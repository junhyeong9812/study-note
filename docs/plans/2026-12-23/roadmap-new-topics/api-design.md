# 로드맵의 새 주제 — api-design 기록

새로 쓴 주제마다 범위 · 뺀 것 · 연 출처 · 실험 · 넣을 링크 · 확인하지 못한 것을 적는다.

## 30-partial-update-field-masks-and-batch-methods — 부분 수정 · 필드 마스크 · 일괄 메서드 (2026-12-31)

### 범위

PATCH 요청의 본문이 무엇을 뜻하는가(RFC 5789가 정한 것과 정하지 않은 것), 널리 쓰이는 세 꼴(JSON Merge Patch · JSON Patch · 필드 마스크)의 규칙과 한계, 부분 응답(보기 열거형 · 읽기용 마스크 · sparse fieldsets · `Prefer`), 일괄 메서드의 계약(원자적 · 부분 성공)과 부분 실패를 알리는 응답의 꼴(작업 자원의 실패 표 · 200 안의 항목별 상태 · 207)을 다뤘다.

파일: `1-question.md`(10문 — 질문이 쓰는 자료는 질문의 몸 안에 넣었다) · `2-summary.md`(490줄 — 실험 출력 둘이 길어 정한 범위 450줄을 넘겼다) · `3-answer.md` · `4-study.md`(절 10 · 통합 1) · `metadata.md`. 영역 목록은 커리큘럼 원본 15.2절의 11 줄 뒤에 한 줄을 더하고 생성기로 `cs/api-design/curriculum.md`를 다시 만들었다. 커리큘럼의 "권장 학습 순서" 줄에는 `11 → 30 → 12`로 넣었다.

### 이미 있어 뺀 것과 가리킨 글

- `ETag` · `If-Match` · 412와 서버 안의 검사 방식 — `cs/api-design/11-concurrency-control-in-apis`에 있다. 다시 설명하지 않고 "어느 꼴이든 같은 필드의 경합은 막지 못하니 조건부 요청을 따로 쓴다"에서 가리켰다.
- 멱등 메서드의 정의와 멱등 키 — `cs/api-design/05-idempotency-keys`에 있다(그 글 2절에 "PATCH는 RFC 5789가 정의하고 neither safe nor idempotent"가 한 줄 있다). 정의는 가리키고, 여기서는 패치 형식과 연산에 따라 재시도의 결과가 달라지는 것만 썼다.
- proto3에서 0과 "안 보냄"이 선 위에서 같아지는 까닭 — `cs/api-design/08-schema-and-serialization` 장애 5에 있고, 거기에 "필드 마스크를 함께 보낸다"는 대처가 낱말로만 있다. 까닭은 가리키고 마스크의 규칙을 여기서 썼다.
- 일괄로 왕복을 줄이는 성능과 드라이버 · 제품마다의 부분 실패(pgjdbc · Redis 파이프라인 · Elasticsearch `_bulk` · DataLoader) — `cs/reliability/40-batching-and-round-trips` 4절과 실험 3에 있다. 성능은 가리키기만 하고, 여기서는 API 응답의 계약(원자적인가 · 항목 결과를 어디에 싣나)만 썼다. Elasticsearch는 응답의 꼴을 보이는 예로 한 줄만 다시 들었다.
- 작업 자원(`Operation`)의 꼴과 폴링 — `cs/api-design/13-long-running-operations`에 있다. 부분 실패를 메타데이터에 싣는다는 것만 쓰고 가리켰다.
- 집계 응답의 부분 응답(하위 호출이 늦을 때 일부만 돌려줌) — `cs/api-design/19-api-gateway-and-bff`에 있다. 낱말은 같지만 다른 문제라(필드를 고르는 것이 아니라 못 받은 조각을 비우는 것) 다루지 않았다.
- GraphQL의 필드 선택 — `cs/api-design/17-graphql`에 있다. 한 줄로 가리켰다.
- `languages/sql/syntax/41-json-types-and-functions`에 MySQL `JSON_MERGE_PATCH` 함수가 표의 한 칸으로 나온다. HTTP의 패치 형식 설명은 아니어서 겹치지 않는다.
- `languages/` · `playground/` · `history/`에서 merge patch · json patch · field mask · 일괄 · 부분 실패로 찾은 결과: 위 말고 정리 글 수준의 설명은 없었다.

### 연 출처

받은 때는 시스템 시계로 2027-01-01 새벽(한국 시각)이다. 정리 글의 실험 날짜와 "받은 판"의 날짜는 이 날로 적었고, `metadata.md`의 초안 날짜는 작업 지시대로 2026-12-31로 적었다.

- rfc-editor.org의 원문 텍스트 — RFC 5789(§2 · §2.2 · §3.1) · RFC 7396(§1 ~ §3, 머리의 Obsoletes 7386) · RFC 6902(§3 ~ §5) · RFC 6901(§3 · §4) · RFC 9110(§14.5 Partial PUT) · RFC 4918(§11.1 · §13) · RFC 7240(§4.2)
- aip-dev/google.aip.dev 저장소의 원문(`aip/general/0NNN.md`) — AIP-134 · 157 · 161 · 231 · 233 · 234 · 235 · 193("Partial errors"). 133 · 135 · 154 · 203도 받았으나 글에 인용하지 않았다. 정리 글의 링크는 `google.aip.dev/<번호>`로 적었는데 그 주소 자체는 열지 않았다(같은 글의 원본이 이 저장소다).
- protocolbuffers/protobuf 저장소 `src/google/protobuf/field_mask.proto`의 주석(수정에서의 뜻 · 반복 필드는 덧붙임 · JSON 표기 · 빈 마스크와 `*`는 라이브러리마다 다름). 출처 대조 때 `FieldMaskUtil.java` · `field_mask_util.h`의 주석과 protobuf.dev "Field Presence"를 더 열었다.
- Google Cloud "System parameters"(`$fields` · `X-Goog-FieldMask`의 줄) — HTML을 받아 글자를 뽑아 봤다.
- jsonapi.org `format/`(v1.1 "Sparse Fieldsets")
- kubernetes/website 저장소 `content/en/docs/reference/using-api/api-concepts.md`(PATCH의 네 가지 `Content-Type`). `update-api-object-kubectl-patch.md`도 받았으나 인용하지 않았다. 정리 글의 링크는 kubernetes.io 주소로 적었다.
- microsoftgraph/microsoft-graph-docs-contrib 저장소 `concepts/json-batching.md`(20건 · `id` · 겉의 200의 뜻 · 응답의 차례 · 한도)
- Elasticsearch Bulk API 문서(`errors` · `items`의 설명) — HTML을 받아 글자를 뽑아 봤다.

### 돌린 실험과 돌리지 못한 것

환경: Node v18.19.1 · 리눅스 7.0.0 · x86_64, 표준 라이브러리만.

- 돌림(E1 ~ E4): RFC 7396 §2의 의사코드를 옮긴 Merge Patch(RFC §3의 예와 같은 결과 · 배열 통째 교체 · null은 지움 · 두 번 적용), JSON Patch의 `add` · `remove` · `replace` · `test`와 JSON Pointer(덧붙이기 두 번 · `test` 실패 때 복사본에 적용하는 구현과 원본을 바로 고치는 구현 · `~0` · `~1`), 두 사람이 태그를 하나씩 더하는 경우, 필드 마스크(PUT · `update_mask=title` · `*` · 마스크 없는 0 · 마스크만 있는 필드 · 없는 필드 이름). 두 번 돌려 출력이 같았다.
- 돌림(E5 · E6): `node:http` 서버의 일괄 수정 엔드포인트 셋(원자적 · 200 안의 항목별 결과 · 207)에 같은 요청을 보내 저장소와 `response.ok`를 견줌, 항목 결과를 읽어 실패한 것만 다시 보내는 클라이언트.
- 질문 3 · 4 · 6의 정답은 같은 코드에 질문의 입력을 넣어 확인했다.
- 필드 마스크 구현은 최상위 필드 이름만 다루는 직접 짠 축소판이다. AIP-134의 규칙(생략 = 채워진 필드 · `*` = 전체 교체)을 옮긴 것이고 Protocol Buffers 라이브러리의 동작이 아니다. 글에도 그렇게 적었다.
- 돌리지 못함: Protocol Buffers 라이브러리의 `FieldMask` 도구(새 의존성) · Kubernetes · Microsoft Graph · Elasticsearch의 실제 호출 · 적용 4절의 `curl` 명령. 글에 "돌리지 않았다"고 밝히고 문서의 서술만 옮겼다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/api-design/11-concurrency-control-in-apis/2-summary.md` — `## 관련 주제·근거`의 "후속·연결"에 `[30-partial-update-field-masks-and-batch-methods](../30-partial-update-field-masks-and-batch-methods/2-summary.md) — PATCH 본문의 세 가지 꼴, 필드 하나 안의 lost update` 한 줄. 본문 "적용 2"의 "`PATCH`(부분 수정)를 써도 필드 단위 덮어쓰기는 막아 주지 않는다"를 읽은 독자가 넘어올 자리다.
- `cs/api-design/02-rest-and-resource-modeling/2-summary.md` — `## 관련 주제·근거`의 후속 목록에 이 주제로 가는 한 줄(메서드 표의 "부분 수정 = PATCH" 다음).
- `cs/api-design/08-schema-and-serialization/2-summary.md` — 관련 주제에 한 줄(장애 5의 "필드 마스크를 함께 보낸다"의 규칙).
- `cs/api-design/13-long-running-operations/2-summary.md` — 관련 주제에 한 줄(작업의 메타데이터에 싣는 일괄 요청의 부분 실패).
- `cs/reliability/40-batching-and-round-trips/2-summary.md` — 관련 주제에 한 줄(4절 "배치의 부분 실패"의 API 계약 쪽).
- `cs/api-design/05-idempotency-keys/2-summary.md` — 관련 주제에 한 줄(패치 형식과 연산에 따라 달라지는 PATCH의 재시도).
- `cs/api-design/28-api-symptom-index/2-summary.md` — 역색인에 증상 셋의 줄("저장했더니 다른 필드가 사라짐" · "일괄 요청은 200인데 일부 미반영" · "재시도 뒤 같은 원소가 둘")을 더할 만하다. 표의 줄을 더하는 일이라 링크 한 줄의 범위를 넘는다 — 검증 작업에서 판단한다.

### 확인하지 못한 것

- Protocol Buffers 런타임이 `FieldMask`로 병합할 때의 실제 동작(반복 필드를 덧붙이는지 바꾸는지 · 빈 마스크 · `*`). `field_mask.proto`의 주석과 AIP의 문장만 근거다.
- AIP-134가 마스크를 생략했을 때의 "채워진(populated) 필드"를 어떻게 세는지의 세부(빈 메시지 · `optional` 필드의 0). 글은 "비어 있지 않은 값"이라는 AIP의 괄호 풀이(`have a non-empty value`)와 protobuf.dev "Field Presence"의 0 이야기까지만 옮겼고, 실험의 축소판은 0 · 빈 문자열 · null을 채워지지 않은 값으로 셌다.
- Microsoft Graph의 20건 한도와 Elasticsearch의 응답 꼴은 문서의 서술이다. 문서의 판 뒤에 바뀌었는지는 확인하지 않았다(Graph 문서의 날짜는 2025-02-21).
- Kubernetes 문서가 Merge Patch의 출처로 RFC 7386을 가리킨다. 글에는 RFC 7396(7386을 대체)으로 적고 Kubernetes가 받는 미디어 타입만 옮겼다.
- GitHub · Stripe처럼 `application/json` 본문의 PATCH나 POST로 부분 수정을 받는 공개 API의 규칙은 열어 보지 않아 쓰지 않았다.
- OData `$batch`의 명세(변경 묶음의 원자성)는 열지 않았다. Microsoft Graph 문서가 가리킨다는 것만 봤다.
- 적용 1절 · 2절의 차례(꼴을 고르는 기준 · 일괄이 필요한지 먼저 보라 · 상한이 없으면 긴 트랜잭션이 된다)는 출처의 문장이 아니라 앞 절의 규칙에서 끌어낸 쓴 쪽의 풀이다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 95개(RFC 일곱 · AIP 여덟 · `field_mask.proto` 주석 · Google Cloud · JSON:API · Kubernetes · Microsoft Graph · Elasticsearch 문서의 서술과 날짜 · 실험 출력)를 출처를 새로 받아 대조했다. 실험 E1 ~ E6과 질문 3 · 4 · 6의 입력을 다시 돌려 출력이 같았다. 고친 것 열하나: ① 재시도를 막는 `test`로 "줄 수나 마지막 줄의 값"을 든 정답 10 — 마지막 줄을 보는 `test`는 두 번째 요청에서도 통과해 줄이 둘이 됐다(돌려 확인). 배열 전체를 보는 `test`로 바꾸고 정리 글 장애 5 · 단계 학습도 맞춤. ② "값으로서의 null을 저장할 수 없다" — 배열 안의 null은 저장된다(돌려 확인). 객체의 멤버 값으로 좁힘. ③ 이미 있는 동기 일괄 메서드에 부분 성공을 "요청의 선택 필드로 연다" — AIP-233 · 234 · 235는 동기 메서드면 `Operation`을 돌려주는 새 판을 만들게 하고, 선택 필드(`return_partial_success`)는 이미 `Operation`을 돌려주는 메서드의 길이다. 장애 4를 고치고 7절에 더함. ④ 마스크 없는 0이 "채워진 값이 아니다" — `optional` 없는 proto3 필드라는 조건을 정리 글 · 질문 6 · 정답 6에 더함. ⑤ "마스크에 있고 본문에 없으면 비운다" — 기본형 필드로 좁히고 하위 메시지는 병합이 기본임을 더함(`FieldMaskUtil.java` · `field_mask_util.h` 주석). ⑥ "어느 꼴이든 뒤에 쓴 쪽이 덮는다" — 실험 E3의 덧붙이기와 어긋나 값을 정하는 수정으로 좁힘. ⑦ 부분 응답이 기본이면 선언형 클라이언트의 효과가 "떨어진다" → "떨어질 수 있다", 목록의 기본 보기는 `BASIC`이 권고임을 더함. ⑧ 일괄 삭제의 필터 금지에 붙은 예외. ⑨ `*`를 "필드를 전부 안다고 확신할 때만"이라 AIP-134에 돌린 문장. ⑩ "Google API는 PATCH만" → "대체로". ⑪ 동기 응답의 항목별 결과를 "많다 · 셋쯤으로 모인다"고 한 문장과, RFC 9110 §14.5가 PATCH만 가리킨다고 읽히던 문장. 남은 약한 곳: Protocol Buffers 라이브러리는 돌리지 않고 주석만 봤다. 적용 1절 · 2절의 고르는 차례는 쓴 쪽의 풀이다.
