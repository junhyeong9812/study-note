# api-design/30-partial-update-field-masks-and-batch-methods — 질문

## 질문

1. (왜) 서버가 책 자원에 `rating` 필드를 새로 더했다. 그 필드를 모르는 옛 앱이 아래처럼 책을 저장하면 평점이 사라진다. PUT의 본문과 PATCH의 본문이 뜻하는 것의 차이로 이 일을 설명하라. Google의 API 지침이 수정에 PATCH를 쓰게 하는 까닭도 함께 말하라.

   ```text
   저장된 자원   {"title":"Mary Poppins","author":"P.L. Travers","rating":5}

   옛 앱의 요청  PUT /books/1
                 {"title":"Mary Poppins (2판)","author":"P.L. Travers"}
   ```

2. (경계) 아래 요청을 받은 서버는 `subtitle`을 어떻게 해야 하는가? RFC 5789만 읽어서는 답할 수 없는 까닭을 말하라. 패치 형식과 상관없이 RFC 5789가 서버에 요구하는 것 한 가지와, 서버가 받지 않는 패치 형식으로 요청이 왔을 때의 응답도 적어라.

   ```text
   PATCH /books/1
   Content-Type: application/json

   {"title":"새 제목","subtitle":null}
   ```

3. (예측) 아래 문서에 JSON Merge Patch(RFC 7396)를 적용한 결과를 적어라. 이 결과에서 드러나는 Merge Patch의 한계 두 가지를 말하라.

   ```text
   저장된 문서
   {"title":"초안","owner":{"name":"kim","team":"a"},"tags":["x","y"],"note":"keep"}

   PATCH /docs/1
   Content-Type: application/merge-patch+json

   {"title":"확정","owner":{"team":null},"tags":["z"]}
   ```

4. (예측) 아래 JSON Patch(RFC 6902)를 받은 서버가 명세대로 동작하면 요청이 끝난 뒤 저장된 문서는 어떤 모습인가? 서버가 연산을 하나씩 저장소에 바로 쓰는 구현이었다면 어떻게 달라지나? `path`의 끝에 쓴 `-`는 무슨 뜻인가?

   ```text
   저장된 문서
   {"title":"Goodbye!","tags":["example"],"stock":5}

   PATCH /items/1
   Content-Type: application/json-patch+json

   [
     { "op": "replace", "path": "/title",  "value": "Hello!" },
     { "op": "add",     "path": "/tags/-", "value": "new" },
     { "op": "test",    "path": "/stock",  "value": 4 },
     { "op": "replace", "path": "/stock",  "value": 3 }
   ]
   ```

5. (맞바꿈) 두 운영자가 같은 상품을 같은 때에 읽고 각자 태그를 하나씩 붙인다. 조건부 요청은 쓰지 않는다. API가 Merge Patch만 받을 때와 JSON Patch를 받을 때 마지막에 남는 태그를 각각 적고, 차이가 나는 까닭을 두 형식의 규칙으로 설명하라. 표현력이 큰 쪽이 치르는 값도 하나 말하라.

   ```text
   두 사람이 읽은 판   {"title":"T","tags":["a"]}
   운영자 A가 붙일 태그  "alice"   (먼저 도착)
   운영자 B가 붙일 태그  "bob"     (나중에 도착)
   ```

6. (예측) 필드 마스크를 받는 Update 메서드(Google AIP-134의 규칙)에 아래 네 요청을 따로따로 보낸다. `rating`은 proto3에서 `optional` 없이 선언한 `int32` 필드다. 요청마다 수정 뒤의 `title`과 `rating`을 적어라.

   ```text
   저장된 자원  {"name":"books/1","title":"Mary Poppins","author":"P.L. Travers","rating":5}

   (가) update_mask=title    본문 {"name":"books/1","title":"2판","rating":1}
   (나) 마스크 생략          본문 {"name":"books/1","rating":0}
   (다) update_mask=rating   본문 {"name":"books/1"}
   (라) update_mask=*        본문 {"name":"books/1","title":"2판","author":"P.L. Travers"}
   ```

7. (설계) 책 자원에는 본문 전체(`content`)처럼 큰 필드가 있다. 목록 화면은 제목만 쓰고, 상세 화면은 전부 쓴다. 응답에 실을 필드를 클라이언트가 고르게 하는 방법을 둘 이상 들고 견주어라. "기본으로는 일부만 돌려준다"로 정할 때와 그 기본값을 나중에 바꿀 때 조심할 점도 말하라.

8. (왜) Google의 API 지침은 응답을 바로 돌려주는(동기) 일괄 생성 · 수정 · 삭제 메서드가 원자적이어야 한다고 정한다. 그 까닭은 무엇인가? 부분 성공을 지원하려면 응답을 어떤 꼴로 돌려주라고 하며, 실패한 항목을 요청 목록의 번호로 가리키는 까닭은 무엇인가?

9. (장애 진단) 재고 동기화 배치가 아래 응답을 받고 "4건 성공"이라고 기록했다. 다음 날 `b3`의 재고가 옛 값인 것이 드러났다. HTTP 오류율 그래프는 깨끗했다. 무슨 일이 있었나? 클라이언트와 서버에서 각각 무엇을 고치나? 겉의 상태 코드를 207로 바꾸면 이 클라이언트의 문제가 풀리는가?

   ```text
   POST /books:batchUpdate
   {"requests":[{"id":"b1","stock":7},{"id":"b2","stock":3},{"id":"b3","stock":-1},{"id":"b4","stock":0}]}

   HTTP/1.1 200 OK
   {"failedCount":1,"results":[{"index":0,"status":200},{"index":1,"status":200},
    {"index":2,"status":400,"error":"stock must be >= 0"},{"index":3,"status":200}]}
   ```

10. (장애 진단) 모바일 앱이 아래 PATCH를 보낸 뒤 응답을 받지 못해 같은 요청을 한 번 더 보냈다. 그 뒤 메모 목록에 같은 줄이 두 번 보인다. 원인을 PATCH 메서드의 성질과 이 연산의 성질로 설명하고, 막는 방법을 둘 이상 적어라.

    ```text
    PATCH /notes/1
    Content-Type: application/json-patch+json

    [ { "op": "add", "path": "/lines/-", "value": "우유 사기" } ]
    ```

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
