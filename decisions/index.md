# decisions 인덱스

문서 목록과 근거의 상태다.\
근거의 상태: **실측 있음**(줄 가운데 실측을 담은 것이 있다) / **잴 것 남음**("아직 재지 않음"이 붙은 줄이 있다) / **잴 것 없음**(크기가 없는 선택만 있다).\
"정해지지 않음"과 "초안의 판단"의 수는 그 문서 안의 표시 수다(읽는 법은 [README.md](README.md)).\
확인한 날은 문서 안 줄들의 "확인한 날" 범위다 — 석 달이 지난 줄은 다시 본다.

| 갈래 | 정하려는 것 | 문서 | 근거의 상태 | 확인한 날 |
|---|---|---|---|---|
| communication | 서비스 간 통신 | [01 함께 성공하거나 함께 실패해야 하는가](communication/service-to-service/01-consistency.md) | 잴 것 남음 | 2026-11-22 |
| communication | 서비스 간 통신 | [02 동기 호출인가 메시지인가](communication/service-to-service/02-sync-call-or-message.md) | 실측 있음 · 잴 것 남음 | 2026-11-22 \~ 2026-12-03 |
| communication | 서비스 간 통신 | [03 HTTP인가 gRPC인가 — 본문 형식, 큰 바이트, 스트림](communication/service-to-service/03-http-or-grpc.md) | 실측 있음 · 잴 것 남음 | 2026-11-22 \~ 2026-12-03 |
| communication | 서비스 간 통신 | [04 암호화](communication/service-to-service/04-encryption.md) | 잴 것 남음 | 2026-11-22 |
| communication | 메시징 | [01 어느 브로커를 쓰나](communication/messaging/01-which-broker.md) | 잴 것 남음 · 초안의 판단 2 | 2026-11-22 |
| communication | 메시징 | [02 방식별 기능과 장단점](communication/messaging/02-feature-comparison.md) | 잴 것 남음(사실 표) | 2026-11-22 |
| communication | 메시징 | [03 규모에 따라 달라지는 것](communication/messaging/03-limits-by-scale.md) | 잴 것 남음(사실 표) | 2026-11-22 |
| communication | 브라우저와 서버 | [01 무엇으로 통신할까](communication/browser-to-server/01-which-method.md) | 잴 것 남음 | 2026-11-22 \~ 2026-11-23 |
| communication | 브라우저와 서버 | [02 방식별 기능과 장단점](communication/browser-to-server/02-feature-comparison.md) | 잴 것 남음(사실 표) | 2026-11-22 \~ 2026-11-23 |
| communication | 브라우저와 서버 | [03 규모에 따라 달라지는 것](communication/browser-to-server/03-limits-by-scale.md) | 잴 것 남음(사실 표) | 2026-11-22 |
| communication | 장애 대응 | [01 중요도 등급과 "두 번 처리되면 틀리나"](communication/failure-handling/01-criticality.md) | 잴 것 없음(가르는 물음) · 정해지지 않음 3 · 초안의 판단 2 | 근거 2026-11-22 \~ 2026-12-03 |
| communication | 장애 대응 | [02 동기 호출의 타임아웃](communication/failure-handling/02-sync-timeouts.md) | 실측 있음 · 잴 것 남음 · 초안의 판단 2 | 2026-12-03 |
| communication | 장애 대응 | [03 동기 호출의 재시도와 멱등 키](communication/failure-handling/03-sync-retries-and-idempotency-keys.md) | 실측 있음 · 잴 것 남음 · 정해지지 않음 1 · 초안의 판단 2 | 2026-12-03 |
| communication | 장애 대응 | [04 여러 호출을 모은 응답의 일부 실패](communication/failure-handling/04-aggregated-response.md) | 잴 것 없음 · 초안의 판단 2 | 2026-12-03 |
| communication | 장애 대응 | [05 메시지의 전달 보장](communication/failure-handling/05-messages.md) | 잴 것 남음 · 초안의 판단 1 | 2026-11-23 \~ 2026-12-03 |
| communication | 장애 대응 | [06 메시지의 순서](communication/failure-handling/06-message-ordering.md) | 잴 것 남음 · 정해 둔 답 없음 | — (선택지만) |
| code | 공유 코드 | [01 어디로 뺄까](code/shared-code/01-where-to-extract.md) | 잴 것 없음 · 초안의 판단 1 | 2026-11-23 |

실측의 출처는 두 실험 저장소다.

- [communication-reliability-lab](https://github.com/measured-labs/communication-reliability-lab) — 동기 호출의 타임아웃, 재시도, 멱등 키, 기한·취소(정리: [lab/communication-reliability-lab](../lab/communication-reliability-lab/)).
- [http-grpc-lab](https://github.com/measured-labs/http-grpc-lab) — HTTP와 gRPC, 본문 형식, 바이트 크기의 처리량.

아직 하지 않은 실험(이 문서들의 "아직 재지 않음"이 모인 것): 메시징 실험 · 웹 통신 실험 · http-grpc-lab의 스트림·TLS·인스턴스 여러 개 · 장애 대응 실험의 "다음에 잴 것"(취소 전파만의 지연, 순간의 몰림에 민감한 한도에서의 지터, 포화 부하의 gRPC).
