# api-design/30-partial-update-field-masks-and-batch-methods — 부분 수정의 세 가지 꼴(Merge Patch · JSON Patch · 필드 마스크)과 일괄 메서드의 부분 실패 — 정리 (힌트)

## 해결하는 문제

[02-rest-and-resource-modeling](../02-rest-and-resource-modeling/2-summary.md)은 "부분 수정 = PATCH"라고 메서드 표에 적었고, [11-concurrency-control-in-apis](../11-concurrency-control-in-apis/2-summary.md)는 "PATCH를 써도 필드 단위 덮어쓰기는 막아 주지 않는다"는 한 줄에서 멈췄다.
이 주제는 그 사이를 채운다. PATCH 요청의 **본문이 무엇을 뜻하는지**는 누가 정하고, 어떤 꼴이 있으며, 꼴마다 무엇을 못 하는가.
뒤쪽 절반은 같은 물음을 여러 자원으로 넓힌다. 한 요청에 수정 여럿을 실으면 그 가운데 하나가 실패했을 때 무엇을 돌려줘야 하는가.
여기서 정한 것은 [13-long-running-operations](../13-long-running-operations/2-summary.md)의 작업 자원(부분 실패를 싣는 자리)과 [07-versioning-and-compatibility](../07-versioning-and-compatibility/2-summary.md)의 호환 규칙(필드를 더해도 옛 클라이언트가 깨지지 않게)으로 이어진다.

자원을 고치는 요청이 풀어야 하는 물음은 셋이다.

- **보내지 않은 필드는 어떻게 되나.** 그대로 두나, 지우나.
- **"지워라"와 "0으로 바꿔라"와 "안 보냈다"를 어떻게 구별하나.**
- **여러 건을 한 번에 보냈을 때 일부만 실패하면 무엇이 저장되고 무엇이 돌아오나.**

- *부분 수정(partial update)*: 자원의 일부 필드만 바꾸고 나머지는 그대로 두는 수정이다. 예: 책의 제목만 바꾸고 저자와 평점은 건드리지 않는다.
- *패치 문서(patch document)*: PATCH 요청의 본문이다. 새 자원의 모습이 아니라 **어떻게 고칠지의 지시**를 담는다(RFC 5789 §2).

쉬운 예: 주소록 카드를 고쳐 달라고 부탁한다.
카드를 통째로 새로 써서 건네면, 내가 모르는 사이에 다른 사람이 적어 둔 메모 칸은 새 카드에 없으니 사라진다.
"전화번호 칸만 이것으로 바꿔 주세요"라고 쪽지를 건네면 메모 칸은 남는다.
카드 100장을 한 묶음으로 맡겼는데 한 장의 번호가 틀렸다면, 맡은 사람은 묶음을 통째로 돌려보낼지 99장만 고치고 한 장을 표시해 돌려줄지를 미리 정해 둬야 한다.

똑같은 구조다.
새 카드가 PUT의 본문, 쪽지가 패치 문서, 메모 칸이 나중에 더해진 필드, 묶음이 일괄 요청이다.

실무 예:
- 서버가 `rating` 필드를 새로 더한 뒤, 그 필드를 모르는 옛 앱이 PUT으로 책을 저장할 때마다 평점이 사라진다(아래 장애 1).
- 재고 1,000건을 한 번에 고치는 요청이 `200`을 돌려줬는데 세 건은 반영되지 않았다(아래 장애 4).

## 동작·원리

### 1. PATCH가 정한 것과 정하지 않은 것

PATCH는 RFC 9110이 아니라 RFC 5789(2010-03)가 정의한다.
RFC 9110은 부분 수정의 길로 둘을 들 뿐이다. 큰 자원의 일부와 겹치는 다른 자원을 따로 두고 그것을 고치거나, "부분 수정용으로 따로 정의된 메서드(예: PATCH)"를 쓴다(§14.5).

```text
 PUT   /books/1   본문 = 자원의 새 모습 전체       → 서버: 저장된 것을 본문으로 바꾼다
 PATCH /books/1   본문 = 고치는 방법(패치 문서)    → 서버: 지금 있는 것에 지시를 적용한다
                  Content-Type = 패치 문서의 형식   ← 형식마다 지시를 읽는 법이 다르다
```

RFC 5789가 **정한 것**은 이렇다.

- PUT의 본문은 자원의 고친 판이고 클라이언트는 저장된 판을 그것으로 바꿔 달라고 요청한다. PATCH의 본문은 지금 서버에 있는 자원을 어떻게 고쳐 새 판을 만들지의 지시다(§2).
- 서버는 변경 전체를 **원자적으로** 적용해야 한다(MUST). 패치 문서 전체를 적용할 수 없으면 일부도 적용하면 안 된다(MUST NOT). 적용 도중의 반쯤 고쳐진 표현을 GET에 내주면 안 된다(§2).
- PATCH는 안전하지도 멱등하지도 않다("neither safe nor idempotent"). 멱등하게 보낼 수는 있다(§2). 멱등 메서드의 뜻은 [05-idempotency-keys](../05-idempotency-keys/2-summary.md)에 있다.
- 알려진 기준 판에서 출발해야 하는 패치 형식을 쓰는 클라이언트는 조건부 요청을 써야 한다(SHOULD). 예로 강한 ETag를 `If-Match`에 싣는다(§2). 조건부 요청은 [11](../11-concurrency-control-in-apis/2-summary.md)의 몫이다.
- 서버는 `Accept-Patch` 응답 헤더로 받는 패치 형식을 알린다. OPTIONS 응답에 실어야 한다(SHOULD, §3.1).

**정하지 않은 것**이 이 주제의 중심이다.

- 패치 문서의 형식은 정하지 않았다. 구현이 지원해야 하는 기본 형식이 없다고 명세가 적는다(§2).
- 그래서 `PATCH /books/1`에 `{"title":"새 제목"}`을 보냈을 때의 뜻은 `Content-Type`과 API 문서가 정한다. 아래 2\~4절이 널리 쓰이는 세 가지 꼴이다.

오류의 상태 코드는 RFC 5789 §2.2가 권하는 것을 표로 옮긴다.

| 상황 | 상태 코드 |
|---|---|
| 패치 문서의 형식이 깨졌다 | 400 |
| 서버가 받지 않는 패치 형식이다 | 415 + `Accept-Patch` |
| 문법은 맞지만 적용하면 자원이 유효하지 않게 된다 | 422 |
| 없는 자원에 적용할 수 없는 패치다 | 404 |
| 자원의 지금 상태에는 적용할 수 없다(있어야 할 구조가 없다) | 409 |
| `If-Match` 조건이 거짓이다 | 412 |

### 2. JSON Merge Patch — 닮은꼴 문서로 고친다

JSON Merge Patch는 RFC 7396(2014-10, RFC 7386을 대체)이 정의한다. 미디어 타입은 `application/merge-patch+json`이다.
패치 문서는 고칠 자원과 **닮은 모양의 JSON**이다. 바꿀 멤버만 적고, 나머지는 적지 않는다.

```text
 저장된 문서                 패치 문서                    결과
 {                           {                            {
   "title": "Goodbye!",        "title": "Hello!",           "title": "Hello!",      ← 바뀜
   "author": {                 "author": {                  "author": {
     "givenName": "John",        "familyName": null           "givenName": "John"   ← 그대로
     "familyName": "Doe"       },                           },                      ← familyName 사라짐
   },                          "tags": ["example"]          "tags": ["example"],    ← 통째로 바뀜
   "tags": ["example",       }                              "content": "..."        ← 그대로
            "sample"],                                    }
   "content": "..."
 }
```

규칙은 RFC 7396 §2의 의사코드 한 덩어리다.

- 패치가 객체면 멤버마다 본다. 값이 `null`이면 대상에서 그 멤버를 **지운다**. 그 밖의 값이면 대상의 같은 이름 멤버에 재귀로 적용한다.
- 패치가 객체가 아니면(배열 · 문자열 · 수) 대상을 패치로 **통째로 바꾼다**.

이 규칙에서 한계 둘이 나온다.

- **배열의 일부만 고칠 수 없다.** 객체가 아닌 대상의 일부를 패치할 수 없다고 §2가 적는다. 태그 하나를 더하려면 배열 전체를 다시 보내야 한다.
- **객체의 멤버 값을 `null`로 바꿀 수 없다.** `null`이 "지워라"의 뜻으로 쓰였기 때문이다. 배열은 통째로 들어가므로 배열 안의 `null`은 그대로 저장된다. §1은 이 형식이 "명시적인 null 값을 쓰지 않는" JSON 문서에 알맞고, 모든 JSON 문법에 맞는 형식은 아니라고 적는다.

### 3. JSON Patch — 연산의 목록으로 고친다

JSON Patch는 RFC 6902(2013-04)가 정의한다. 미디어 타입은 `application/json-patch+json`이다.
패치 문서는 **연산 객체의 배열**이다. 서버는 배열의 차례대로 하나씩 적용하고, 앞 연산의 결과가 다음 연산의 대상이 된다(§3).

```json
[
  { "op": "test",    "path": "/stock",  "value": 5 },
  { "op": "replace", "path": "/stock",  "value": 4 },
  { "op": "add",     "path": "/tags/-", "value": "new" },
  { "op": "remove",  "path": "/author/familyName" }
]
```

- 연산은 여섯이다: `add` · `remove` · `replace` · `move` · `copy` · `test`(§4).
- `path`는 JSON Pointer(RFC 6901)다. `/`로 나눈 토큰의 줄이고, 배열에서는 토큰이 0부터 세는 번호다.
  - *JSON Pointer*: JSON 문서 안의 한 자리를 가리키는 문자열이다. 예: `/author/familyName`. 멤버 이름에 든 `~`는 `~0`으로, `/`는 `~1`로 적는다(RFC 6901 §3).
- `add`의 경로 끝이 `-`면 배열의 **맨 뒤에 덧붙인다**(§4.1). 배열 전체를 다시 보내지 않아도 된다.
- `remove` · `replace`는 그 자리가 있어야 성공한다(§4.2 · §4.3). `add`는 멤버가 이미 있으면 값을 바꾼다(§4.1).
- `test`는 그 자리의 값이 주어진 값과 같은지 확인한다. 다르면 그 연산이 실패한다(§4.6).
- 연산 하나가 실패하면 패치 전체가 성공하지 않은 것이다(§5). HTTP PATCH는 원자적이므로, 뒤쪽의 `test`가 실패하면 앞쪽 `replace`도 적용되지 않은 것으로 끝나야 한다고 명세가 예를 든다(§5).

`test`를 맨 앞에 두면 패치 문서 안에 조건을 넣은 셈이 된다. "재고가 5일 때만 4로 바꿔라"가 요청 하나로 표현된다.
자원 전체의 판을 보는 `If-Match`와 달리 **내가 기대하는 필드 하나**만 본다.

### 4. 필드 마스크 — 고칠 필드의 이름을 따로 보낸다

필드 마스크는 Google의 API 지침(AIP-134 · AIP-161)과 Protocol Buffers의 `google.protobuf.FieldMask`가 정한 꼴이다. IETF 표준이 아니라 회사 지침이다.
본문에는 자원을 싣고, **어느 필드를 고칠지는 본문 밖의 목록**으로 보낸다.

```text
 PATCH /v1/publishers/p1/books/b1?updateMask=title,author.givenName
 { "title": "새 제목", "author": { "givenName": "Jane" }, "rating": 1 }
                                                           └ 마스크에 없다 → 서버가 무시한다
```

- *필드 마스크(field mask)*: 필드 경로의 집합이다. 경로는 `.`으로 하위 필드를 가리킨다(예: `author.given_name`). JSON에서는 쉼표로 이은 문자열 하나로 적고 필드 이름은 lowerCamel로 바꾼다(`field_mask.proto` 주석).
- 서버는 마스크가 가리킨 필드만 바꾸고 나머지는 그대로 둔다. 본문에 값이 있어도 마스크에 없으면 무시한다(`field_mask.proto` 주석).
- 마스크를 **생략하면** 서버는 "본문에 채워진(비어 있지 않은) 필드 전부"를 마스크로 삼아야 한다(AIP-134, must). proto3에서 `optional` 없이 선언한 수 필드는 0과 "안 보냄"이 구별되지 않으므로, 0을 보내도 채워진 필드로 세지 못한다. `optional`을 붙인 필드는 0도 보낸 것으로 구별된다(protobuf.dev "Field Presence").
- 마스크가 있는데 **경로가 하나도 없으면** 아무것도 하지 않고 지금 자원을 돌려줘야 한다(AIP-134, should).
- `*`는 **전체 교체**(PUT과 같은 뜻)다. Update 메서드는 이 값을 받아야 한다(AIP-134, must). 다만 표준 Protocol Buffers 라이브러리는 `*`를 경로로 알지 못하므로 서비스가 직접 처리해야 한다(AIP-134, 2026-10-08 개정).
- 반복 필드는 통째로만 가리킨다. 번호로 원소 하나를 가리키는 경로(`authors.0`)는 `INVALID_ARGUMENT`로 거절해야 한다(AIP-161, must).
- 쓸 때 스키마에 없는 필드를 가리킨 마스크는 `INVALID_ARGUMENT`로 거절하는 것이 권고다(AIP-161, should).

마스크가 따로 있어서 풀리는 것이 "안 보냄"과 "비움"의 구별이다.
수 · 문자열 같은 기본형 필드는, 마스크에 이름이 있는데 본문에 값이 없으면 **그 필드를 비워라**는 뜻이 된다. 마스크에 이름이 없으면 건드리지 않는다.
Java의 `FieldMaskUtil`은 이때 대상 필드를 기본값으로 바꾸고, 옵션을 켜면 아예 지운다(`FieldMaskUtil.java` 주석).
proto3에서 0과 "안 보냄"이 선 위에서 같아지는 까닭은 [08-schema-and-serialization](../08-schema-and-serialization/2-summary.md) 장애 5에 있다.

라이브러리마다 동작이 다른 곳이 있다는 것도 원문이 적는다.
`field_mask.proto` 주석은 수정에서 반복 필드를 가리키면 새 값이 기존 값 **뒤에 덧붙는다**고 적고, 하위 메시지를 가리키면 새 값이 기존 하위 메시지에 **병합된다**고 적는다. 구현이 이 기본 동작을 바꾸는 옵션을 줄 수 있다고도 덧붙인다.
그래서 하위 메시지를 비우려면 서비스가 병합이 아니라 교체로 처리해야 한다. C++ 라이브러리는 교체 옵션을 켜야 본문에 없는 하위 메시지를 지운다(`field_mask_util.h` 주석).
빈 마스크와 `*`의 동작도 라이브러리마다 다르니 서비스가 직접 확인하라고 적는다.

### 실험: 같은 수정을 세 꼴로 보낸다

세 꼴의 규칙을 Node로 짧게 구현해 같은 문서에 적용했다. Merge Patch는 RFC 7396 §2의 의사코드를 그대로 옮겼다.

```javascript
// patch30.mjs — RFC 7396 §2 의 의사코드 그대로
function mergePatch(target, patch) {
  if (patch !== null && typeof patch === 'object' && !Array.isArray(patch)) {
    if (target === null || typeof target !== 'object' || Array.isArray(target)) target = {};
    for (const [name, value] of Object.entries(patch)) {
      if (value === null) delete target[name];
      else target[name] = mergePatch(target[name], value);
    }
    return target;
  }
  return patch;
}
```

(실험, Node v18.19.1 · Linux 7.0.0, 2027-01-01 — 두 번 돌려 같은 출력)

```text
[E1] Merge Patch — RFC 7396 §3 의 예
  결과: {"title":"Hello!","author":{"givenName":"John"},"tags":["example"],"content":"This will be unchanged","phoneNumber":"+01-123-456-7890"}
  {"tags":["new"]} 를 보내면 tags = ["new"]  ← 덧붙지 않고 통째로 바뀜
  {"deletedAt":null} 을 보내면 {"nickname":"jd"}  ← 값 null 로 남지 않고 멤버가 사라짐
  같은 패치를 두 번 적용한 결과가 한 번과 같은가: true
[E2] JSON Patch — 연산의 차례 · test · 원자성
  add /tags/- 한 번: ["example","sample","new"]  두 번: ["example","sample","new","new"]
  복사본에 적용(원자적) → 실패(test failed at /stock) | 저장된 문서의 title = "Goodbye!" stock = 5
  원본을 바로 고침 → 실패(test failed at /stock) | 저장된 문서의 title = "Hello!" stock = 5
  포인터 /a~1b 와 /m~0n 이 가리킨 멤버: {"a/b":10,"m~n":20}
[E3] 두 사람이 같은 판을 읽고 태그를 하나씩 더한다(조건부 요청 없음)
  Merge Patch(배열을 통째로 보냄): ["a","bob"]
  JSON Patch(add /tags/-):         ["a","alice","bob"]
  Merge Patch(서로 다른 멤버):     {"title":"T2","price":90}
[E4] 필드 마스크 — 자원에 rating 이 나중에 더해졌고 옛 클라이언트는 title · author 만 안다
  PUT(본문으로 통째 교체):       {"name":"books/1","title":"Mary Poppins (2판)","author":"P.L. Travers"}
  PATCH update_mask=title:       {"name":"books/1","title":"Mary Poppins (2판)","author":"P.L. Travers","rating":5}
  PATCH update_mask=* :          {"name":"books/1","title":"Mary Poppins (2판)","author":"P.L. Travers"}
  PATCH 마스크 없음, {rating:0}:  {"name":"books/1","title":"Mary Poppins","author":"P.L. Travers","rating":5}
  PATCH update_mask=rating, {rating:0}: {"name":"books/1","title":"Mary Poppins","author":"P.L. Travers","rating":0}
  PATCH update_mask=rating, 본문에 rating 없음: {"name":"books/1","title":"Mary Poppins","author":"P.L. Travers"}
  PATCH update_mask=ratnig → INVALID_ARGUMENT: unknown field ratnig
```

- 관찰 1 (E1) — 첫 줄은 RFC 7396 §3이 적은 결과 문서와 멤버와 값이 같다. `null`은 멤버를 지웠고 배열은 통째로 바뀌었다.
- 관찰 2 (E1 · E2) — 같은 Merge Patch를 두 번 적용해도 결과가 같았다. `add /tags/-`는 두 번 적용하자 `"new"`가 둘이 됐다. 같은 PATCH라도 패치 형식과 연산에 따라 재시도의 결과가 다르다.
- 관찰 3 (E2) — `replace` 뒤의 `test`가 실패했을 때, 복사본에 적용하고 성공해야 바꿔 끼우는 구현은 문서가 그대로였다. 원본을 바로 고치는 구현은 요청이 실패했는데 `title`이 바뀌어 있었다. RFC 5789의 원자성을 어긴 모습이다.
- 관찰 4 (E3) — 두 사람이 같은 판을 읽고 태그를 하나씩 더했다. Merge Patch는 배열 전체를 보내야 하므로 뒤에 쓴 쪽이 앞사람의 태그를 지웠다. `add /tags/-`는 둘 다 남았다. 서로 다른 멤버를 고친 Merge Patch 둘은 둘 다 남았다.
- 관찰 5 (E4) — PUT과 `update_mask=*`는 옛 클라이언트가 모르는 `rating`을 지웠다. `update_mask=title`은 남겼다.
- 관찰 6 (E4) — 마스크 없이 `rating: 0`을 보내면 바뀌지 않았다. 실험의 구현이 `optional` 없는 proto3 필드처럼 0을 "채워진 값"으로 세지 않아 암묵 마스크에 들지 않았기 때문이다. 마스크에 `rating`을 적어야 0이 됐고, 마스크에만 있고 본문에 없으면 필드가 비워졌다.

실험의 필드 마스크는 최상위 필드 이름만 다루는 축소판이다. 실제 Protocol Buffers 라이브러리의 동작을 돌려 본 것은 아니다.

### 5. 세 꼴을 견준다

세 꼴이 같은 물음에 내는 답을 표로 모은다.

| 물음 | Merge Patch | JSON Patch | 필드 마스크 |
|---|---|---|---|
| 본문의 모양 | 자원과 닮은 JSON | 연산의 배열 | 자원 + 필드 이름 목록 |
| 필드를 지우려면 | 값에 `null` | `remove` 연산 | 마스크에 적고 본문에서 뺀다 |
| 배열 원소 하나 | 못 한다(배열 전체) | `add` · `remove`에 번호나 `-` | 못 한다(필드 전체) |
| 조건을 싣나 | 없다 | `test` 연산 | 없다(자원의 `etag` 필드를 따로) |
| 정한 곳 | RFC 7396 | RFC 6902 | AIP-134 · 161(회사 지침) |

- Merge Patch는 클라이언트가 쓰기 쉽다. 고칠 것만 적은 JSON이 곧 패치다. 대신 `null`과 배열에서 표현력이 모자란다.
- JSON Patch는 표현력이 가장 크다. 대신 클라이언트가 경로와 연산을 만들어야 하고, 서버는 경로가 가리키는 자리가 고쳐도 되는 필드인지 연산마다 검사해야 한다.
- 필드 마스크는 본문의 스키마가 자원과 같아서 Protocol Buffers처럼 "안 보냄"을 표현하기 어려운 형식과 잘 맞는다. 대신 마스크와 본문을 따로 맞춰 보내야 한다.

한 API가 여러 꼴을 `Content-Type`으로 가려 받기도 한다.
Kubernetes API는 PATCH를 `Content-Type`에 따라 넷으로 나눠 받고, 그 가운데 `application/json-patch+json`과 `application/merge-patch+json`이 위의 두 표준이다(Kubernetes "API Concepts").

### 6. 부분 응답 — 돌려줄 필드를 고른다

수정의 반대편에 같은 물음이 있다. 자원이 크거나 일부 필드가 계산하기 비쌀 때 **응답에 무엇을 실을지**를 클라이언트가 고르게 하는 것이다.

- **보기(view) 열거형** — 미리 정해 둔 몇 가지 묶음 가운데 고른다(예: `BASIC` · `FULL`). 내놓을 조합이 적고 미리 정해져 있을 때 알맞다. AIP-157은 부분 응답이 필요하면 이것을 먼저 쓰라고 권한다(should). 보기에 필드를 더하는 것은 되지만 빼면 깨지는 변경이다(must not).
- **읽기용 필드 마스크** — 필드 이름을 하나하나 고른다. 호출자가 돌려받을 필드를 세밀하게 정한다. AIP-157은 마스크를 요청 메시지의 필드가 아니라 옆길(쿼리 파라미터 · 헤더)로 받으라고 권한다. Google Cloud API는 `$fields`(또는 `fields`) 쿼리 파라미터와 `X-Goog-FieldMask` 헤더를 쓴다(Google Cloud "System parameters"). 마스크를 생략하면 전부(또는 문서에 적은 기본 보기)를 돌려줘야 한다(AIP-157, must).
- **JSON:API의 sparse fieldsets** — `fields[TYPE]=title,body`처럼 자원 종류마다 돌려받을 필드를 쉼표로 적는다. 필드를 좁혀 요청받은 서버는 그 종류의 자원에 다른 필드를 더 실으면 안 된다(JSON:API v1.1, MUST NOT).
- **`Prefer: return=minimal`** — 수정에 성공했을 때 본문을 최소로 달라는 요청이다. 보통 `204`가 된다. `return=representation`은 반대로 수정 뒤의 표현을 달라는 요청이다(RFC 7240 §4.2). 서버가 따를지는 서버가 정한다.

AIP-134는 Update의 응답에 자원 전체를 싣는 것을 기본으로 권한다(should).
표준 메서드가 부분 응답을 **기본값**으로 삼으면 선언형 클라이언트의 효과가 떨어질 수 있다고 AIP-157이 적는다. 다만 목록(List)의 기본 보기는 `BASIC`으로 하라고 권한다(should). 읽기용 마스크의 기본값을 나중에 바꾸는 것은 깨지는 변경이라고도 적는다.
클라이언트가 필드를 고르는 것을 언어의 중심에 둔 쪽이 [17-graphql](../17-graphql/2-summary.md)이다.

### 7. 일괄 메서드 — 한 요청에 여러 자원

같은 종류의 자원 여럿을 한 요청으로 다루는 메서드다. 왕복을 줄이는 성능의 이야기는 [reliability/40-batching-and-round-trips](../../reliability/40-batching-and-round-trips/2-summary.md)에 있다. 여기서는 **계약**만 본다.

```text
 GET  /v1/publishers/p1/books:batchGet?names=...      → { books: [...] }      요청한 차례 그대로
 POST /v1/publishers/p1/books:batchCreate   { requests: [ CreateBookRequest, ... ] }
 POST /v1/publishers/p1/books:batchUpdate   { requests: [ UpdateBookRequest, ... ] }
 POST /v1/publishers/p1/books:batchDelete   { names: [...] }
```

AIP-231 · 233 · 234 · 235가 정하는 꼴이다.

- URI는 컬렉션 뒤에 `:batchGet` 같은 접미사를 붙인다. 조회는 GET, 나머지 셋은 POST다.
- 일괄 수정의 `requests`에는 단건 Update의 요청 메시지를 그대로 넣는다. 그래서 항목마다 `update_mask`를 실을 수 있다. `update_mask`를 일괄 요청의 바깥에 한 번만 적게 끌어올려도 되고, 안팎에 다 적었으면 두 값이 같아야 한다(AIP-234).
- 일괄 조회의 응답은 요청의 `names`와 **같은 차례**여야 한다(AIP-231, must).
- 한 번에 받을 수 있는 최대 건수를 문서에 적어야 한다(should). AIP의 예시 주석은 1000건이다(예시).
- 일괄 삭제에서 필터로 대상을 고르는 것은 지원하면 안 된다(AIP-235, must not). 단건 삭제 요청을 담는 꼴에는 "그것 없이는 꼭 필요한 쓰임을 지원할 수 없을 때"라는 예외가 붙는다.

핵심은 **일부가 실패했을 때의 약속**이다.

```text
 원자적(all-or-nothing)                 부분 성공(partial success)
 [r0 r1 r2(실패) r3]                    [r0 r1 r2(실패) r3]
   → 아무것도 저장하지 않는다              → r0 r1 r3 은 저장, r2 만 실패
   → 오류 응답 하나                        → 응답 안에 "2번이 이래서 실패"
```

- 일괄 조회는 원자적이어야 한다. 전부 성공하거나 전부 실패한다(AIP-231, must).
- 일괄 생성 · 수정 · 삭제는 원자적일 수도 부분 성공일 수도 있다. 다만 **응답을 바로 돌려주는(동기) 일괄 메서드는 원자적이어야 한다**(AIP-233 · 234 · 235, must).
- 부분 성공을 지원하려면 장기 실행 작업(`Operation`)을 돌려주고, 그 메타데이터에 `map<int32, google.rpc.Status> failed_requests`를 둔다. 키는 요청 목록에서의 **번호**이고 값은 단건 메서드가 냈을 오류다(must).
- 전부 실패했으면 `Operation.error`를 `ABORTED`로 채운다(must). 서버가 다시 시도해 성공할 수 있는 일시 오류는 `failed_requests`에 싣지 않는다(must not).
- 고르는 기준으로 AIP는 둘을 든다. 데이터베이스 트랜잭션을 그대로 넘기는 단순한 연산은 원자적으로, 복잡한 자원을 다루는 연산은 부분 성공으로 한다. 그리고 큰 묶음이 한두 건 때문에 통째로 실패하는 것을 호출자가 받아들일 수 있는지를 본다.

동기 응답에서 부분 성공을 막는 까닭을 AIP-233의 근거 절이 적는다.
동기 응답의 상태 코드에는 부분 실패를 전할 뚜렷한 길이 없다. `OK`는 전부 됐다는 뜻으로 읽히기 때문이다.
그래서 이미 있는 동기 일괄 메서드의 응답에 "일부 실패" 필드를 더하는 것은 깨지는 변경이다. 옛 클라이언트는 `OK`를 전부 성공으로 읽는다.
이미 있는 동기 메서드에 부분 성공이 필요하면, 그 메서드는 그대로 두고 `Operation`을 돌려주는 새 판을 만들어야 한다(must).
이미 `Operation`을 돌려주던 메서드라면 원자적인 기본 동작을 지키고, 요청에 `bool return_partial_success` 필드를 더해 켠 호출자에게만 부분 성공으로 동작한다(AIP-233 · 234 · 235).
작업 자원은 응답의 상태 코드가 작업의 결과를 말하지 않고, 클라이언트가 본문을 봐야 결과를 안다. 그래서 부분 상태를 싣기에 낫다.
작업 자원의 꼴은 [13-long-running-operations](../13-long-running-operations/2-summary.md)에 있다.

실패를 번호로 가리키는 까닭도 근거 절에 있다.
오류만 늘어놓은 목록은 어느 요청의 것인지 알 수 없다. 요청 ID를 키로 쓰면 클라이언트가 ID와 요청의 대응표를 따로 들고 있어야 한다. 실패한 요청을 응답에 되돌려 싣는 것은 사용자 데이터를 다시 내보내는 일이라 피한다.

### 8. 부분 실패를 알리는 다른 꼴 — 항목별 상태

Google의 지침 밖에는 동기 응답에 항목별 결과를 싣는 API가 있다. 두 꼴을 7절의 작업 자원과 나란히 놓는다.

| 꼴 | 겉의 상태 코드 | 항목의 결과 | 예 |
|---|---|---|---|
| 겉은 200, 안에 항목별 상태 | 200 | 항목마다 `status` | Microsoft Graph `$batch` · Elasticsearch `_bulk` |
| 207 Multi-Status | 207 | 항목마다 상태 | WebDAV(RFC 4918) |
| 작업 자원 | 작업 조회는 200 | 메타데이터의 실패 표 | AIP-233 · 234 · 235 |

- Microsoft Graph의 JSON 일괄 요청은 요청마다 `id`를 달게 하고, 응답은 요청과 **다른 차례**로 올 수 있어 `id`로 맞춘다. 일괄 요청 자체가 읽히면 겉의 상태는 `200`이고, 이 `200`은 안의 요청이 성공했다는 뜻이 아니라고 문서가 적는다. 한 번에 20건까지다.
- Elasticsearch `_bulk`는 응답 최상위의 `errors`가 `true`면 하나 이상이 실패한 것이고, `items`는 보낸 차례대로 항목의 결과를 싣는다.
- `207 Multi-Status`는 WebDAV가 정의한 상태 코드다. 여러 독립된 연산의 상태를 한 응답에 싣는다(RFC 4918 §11.1). 겉이 207이어도 성공과 실패는 본문을 봐야 알고, 성공 · 부분 성공 · 실패 어느 때나 쓸 수 있다고 명세가 적는다(§13). 기본 본문은 XML이다. JSON API가 207을 빌려 쓸 때 본문의 꼴은 API가 스스로 정해야 한다.

어느 꼴이든 겉의 상태 코드가 2xx다. 상태 코드만 보는 클라이언트 · 모니터링 · 재시도 로직은 실패를 보지 못한다([03-status-codes-for-apis](../03-status-codes-for-apis/2-summary.md)가 다룬 "200에 오류 본문"과 같은 문제가 항목 단위로 생긴다).

### 실험: 일괄 수정의 세 가지 응답과 상태 코드만 보는 클라이언트

Node의 `http` 서버에 일괄 수정 엔드포인트 셋을 두고 같은 요청을 보냈다. 넷 가운데 셋째(`b3`)의 재고가 음수라 검증에 걸린다. 처음 재고는 모두 10이다.

```javascript
// patch30.mjs — 항목별 결과를 차례대로 돌려주는 쪽
const results = requests.map((item, index) => {
  const failure = validate(item);
  if (failure) return { index, status: failure.code, error: failure.message };
  books.get(item.id).stock = item.stock;
  return { index, status: 200 };
});
```

(실험, Node v18.19.1 `node:http` + 내장 `fetch` · 루프백, 2027-01-01 — 두 번 돌려 같은 출력)

```text
[E5] 일괄 수정 — 넷 가운데 셋째가 검증에 걸린다(stock 이 음수)
  POST /books:batchUpdate → HTTP 400
    본문: {"error":{"index":2,"code":400,"message":"stock must be >= 0"}}
    저장소: b1=10 b2=10 b3=10 b4=10 | 상태 코드만 보는 클라이언트(response.ok): 실패로 봄
  POST /books:batchUpdatePartial → HTTP 200
    본문: {"failedCount":1,"results":[{"index":0,"status":200},{"index":1,"status":200},{"index":2,"status":400,"error":"stock must be >= 0"},{"index":3,"status":200}]}
    저장소: b1=7 b2=3 b3=10 b4=0 | 상태 코드만 보는 클라이언트(response.ok): 전부 성공으로 봄
  POST /books:batchUpdatePartial207 → HTTP 207
    본문: {"failedCount":1,"results":[{"index":0,"status":200},{"index":1,"status":200},{"index":2,"status":400,"error":"stock must be >= 0"},{"index":3,"status":200}]}
    저장소: b1=7 b2=3 b3=10 b4=0 | 상태 코드만 보는 클라이언트(response.ok): 전부 성공으로 봄
[E6] 항목별 결과를 읽는 클라이언트 — 실패한 항목만 고쳐 다시 보낸다
  1차: 성공 b1,b2,b4 | 실패 b3(400 stock must be >= 0)
  2차(실패한 것만, 값을 고쳐서): 성공 b3 | 실패 0 건 | 저장소: b1=7 b2=3 b3=0 b4=0
```

- 관찰 1 (E5 원자적) — 하나가 걸리자 넷 모두 저장되지 않았다. 응답은 오류 하나이고 상태 코드만 봐도 실패를 안다.
- 관찰 2 (E5 부분 성공) — 셋은 저장되고 `b3`만 그대로다. 겉의 상태가 200이든 207이든 `response.ok`는 참이라, 상태 코드만 보는 클라이언트는 전부 성공으로 읽었다. 207로 바꾸는 것만으로는 이런 클라이언트를 구하지 못한다.
- 관찰 3 (E6) — 결과의 `index`로 요청을 다시 찾아 실패한 것만 고쳐 보내자 넷이 모두 반영됐다. 부분 성공 계약에서 클라이언트가 해야 하는 일이 이것이다.

## 쓰이는 자료구조·알고리즘

- **트리의 재귀 병합** — Merge Patch는 JSON 객체 트리 둘을 뿌리부터 같이 내려가며 합친다. 객체끼리 만나면 더 내려가고, 객체가 아닌 것을 만나면 그 자리에서 바꾼다. 그래서 배열 안으로는 내려가지 못한다.
- **트리의 경로** — JSON Pointer와 필드 마스크의 경로는 둘 다 뿌리에서 한 마디까지의 이름 줄이다. 필드 마스크는 경로의 집합이고, `author`가 있으면 `author.given_name`은 그 안에 든다. 경로를 접두사로 묶어 다루는 구조는 [data-structure/09-trie](../../data-structure/09-trie/2-summary.md)에 있다.
- **복사해서 고친 뒤 바꿔 끼우기** — 패치를 복사본에 다 적용하고, 성공했을 때만 저장된 것과 바꾼다. 실험 E2의 원자적 구현이 이것이다. 데이터베이스에서는 트랜잭션이 같은 일을 한다.
- **compare-and-swap** — JSON Patch의 `test` + `replace`와 `If-Match`는 둘 다 "기대한 값이면 바꾼다"다. 서버 안에서 검사와 쓰기를 한 덩어리로 해야 하는 까닭은 [11](../11-concurrency-control-in-apis/2-summary.md) 4절과 [database/17-occ-and-timestamp-ordering](../../database/17-occ-and-timestamp-ordering/2-summary.md)에 있다.
- **번호를 키로 둔 표** — 일괄 응답의 실패 표(`failed_requests`)는 요청 배열의 번호를 키로 쓴다. 클라이언트는 자기가 보낸 배열에서 그 번호를 바로 꺼낸다.

## 적용 — 풀어나가는 법

### 1. 부분 수정의 꼴을 고르는 차례

1. **자원의 스키마를 본다.** 값으로서의 `null`이 뜻을 갖는 필드가 있는가. 원소 단위로 고치는 배열이 있는가. 둘 다 없으면 Merge Patch로 충분하다.
2. **배열을 원소 단위로 고쳐야 하면** JSON Patch를 받거나, 그 배열을 하위 자원으로 떼어 낸다(`POST /books/1/tags` · `DELETE /books/1/tags/new`). 하위 자원으로 떼면 패치 형식이 필요 없어진다.
3. **스키마가 Protocol Buffers이거나 "0으로 바꿔라"와 "안 보냄"을 구별해야 하면** 필드 마스크를 쓴다.
4. **받는 형식을 `Content-Type`으로 못 박는다.** `application/json`으로 온 PATCH의 뜻을 어림하지 않는다. 받지 않는 형식은 415와 `Accept-Patch`로 답한다.
5. **고칠 수 없는 필드를 정한다.** ID · 생성 시각 · 상태 필드처럼 서버가 정하는 필드를 패치가 건드리면 무시할지 거절할지 문서에 적는다. AIP-134는 상태 필드를 Update로 직접 쓰게 하면 안 된다고 적는다(must not).
6. **원자성을 지킨다.** 검증과 적용을 한 트랜잭션 안에서 하거나, 복사본에 적용한 뒤 한 번에 저장한다.
7. **경합이 있으면 조건부 요청을 함께 받는다.** 값을 정하는 수정은 어느 꼴이든 같은 필드를 둘이 고치면 뒤에 쓴 쪽이 덮는다. `If-Match`(또는 자원의 `etag` 필드)를 받는다. JSON Patch면 `test` 연산도 쓸 수 있다.

### 2. 일괄 메서드의 계약을 정하는 차례

1. **일괄이 필요한지 먼저 본다.** 단건 요청을 HTTP/2 연결 하나로 동시에 보내는 것으로 충분하면 일괄 메서드를 만들지 않는다. 부분 실패의 계약이 통째로 생기기 때문이다.
2. **원자적인가 부분 성공인가를 정하고 문서 첫 줄에 적는다.** 한 트랜잭션으로 끝나는 크기면 원자적이 호출자에게 쉽다.
3. **최대 건수와 본문 크기의 상한을 정한다.** 넘으면 400으로 거절한다. 상한이 없으면 요청 하나가 긴 트랜잭션과 긴 락이 된다.
4. **부분 성공이면 응답의 꼴을 정한다.** 항목의 결과를 요청의 번호나 ID에 묶고, 응답 최상위에 "실패가 있다"를 한 번에 알 수 있는 값을 둔다(`errors: true` · 실패 건수).
5. **재시도의 약속을 정한다.** 일괄 요청 전체를 다시 보내도 되는가. 이미 성공한 항목이 두 번 적용되지 않으려면 항목이 멱등해야 한다(값을 정하는 수정 · 멱등 키).
6. **한도를 어떻게 셀지 정한다.** 일괄 요청 하나를 한 건으로 셀지 항목 수로 셀지는 [14-rate-limit-and-quota-contracts](../14-rate-limit-and-quota-contracts/2-summary.md)의 물음이다. Microsoft Graph는 일괄 요청 안의 요청을 하나하나 한도에 견준다.

### 3. 일괄 응답을 읽는 클라이언트

```javascript
// patch30.mjs — 항목별 결과를 요청과 다시 잇는다
function splitBatchResult(requests, body) {
  const succeeded = [], failed = [];
  for (const result of body.results) (result.status === 200 ? succeeded : failed).push({ request: requests[result.index], result });
  return { succeeded, failed };
}
```

- 겉의 상태 코드가 2xx여도 항목별 결과를 **전부** 읽는다(실험 E6).
- 실패한 항목은 오류의 종류로 나눈다. 400 · 404 · 409처럼 다시 보내도 같은 결과인 것은 사람이나 상위 로직에 넘기고, 429 · 503처럼 일시적인 것만 다시 보낸다.
- 응답의 차례가 요청과 같다고 문서가 약속하지 않았으면 차례에 기대지 않고 ID로 맞춘다.

### 4. 진단 — 서버가 무엇을 받는지 확인한다

아래 명령은 꼴을 보이려는 예다. 이 PC에서 돌리지 않았다.

```bash
curl -si -X OPTIONS https://api.example.com/books/1 | grep -i -E 'allow|accept-patch'
curl -si -X PATCH https://api.example.com/books/1 \
     -H 'Content-Type: application/merge-patch+json' -H 'If-Match: "7"' \
     -d '{"title":"새 제목"}'
```

- 수정이 "안 먹는다"면 차례대로 본다. 요청의 `Content-Type`은 무엇인가. 서버는 그것을 어느 꼴로 읽는가. 마스크가 있는 API면 마스크에 그 필드가 있는가.
- 수정 뒤 다른 필드가 사라졌다면 요청이 PUT인지, 마스크가 `*`인지, Merge Patch에 배열이나 객체를 통째로 실었는지 본다.
- 지표: 일괄 응답의 **항목 실패 수**를 HTTP 상태와 따로 센다. 겉이 200인 응답은 HTTP 오류율에 잡히지 않는다.

## 장애 시나리오와 대처

### 1. PUT으로 통째로 바꿔 새 필드가 지워진다

- **현상**: 서버에 필드를 더한 뒤 그 값이 가끔 사라진다. 옛 버전 앱을 쓰는 사용자가 저장한 자원에서만 그렇다.
- **보이는 형태**: 요청은 200이다. 저장 전후를 견주면 옛 앱이 모르는 필드가 비어 있다(실험 E4의 PUT · `update_mask=*`).
- **원인**: PUT의 본문은 자원의 새 모습 전체다. 옛 클라이언트의 본문에는 새 필드가 없으니 서버가 지운다. AIP-134는 이 때문에 자원에 필드를 더하는 것이 PUT에서는 호환이 깨지는 변경이 된다고 적는다.
- **대처**: 수정은 PATCH로 받는다. 마스크의 `*`는 클라이언트가 자원의 모든 필드를 안다고 확신할 때만 쓰게 한다. 호환 규칙은 [07](../07-versioning-and-compatibility/2-summary.md)에 있다.

### 2. Merge Patch로 배열에 하나 더하려다 남의 원소를 지운다

- **현상**: 두 운영자가 같은 상품에 태그를 하나씩 붙였는데 한 사람의 태그만 남는다.
- **보이는 형태**: PATCH 두 건이 모두 200이다. 뒤 요청의 본문에 배열 전체가 들어 있다(실험 E3: `["a","bob"]`).
- **원인**: Merge Patch는 배열을 통째로 바꾼다. 클라이언트가 읽은 판의 배열에 자기 원소를 더해 보내므로, 그 사이에 들어온 다른 원소가 없어진다. [11](../11-concurrency-control-in-apis/2-summary.md)의 lost update가 필드 하나 안에서 생긴 것이다.
- **대처**: `If-Match`를 받는다. 또는 원소 단위 연산(JSON Patch `add /tags/-`)이나 하위 자원(`POST /books/1/tags`)을 준다.

### 3. null이나 0을 보냈는데 뜻대로 되지 않는다

- **현상**: 필드를 비우려고 `null`을 보냈더니 응답에서 필드가 아예 사라져 클라이언트가 깨진다. 또는 할인율을 0으로 바꾸려 했는데 그대로다.
- **보이는 형태**: Merge Patch 뒤 GET 응답에 그 멤버가 없다(실험 E1). 마스크 없는 Update에 `rating: 0`을 보내면 200인데 값이 그대로다(실험 E4).
- **원인**: Merge Patch의 `null`은 "지워라"다. 마스크를 생략한 Update는 채워진 필드만 고치는데, `optional` 없는 proto3 필드의 0과 빈 문자열은 채워진 값이 아니다.
- **대처**: `null`이 값으로 필요한 스키마면 Merge Patch를 쓰지 않는다. 기본값으로 바꿔야 하는 필드는 마스크에 이름을 적어 보낸다. 클라이언트는 "없는 멤버"와 `null`을 같게 읽도록 짠다.

### 4. 일괄 응답의 200만 보고 전부 성공으로 처리한다

- **현상**: 재고 동기화가 끝났다고 기록됐는데 몇 건이 옛 값이다. 다음 동기화까지 아무도 모른다.
- **보이는 형태**: 일괄 요청의 HTTP 상태는 200(또는 207)이다. 본문의 항목 결과에 실패가 섞여 있다(실험 E5). HTTP 오류율 그래프에는 아무것도 없다.
- **원인**: 클라이언트가 겉의 상태 코드만 본다. 또는 서버가 원자적이던 일괄 메서드를 말없이 부분 성공으로 바꿨다.
- **대처**: 클라이언트는 항목 결과를 전부 읽고 실패를 따로 처리한다(실험 E6). 서버는 항목 실패 수를 지표로 내고, 이미 있는 동기 일괄 메서드의 뜻을 바꾸지 않는다(부분 성공은 새 메서드로 연다 — 원리 7절).

### 5. 덧붙이는 패치를 재시도해 원소가 두 번 들어간다

- **현상**: 타임아웃 뒤 재시도한 요청 때문에 같은 태그 · 같은 줄이 두 번 들어간다.
- **보이는 형태**: 같은 본문의 PATCH가 짧은 간격으로 두 번, 둘 다 200이다(실험 E2: `"new"`가 둘).
- **원인**: PATCH는 멱등하다고 약속된 메서드가 아니다. `add /tags/-`처럼 지금 상태에 기대는 연산은 적용할 때마다 결과가 달라진다. 라이브러리나 프록시가 PATCH를 자동으로 다시 보내면 안 되는 까닭이다.
- **대처**: `If-Match`를 걸어 두 번째 요청이 412가 되게 한다. 또는 배열 전체가 읽은 판과 같은지 보는 `test`를 패치 앞에 두거나(`{"op":"test","path":"/tags","value":["example","sample"]}`), 멱등 키를 받는다([05](../05-idempotency-keys/2-summary.md)). 마지막 원소 하나만 보는 `test`(`/tags/1`)로는 막지 못한다. 첫 요청이 그 뒤에 덧붙였을 뿐이라 두 번째 요청의 `test`도 통과한다.

### 6. 패치가 중간에 실패해 자원이 반쯤 고쳐진다

- **현상**: PATCH가 4xx로 실패했는데 자원을 다시 읽으면 일부 필드가 바뀌어 있다.
- **보이는 형태**: 실패 응답 뒤의 GET에서 앞쪽 연산의 결과가 보인다(실험 E2의 "원본을 바로 고침").
- **원인**: 서버가 연산을 하나씩 저장소에 바로 쓴다. 뒤 연산의 검증이나 `test`가 실패해도 앞의 쓰기는 남는다.
- **대처**: 한 트랜잭션 안에서 적용하거나, 메모리의 복사본에 전부 적용하고 검증한 뒤 한 번에 저장한다. 실패하는 패치를 보낸 뒤 자원이 그대로인지 보는 테스트를 둔다.

## 핵심 문장

- PATCH의 본문은 자원의 새 모습이 아니라 고치는 지시다. 지시를 읽는 법은 RFC 5789가 아니라 `Content-Type`이 가리키는 패치 형식이 정한다.
- Merge Patch는 닮은꼴 JSON이라 쓰기 쉽지만 멤버의 값을 `null`로 바꾸지 못하고 배열을 통째로만 바꾼다. JSON Patch는 연산의 목록이라 배열 원소와 조건(`test`)을 다루지만 연산에 따라 재시도가 안전하지 않다.
- 필드 마스크는 "어느 필드를 고치나"를 본문 밖에 적는다. 그래서 "안 보냄"과 "비움"이 구별되고, 옛 클라이언트가 모르는 필드가 지워지지 않는다. `*`는 PUT과 같은 위험을 되살린다.
- 어느 꼴이든 PATCH는 원자적이어야 한다. 원자성은 같은 필드의 경합까지 막아 주지는 않는다. 경합은 `If-Match`나 JSON Patch의 `test`로 따로 막는다.
- 일괄 메서드는 원자적인지 부분 성공인지를 먼저 정한다. 부분 성공의 응답은 겉이 2xx이므로 항목별 결과를 요청의 번호나 ID에 묶어 싣고, 클라이언트는 그것을 전부 읽어야 한다.
- 원자적이던 동기 일괄 응답에 "일부 실패"를 더하는 것은 깨지는 변경이다. 옛 클라이언트는 성공 응답을 전부 성공으로 읽는다.

## 관련 주제·근거

- 선행
  - [02-rest-and-resource-modeling](../02-rest-and-resource-modeling/2-summary.md) — 표준 메서드와 PUT · PATCH의 자리.
  - [11-concurrency-control-in-apis](../11-concurrency-control-in-apis/2-summary.md) — `ETag` · `If-Match` · 412, 검사와 쓰기를 한 덩어리로.
- 후속·연결
  - [05-idempotency-keys](../05-idempotency-keys/2-summary.md) — 멱등 메서드와 재시도, PATCH의 멱등성.
  - [07-versioning-and-compatibility](../07-versioning-and-compatibility/2-summary.md) — 필드를 더하는 변경과 깨지는 변경.
  - [08-schema-and-serialization](../08-schema-and-serialization/2-summary.md) — proto3의 필드 존재와 기본값.
  - [13-long-running-operations](../13-long-running-operations/2-summary.md) — 부분 실패를 싣는 작업 자원.
  - [03-status-codes-for-apis](../03-status-codes-for-apis/2-summary.md) · [04-error-format-problem-details](../04-error-format-problem-details/2-summary.md) — 415 · 422 · 409의 선택과 오류 본문.
  - [14-rate-limit-and-quota-contracts](../14-rate-limit-and-quota-contracts/2-summary.md) — 일괄 요청을 한도에 세는 법.
  - [17-graphql](../17-graphql/2-summary.md) — 클라이언트가 필드를 고르는 다른 길.
  - [reliability/40-batching-and-round-trips](../../reliability/40-batching-and-round-trips/2-summary.md) — 일괄로 왕복을 줄이는 성능 쪽, 드라이버와 제품마다의 부분 실패.
  - [database/17-occ-and-timestamp-ordering](../../database/17-occ-and-timestamp-ordering/2-summary.md) — 버전 비교와 낙관적 동시성 제어.
  - [data-structure/09-trie](../../data-structure/09-trie/2-summary.md) — 접두사로 묶는 경로의 집합.
- 근거 — IETF
  - RFC 5789 "PATCH Method for HTTP" §2(패치 문서 · 원자성 MUST · "neither safe nor idempotent" · 조건부 요청 SHOULD · 기본 형식 없음) · §2.2(오류의 상태 코드) · §3.1(`Accept-Patch`) <https://www.rfc-editor.org/rfc/rfc5789>
  - RFC 7396 "JSON Merge Patch" §1(null의 뜻 · 맞지 않는 문서) · §2(의사코드 · 배열의 일부를 못 고침) · §3(예) <https://www.rfc-editor.org/rfc/rfc7396>
  - RFC 6902 "JSON Patch" §3(차례대로 적용) · §4(연산 여섯) · §4.1(`add`와 `-`) · §4.6(`test`) · §5(오류와 원자성) <https://www.rfc-editor.org/rfc/rfc6902>
  - RFC 6901 "JSON Pointer" §3(`~0` · `~1`) · §4(배열 번호와 `-`) <https://www.rfc-editor.org/rfc/rfc6901>
  - RFC 9110 §14.5 Partial PUT — 부분 수정은 따로 정의된 메서드(PATCH)로 <https://www.rfc-editor.org/rfc/rfc9110#section-14.5>
  - RFC 4918 §11.1 · §13 — 207 Multi-Status <https://www.rfc-editor.org/rfc/rfc4918#section-13>
  - RFC 7240 §4.2 — `Prefer: return=representation` · `return=minimal` <https://www.rfc-editor.org/rfc/rfc7240#section-4.2>
- 근거 — Google API 지침(회사 지침, 2027-01-01에 받은 판)
  - AIP-134 Standard methods: Update(PATCH와 PUT · `update_mask` · `*` · 응답은 자원 전체 · 상태 필드. 마지막 개정 2026-10-08) <https://google.aip.dev/134>
  - AIP-161 Field masks(경로 · 반복 필드 · 잘못된 경로. 마지막 개정 2026-10-08) <https://google.aip.dev/161>
  - AIP-157 Partial responses(보기 열거형 · 읽기용 마스크. 마지막 개정 2026-10-08) <https://google.aip.dev/157>
  - AIP-231 Batch methods: Get(원자적 · 차례) <https://google.aip.dev/231> · AIP-233 Create <https://google.aip.dev/233> · AIP-234 Update <https://google.aip.dev/234> · AIP-235 Delete <https://google.aip.dev/235>(동기는 원자적 · `failed_requests` · 부분 성공을 나중에 여는 법 · 근거 절. 233 · 234 · 235의 부분 성공 지침은 2025-03-06 개정)
  - AIP-193 Errors "Partial errors" — 부분 오류는 피하되 필요하면 장기 실행 작업의 메타데이터에 <https://google.aip.dev/193>
  - protocolbuffers/protobuf `src/google/protobuf/field_mask.proto`의 주석(수정에서의 뜻 · 반복 필드는 덧붙임 · JSON 표기 · 하위 메시지는 병합 · 라이브러리마다 다른 `*`와 빈 마스크) <https://github.com/protocolbuffers/protobuf/blob/main/src/google/protobuf/field_mask.proto>
  - 같은 저장소의 `FieldMaskUtil.java`(마스크에 있고 원본에 없는 기본형 필드) <https://github.com/protocolbuffers/protobuf/blob/main/java/util/src/main/java/com/google/protobuf/util/FieldMaskUtil.java> · `field_mask_util.h`(하위 메시지 · 반복 필드의 교체 옵션) <https://github.com/protocolbuffers/protobuf/blob/main/src/google/protobuf/util/field_mask_util.h>의 주석
  - protobuf.dev "Field Presence"(`optional`이 있고 없을 때의 0과 병합) <https://protobuf.dev/programming-guides/field_presence/>
  - Google Cloud "System parameters" — `$fields` · `X-Goog-FieldMask` <https://docs.cloud.google.com/apis/docs/system-parameters>
- 근거 — 그 밖의 API 문서
  - JSON:API v1.1 "Sparse Fieldsets" <https://jsonapi.org/format/#fetching-sparse-fieldsets>
  - Kubernetes "API Concepts" — PATCH의 네 가지 `Content-Type` <https://kubernetes.io/docs/reference/using-api/api-concepts/#patch-and-apply>
  - Microsoft Graph "Combine multiple HTTP requests using JSON batching"(20건 · `id`로 맞춤 · 겉의 200의 뜻 · 한도는 요청마다) <https://github.com/microsoftgraph/microsoft-graph-docs-contrib/blob/main/concepts/json-batching.md>(문서 저장소의 원문, 2025-02-21 판)
  - Elasticsearch Bulk API(`errors` · `items`의 차례) <https://www.elastic.co/docs/api/elasticsearch/operation/operation-bulk>
- 실험 목록
  - E1\~E4: Merge Patch(RFC 예 · 배열 · null · 두 번 적용) / JSON Patch(덧붙이기 두 번 · `test` 실패와 원자성 · 포인터 이스케이프) / 두 사람의 태그 더하기 / 필드 마스크(PUT · 마스크 · `*` · 암묵 마스크와 0) — `patch30.mjs`, Node v18.19.1, Linux 7.0.0, 표준 라이브러리만, 2회 같은 출력(2027-01-01). 필드 마스크는 최상위 필드만 다루는 직접 짠 축소판이다.
  - E5 · E6: 일괄 수정의 원자적 응답 · 200 안의 항목별 결과 · 207, 상태 코드만 보는 클라이언트와 항목을 읽는 클라이언트 — 같은 파일, `node:http` 서버와 내장 `fetch`, 루프백, 2회 같은 출력(2027-01-01).
  - 보탠 확인: 배열 안의 `null`을 실은 Merge Patch(`{"a":[null]}`)와, 마지막 원소를 보는 `test` · 배열 전체를 보는 `test`를 앞에 둔 덧붙이기를 두 번씩 보내기 — 같은 구현, 2027-01-01.
  - 돌리지 않은 것: Protocol Buffers 라이브러리의 `FieldMask` 도구, Kubernetes · Microsoft Graph · Elasticsearch의 실제 호출, 4절의 `curl` 명령. 문서의 서술만 옮겼다.
