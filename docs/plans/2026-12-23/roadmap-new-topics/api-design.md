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

## 31-api-caller-authentication-schemes — API 호출자 인증 방식 (2026-12-31)

### 범위

사용자 없이 API를 부르는 프로그램을 확인하는 네 방식 — API 키(꼴 · 해시 저장 · 싣는 자리 · 범위 · 회전), 요청 서명(RFC 9421의 서명 범위와 파라미터 · `Content-Digest` · AWS SigV4의 정규 요청과 서명 키 유도 · 서명이 막지 못하는 것), OAuth 클라이언트 자격 증명(흐름 · 클라이언트 인증 방법 다섯 · 대칭과 비대칭), mTLS(RFC 8705의 클라이언트 인증 두 방법 · 인증서에 묶은 토큰 · DPoP는 한 문단) — 와 넷을 견주는 표, 실패 응답(401 · 403), 고르는 차례를 다뤘다.

파일: `1-question.md`(10문 — 질문이 쓰는 자료는 질문의 몸 안에 넣었다) · `2-summary.md`(447줄) · `3-answer.md` · `4-study.md`(절 8 · 통합 1) · `metadata.md`. 영역 목록은 커리큘럼 원본 15.2절의 14 줄 뒤에 한 줄을 더하고 생성기로 `cs/api-design/curriculum.md`를 다시 만들었다. 커리큘럼의 "권장 학습 순서" 줄에는 `14 → 31 → 15`로 넣었다.

### 이미 있어 뺀 것과 가리킨 글

- TLS 1.3의 클라이언트 인증 흐름 · 인증서에서 신원 꺼내기 · TLS 종단과 신원 헤더의 위조 · 발급과 갱신 — `cs/network/32-mtls-and-cert-operations`에 깊게 있다. 다시 쓰지 않고 가리켰고, 여기서는 OAuth에서의 쓰임(RFC 8705)과 토큰 묶기만 썼다.
- HMAC의 구조 · 상수 시간 비교 · 서명 원문의 바이트 — `cs/security/05-mac-and-hmac`에 있다. 가리켰다.
- 웹훅의 서명 형식 · 재전송 창 · 허용 오차의 기본값 — `cs/api-design/09-async-apis-and-webhooks` 4절과 실험에 있다. "같은 원리의 반대 방향"으로 가리키고 호출자 쪽의 표준(RFC 9421)과 SigV4만 썼다.
- JWT의 검증 차례 · 폐기 — `cs/security/12-tokens-and-jwt`, 공개키 배포 — `cs/security/13-jwks-and-key-rotation`. 가리켰다.
- OAuth의 역할 넷 · 기밀/공개 클라이언트의 뜻 · 인가 코드 흐름 — `cs/security/14-oauth2-and-oidc`에 있다. 그 글에는 클라이언트 자격 증명 방식과 클라이언트 인증 방법의 설명이 없어서 그것을 여기서 썼다.
- 토큰의 해시 저장 · sender-constrained 토큰이라는 낱말(refresh 토큰 쪽) — `cs/security/17-refresh-token-rotation-and-revocation`에 있다. 가리키고 access token을 인증서에 묶는 쪽을 썼다.
- 시크릿을 코드 밖에 두기 · git 이력에 남는 키 · 유출 대응 — `cs/security/09-randomness-and-key-management` 6절. 가리켰다.
- API 키를 제한 키로 쓰기 — `cs/api-design/14-rate-limit-and-quota-contracts` 1절. 게이트웨이의 키 검사 오프로딩 — `cs/api-design/19-api-gateway-and-bff`. 가리켰다.
- 401 · 403 · 404의 선택 — `cs/api-design/03-status-codes-for-apis`. 인증 실패에 걸리는 둘만 다시 적고 가리켰다.
- `playground/python`의 `python-security/04-secrets-module` · `python-web-deep/15-api-rate-limit` · `python-libraries/02-requests-advanced`에 API 키가 낱말로 나오지만 방식의 비교는 없다. `languages/` · `history/`에는 정리 글 수준의 설명이 없었다.

### 연 출처

받은 때는 시스템 시계로 2027-01-01 새벽(한국 시각)이다. 정리 글의 실험 날짜와 "받은 판"의 날짜는 이 날로 적었고, `metadata.md`의 초안 날짜는 작업 지시대로 2026-12-31로 적었다.

- rfc-editor.org의 원문 텍스트 — RFC 9110(§11.1 ~ §11.5 · §15.5.2 · §15.5.4) · RFC 6749(§2.1 · §2.3.1 · §4.4 · §5.2의 `invalid_client`) · RFC 6750(§2 · §3.1 · §5.3) · RFC 7523(§2.2 · §3) · RFC 8705(§1 · §2 · §2.1 · §2.2 · §3 · §3.1) · RFC 9449(§1 · §4.2 · §6.1 · §7.1 · §11.1) · RFC 9700(§2.2.1 · §2.5 · §4.10.1) · RFC 9421(§1 · §2.3 · §2.5의 예 · §7.1.2 · §7.2.1 · §7.2.2 · §7.2.8 · §7.3.3) · RFC 9530(§2) · RFC 10070(§1 · §4, 대조에서 더함) · RFC 6819(§5.1.4.1.3, 대조에서 더함). RFC 7521 · 7235 · 8725도 받았으나 글에 인용하지 않았다.
- OpenID Connect Core 1.0(errata set 2)의 HTML — §9 Client Authentication(방법의 이름 · 기본값 `client_secret_basic` · JWT의 클레임).
- OWASP/API-Security 저장소 `editions/2023/en/0xa2-broken-authentication.md`와 OWASP/CheatSheetSeries 저장소 `cheatsheets/REST_Security_Cheat_Sheet.md`의 원문. 정리 글의 링크는 owasp.org · cheatsheetseries.owasp.org 주소로 적었는데 그 주소 자체는 열지 않았다.
- AWS IAM 사용 설명서 — "AWS Signature Version 4 for API requests" · "Elements of an AWS API request signature" · "Create a signed AWS API request". HTML을 받아 글자를 뽑아 봤다.
- GitHub Blog "Behind GitHub's new authentication token formats"(2021-04-05, 2023-05-10 고침) — HTML을 받아 글자를 뽑아 봤다.
- Stripe "API keys"(docs.stripe.com/keys) — HTML을 받아 글자를 뽑아 봤다.
- Google Cloud "Manage API keys" · "Best practices for managing API keys"(둘 다 문서의 날짜 2026-12-29) — HTML을 받아 글자를 뽑아 봤다.

### 돌린 실험과 돌리지 못한 것

환경: Node v18.19.1 · OpenSSL 3.0.13 · 리눅스 7.0.0 · x86_64, 표준 라이브러리만. 시계는 손으로 돌리는 변수다.

- 돌림(E1): API 키의 발급(접두사 + 찾기용 ID + 무작위) · SHA-256 해시 저장 · 범위(403) · 저장된 해시를 키 자리에 넣기 · 회전의 유예 기간.
- 돌림(E2): 가로챈 요청 하나 — API 키로 다른 요청 만들기, HMAC으로 서명한 요청의 본문 · 경로 변조, 창 안과 밖의 재전송, nonce를 기억하는 서버, 서명 범위에서 뺀 쿼리의 변조.
- 돌림(E3): Ed25519 개인키로 서명한 단언을 토큰으로 바꾸는 축소판 인가 서버 — `jti` 재사용 · 다른 `aud` · 토큰 엔드포인트의 URL을 적은 `aud`(대조에서 더함) · 다른 키의 서명 · 토큰 만료 뒤 다시 받기.
- 돌림(E4): `node:https` 서버(`requestCert`)와 `openssl`로 만든 사설 CA · 서버 인증서 · 클라이언트 인증서 둘(EC P-256), 루프백 — 인증서만으로 호출자 알아내기, 인증서에 묶은 토큰(`cnf.x5t#S256`)과 묶지 않은 토큰을 다른 인증서 · 인증서 없는 연결에서 쓰기.
- 두 번 돌려 무작위 값(키의 ID와 해시) 말고는 출력이 같았다. 질문 4의 다섯 시도는 같은 규칙을 옮긴 짧은 코드에 넣어 확인했다.
- 실험의 서명 원문은 RFC 9421의 꼴을 줄인 직접 짠 것이고(구조화 필드의 직렬화를 따르지 않는다), 인가 서버는 access token을 HS256으로 서명하는 축소판이다. 글에 그렇게 적었다.
- 돌리지 못함: RFC 9421 · AWS SigV4의 구현 라이브러리(새 의존성) · 실제 인가 서버 제품 · DPoP · 적용 2절의 SQL · 4절의 `curl` 명령 · Stripe · Google Cloud · GitHub의 실제 키 발급과 회전. 글에 "돌리지 않았다"고 밝히고 문서의 서술만 옮겼다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/api-design/14-rate-limit-and-quota-contracts/2-summary.md` — `## 관련 주제·근거`의 후속 목록에 `[31-api-caller-authentication-schemes](../31-api-caller-authentication-schemes/2-summary.md) — 제한 키로 쓰는 API 키가 어떻게 발급되고 실려 오나, 호출자 인증 방식 넷` 한 줄. 본문 1절의 "API 키·앱" 줄을 읽은 독자가 넘어올 자리다.
- `cs/api-design/19-api-gateway-and-bff/2-summary.md` — 관련 주제에 한 줄(게이트웨이가 대신 검사하는 호출자 인증의 내용).
- `cs/api-design/09-async-apis-and-webhooks/2-summary.md` — 관련 주제에 한 줄(받는 쪽이 아니라 부르는 쪽의 요청 서명 — RFC 9421 · SigV4).
- `cs/security/14-oauth2-and-oidc/2-summary.md` — 관련 주제에 한 줄(사용자 없는 클라이언트 자격 증명 방식과 클라이언트 인증 방법).
- `cs/network/32-mtls-and-cert-operations/2-summary.md` — 관련 주제에 한 줄(OAuth에서의 mTLS — 클라이언트 인증과 인증서에 묶은 토큰).
- `cs/security/05-mac-and-hmac/2-summary.md` — 관련 주제에 한 줄(HMAC으로 요청에 서명하는 호출자 인증).
- `cs/security/17-refresh-token-rotation-and-revocation/2-summary.md` — 관련 주제에 한 줄(access token을 인증서에 묶는 실험).
- `cs/api-design/28-api-symptom-index/2-summary.md` — 역색인에 증상 둘의 줄("키를 바꾼 뒤 일부 호출자만 401" · "서명은 맞는데 요청이 두 번 처리됨")을 더할 만하다. 표의 줄을 더하는 일이라 링크 한 줄의 범위를 넘는다 — 검증 작업에서 판단한다.

### 확인하지 못한 것

- API 키를 SHA-256 한 번으로 저장해도 된다(느린 KDF가 필요 없다)는 문장은 출처의 문장이 아니라 `cs/security/08`의 "낮은 엔트로피 입력"이라는 조건에서 끌어낸 쓴 쪽의 풀이다. 글에 풀이라고 적었다. Stripe · GitHub가 서버에서 키를 어떤 모습으로 저장하는지는 문서에 없어 쓰지 않았다(Stripe는 "다시 보여 주지 못한다"까지만 적는다).
- 정답 3의 "원문을 한 번만 보여 주면 관리 화면이 뚫려도 발급된 키는 새지 않는다"도 쓴 쪽의 풀이다.
- AWS SigV4의 5분은 문서가 "대부분의 경우(in most cases)"라고 적은 것이다. 서비스마다의 값은 확인하지 않았다.
- Stripe의 회전 유예 "최대 7일" · `rk_` 접두사 · 한 번만 보여 주기와 Google Cloud의 제한 두 가지는 2027-01-01에 받은 문서의 서술이다. 대시보드나 콘솔의 실제 동작은 보지 않았다.
- GitHub의 토큰 꼴(접두사 · CRC32 체크섬)은 2021년 글의 서술이다. 그 뒤에 나온 fine-grained 토큰(`github_pat_`)의 꼴은 열어 보지 않아 쓰지 않았다.
- RFC 9421의 서명 알고리즘 목록(§3.3)과 `Accept-Signature`(§5)는 읽지 않아 쓰지 않았다. RFC 9449는 §1 · §4.2 · §6.1 · §7.1 · §11.1만 읽었고 DPoP는 한 문단으로만 적었다.
- 적용 1절의 고르는 차례와 6절의 견줌 표("가로챈 요청 하나로" · "치르는 값" 줄)는 출처의 문장이 아니라 앞 절의 규칙과 실험에서 끌어낸 쓴 쪽의 풀이다.
- 장애 3 · 5의 지표의 모습(키 ID마다의 401 · 감사 로그의 호출자 칸)은 꾸민 예다. 질문 9의 수치도 꾸민 예다.
- API 키를 싣는 헤더 이름의 표준이 있는지는 확인하지 않았다. 글에는 Stripe(`Authorization`)와 Google(`x-goog-api-key`)의 예만 적었다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 110개(RFC 열하나 · OpenID Connect Core · OWASP 둘 · AWS · GitHub · Stripe · Google Cloud 문서의 서술과 날짜 · 실험 출력)를 출처를 새로 받아 대조했다. 실험 E1 ~ E4와 질문 4의 다섯 시도를 다시 돌려 무작위 값 말고는 출력이 같았다. 고친 것 열넷: ① 클라이언트 인증 단언의 `aud` — 2026-11에 나온 RFC 10070이 RFC 7523을 고쳐 인가 서버의 발급자 식별자 하나만 허용하고 토큰 엔드포인트의 URL을 금지한다. 정리 글 4절 · 질문 7 · 정답 7을 새 규칙으로 바꾸고 E3을 `aud`가 발급자 식별자일 때만 받게 고쳐 다시 돌렸다(토큰 엔드포인트 URL의 단언이 거절되는 줄을 더함). ② 질문 5의 `Content-Digest`가 실린 본문의 값이 아니라 RFC 9421의 예(`{"hello": "world"}`)의 값이었다 — 본문의 SHA-256으로 바꿈. ③ 질문 7에 인가 서버가 `jti`를 기억한다는 조건을 더함(RFC 7523에서는 MAY라 답이 둘이었다). ④ 질문 8에 인증서 없는 연결도 맺는다는 것과 토큰이 만료 전이라는 조건을 더함(핸드셰이크에서 끊기는 서버면 (다)는 401이 아니다). ⑤ nonce를 "창의 폭만큼" 기억한다는 문장 — `created`에 창을 더한 시각까지로 고침(시계가 앞선 요청은 300초만 기억하면 다시 통과하는 것을 돌려 확인). ⑥ API 키 · 토큰으로 "어떤 요청이든" 만든다는 문장에 범위 조건을 더함. ⑦ 견줌 표의 요청 서명 칸에 서명하지 않은 부분의 변조를 더함. ⑧ 클라이언트 인증 표에서 비밀을 해시로 둘 수 있는 방법과 원문이 있어야 하는 `client_secret_jwt`를 구별함(RFC 6819 §5.1.4.1.3). ⑨ "키는 프로젝트나 앱을 가리킨다" — 서비스 계정에 묶은 Google Cloud의 키를 더함. ⑩ RFC 8705 §3이 흔할 것이라 한 구성 둘 가운데 빠진 하나(자원 전부에 mTLS)를 더함. ⑪ 인증서에 묶는 구성을 RFC 8705가 "권한다"고 한 문장 — 정하는 것은 RFC 8705, 권하는 것은 RFC 9700으로 나눔. ⑫ Stripe의 `pk_`에 권한이 없다고 읽히던 문장 — 한정된 조작이 된다. ⑬ 서명 키가 "호출자에게만 있다"(HMAC이면 서버에도 있다) · 행을 지운 옛 키는 "기다릴 수밖에 없다"는 정답의 두 문장. ⑭ 정규화 규칙의 서술과, 서비스마다 키를 내라는 권고를 Google Cloud에도 돌린 문장(그 문서는 팀원 · 앱마다의 키를 말한다). 남은 약한 곳: 고르는 차례와 견줌 표는 쓴 쪽의 풀이다. RFC 9421 · SigV4의 라이브러리와 실제 인가 서버 제품은 돌리지 않았고, 제품들이 RFC 10070을 따르는지는 확인하지 않았다.

## 32-api-governance-and-inventory — API 거버넌스와 목록 관리 (2026-12-31)

### 범위

API가 여럿인 조직에서 쓰는 장치 셋과 그 바탕을 다뤘다 — 스타일 가이드(Google AIP · Zalando 가이드의 꼴, 기계가 볼 규칙과 사람이 볼 규칙, 예외를 적는 법)와 그것을 옮긴 lint(Spectral의 규칙 꼴 · 심각도 · 예외, Protobuf 쪽의 `buf lint` · api-linter), CI에서 두 판의 명세를 견주는 파괴적 변경 검사(oasdiff의 등급 · 폐기 표시와 삭제 · 무시 파일, `buf breaking`의 네 묶음, 도구가 보지 못하는 의미 변경), 살아 있는 API 목록(OWASP API9:2023의 사각지대와 예방책, 목록의 한 줄에 적을 것, 적어 둔 것과 관측한 트래픽의 견주기, RFC 9727의 `api-catalog`)과 들이는 차례.

파일: `1-question.md`(10문 — 질문이 쓰는 자료는 질문의 몸 안에 넣었다) · `2-summary.md`(503줄 — 실험 넷의 출력이 길어 정한 범위 450줄을 넘겼다) · `3-answer.md` · `4-study.md`(절 11 · 통합 1) · `metadata.md`. 영역 목록은 커리큘럼 원본 15.3절의 21 줄 뒤에 한 줄을 더하고 생성기로 `cs/api-design/curriculum.md`를 다시 만들었다. 커리큘럼의 "권장 학습 순서" 줄에는 `21 → 32 → 22~27`로 넣었다.

### 이미 있어 뺀 것과 가리킨 글

- 변경 분류표(무엇이 파괴적 변경인가) · `Deprecation`/`Sunset` 헤더 · 폐기의 차례 · 사용량 지표로 제거를 판단하기 — `cs/api-design/07-versioning-and-compatibility`에 깊게 있다. 다시 쓰지 않고 가리켰고, 여기서는 그 표를 도구가 PR마다 적용하는 것과 폐기 표시를 도구가 읽는 것만 썼다. 그 글의 `쓰이는 자료구조` 절에 "OpenAPI diff 도구가 이런 비교를 자동화한다"가 한 줄, 적용 3절에 계약 테스트와 diff가 짧게 있다.
- 명세 우선과 코드 우선 · 명세와 구현의 대조(드리프트 검출) · 예제 검증 · "명세 diff에서 파괴적 변경을 탐지해 리뷰를 요구한다"는 한 줄 — `cs/api-design/21-api-documentation-openapi`에 있다. 명세와 구현의 대조는 다시 다루지 않는다고 적고 가리켰다. 그 글에는 lint 규칙을 쓰는 법과 diff 도구의 등급 · 폐기 처리가 없어서 그것을 여기서 썼다.
- Protobuf의 와이어 호환 규칙과 "PR마다 `buf breaking` 같은 도구로 막는다"는 한 줄(돌리지 않았다고 적혀 있다) — `cs/api-design/08-schema-and-serialization`. 호환 규칙은 가리키고, 묶음을 고르는 기준과 실제 출력만 썼다.
- 소비자 주도 계약 테스트 · "계약은 통과했는데 의미가 바뀌었다" — `cs/testing/13-contract-testing`. 가리켰다.
- 이벤트 스키마의 레지스트리 호환성 검사 — `cs/data-engineering/09-data-contracts-and-schema-registry`. 관련 주제에만 적었다.
- CI 파이프라인의 단계와 병합 게이트 — `cs/engineering-practice/06-ci-cd-pipelines`, 포매터 · 정적 분석 · 품질 게이트 — `cs/engineering-practice/14-quality-standards`. 가리켰다.
- 게이트웨이의 경로 맞추기(접두사 · 트라이) — `cs/api-design/19-api-gateway-and-bff`. 가리켰다.
- 속도 제한 — `cs/api-design/14-rate-limit-and-quota-contracts`. 장애 1에서 가리켰다.
- `cs/` · `languages/` · `playground/`에서 `Spectral` · `oasdiff` · `API9` · `api-linter` · `섀도 API`는 한 건도 없었다. OWASP API9의 내용(API 목록)은 이 글이 처음이다.

### 연 출처

- OWASP API Security Top 10 2023, API9:2023 Improper Inventory Management — 공식 저장소의 원문(`editions/2023/en/0xa9-improper-inventory-management.md`) 전부. 사각지대 둘의 조건 · 시나리오 둘 · 예방책 여덟. 저장소의 판이 2019와 2023 둘뿐인 것도 확인했다.
- RFC 9727(api-catalog) — §1 · §2 · §3 · §4 · §5.2 · §5.4 · §8 · 부록 A.1. RFC 8631 — §4(링크 관계 셋).
- OpenAPI Specification 3.1.1 원문 — Operation · Parameter · Header Object의 `deprecated` 줄. 공식 저장소의 배포 목록으로 최신 판이 3.2.1(2026-09-10)인 것을 확인했다.
- Google AIP-1 · AIP-180(앞부분 — 호환성 셋과 "Adding components") · AIP-200 — 공식 저장소의 원문.
- Zalando RESTful API Guidelines — 한 페이지 판에서 1절 Introduction · 2절 API First 대목 · 3절 용어 · 규칙 "MUST follow API first principle" · "MUST provide API Specifications using OpenAPI" · "MUST contain API meta information" · "MUST provide API identifiers" · "MUST provide API audience" · 17절 Deprecation · "MUST publish OpenAPI specification for APIs".
- Spectral — 공식 저장소 `docs/`의 "Create a Ruleset" · "Rulesets"(4) · "Rules"(4a) · "Extends"(4b) · "Overrides"(4d) · "Recommended or All"(4e) · CLI 안내(종료 코드 · `--fail-severity`). 배포 목록으로 최신 판 6.17.1(2026-11-06)과 npm 꾸러미의 Node 요구(22 이상)를 확인했다.
- oasdiff — 공식 저장소 `docs/`의 BREAKING-CHANGES · WHAT-IS-BREAKING · DEPRECATION · STABILITY · IGNORING-CHANGES · GIT-REVISION · CHECKS(앞부분). 최신 판 1.47.0(2026-12-31).
- Buf — `buf.build/docs/breaking/` · `buf.build/docs/lint/`의 개요 쪽과 규칙 목록 쪽(규칙 이름만 찾아봄). 최신 판 1.76.0(2026-12-03).
- Google api-linter — 공식 저장소의 README(버저닝) · `docs/configuration.md`. 최신 판 2.4.1(2026-10-29).
- Backstage — 공식 저장소 `docs/features/software-catalog/descriptor-format.md`의 "Kind: API" 절.

### 돌린 실험과 돌리지 못한 것

- E1(돌림): OpenAPI 3.1 문서 하나를 Spectral CLI 6.15.0(Node v18.19.1)으로 내장 묶음 · 조직 묶음 · 한 자리에 예외를 건 묶음 · `--fail-severity=warn`으로 lint. `x-audience`를 넣은 문서로 한 번 더. 질문 3의 문서와 규칙 묶음도 따로 돌려 정답의 출력으로 썼다.
- E2(돌림): oasdiff 1.47.0(공식 배포 바이너리)으로 `breaking` · `changelog` — 변경 다섯이 든 판, 설명만 바꾼 판, 폐기 표시가 없는 것 · 지난 날짜 · 남은 날짜의 base 셋에서 삭제. git 참조를 인자로 주는 꼴은 임시 로컬 저장소에서 한 번 확인했다.
- E3(돌림): buf 1.76.0(공식 배포 바이너리)으로 `.proto`의 이름 변경과 타입 변경을 `FILE` · `WIRE_JSON` · `WIRE`로.
- E4(돌림): 목록과 접근 로그를 견주는 스크립트(Node 표준 라이브러리만). 정리 글의 표와 질문 8의 표를 각각 넣어 돌렸다. 목록과 로그의 값은 꾸민 예다.
- 돌리지 못한 것: CI 서비스 위의 작업(GitHub Actions) · Zally · api-linter · Backstage · RFC 9727의 목록을 내놓는 서버. Spectral은 최신 판이 Node 22 이상을 요구해 이 PC의 Node 18에서 도는 6.15.0으로 돌렸다 — 최신 판에서 출력의 꼴이 같은지는 보지 않았다.

### 넣을 링크(기존 글은 고치지 않았다)

- `cs/api-design/21-api-documentation-openapi/2-summary.md` — `## 관련 주제·근거`의 후속 목록에 `[32-api-governance-and-inventory](../32-api-governance-and-inventory/2-summary.md) — 명세가 여럿일 때: lint · 파괴적 변경 검사 · API 목록` 한 줄. 적용 1절의 "명세 diff에서 파괴적 변경을 탐지해 리뷰를 요구한다"를 읽은 독자가 넘어올 자리다.
- `cs/api-design/07-versioning-and-compatibility/2-summary.md` — 관련 주제에 한 줄(변경 분류표를 도구가 PR마다 적용하기 · 폐기 표시와 삭제의 검사).
- `cs/api-design/08-schema-and-serialization/2-summary.md` — 관련 주제에 한 줄(`buf breaking`의 묶음을 고르는 기준과 실제 출력).
- `cs/testing/13-contract-testing/2-summary.md` — 관련 주제에 한 줄(명세 둘을 견주는 검사가 보지 못하는 것).
- `cs/engineering-practice/14-quality-standards/2-summary.md` — 관련 주제에 한 줄(API 명세에 거는 lint와 규칙을 늘리는 차례).
- `cs/api-design/28-api-symptom-index/2-summary.md` — 역색인에 증상 둘의 줄("목록에 없는 호스트가 답한다" · "검사는 통과했는데 클라이언트의 계산이 틀린다")을 더할 만하다. 표의 줄을 더하는 일이라 링크 한 줄의 범위를 넘는다 — 검증 작업에서 판단한다.
- `cs/security/29-security-symptom-index/2-summary.md`에 OWASP API9로 가는 줄을 둘지는 그 글을 읽지 않아 정하지 않았다.

### 확인하지 못한 것

- "세 장치가 서는 자리"(명세 하나 · 명세 둘 · 명세 밖)와 적용 1절의 들이는 차례, 3절의 규칙을 늘리는 차례는 출처의 문장이 아니라 출처의 규칙과 실험에서 끌어낸 쓴 쪽의 풀이다. "파괴적 변경 검사를 lint보다 먼저 건다"도 풀이다.
- 목록의 한 줄에 적을 것을 견준 표(OWASP · Zalando · Backstage)는 세 문서의 칸을 쓴 쪽이 맞춰 놓은 것이다. "해당 없음"은 그 문서에서 그 칸을 찾지 못했다는 뜻이다.
- "적어 둔 것과 관측한 것을 견준다"는 방법은 OWASP 문서의 문장이 아니다. OWASP는 목록을 만들라고 하고 RFC 9727은 낡은 항목을 지우고 감사하라고 할 뿐이다. 견주는 스크립트는 쓴 쪽이 만든 예다.
- Zalando의 lint 도구 이름 Zally는 가이드의 다른 규칙에 "API Linter (Zally)"로 한 번 나온 것을 옮겼다. Zally 자체의 문서는 열지 않았다.
- AIP-180은 앞부분(호환성 셋 · 추가의 규칙)만 읽었다. 삭제와 변경의 규칙은 읽지 않아 쓰지 않았다.
- oasdiff가 응답 enum의 값 추가를 오류로 보는 것 · 종료 코드 · 보고 문장은 1.47.0의 동작이다. 옛 판의 등급은 확인하지 않았다. `x-stability-level`과 `--deprecation-days-*`는 문서의 서술만 옮기고 정리 글의 실험에는 넣지 않았다.
- `buf breaking`의 종료 코드 100은 실험에서 본 값이다. 문서에서 그 값의 뜻을 찾아 읽지는 않았다.
- 장애 2 · 4 · 5의 모습과 질문 9 · 10의 수치는 꾸민 예다. 장애 1만 OWASP API9의 시나리오 1을 옮긴 것이다.
- 장애 5가 가리킨 Equifax 2017의 서술은 `cs/security/30-security-incidents`의 글을 읽고 옮긴 것이고 원출처(GAO 보고서)는 열지 않았다.
- 정답 6의 "모르면 엄격한 쪽에서 시작한다"는 Buf 문서의 문장이 아니라 "엄격한 묶음을 통과하면 느슨한 묶음도 통과한다"에서 끌어낸 풀이다.

### 출처 대조

정리 글 · 정답 · 단계 학습의 사실 문장 약 130개(OWASP API9 · RFC 9727 · RFC 8631 · AIP 셋 · Zalando 가이드 · Spectral · oasdiff · Buf · api-linter · Backstage 문서의 서술과 판 번호 · 실험 출력)를 출처를 새로 받아 대조했다. 실험 E1 ~ E4와 질문 3 · 질문 8을 같은 판의 도구로 다시 돌려 출력이 같았다. 고친 것 열넷: ① "타입을 바꾼 것은 어느 묶음에서든 걸린다" — 틀렸다. `int32` → `int64`는 `buf breaking`의 `WIRE`를 통과한다(돌려 확인). 정리 글 E3 · 정답 6 · 단계 학습 Q6의 바꾼 질문을 고치고 이 경우의 바꾼 질문을 하나 더했다. ② "이름을 바꾼 것은 `FILE`에서만 걸린다" — 같은 줄의 `WIRE_JSON` 결과와 어긋나 "`WIRE`에서는 걸리지 않는다"로 고침. ③ 조직의 묶음을 `extends`로 나눠 쓰라는 권고에, Spectral의 `overrides`는 `extends`로 이어지지 않는다는 것을 더함(문서와 실행으로 확인 — 다시 `extends`하면 예외가 사라져 4건이 5건이 된다). ④ `documentationUrl`의 링크를 "결과에 보여 준다" — 6.15.0의 기본 출력에는 나오지 않고 `github-actions` · `sarif` · `markdown` 형식에만 나온다. ⑤ "분류의 규칙은 07의 변경 분류표와 같다" · "07의 장애 1과 같은 판정" — 07은 응답 enum의 값 추가를 조건부로 두고 AIP-180은 주의를 달아 허용한다. 도구의 판정이 표와 다른 곳을 밝혔다(정답 4도). ⑥ 의미 호환은 "명세의 구조에 드러나지 않는다"는 단정을 줄이고, oasdiff가 요청 기본값의 변경을 info로 두는 것을 더함. ⑦ 설명만 바꾼 판에 "구조에는 차이가 없다" — `breaking` · `changelog`가 보고하지 않을 뿐이고 `oasdiff diff`에는 나온다(정답 5도). ⑧ E1에서 달라진 것은 심각도만이 아니라 규칙과 심각도. ⑨ 파괴적 변경 검사를 먼저 거는 까닭 "걸리는 변경이 드물어서" — 근거가 없어 "앞으로의 변경에만 걸려 쌓인 위반이 없다"로 바꿈(정답 10 · 단계 학습 Q10도). ⑩ sunset "날짜 뒤"를 "날짜부터"로. ⑪ OWASP의 데이터 흐름 사각지대의 조건 셋과, 비운영 배포에 운영 데이터를 쓰지 말라는 앞 문장. ⑫ Zalando의 명세 공개에서 `component-internal`은 선택이라는 예외. ⑬ RFC 9727의 링크 관계 넷은 부록의 예이고, §8의 항목은 둘만이 아니라는 것 · 목록에 적을 것의 "거의 같은 답"을 "많이 겹친다"로. ⑭ 정답 8의 "주문 번호"를 "결제 번호"로. 남은 약한 곳: 들이는 차례와 적을 것의 표는 쓴 쪽의 풀이다. Spectral은 최신 판(6.17.1)이 아니라 6.15.0으로 돌려, `documentationUrl`과 `overrides`의 동작이 최신 판에서도 같은지는 보지 않았다. CI 서비스 위에서는 돌리지 않았다.
