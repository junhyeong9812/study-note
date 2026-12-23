# cs/systems — 학습 글 검증 기록

- 무엇을: `cs/systems/` 의 주제를 다섯씩 묶어, 주제마다 세 파일(`2-summary.md` · `1-question.md` · `3-answer.md` — 첫 다섯 주제에는 `4-study.md` 가 없다)을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 보았다.
- 어떻게: 사실은 1차 출처의 원문을 직접 받아(`curl` · GitHub 는 `gh api`) 글자로 대조했다 — 공식 저장소의 소스와 문서(ClickHouse · Apache Kafka · Spring for Apache Kafka · KurrentDB), Pro Git, 글이 든 글의 원문. 받은 원문은 저장소에 싣지 않았다. 이 다섯 주제에는 돌려 볼 실험 기록이 없다.
- 고친 범위: 출처로 확인한 틀린 사실 · 낡은 문장 · 정리 글에 없던 답 · 어긋난 가리킴말 · 풀이 없는 낱말만 고쳤다. 절의 제목 · 질문의 번호와 수는 그대로이고 질문의 글은 고치지 않았다. 차례 · 질문의 꼴에 걸린 것은 제안으로 남겼다.

## 묶음 01 (Hysteresis ~ kafka-consumer-failure) — 기준 `8f8ba0c5`

### Hysteresis

본 것: `2-summary.md` 177줄 · `1-question.md` 16줄 · `3-answer.md` 33줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:26 | 구조 | "아까 동적 배열을 그대로 예로 들면" — "아까"가 가리키는 글(선행 주제 thrashing)이 이 글 안에 없다. 안: "선행 주제 thrashing 의 동적 배열을 그대로 예로 들면" | 1 ~ 5절은 원고 그대로 둔다고 글의 출처 절이 밝혀 두었고 뜻은 통한다. 원고 문장을 바꾸는 일이라 고르시도록 남긴다 | 제안 |

- 사실: 본문(1 ~ 5절)은 정의와 든 예(16 / 4 · 80°C / 70°C)라 틀릴 값이 없다. `[Claude 추가]` 의 값(해시 테이블 0.75 · JVM `MinHeapFreeRatio` / `MaxHeapFreeRatio` · C/4 의 "최대 4배")은 읽어서 맞다고 보았고 의심되는 곳이 없어 출처를 따로 열지 않았다.
- 질문과 정답: 여섯 질문 모두 정리 글만으로 풀 수 있고 정답이 정리 글과 같다. 문제 없음.
- 낡음: 시간이 지나 틀릴 문장이 없다.

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 0.

### architecture-styles

본 것: `2-summary.md` 578줄 · `1-question.md` 53줄 · `3-answer.md` 108줄.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:406 | 이해 | "(비중복 N ↔ 느슨한 결합 L 충돌)" → "(CLEAN 5속성의 비중복 N(Nonredundant) ↔ 느슨한 결합 L(Loosely coupled)이 충돌할 때 L을 고른 것)" | N · L 이 무엇의 머리글자인지가 126줄 뒤의 「관련 자료」에야 나온다. CLEAN 의 다섯 낱말은 이 저장소의 `cs/software-design/README.md` 06 줄과 같다. "L 쪽으로 푼다"는 정답 18 과 같다 | 고침 |
| `2-summary.md`:429 | 질문정답 | "잘못 그은 경계는 모놀리식보다 고치기 훨씬 어렵다." 뒤에 "(모놀리식에서는 코드를 옮기면 되지만, 서비스 경계는 이미 나눈 DB·배포·서비스 사이 계약까지 되돌려야 한다)" 를 덧붙임 | 질문 19 의 둘째 물음("왜 고치기 어려운가")의 답이 정답 19 에만 있었다. 덧붙인 것은 정답 19 의 문장이다 | 고침 |
| `1-question.md`:25 (질문 9 의 힌트) | 구조 | 힌트 "데이터 소유권의 분리 정도." 가 둘째 물음("비용은 무엇에 비례하는가")의 답 그대로다. 질문 2 · 4 · 8 의 힌트도 답의 뼈대를 준다. 안: 힌트를 "코드와 데이터 가운데 무엇을 나누기가 더 비싼가" 같은 되묻는 꼴로 | 질문 파일의 글을 바꾸면 이미 푼 기록이 풀린다(불변식 2). 틀린 글은 아니라 고르시도록 남긴다 | 제안 |
| `2-summary.md`:108 · :513 · :549 | 사실 | 싱크홀의 "20% 이하면 정상 · 80%면 층이 과하다" | 이 수의 원전(Richards · Ford 의 책)은 공개된 원문이 없어 열지 못했다. 글의 수를 그대로 둔다 | 확인하지 못함 |

- 사실: `[Claude 추가]` 의 분산 컴퓨팅의 오류 여덟 · CAP · 콘웨이의 법칙 · 스트랭글러 무화과는 읽어서 틀린 곳을 찾지 못했다(출처를 따로 열지 않았다).
- 질문과 정답: 스무 질문의 번호와 정답이 맞물린다. 정답 8 · 9 는 정리 글 끝의 `[Claude 추가]` 를 근거로 삼는다(글 안에 있어 풀 수 있다).
- 낡음: 시간이 지나 틀릴 문장이 없다.

갈래별 수 — 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 1.

### clickhouse-mergetree

본 것: `2-summary.md` 357줄 · `1-question.md` 31줄 · `3-answer.md` 97줄.

대조한 출처: ClickHouse 저장소의 `src/Storages/MergeTree/MergeTreeSettings.cpp`(설정의 풀이와 기본값) · `src/Core/Settings.cpp`(`async_insert` 묶음) · 문서 `mergetree-family/mergetree` · `custom-partitioning-key` · `statements/delete`. 글의 시스템 테이블 쿼리는 서버 없이 돌리지 못해 읽어서 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:280 ~ 282 | 사실 | `parts_to_delay_insert` · `parts_to_throw_insert` "이 수를 넘으면 …" → "한 파티션의 활성 파트가 이 수를 넘으면 …" · `max_parts_in_total` "테이블 전체 파트 수 상한" → "테이블의 모든 파티션을 합친 활성 파트 수 상한 — 넘으면 역시 예외" | 한 줄 풀이가 원문보다 넓었다. 원문: "If the number of active parts in a single partition exceeds the `parts_to_delay_insert` value, an `INSERT` is artificially slowed down." · "If the total number of active parts in all partitions of a table exceeds the `max_parts_in_total` value `INSERT` is interrupted with the `Too many parts (N)` exception." — <https://github.com/ClickHouse/ClickHouse/blob/master/src/Storages/MergeTree/MergeTreeSettings.cpp> | 고침 |
| `2-summary.md`:349 | 사실 | "**"기본 키 = 정렬 키"라는 오해.**" → "**"기본 키 = 유일 키"라는 오해.** … (따로 적지 않으면 정렬 키가 그대로 기본 키가 된다)" | 뒤따르는 풀이는 "유일성 제약이 아니다"인데 머리말은 다른 등식을 오해라고 했고, 110줄의 주석 "정렬 키 (= 기본 키)"와도 부딪혔다. 원문: "If no primary key is defined (i.e. `PRIMARY KEY` was not specified), ClickHouse uses the sorting key as primary key." · "ClickHouse does not require a unique primary key." — 문서 `mergetree` | 고침 |
| `2-summary.md`:339 | 사실 | TTL "지나면 파티션 단위로 싸게 지운다." → "기간이 지난 행은 병합 때 지워지고, 파트의 모든 행이 지났으면 파트를 통째로 버리게 할 수 있다(`ttl_only_drop_parts`)." | TTL 이 지우는 단위는 파티션이 아니다. 원문: "Data with an expired `TTL` is removed when ClickHouse merges data parts." · "`ttl_only_drop_parts` drops a part once all its rows have expired" — 문서 `mergetree` 의 Removing expired data | 고침 |
| `2-summary.md`:340 | 낡음 | mutation "UPDATE·DELETE를 파트 재작성으로 처리하는 무거운 연산." → "`ALTER TABLE ... UPDATE`·`DELETE`를 … 무거운 연산. `DELETE FROM`(가벼운 삭제)은 …" → 출처 대조 뒤 "`DELETE FROM`(가벼운 삭제)도 안에서는 mutation으로 돌지만, 행에 삭제 표시만 해 두고 실제로 지우는 일은 뒤의 병합에 맡겨 훨씬 가볍다(… compact 파트는 이때도 컬럼을 모두 다시 쓴다)." | `DELETE FROM` 도 mutation 이고 표시만 쓴다 — 첫 문장은 mutation 이 아닌 것처럼 읽혔다. 원문: "Lightweight `DELETE` is implemented as a mutation that marks rows as deleted but does not immediately physically delete them." · "For compact parts, all columns are re-written" · "ClickHouse saves a mask where each row is marked as either "existing" or as "deleted" … rows are actually only removed later by subsequent merges. Writing this mask is much more lightweight than what is done by an `ALTER TABLE ... DELETE` query." — 문서 `statements/delete` | 고침 |
| `2-summary.md`:229 | 낡음 | (없음) → "`async_insert`의 기본값은 판마다 다르다 — 26.2부터 켜짐(1)이 기본이고 그 전에는 꺼짐(0)이었다. `wait_for_async_insert`의 기본값은 1이다. 실제 값은 서버에서 확인한다." | 글의 `SET async_insert = 1;` 은 "켜야 쓰는 기능"으로 읽힌다. 소스의 바뀐 기록: `{"26.2", false, true, "Enable async inserts by default."}` · `DECLARE(Bool, wait_for_async_insert, true, …` — <https://github.com/ClickHouse/ClickHouse/blob/master/src/Core/Settings.cpp> | 고침 |
| `2-summary.md`:304 | 이해 | "(아래 PARTITION BY 절과 맞교환)" → "(위 「쓰이는 자료구조·알고리즘」의 PARTITION BY 절과 맞교환)" | PARTITION BY 절은 이 줄보다 앞(125줄)에 있다 | 고침 |
| `3-answer.md`:53 | 이해 | `"유실 창**"` → `"유실 창"**` 로 바꿨다가 `"유실 창**"` 로 되돌림 | 처음 꼴이 맞다. CommonMark 에서는 닫는 `**` 의 앞이 따옴표 같은 문장 부호이고 뒤가 한글이면 닫는 표시로 읽히지 않는다. 사이트가 쓰는 렌더러의 파서(micromark + GFM)로 두 꼴을 돌리니 처음 꼴은 굵게 나오고 바꾼 꼴은 `**` 가 글자 그대로 보였다 | 되돌림 |

- 대조해 그대로 둔 것: `index_granularity` 기본 8192("The `index_granularity` setting can be omitted because 8192 is the default value") · "월 단위보다 잘게 나누지 않는다"와 파티션 수의 어림("more than about a thousand partitions") · 예외 글귀("Too many parts (N). Merges are processing significantly slower than inserts").
- 질문과 정답: 열한 질문 모두 정리 글만으로 풀 수 있다. 정답 5 의 "Kafka 소비 측의 처리 전/후 커밋 선택"은 정리 글에 없는 예지만 답의 뼈대(유실 창)는 정리 글에 있다.

갈래별 수 — 사실 3 · 질문정답 0 · 낡음 2 · 이해 1(되돌린 1은 뺌) · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### event-sourcing

본 것: `2-summary.md` 357줄 · `1-question.md` 49줄 · `3-answer.md` 117줄.

대조한 출처: Pro Git 1.3절 "What is Git?" · 10.4절 "Packfiles" · Fowler "Event Sourcing" · KurrentDB 저장소의 README.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:347 | 사실 | "**git이 곧 이벤트 소싱이다.** … 커밋(사건)을 쌓고, 어떤 시점의 트리든 커밋을 접어 재구성한다. … packfile이 스냅샷에 해당한다." → "**git은 이벤트 소싱과 닮았지만 같지는 않다.** 닮은 점 — 지난 커밋을 고치지 않고 쌓기만 하고 어느 시점이든 다시 볼 수 있다. 다른 점 — 커밋은 변경분이 아니라 그 시점 파일 전체의 스냅샷이다. packfile은 차이(delta)만 남기는 압축 형식이다." | 커밋은 접어야 하는 사건이 아니고, packfile 은 스냅샷이 아니라 그 반대(차이 저장)다. 원문: "Git doesn't think of or store its data this way. Instead, Git thinks of its data more like a series of snapshots of a miniature filesystem. … Git thinks about its data more like a stream of snapshots." — <https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F> · "Wouldn't it be nice if Git could store one of them in full but then the second object only as the delta between it and the first? It turns out that it can." — <https://git-scm.com/book/en/v2/Git-Internals-Packfiles> | 고침 |
| `2-summary.md`:322 | 사실 | "*(… 게재 연도 확인 필요)*" → "*(… 글에 적힌 날짜는 2005-12-12 — 링크)*" | 원문의 날짜 줄이 "12 December 2005" 다 — <https://martinfowler.com/eaaDev/EventSourcing.html> | 고침 |
| `2-summary.md`:350 | 낡음 | "EventStoreDB, Axon 등이" → "EventStoreDB(지금 이름은 KurrentDB), Axon 등이" | 원문: "Event Store – the company and the product – are rebranding as Kurrent. … EventStoreDB will be referred to as KurrentDB" — <https://github.com/kurrent-io/KurrentDB> 의 README. 같은 줄의 "(제품 세부 기능은 확인 필요)" 는 그대로 둔다(스냅샷을 서버가 기본으로 주는지는 대조하지 않았다) | 고침 |
| `2-summary.md`:347 | 문장 | "이력이 정본이라는 점에서 이벤트 소싱이 낯설면 …" → "이력이 정본이라는 점이 같아서, 이벤트 소싱이 낯설면 …" | 위의 고침에서 새로 쓴 문장의 앞뒤가 이어지지 않았다 | 고침 |
| `3-answer.md`:100 | 이해 | `"재구축**"` → `"재구축"**` 로 바꿨다가 `"재구축**"` 로 되돌림 | 처음 꼴이 맞다. CommonMark 에서는 닫는 `**` 의 앞이 따옴표 같은 문장 부호이고 뒤가 한글이면 닫는 표시로 읽히지 않는다. 사이트가 쓰는 렌더러의 파서(micromark + GFM)로 두 꼴을 돌리니 처음 꼴은 굵게 나오고 바꾼 꼴은 `**` 가 글자 그대로 보였다 | 되돌림 |
| `1-question.md`:41 · :43 (질문 19 · 20) | 구조 | 두 질문이 괄호 안에 답의 목록을 통째로 싣고 있다("최소 넷 — 어느 컨텍스트·전면/부분·…"). 안: 괄호를 "최소 넷"만 남기고 줄인다 | 질문의 글을 바꾸는 일이고 틀린 글은 아니다(불변식 2) | 제안 |
| `2-summary.md`:307 · :333 · `3-answer.md`:95 | 사실 | 업캐스팅이 "스키마 변경의 유일한 길"이라는 단정 | 사건 스트림을 새 꼴로 옮겨 쓰는 길처럼 다른 방법을 드는 글이 있다고 알고 있으나, 그 1차 출처(Greg Young 의 사건 판 관리 책)를 열지 못했다. 고치지 않는다 | 확인하지 못함 |

- 질문과 정답: 스무 질문의 번호와 정답이 맞물리고 정답이 정리 글과 어긋나지 않는다. 고친 `[Claude 추가]` 의 git 대목을 묻는 질문은 없다.
- 글 안의 가리킴말("아래 §무엇을 내주나" · "스키마 고정(위)" · "뒤 절의 원장")은 모두 맞는 절을 가리킨다.

갈래별 수 — 사실 2 · 질문정답 0 · 낡음 1 · 이해 0(되돌린 1은 뺌) · 문장 1줄 · 구조 제안 1 · 확인하지 못함 1.

### kafka-consumer-failure

본 것: `2-summary.md` 327줄 · `1-question.md` 33줄 · `3-answer.md` 94줄.

대조한 출처: Apache Kafka 저장소의 `KafkaConsumer.java` Javadoc · `ConsumerConfig.java` · `CooperativeStickyAssignor.java` · Spring for Apache Kafka 저장소의 `RetryableTopic.java`(main · 3.3.x) · `BackOff.java` · `KafkaHeaders.java` · `ContainerProperties.java` · 문서 `appendix/change-history`. Spring 코드 예는 Kafka 브로커 없이 돌리지 못해 소스의 서명과 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:9 | 사실 | "오프셋 105를 커밋했다면 재시작 시 106부터 읽는다." → "오프셋 105까지 처리했다면 106을 커밋하고(커밋하는 값은 "다음에 읽을 위치"다), 재시작 시 106부터 읽는다." | 커밋한 값이 곧 다시 읽기 시작하는 자리다 — 105를 커밋하면 105부터 읽는다. 원문: "The committed offset should always be the offset of the next message that your application will read." — <https://github.com/apache/kafka/blob/trunk/clients/src/main/java/org/apache/kafka/clients/consumer/KafkaConsumer.java> | 고침 |
| `2-summary.md`:110 ~ 111 · :304 · `3-answer.md`:31 | 사실 | "자동 커밋 … → at-most-once." 뒤에 "단, 늘 그런 것은 아니다 — `poll()`이 돌려준 레코드를 다음 `poll()`이나 `close()` 전에 모두 처리하면 자동 커밋으로도 at-least-once가 된다. 레코드를 다른 스레드에 넘기는 것처럼 이 조건을 어길 때 커밋이 처리를 앞질러 유실이 난다." 를 덧붙임 · 용어 풀이의 "사실상 at-most-once." → "처리가 다음 `poll()` 전에 끝나지 않으면 at-most-once가 된다." · 정답 3 에 같은 조건 한 문장 | "자동 커밋 = at-most-once"는 원문보다 넓은 단정이었다. 원문: "Using automatic offset commits can also give you "at-least-once" delivery, but the requirement is that you must consume all data returned from each call to poll(Duration) before any subsequent calls, or before closing the consumer. If you fail to do either of these, it is possible for the committed offset to get ahead of the consumed position, which results in missing records." — 같은 Javadoc. 질문 3 의 글은 그대로다(처리 전 커밋의 결과를 묻는다) | 고침 |
| `2-summary.md`:273 | 사실 | 리밸런싱 "이 동안 소비가 멈춘다." → "기본 할당 방식(eager)에서는 이 동안 가진 파티션을 모두 내놓아 소비가 멈춘다(협력적(cooperative) 방식은 옮겨 갈 파티션만 내놓는다)." | 원문: "eager assignors (e.g., RangeAssignor, RoundRobinAssignor) revoke all partitions on every rebalance …; cooperative assignors (e.g., CooperativeStickyAssignor) only revoke the partitions that are reassigned to another consumer" — 같은 Javadoc. 기본 할당자는 "[RangeAssignor, CooperativeStickyAssignor], which will use the RangeAssignor by default" — `ConsumerConfig.java` | 고침 |
| `2-summary.md`:238 ~ 239 | 낡음 | (없음) → "위 코드는 Spring Kafka 3.x까지의 꼴이다. 4.0부터는 Spring Retry 의존이 빠지면서 `backoff = @Backoff(...)`가 `backOff = @BackOff(...)`로 바뀌었다." | 원문: "Spring for Apache Kafka has removed its dependency on Spring Retry … the annotation has been moved to Spring Kafka as `@BackOff`" · 옮기는 예 "// Before `@RetryableTopic(backoff = @Backoff(…))` // After `@RetryableTopic(backOff = @BackOff(…))`" — <https://github.com/spring-projects/spring-kafka/blob/main/spring-kafka-docs/src/main/antora/modules/ROOT/pages/appendix/change-history.adoc> · `BackOff.java` 의 `@since 4.0` | 고침 |
| `2-summary.md`:238 | 이해 | (없음) → "이 설정의 재시도 간격은 1초 → 3초 → 9초다(시도 4번 = 첫 시도 1 + 재시도 3. 위 그림의 1s·10s·1m은 단계마다 간격이 늘어난다는 예시다)." | 그림의 재시도 토픽(1s · 10s · 1m)과 코드의 설정(`delay = 1000, multiplier = 3.0`)이 다른 간격인데 풀이가 없었다. 1000 × 3ⁿ(n = 0, 1, 2)로 셈했다 | 고침 |
| `2-summary.md`:256 · :283 | 사실 | 면접용 요약 "커밋돼서 크래시 시 건너뜀 유실이 나고" → "커밋될 수 있어서 크래시 시 건너뜀 유실이 날 수 있고" · 핵심 문장 "자동 커밋은 사실상 전자다." → "자동 커밋은 처리가 다음 `poll()` 전에 끝나지 않으면 전자가 된다." | 110 ~ 111줄에 더한 조건과 같은 글 안에서 어긋났다. 근거는 위의 Javadoc 과 같다. 케이스 A 의 제목("사실상 이것")은 제목이라 두었다 | 고침 |
| `2-summary.md`:248 | 사실 | DLT 의 예 "4번 재시도 후에도 실패하면" → "4번 시도해도(첫 시도 1 + 재시도 3) 실패하면" | 238줄의 셈과 어긋났다. 원문: "The number of attempts made before the message is sent to the DLT." — `RetryableTopic.java` 의 `attempts` | 고침 |

- 대조해 그대로 둔 것: `auto.commit.interval.ms` 의 풀이("periodically committed in the background" — 글의 "백그라운드에서 주기적으로"와 같다) · `exclude` · `dltStrategy` · `attempts` 는 지금의 `RetryableTopic` 에도 있다 · `KafkaHeaders.ORIGINAL_TOPIC`("Original topic for a record published to another topic") · `AckMode` 의 RECORD · BATCH · MANUAL.
- 질문과 정답: 열두 질문 모두 정리 글만으로 풀 수 있고 번호가 맞물린다.

갈래별 수 — 사실 5 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 01 의 검사

- `check_notes.py --all`: 고치기 전 901 PASS / 0 FAIL → 고친 뒤 901 PASS / 0 FAIL. `check_question_form.py --all` · `gen_area_readme.py --check` · 두 시험 묶음 통과.
- 불변식 1: 다섯 주제 모두 `origin/main` 과 견준 제목 줄의 차이 0 · 질문 수(6 · 20 · 11 · 20 · 12)와 정답 번호 수가 고치기 전과 같다 · 파일 목록이 같다 · `1-question.md` 는 한 줄도 바뀌지 않았다.
- 다음 묶음이 알아야 할 것: 이 영역의 앞쪽 주제는 원고를 옮긴 글이라 실험 기록이 없고, 틀린 곳은 끝의 `[Claude 추가]` 와 용어 풀이의 한 줄 요약에 몰려 있다(비유가 사실과 반대 · 설정의 범위가 원문보다 넓음 · 제품의 바뀐 이름과 바뀐 기본값). 정답 글에 굵은 글씨가 따옴표 안에서 닫힌 곳(`"…**"`)이 있는데 틀린 것이 아니다 — 밖으로 옮기면 뒤에 한글이 붙을 때 굵은 글씨가 깨지므로 고치지 않는다.

## 묶음 02 (kafka-why-fast ~ orchestration-choreography) — 기준 `7144d192`

이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 돌려 볼 실험 기록은 없고, 글의 수식(WAF · 가용성의 곱 · 매핑 테이블의 크기)은 손으로 다시 셈했다. 받은 원문은 저장소에 싣지 않았다.

### kafka-why-fast

본 것: `2-summary.md` 361줄 · `1-question.md` 17줄 · `3-answer.md` 35줄.

대조한 출처: Apache Kafka 저장소의 `docs/design/design.md` · `docs/operations/hardware-and-os.md` · `docs/getting-started/upgrade.md` · `storage/.../LogValidator.java` · 3.6.0 과 3.9.0 태그의 `docs/ops.html` · `docs/upgrade.html` · Apache 위키의 KIP-1150.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:17 | 사실 | (없음) → "*(600 MB/s는 Kafka 설계 문서가 든 수인데, 디스크 한 대가 아니라 7200rpm SATA 디스크 여섯 대를 묶은 배열에서 잰 순차 쓰기다. 같은 문서는 그 배열의 랜덤 쓰기를 약 100 kB/s로 적고 차이를 "6000배 넘게"라고 한다.)*" | 글은 "같은 HDD 기준 … 같은 디스크인데"라고 적어 디스크 한 대의 수로 읽혔다. 원문: "the performance of linear writes on a JBOD configuration with six 7200rpm SATA RAID-5 array is about 600MB/sec but the performance of random writes is only about 100kB/sec--a difference of over 6000X." — <https://github.com/apache/kafka/blob/trunk/docs/design/design.md>. 원고의 표와 정답 1 의 글은 그대로 두고 조건만 덧붙였다 | 고침 |
| `2-summary.md`:99 · `3-answer.md`:11 | 사실 | "압축도 프로듀서가 배치 단위로 하고 브로커는 풀지 않는다." → "압축도 프로듀서가 배치 단위로 한다. 브로커는 받을 때 배치를 검증하려고 한 번 풀어 볼 뿐, 압축된 그대로 로그에 쓰고 컨슈머에게도 압축된 채로 보낸다(브로커·토픽의 압축 설정이 프로듀서와 다를 때만 다시 압축한다)." → 출처 대조 뒤 괄호를 "(브로커·토픽에 정한 압축 종류가 프로듀서와 다르거나 옛 메시지 형식을 바꿔야 할 때는 다시 압축한다)"로 · 정답 2 의 "(… 브로커는 안 풂)" → "(… 브로커는 받을 때 검증하려고 풀어 볼 뿐 압축된 그대로 저장·전달한다)" | 원문: "The broker decompresses the batch in order to validate it. … This batch of messages is then written to disk in compressed form. The batch will remain compressed in the log and it will also be transmitted to the consumer in compressed form." — 같은 설계 문서. 다시 압축하는 조건은 `LogValidator.java` 의 주석 "We cannot do in place assignment in one of the following situations: 1. Source and target compression codec are different 2. When the target magic is not equal to batches' magic, meaning format conversion is needed" — 압축 종류만이 조건이 아니어서 "때만"을 뺐다 | 고침 |
| `2-summary.md`:342 | 낡음 | "…Kafka 브로커에 바로 적용되지는 않는다**(정확한 현황은 확인 필요)." → "…**(Kafka 설계 문서도 커널 안에서 암호화하는 `SSL_sendfile`은 지금 지원하지 않아 SSL을 켜면 `sendfile`을 쓰지 않는다고 적는다. JDK 쪽의 현황은 확인하지 못했다)." | 원문: "TLS/SSL libraries operate at the user space (in-kernel `SSL_sendfile` is currently not supported by Kafka). Due to this restriction, `sendfile` is not used when SSL is enabled." — 같은 설계 문서. JDK 의 `SSLEngine` 이 kTLS 를 쓰는지는 열지 않았다 | 고침 |
| `2-summary.md`:354 | 낡음 | "3.6에서 early access, 3.9에서 GA(정확 버전은 확인 필요)." → "3.6에서 early access, 3.9에서 GA(production ready)가 됐다." | 3.6.0 의 `upgrade.html`: "Early access of tiered storage feature is available, and it is not recommended for use in production environments." · 3.9.0 의 `upgrade.html`: "Tiered storage is now a production ready feature." | 고침 |
| `2-summary.md`:355 | 낡음 | 'KIP-1150 "Diskless Topics" 제안)' → '채택된 KIP-1150 "Diskless Topics")' → 출처 대조 뒤 'KIP-1150 "Diskless Topics" — 이 KIP은 채택됐지만 필요성과 요구사항까지만 합의한 것이고 구현은 하위 KIP에서 다룬다)' | 위키의 KIP-1150 쪽 상태 줄이 "Current state: Accepted" 다 — <https://cwiki.apache.org/confluence/x/agyWF>. 다만 같은 쪽: "This KIP will not require any changes to the codebase or documentation upon acceptance … we will come to a consensus on the need for this feature, and its end-user requirements, but not any specific implementation details" · "This KIP does not propose any new public interfaces; but its sub-KIPs will" — "채택된"만 적으면 이미 들어간 기능으로 읽힌다 | 고침 |
| `2-summary.md`:321 | 구조 | "따라 친 원본 노트(직접 작성)" 줄이 저장소 밖 PC 의 절대 경로를 싣고 있다. 안: 아래 「출처」 절처럼 저장소 이름부터의 경로로 줄인다 | 같은 꼴이 `cs/` 의 246 파일에 있어 이 묶음에서만 고치지 않았다(lsm-tree:131 · nand-flash:211 도 같다) | 제안 |
| `2-summary.md`:355 | 구조 | "브로커가 로컬 디스크 없이 오브젝트 스토리지에 직접 쓴다"가 KIP-1150 까지 묶는다. 안: KIP-1150 은 붙은 디스크를 짧은 보관용으로 계속 쓸 수 있다고 나눠 적는다 | 같은 KIP: "the attached disks become a less important abstraction for operators but are still functionally present" | 제안 |

- 대조해 그대로 둔 것: KRaft 가 3.3 에서 production-ready · 4.0 에서 ZooKeeper 모드가 빠짐("at least 3.3.x (the first version when KRaft mode was deemed production ready)" · "Apache Kafka 4.0 only supports KRaft mode - ZooKeeper mode has been removed") · 일반 경로의 "four copies and two system calls" · 컨슈머가 따라붙으면 디스크 읽기가 없다는 것("you will see no read activity on the disks whatsoever") · 기본 flush 설정이 fsync 를 끈다는 것("We recommend using the default flush settings which disable application fsync entirely") · dirty 페이지가 밀리면 쓰는 프로세스가 막힌다는 것("it will eventually cause the writing process to block").
- 질문과 정답: 일곱 질문 모두 정리 글만으로 풀 수 있고 번호가 맞물린다. 정답 6 의 ⑤ ⑥ 은 정리 글의 「컨슈머 · 컨슈머 그룹」 · 「리더 · 팔로워 · ISR」에 있다.

갈래별 수 — 사실 2 · 질문정답 0 · 낡음 3 · 이해 0 · 문장 0줄 · 구조 제안 2 · 확인하지 못함 0.

### lsm-tree

본 것: `2-summary.md` 173줄 · `1-question.md` 16줄 · `3-answer.md` 31줄.

대조한 출처: RocksDB 위키의 "RocksDB Bloom Filter" · Apache Cassandra 저장소의 `conf/cassandra.yaml`.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:150 | 낡음 | "key당 10비트 정도에서 ~1% 수준이 흔히 인용된다(확인 필요)." → "key당 10비트 정도에서 ~1% 수준이다(RocksDB 문서의 수 — 9.9비트에서 1%)." | 원문: "9.9 bits per key (1% false positive rate)" · "This generates filters using about 10 bits of space per key" — <https://github.com/facebook/rocksdb/wiki/RocksDB-Bloom-Filter> | 고침 |
| `2-summary.md`:22 · :41 · :68 | 구조 | 절의 번호가 2 → 4 → 3 차례로 놓여 있다(원고의 3절 「읽기와 그 대가」가 틀의 「쓰이는 자료구조·알고리즘」 아래로 옮겨져 4절 Compaction 뒤에 온다). 4절은 "읽기가 느려지고"로 시작해 3절의 read amplification 을 먼저 알아야 읽힌다. 안: 3절을 「동작·원리」 안의 2절 뒤로 옮긴다 | 절의 차례를 바꾸는 일이다(불변식 3) | 제안 |

- 대조해 그대로 둔 것: Cassandra 의 기본 compaction 이 STCS(`# default_compaction: class_name: SizeTieredCompactionStrategy`).
- 질문과 정답: 여섯 질문 모두 정리 글만으로 풀 수 있다. 정답 4 의 "대역폭과 지연을 잠식한다"는 정리 글에 없는 덧말이지만 답의 뼈대(시키지 않은 쓰기 = write amplification)는 4절에 있다.
- 읽어서 틀린 곳을 찾지 못해 출처를 열지 않은 것: `[Claude 추가]` D 의 LevelDB · RocksDB 의 풀이, A 의 "최악엔 디스크 2배" · "레벨당 ~10배".

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 1 · 이해 0 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 0.

### multi-tenancy

본 것: `2-summary.md` 349줄 · `1-question.md` 49줄 · `3-answer.md` 116줄.

대조한 출처: PostgreSQL 문서 "Row Security Policies" · Microsoft Learn 의 "Row-level security" · AWS Well-Architected SaaS Lens 의 "Silo, pool, and bridge models" · OWASP Top 10 저장소의 A01(2021 · 2025).

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:81 | 이해 | "위로 갈수록 격리가 약하고 싸다." → "아래 그림에서 아래로 갈수록 격리가 약하고 싸다." | 바로 아래 그림은 위가 "강함(인스턴스 분리)" · 아래가 "약함(행 단위)"이라 문장과 반대였다. 정답 2 의 차례(행 단위 → … → 인스턴스 분리 = 약 → 강)와도 그림이 맞다 | 고침 |
| `2-summary.md`:122 | 이해 | "그건 다음 절(권한 누수)이 아니라 인가(authorization) 모델의 몫이다." → "그건 뒤의 「권한 누수」 절이 다루는 데이터 누수가 아니라 인가(authorization) 모델의 몫이다." | 「권한 누수」는 다음 절이 아니라 두 `##` 뒤(「장애 시나리오와 대처」)에 있다 | 고침 |
| `2-summary.md`:181 | 이해 | "저장소만 보면 절반(L6·L8)은 안 보인다." → "저장소만 보면 이 가운데 둘(L6·L8)은 안 보인다." | 여덟 가운데 둘은 절반이 아니다. 질문 5 · 정답 5 도 "경로 둘"이라고 한다 | 고침 |
| `2-summary.md`:309 | 이해 | "같은 폴더의 형제 주제: `../../ops-patterns/`" → "다른 영역의 주제 묶음: `../../ops-patterns/`" | 가리키는 곳이 같은 폴더가 아니라 `cs/ops-patterns/` 영역이다 | 고침 |
| `2-summary.md`:310 | 사실 | "OWASP, "Broken Access Control" / IDOR — 권한 누수(L1~L8)의 보안 관점 원 출처. *(… 확인 필요)*" → "OWASP Top 10의 A01 "Broken Access Control" — 권한 누수를 보안 쪽에서 부르는 이름이다. 흔한 취약점의 하나로 "고유 식별자를 넣어 남의 계정을 보거나 고칠 수 있는 것(insecure direct object references)"을 든다(2021·2025판 모두 1위). L1~L8이라는 분류는 원고의 것이다." | L1 ~ L8 의 분류는 OWASP 에 없다 — 한 줄 요약이 원문보다 넓었다. 원문: "Permitting viewing or editing someone else's account by providing its unique identifier (insecure direct object references)" · 2025: "Maintaining its position at #1 in the Top Ten" · 2021: "Moving up from the fifth position" — <https://github.com/OWASP/Top10> 의 `2025/docs/en/A01_2025-Broken_Access_Control.md` · `2021/docs/en/A01_2021-Broken_Access_Control.md` | 고침 |
| `2-summary.md`:339 | 사실 | "단, DB superuser·`BYPASSRLS` 권한은 예외라 운영 계정 관리가 함께 필요하다. *(확인 필요 — DB별 세부 문법)*" → "단, 예외가 있다 — PostgreSQL에서는 superuser와 `BYPASSRLS` 속성을 가진 역할이 정책을 늘 건너뛰고, **테이블 소유자도 기본으로는 건너뛴다**(`ALTER TABLE ... FORCE ROW LEVEL SECURITY`를 걸어야 소유자에게도 적용된다). 애플리케이션이 테이블 소유자 계정으로 접속하면 RLS가 걸러 주지 않으므로 접속 계정 관리가 함께 필요하다. SQL Server는 문법이 달라 `CREATE SECURITY POLICY`와 인라인 테이블 값 함수로 건다." → 출처 대조 뒤 앞머리에 "PostgreSQL이라면 테이블에 `ALTER TABLE ... ENABLE ROW LEVEL SECURITY`를 켜고"를, 소유자 문장에 "이 설정 없이"를 더함 | 빠진 예외(테이블 소유자)가 "쿼리를 우회할 수 없다"를 가장 흔히 깨는 경우다. 원문: "Superusers and roles with the `BYPASSRLS` attribute always bypass the row security system when accessing a table. Table owners normally bypass row security as well, though a table owner can choose to be subject to row security with `ALTER TABLE ... FORCE ROW LEVEL SECURITY`." — <https://www.postgresql.org/docs/current/ddl-rowsecurity.html> · 정책만 만들고 켜지 않으면 걸리지 않는다: "row-level security must be enabled on the table (using `ALTER TABLE ... ENABLE ROW LEVEL SECURITY`) in order for created policies to be applied" — <https://www.postgresql.org/docs/current/sql-createpolicy.html> · "Implement RLS by using the CREATE SECURITY POLICY Transact-SQL statement, and predicates created as Inline table-valued functions." — <https://learn.microsoft.com/en-us/sql/relational-databases/security/row-level-security> | 고침 |
| `2-summary.md`:340 | 이해 | "§3의 리소스 편중을 부르는 표준 용어다." → "위 「리소스 편중」 절의 현상을 부르는 표준 용어다." | 이 글의 절에는 번호가 없다(§3 은 원고의 번호다) | 고침 |
| `1-question.md`:27 (질문 12) | 구조 | "이 한 줄 요구사항(운영자가 결제를 보류한다)"이라는 글귀와 "되돌릴 권한"은 정리 글에 없다 — 정리 글에는 운영자 조작의 보기(보류 · 통지 …)와 권한 단계(조회만 / 정정까지 / 승인필요)만 있다. 안: 정리 글의 「현장에서 만나는 상황 — 인가 구멍」에 "운영자가 결제를 보류한다" 한 줄에 빠진 결정(어느 운영자 · 푸는 권한)을 한 문단 덧붙인다 | 힌트가 답의 방향을 주어 풀 수는 있다. 덧붙일 글의 줄기가 원고에 없어 고르시도록 남긴다 | 제안 |
| `2-summary.md`:330 | 구조 | 용어 풀이의 "결과적 일관성"이 본문 · 질문 · 정답 어디에도 쓰이지 않는다. 안: 줄을 지우거나 expand-contract 의 공존 구간에 이어 쓴다 | 틀린 글이 아니다 | 제안 |

- 대조해 그대로 둔 것: silo · pool · bridge("These patterns fall into one of three categories—silo, bridge, and pool" · "each tenant of your system has a separate database … we refer to this as a silo").
- 질문과 정답: 스무 질문의 번호와 정답이 맞물린다. 질문 14 의 "원장이 대신할 수 없는 까닭"은 `[Claude 추가]` 에 있다. 질문 19 · 20 은 정리 글의 한 줄(「전체 흐름」의 판별 · 핵심 문장)에서 풀어 쓴 답이다.

갈래별 수 — 사실 2 · 질문정답 0 · 낡음 0 · 이해 5 · 문장 0줄 · 구조 제안 2 · 확인하지 못함 0.

### nand-flash

본 것: `2-summary.md` 253줄 · `1-question.md` 17줄 · `3-answer.md` 35줄.

대조한 출처: OSTEP 44장 "Flash-based SSDs" · util-linux 저장소의 `fstrim.8.adoc` · `fstrim.timer` · NVM Express 의 FDP 글 · SK hynix 뉴스룸의 321단 양산 글.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:191 · `3-answer.md`:15 | 사실 | "p≈0.6 → … WAF 3~10" → "p≈0.6~0.9 → … WAF 2.5~10" · 정답 3 의 "p≈0.6\~0.9 → WAF 3\~10" → "… WAF 2.5\~10" | 같은 글의 수식 WAF = 1 / (1 − p) 로 다시 셈하면 p = 0.6 → 2.5 · p = 0.9 → 10 이다. p ≈ 0.6 하나로는 10 이 나오지 않는다(그림의 블록은 유효 5 / 8 = 0.625 → 2.7). 정리 글의 p 범위를 정답 3 과 맞췄다 | 고침 |
| `2-summary.md`:194 · `3-answer.md`:15 | 이해 | "5~10배 차이 난다" → "5~10배(위 수식으로 p가 0.8~0.9일 때) 차이 난다" · 정답 3 의 "WAF 2.5\~10" → "WAF 2.5\~10(p가 0.8\~0.9면 5\~10배)" | 위의 고침으로 범위의 아래 끝이 2.5 가 되면서 질문 3 과 194줄의 "5~10배"와 어긋나 보였다. 1 / (1 − 0.8) = 5 · 1 / (1 − 0.9) = 10 | 고침 |
| `2-summary.md`:151 | 이해 | "실제 스파이크 폭은 장치마다 다름[?] — p99" → "… 장치마다 다름 — p99" | 남은 표시 `[?]`. 앞의 수는 든 출처와 맞다. 원문: "read latencies are quite good, taking just 10s of microseconds to complete. … erases are quite expensive, taking a few milliseconds typically." — <https://pages.cs.wisc.edu/~remzi/OSTEP/file-ssd.pdf> | 고침 |
| `2-summary.md`:71 | 낡음 | "워드라인(게이트)을 200~300층 깔아두고" → "워드라인(게이트)을 200~300층(2024년 말부터는 321층 제품도 양산된다) 깔아두고" | 원문: "SK hynix began mass production of the world's first 321-layer 1Tb 4D TLC NAND"(2024-11-21) — <https://news.skhynix.com/sk-hynix-starts-mass-production-of-world-first-321-high-nand/>. 정답 6 의 "200\~300층"은 정리 글의 수와 같아 그대로 두었다 | 고침 |
| `2-summary.md`:223 | 낡음 | "…권장된다(확인 필요: 배포판별 기본값)." → "…권장된다(util-linux의 `fstrim.timer`는 주 1회 돌고, `fstrim` 매뉴얼도 대부분의 데스크톱·서버에는 주 1회면 충분하다고 적는다. 이 타이머를 기본으로 켜 두는지는 배포판마다 다르다)." | 원문: "Running fstrim frequently, or even using mount -o discard, might negatively affect the lifetime of poor-quality SSD devices. For most desktop and server systems a sufficient trimming frequency is once a week." · `fstrim.timer` 의 `OnCalendar=weekly` — <https://github.com/util-linux/util-linux/tree/master/sys-utils> | 고침 |
| `2-summary.md`:241 | 낡음 | "p를 낮춘다(확인 필요: 표준화 시점·지원 제품)." → "p를 낮춘다(NVM Express가 TP4146으로 비준한 표준이다. 지원 제품은 확인하지 못했다)." | 원문: "Download the recently ratified specification, TP4146, on the NVM Express website" · "FDP defines hints that the host specifies based on the logical block addresses being written which the device then uses for optimal physical media placement." — <https://nvmexpress.org/nvmeflexible-data-placement-fdp-blog/> | 고침 |
| `1-question.md`:5 · `2-summary.md`:200 · `3-answer.md`:7 | 구조 | 질문 1 과 핵심 문장은 네 제약(페이지 단위 · 블록 지우기 · 덮어쓰기 불가 · 유한 수명)이 "전부" 직렬 배선이라는 한 결정에서 나온다고 하는데, 본문 1절이 직렬 구조에서 끌어내는 것은 앞의 둘뿐이고, 정답 1 도 유한 수명은 "전자를 절연층 너머로 통과시킬 때의 손상"(2절 — 셀의 원리)으로 풀이한다. 안: 핵심 문장과 질문을 "접근 단위의 두 제약은 직렬 배선에서, 덮어쓰기 불가와 유한 수명은 전하를 가두는 셀의 원리에서"로 나눈다 | 질문의 글과 글의 줄기를 바꾸는 일이다. NOR 플래시에도 지우기 · 수명의 제약이 있는지는 출처를 열지 않았다 | 제안 |
| `2-summary.md`:91 · :105 · :157 · :172 | 구조 | 절의 번호가 5 → 7 → 6 → 8 → 10 → 9 차례다(원고의 절이 틀의 `##` 아래로 나뉘면서 섞였다). 7절 RMW 는 6절 FTL 보다 먼저 와도 읽히지만, 10절 「Kafka로 돌아와서」는 "p=0 → WAF=1"을 쓰는데 p 와 WAF 의 풀이는 뒤의 9절에 있다. 안: 9절을 10절 앞으로 | 절의 차례를 바꾸는 일이다 | 제안 |
| `2-summary.md`:59 ~ 62 | 사실 | 셀 종류별 P/E 횟수(SLC ~100,000 · MLC ~3,000 · TLC ~1,000 · QLC ~300) | OSTEP 은 SLC 100,000 · MLC 10,000 을 든다("MLC-based blocks as having a 10,000 P/E cycle lifetime … usually 100,000 P/E cycles") — MLC 의 수가 글과 다르다. 다만 OSTEP 의 수는 옛 평면 NAND 의 것이고 TLC · QLC 의 수는 실려 있지 않다. 공정 세대마다 다른 어림값이라 다른 1차 출처 없이 고치지 않았다 | 확인하지 못함 |

- 다시 셈해 맞은 것: 1 TB / 4 KB = 2.5억 엔트리 × 4 B ≈ 1 GB · 1 TB × P/E 1,000 = 1 PB, WAF 5 면 200 TB · p = 0.8 → 80 복사 + 20 기록 = WAF 5 · TLC → QLC 용량 4/3(+33%).
- 질문과 정답: 일곱 질문의 번호와 정답이 맞물린다. 질문 3 의 "5 ~ 10배"는 정리 글 194줄의 글귀 그대로다.

갈래별 수 — 사실 1 · 질문정답 0 · 낡음 3 · 이해 2 · 문장 0줄 · 구조 제안 2 · 확인하지 못함 1.

### orchestration-choreography

본 것: `2-summary.md` 603줄(고친 뒤 609줄) · `1-question.md` 45줄 · `3-answer.md` 109줄.

대조한 출처: Garcia-Molina · Salem 의 논문 "Sagas"(SIGMOD 1987) · microservices.io 의 "Pattern: Saga" · Spring for Apache Kafka 저장소의 `KafkaTemplate.java` · `KafkaOperations.java`. Spring 코드 예는 브로커 없이 돌리지 못해 소스의 서명과 대조했다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:265 | 질문정답 | (없음) → "God Service로 커지는 것을 막는 원칙 한 줄: **조율자는 순서(조율)만 알고, 업무 규칙은 각 참여자에 둔다.** *(Claude 보강 — 원고에는 비대화의 지적만 있고 이 문구는 없다)*" | 질문 6 의 둘째 물음("막는 원칙 한 줄은?")의 답이 정답 6 에만 있었다(정답도 "원본에 없음 — 내 추론"이라고 적는다). 덧붙인 것은 정답 6 의 문장이다 | 고침 |
| `2-summary.md`:342 | 질문정답 | (없음) → "발행자는 다음에 누가 듣는지 모르므로, **이벤트를 발행했는데 아무도 듣지 않는 상황**(구독 누락·소비자 부재)은 코드로는 드러나지 않는다. 발행량 대비 소비량·소비 지연(consumer lag) 같은 운영 지표와 데드레터 알림으로 잡는다. *(Claude 보강 — …)*" → 출처 대조 뒤 뒷문장을 "운영 지표로 잡는다 — 구독하는 그룹이 있는데 처리가 밀리거나 실패하면 소비 지연(consumer lag)과 데드레터 알림에 드러난다. 구독하는 그룹이 아예 없으면 지연도 데드레터도 생기지 않으므로, 토픽마다 있어야 할 소비자 그룹이 실제로 있는지와 발행량 대비 소비량을 따로 확인한다."로 | 질문 8 의 답이 정답 8 에만 있었다. 덧붙인 것은 정답 8 의 줄기인데, 그대로 옮기면 "아무도 듣지 않는" 경우에 나오지 않는 신호를 답으로 들게 된다(아래 정답 8 의 줄) | 고침 |
| `2-summary.md`:487 | 사실 | (없음) → "위 코드는 뼈대만 보인 것이다. `kafkaTemplate.send()`는 비동기라 결과를 `CompletableFuture`로 돌려주고, 브로커가 받지 못해도 그 자리에서 예외가 나지 않는다. 실제 코드에서는 이 future가 성공으로 끝난 것을 확인한 뒤에 `markPublished()`를 불러야 "실패하면 다음 주기에 재시도"가 성립한다." → 출처 대조 뒤 둘째 문장을 "… 결과를 `CompletableFuture`로 돌려준다. 메타데이터를 얻지 못하는 것처럼 보내기 전에 바로 실패하면 그 자리에서 예외가 나지만, 보낸 뒤 브로커가 받지 못한 실패는 나중에 이 future로만 온다."로 | 코드의 주석 "실패하면 다음 주기에 재시도된다"는 `send()` 가 실패를 그 자리에서 던질 때만 맞다 — 그대로 두면 유실을 막으려는 Outbox 의 예가 유실을 낸다. 서명: `CompletableFuture<SendResult<K, V>> send(String topic, @Nullable V data);` · "@return a Future for the SendResult" — <https://github.com/spring-projects/spring-kafka/blob/main/spring-kafka/src/main/java/org/springframework/kafka/core/KafkaOperations.java>. 바로 실패하는 경우는 그 자리에서 던진다: `KafkaTemplate.doSend` 의 "Maybe an immediate failure"(`sendFuture.isDone()` 이면 `get()` 하고 `KafkaException("Send failed", …)`)와 `KafkaProducer.doSend` 의 `return new FutureFailure(e)`. 코드 블록은 고치지 않고 아래에 한 문단을 달았다 | 고침 |
| `2-summary.md`:600 | 낡음 | "…재해석했다. *(확인 필요 — 논문 연도)*" → "…재해석했다(논문의 저작권 줄이 "1987 ACM"이다)." | 논문 첫 쪽: "SAGAS · Hector Garcia-Molina · Kenneth Salem · Department of Computer Science · Princeton University" · "© 1987 ACM 0-89791-236-5/87/0005/0249" — <https://www.cs.cornell.edu/andru/cs711/2002fa/reading/sagas.pdf>. "Long lived transactions (LLTs) hold on to database resources for relatively long periods of time"도 글의 풀이와 같다 | 고침 |
| `2-summary.md`:571 | 낡음 | "형제 주제 후보 … *(Claude 보강 — 실존 경로 아님, 추출 후보)*" 뒤에 "그 뒤 같은 폴더에 [event-sourcing](../event-sourcing/)(이벤트 소싱·CQRS)과 [outbox-vs-dispatch-log](../outbox-vs-dispatch-log/)(Outbox)가 생겼다." 를 덧붙임 | 두 폴더가 지금 `cs/systems/` 에 있고 event-sourcing 의 정리 글이 CQRS 를 다룬다 | 고침 |
| `2-summary.md`:150 · :166 · `3-answer.md`:20 | 사실 | ACID 표의 "원자성 ❌ — 중간 상태가 외부에 보인다" · 정답 3 의 "원자성(A)·격리성(I)을 포기" — 중간 상태가 보이는 것은 격리성이 없어서이고, Saga 는 보상으로 "결국 전부 되거나 전부 되돌려진다"를 지킨다고 보는 글이 있다. 안: 원자성 줄을 "△ 자동 롤백이 없다 — 보상을 직접 짜야 결국 전부 / 전무가 된다"로 | microservices.io 의 Saga 쪽은 단점으로 "Lack of automatic rollback" 과 "Lack of isolation (the "I" in ACID)" 둘만 든다 — 원자성을 잃는다고는 적지 않는다. 그러나 "Saga 는 ACD" 라고 적었다는 책(Microservices Patterns 4장)은 열지 못했고, 고치면 질문 3 의 답이 바뀐다 | 확인하지 못함 |
| `3-answer.md`:46 (정답 8) | 질문정답 | "데드레터 큐로 보내 알림을 울린다." 뒤에 "다만 둘 다 구독하는 그룹이 있을 때의 신호다 — 구독자가 아예 없으면 지연도 데드레터도 생기지 않으므로, 토픽마다 있어야 할 소비자 그룹이 실제로 있는지를 따로 확인한다." 를 덧붙임(처음에는 제안으로 남겼다가 정리 글에도 같은 잘못이 옮겨져 함께 고침) | 소비 지연은 그룹마다 재는 값이고(`kafka-consumer-groups.sh --describe --group my-group` 의 `LAG` 칸 — <https://github.com/apache/kafka/blob/trunk/docs/operations/basic-kafka-operations.md>), Spring 의 데드레터는 듣는 쪽의 오류 처리기가 보낸다(`DeadLetterPublishingRecoverer` — <https://github.com/spring-projects/spring-kafka/blob/main/spring-kafka-docs/src/main/antora/modules/ROOT/pages/kafka/annotation-error-handling.adoc>) | 고침 |
| `1-question.md`:37 (질문 17) | 구조 | 괄호가 답의 목록을 통째로 싣는다("최소 넷 — 방식·조율자 위치·피벗 위치·보상 순서·멱등키 정책 등"). 안: "최소 넷"만 남긴다 | 질문의 글을 바꾸는 일이고 틀린 글은 아니다(묶음 01 의 event-sourcing 질문 19 · 20 과 같은 꼴) | 제안 |

- 다시 셈해 맞은 것: 0.999⁵ = 0.99501(글의 99.5%).
- 대조해 그대로 둔 것: 두 방식의 정의("Choreography - each local transaction publishes domain events that trigger local transactions in other services · Orchestration - an orchestrator (object) tells the participants what local transactions to execute") · Outbox 가 필요한 까닭("a service must atomically update its database and publish a message/event. It cannot use the traditional mechanism of a distributed transaction").
- 질문과 정답: 열여덟 질문의 번호와 정답이 맞물린다. 질문 7(프로세스 매니저) · 16(effectively-once)의 답은 `[Claude 추가]` 에 있다.

갈래별 수 — 사실 1 · 질문정답 3 · 낡음 2 · 이해 0 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 02 의 검사

- `check_notes.py --all`: 고치기 전 901 PASS / 0 FAIL → 고친 뒤 901 PASS / 0 FAIL. `check_question_form.py --all` · `gen_area_readme.py --check` · 두 시험 묶음(387 · 35) 통과.
- 불변식 1: 다섯 주제 모두 `origin/main` 과 견준 제목 줄의 차이 0 · 질문 수(7 · 6 · 20 · 7 · 18)와 정답 번호 수가 고치기 전과 같다 · 파일 목록이 같다 · `1-question.md` 는 한 줄도 바뀌지 않았다.
- 다음 묶음이 알아야 할 것: ① `[Claude 추가]` 의 "(확인 필요)" 표시는 거의 다 1차 출처 한 번으로 풀린다(이 묶음에서 여덟 곳) — 지우기 전에 원문을 열어 맞는지와 빠진 예외가 없는지를 함께 본다(RLS 의 테이블 소유자처럼). ② 원고의 절을 틀의 `##` 아래로 옮긴 글은 절의 번호가 섞여 있고 "다음 절" · "§3" · "위로 갈수록" 같은 가리킴말이 옮긴 뒤의 자리와 어긋난다. ③ 정답이 "원본에 없음 — 내 추론"이라고 적은 질문은 정리 글에 답이 없다. ④ 글의 수식이 있으면 범위의 두 끝을 다시 셈한다.

## 묶음 03 (outbox-vs-dispatch-log ~ semaphore) — 기준 `e0505d53`

이 다섯 주제에는 `4-study.md` 가 없어 세 파일씩 보았다. PostgreSQL · Redis 는 이 기계에서 돌리지 못해 공식 문서와 소스로 대조했고, 돌려 본 것은 Python 의 `asyncio.Semaphore` 와 RESP 직렬화의 셈 둘이다. 받은 원문은 저장소에 싣지 않았다.

### outbox-vs-dispatch-log

본 것: `2-summary.md` 376줄 · `1-question.md` 34줄 · `3-answer.md` 68줄.

대조한 출처: PostgreSQL 문서 SELECT(잠금 절) · Apache Kafka 저장소의 `ProducerConfig.java`(4.0.0 · 4.1.0 · trunk) · KIP-939 · microservices.io 의 "Pattern: Transactional outbox" · Debezium 문서의 Outbox Event Router · Redis 문서의 replication · persistence.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:358 | 이해 | "다른 트랜잭션이 잠근 행을 건너뛰고 잠긴 것만 집는 조회" → "…건너뛰고 잠기지 않은 행만 집는 조회" | 앞뒤가 뒤집힌 문장이다. "With SKIP LOCKED, any selected rows that cannot be immediately locked are skipped." — <https://www.postgresql.org/docs/current/sql-select.html> | 고침 |
| `2-summary.md`:367 · `3-answer.md`:52 (정답 9) | 낡음 | "브로커(카프카)는 애초에 XA 트랜잭션 참여자가 아니어서 이 그림에 끼지 못한다" → "XA 트랜잭션 참여자가 아니어서 오랫동안 이 그림에 끼지 못했다 … 다만 Kafka 4.1부터는 바깥 조정자가 이끄는 2PC에 프로듀서가 참여하게 하는 설정(`transaction.two.phase.commit.enable` — 기본은 꺼짐, KIP-939)이 들어왔다. XA 그대로는 아니고, 이 설정을 켠 트랜잭션은 브로커가 시간 초과로 끊어 주지 않아 조정자가 끝낼 때까지 열려 있다" (정답 9 에도 한 문장). 출처 대조 뒤 "준비 단계를 밟는 공개 API(`prepareTransaction()`)는 4.4.0의 프로듀서에도 아직 없다"를 두 곳에 더했다 | `ProducerConfig.java` 의 `TRANSACTION_TWO_PHASE_COMMIT_ENABLE_DOC`: "If set to true, then the broker is informed that the client is participating in two phase commit protocol and transactions that this client starts never expire." · 기본값 `false` · 이 설정은 태그 4.0.0 의 파일에는 없고 4.1.0 에 있다 — <https://github.com/apache/kafka/blob/4.1.0/clients/src/main/java/org/apache/kafka/clients/producer/ProducerConfig.java>. KIP-939 의 상태는 "Accepted" — <https://cwiki.apache.org/confluence/display/KAFKA/KIP-939%3A+Support+Participation+in+2PC>. `KafkaProducer.java` 에 `prepareTransaction()` 은 태그 4.1.0 · 4.3.0 · 4.4.0 에 없고 trunk 에만 있다. 저장소 코드 검색에서 `XAResource` 는 0건이라 "XA 참여자가 아니다"는 그대로 맞다 | 고침 |
| `2-summary.md`:189 | 구조 | 비교표에서 발송 로그의 중복이 "있음"인데 까닭이 글에 없다. 안: B 절에 "보낸 뒤 기록에 실패하면 대조 배치가 같은 이벤트를 다시 보낸다" 한 줄 | 정리 글만으로 표의 칸을 설명할 수 없다. 원고에 없는 설명을 더하는 일이라 남긴다 | 제안 |
| `2-summary.md`:253 · :357 | 구조 | "배치 주기 = 최대 복구 지연 시간(RTO)" — RTO 는 보통 장애 뒤 서비스를 되살리는 목표 시간을 가리킨다. 여기서는 "유실분이 메워지기까지의 최대 지연"의 뜻으로 넓혀 쓴다(배치가 도는 시간은 셈에 없다). 안: 용어 풀이에 "이 글에서의 뜻"임을 밝힌다 | 글 안에서는 한결같이 쓰여 틀린 문장은 아니다 | 제안 |
| `2-summary.md`:368 | 확인하지 못함 | listen-to-yourself 를 "아웃박스의 변종"이라고 부른 것 | 이 이름의 1차 출처를 찾지 못했다 | 확인하지 못함 |

- 대조해 그대로 둔 것: 릴레이의 두 구현("There are two patterns for implementing the Message relay: The Transaction log tailing pattern · The Polling publisher pattern") · Debezium 의 Outbox Event Router · Redis 의 기본 복제("Redis uses by default asynchronous replication")와 기본 영속화("By default Redis saves snapshots of the dataset on disk").
- 질문과 정답: 열두 질문의 번호와 정답이 맞물린다. 질문 9 의 "더 정확히"와 질문 3 · 10 의 인박스 풀이는 `[Claude 추가]` 에 있다.
- 문장 다듬기: 0줄.

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0줄 · 구조 제안 2 · 확인하지 못함 1.

### partitioning-vs-sharding

본 것: `2-summary.md` 151줄 · `1-question.md` 16줄 · `3-answer.md` 31줄.

대조한 출처: Vitess 문서의 Reshard · CockroachDB 문서의 Distribution Layer · Load-Based Splitting · TiDB 문서의 storage · PostgreSQL 문서 Table Partitioning · MongoDB 문서 Sharding · Citus 문서 concepts · Apache Kafka 저장소의 `BuiltInPartitioner.java`.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:133 | 사실 | "Vitess·CockroachDB·TiDB 류는 데이터를 작은 range 단위로 쪼개 두고 크기·부하에 따라 자동 분할·이동시켜 resharding을 … 상시 동작으로 만든다" → "CockroachDB·TiDB 류는 … (TiDB에서는 Region) … 자동으로 나누고 노드 사이로 옮겨 … 상시 동작으로 만든다. Vitess는 결이 다르다 — 샤드를 다시 나누는 일을 운영자가 `Reshard` 워크플로로 시작해 단계를 밟는다(복사 → 검증 → 트래픽 전환 → 정리)" | Vitess: "`Reshard` is used to create and manage workflows to horizontally shard an existing keyspace" · 단계 "Initiate the migration using `create` … Confirm that data has been copied over correctly using VDiff … Cutover to the target keyspace with `SwitchTraffic` … Cleanup … with `complete`" — <https://vitess.io/docs/reference/vreplication/reshard/>. CockroachDB: "Once a range reaches that limit, we split it into two smaller ranges" · "Load-based splitting is enabled by default". TiDB: "Each segment is called a Region … The default size limit for each Region is 256 MiB" · PD 가 Region 을 노드에 고르게 편다 | 고침 |
| `2-summary.md`:120 · `3-answer.md`:27 (정답 6) | 사실 | "각 파티션이 다른 브로커에 놓이고" → "파티션들이 여러 브로커에 나뉘어 놓이고" | 파티션마다 다른 브로커라는 뜻으로 읽히는데, 브로커 하나가 여러 파티션을 가진다(같은 폴더 kafka-why-fast 의 §4 그림과도 어긋났다). `hash(key) % N` 은 소스와 같다: `Utils.toPositive(Utils.murmur2(serializedKey)) % numPartitions` | 고침 |
| `2-summary.md`:98 | 이해 | 원본 노트의 경로가 저장소 밖의 절대 경로로 적혀 있었다 → `db-engine-lab/docs/study/Partitioning.md` | 공개 저장소에 기계의 경로를 싣지 않는다. 같은 글 「출처」의 표기와 맞췄다 | 고침 |
| `2-summary.md`:41 · :47 · :55 · :59 ~ 60 | 문장 | 아래 "문장 다듬기" | 목록의 항목이 문장 중간에서 끊겨 있었다 | 고침 |
| `3-answer.md`:15 (정답 3) | 구조 | "파티션마다 인덱스를 따로 타야 하므로 단일 테이블보다 오히려 느려질 수 있다"는 까닭이 정리 글에 없다(정리 글은 "키를 잘못 잡으면 오히려 성능이 나빠진다"까지). 안: 「파티셔닝의 단점」에 까닭 한 줄 | 원고 그대로인 절에 설명을 더하는 일이라 남긴다 | 제안 |

- 대조해 그대로 둔 것: PostgreSQL 의 세 방식(Range · List · Hash) · MongoDB("Each shard must be deployed as a replica set") · Citus("distributed tables … horizontally partitioned across worker nodes").
- 문장 다듬기: 5줄. 대표 셋 — "조인이나 파티션 간 쿼리가 복잡해질 수 있다는 점이다." → "…복잡해질 수 있다." · "일부만 가지고 있는다." → "일부만 가지고 있다." · "특정 샤드에 데이터가 몰리는 핫스팟 문제 / 샤드 추가 시 리밸런싱(재분배) 비용 등이 대표적이다." → "대표적인 단점은 넷이다. … 핫스팟이 생긴다. / 샤드를 추가할 때 리밸런싱(재분배) 비용이 든다."
- 질문과 정답: 여섯 질문의 번호와 정답이 맞물린다. 질문 4 · 6 의 답은 `[Claude 추가]` 의 B · C · D 에 있다.

갈래별 수 — 사실 2 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 5줄 · 구조 제안 1 · 확인하지 못함 0.

### postgres-rls

본 것: `2-summary.md` 338줄(고친 뒤 340줄) · `1-question.md` 31줄 · `3-answer.md` 85줄.

대조한 출처: PostgreSQL 문서 CREATE POLICY · Row Security Policies · SET · Configuration Settings Functions · Function Volatility Categories · Customized Options · CREATE VIEW · PostgreSQL 저장소의 `pg_proc.dat` · Hibernate ORM 저장소의 `FilterDef.java` · `TenantId.java`. 고칠 때는 DB 가 없어 SQL 을 돌리지 못했고, 출처 대조에서 PGlite 0.6.4(PostgreSQL 19.0)로 정책의 동작을 돌려 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:123 ~ 124 · :134 · :291 · :40 · `3-answer.md`:19 (정답 2) | 사실 | "**둘 중 하나만 걸면 구멍이 난다**: `USING`만 있으면 남의 테넌트 ID로 INSERT가 가능하고 …" → "**쓰기 검사가 느슨하면 구멍이 난다**: `WITH CHECK`를 `USING`보다 느슨하게 적으면(예: `WITH CHECK (true)`) 남의 테넌트 ID로 INSERT가 가능하다. UPDATE로 `tenant_id`를 바꾸는 것은 문장이 열을 읽지 않을 때만 통과한다 … 다만 `WITH CHECK`를 아예 생략한 경우는 다르다 — 명령을 가리지 않는 정책(`FOR ALL`, 기본)과 `FOR UPDATE` 정책에서는 PostgreSQL이 `USING` 식을 쓰는 행의 검사에도 그대로 쓴다". 「비용」 줄 · 핵심 문장 둘째 · 「문제」의 둘째 물음 · 정답 2 를 같은 뜻으로 맞췄다 | "For policies that can have both USING and WITH CHECK expressions (ALL and UPDATE), if no WITH CHECK expression is defined, then the USING expression will be used both to determine which rows are visible (normal USING case) and which new rows will be allowed to be added (WITH CHECK case)." — <https://www.postgresql.org/docs/current/sql-createpolicy.html>. 글의 예 정책은 명령을 적지 않아 `ALL` 이다. UPDATE 의 한정은 같은 쪽의 표(UPDATE 에 SELECT/ALL 정책의 USING 이 "Filter existing row [a] & check new row [a]" · "[a] If read access is required … (for example, a WHERE or RETURNING clause …)")와, PGlite 0.6.4(PostgreSQL 19.0)로 돌린 결과다: `USING` 만 적으면 INSERT · UPDATE 가 모두 거절 · `WITH CHECK (true)` 면 `INSERT` 와 `WHERE` 없는 `UPDATE` 는 통과, `UPDATE … WHERE id = 1` 과 `RETURNING id` 는 거절("new row violates row-level security policy") | 고침 |
| `1-question.md`:7 (질문 2) | 질문정답 | "`USING`만 걸면 정확히 어디가 뚫리는가?" → "`WITH CHECK`를 생략하고 `USING`만 적으면 쓰는 행은 무엇으로 검사되고, 쓰기 방향의 구멍은 어떤 때 나는가?" | 질문의 전제가 위 문서와 어긋났다(생략만으로는 뚫리지 않는다). 번호와 앞 문장은 그대로다 | 고침 |
| `2-summary.md`:150 · :320 · `3-answer.md`:56 (정답 7) | 사실 | "`current_setting()`은 STABLE 함수라 쿼리당 한 번 평가된다" → "…STABLE 함수라 인덱스 스캔의 비교값으로 쓸 수 있고, 그때는 행마다가 아니라 한 번만 평가된다". 용어 풀이도 "한 문장 안에서는 같은 인자에 같은 결과를 돌려준다고 보장된 함수 … 옵티마이저가 여러 번의 호출을 한 번으로 줄일 수 있다"로 | "A STABLE function … is guaranteed to return the same results given the same arguments for all rows within a single statement. This category allows the optimizer to optimize multiple calls of the function to a single call. In particular, it is safe to use an expression containing such a function in an index scan condition. (Since an index scan will evaluate the comparison value only once, not once at each row …)" — <https://www.postgresql.org/docs/current/xfunc-volatility.html>. 한 번으로 줄이는 것은 허용이지 보장이 아니다. `current_setting` 이 STABLE 인 것은 `pg_proc.dat` 의 `provolatile => 's'` | 고침 |
| `2-summary.md`:200 · `3-answer.md`:70 (정답 9) | 사실 | "`session.get()` / `findById()`에는 적용되지 않는다 (1차 캐시 조회는 필터를 안 탄다)" → "…기본으로 적용되지 않는다 (기본 키로 바로 찾는 조회는 필터를 타지 않는다 — `@FilterDef`의 `applyToLoadByKey`를 켜면 걸 수 있지만 기본값은 `false`이고 아직 시험 단계 기능이다)" | `FilterDef.java`: "By default, a filter declared by an entity does not apply to lookups by primary key, for example, when: fetching a `@ManyToOne` association, or `find()` is called." · `@Incubating(since = "6.6") boolean applyToLoadByKey() default false;` — <https://github.com/hibernate/hibernate-orm/blob/main/hibernate-core/src/main/java/org/hibernate/annotations/FilterDef.java>. 까닭은 캐시가 아니라 기본 키 조회라는 경로다 | 고침 |
| `2-summary.md`:332 | 사실 | "뷰도 뷰 소유자 기준으로 평가될 수 있어, … 그 소유자와 `security_barrier` 설정을 함께 봐야 한다" → "뷰는 기본으로 뷰 소유자의 정책이 적용되고, 뷰에 `security_invoker`를 켜면 뷰를 부른 사용자의 정책과 권한으로 평가된다. … 그 소유자와 `security_invoker`·`security_barrier` 설정을 함께 봐야 한다" | "If any of the underlying base relations has row-level security enabled, then by default, the row-level security policies of the view owner are applied … However, if the view has security_invoker set to true, then the policies and permissions of the invoking user are used instead" — <https://www.postgresql.org/docs/current/sql-createview.html> | 고침 |
| `2-summary.md`:70 | 이해 | "(§4)" · "(§3)" → "(「함정 ② 정책 평가 비용」)" · "(「함정 ① 커넥션 풀에서의 세션 변수 관리」)" | 원고의 절 번호라 이 글에는 그 번호의 절이 없다 | 고침 |
| `2-summary.md`:305 | 낡음 | "형제 주제 `clickhouse-mergetree`(이 배치에서 함께 이관) … *(지금은 텍스트 참조)*" → 같은 폴더의 글로 가는 링크 | 그 폴더가 지금 `cs/systems/` 에 있고 `tenant_id` 를 정렬 키의 앞에 둔 예를 싣는다 | 고침 |
| `2-summary.md`:315 | 이해 | "**SET LOCAL** — … 커넥션 반납 시 자동 복원." → "… 트랜잭션이 끝나면 자동 복원된다." | "After COMMIT or ROLLBACK, the session-level setting takes effect again." — <https://www.postgresql.org/docs/current/sql-set.html>. 같은 글의 표("트랜잭션 종료 시 자동 복원")와도 맞춘다 | 고침 |
| `2-summary.md`:151 · `1-question.md`:19 (질문 8) · `3-answer.md`:61 | 사실 | "타입 캐스팅(`::bigint`)을 … text와 bigint 비교로 남으면 인덱스를 못 쓸 수 있다" — `current_setting` 은 `text` 를 돌려주고 `bigint = text` 연산자는 없으므로, 캐스팅을 빼면 느린 계획이 아니라 정책을 만들 때 오류가 날 것으로 보인다. 인덱스를 못 타는 것은 컬럼 쪽을 `tenant_id::text` 로 바꿔 적었을 때다 | 고칠 때는 DB 를 돌리지 못했다. 출처 대조에서 PGlite 0.6.4(PostgreSQL 19.0)로 돌려 같은 오류(`operator does not exist: bigint = text`)로 정책 생성이 실패하는 것을 확인했다. 또 `cs/database/43-row-level-security` 의 정리 글에 PostgreSQL 17 로 돌린 기록이 있다("캐스트 `::bigint`를 빼면 … 정책 생성이 실패한다: `ERROR: operator does not exist: bigint = text`"). 본문과 질문 8 은 그대로 두고 「관련 자료」에 그 글로 가는 줄을 더해 두 글의 어긋남을 밝혔다 — 질문 8 을 고치는 것은 제안으로 남긴다(안: "캐스팅을 빠뜨리면 무슨 일이 생기는가"로 묻고 정답을 "정책 생성이 실패한다"로) | 제안 |
| `2-summary.md`:271 | 사실 | "변수 미설정 시 … NULL을 반환" — 한 번 `SET LOCAL` 한 커넥션에서는 트랜잭션이 끝난 뒤 그 변수가 NULL 이 아니라 빈 문자열로 남는다고 알려져 있다(그러면 `''::bigint` 가 오류를 낸다 — 닫히기는 하지만 꼴이 다르다) | 공식 문서에서 이 동작을 적은 대목은 찾지 못했다. 출처 대조에서 PGlite 0.6.4(PostgreSQL 19.0)로 돌려 트랜잭션이 끝난 뒤의 값이 `''` 이고 `invalid input syntax for type bigint: ""` 오류가 나는 것을 확인했다. 문서의 문장("If there is no such setting … NULL is returned")은 글과 같다. 같은 `cs/database/43-row-level-security` 에 돌린 기록이 있어(COMMIT 뒤의 값이 `''` · `ERROR: invalid input syntax for type bigint: ""`) 「관련 자료」의 같은 줄에 함께 적었다. 본문을 고치는 것은 제안으로 남긴다(안: "한 번도 설정하지 않은 세션에서는 NULL"로 좁히고 `NULLIF(…, '')`를 곁들인다) | 제안 |
| `2-summary.md`:140 | 구조 | 「함정 ② 정책 평가 비용」이 `## 쓰이는 자료구조·알고리즘` 아래에 있고 「함정 ①」은 `## 장애 시나리오와 대처` 에 있어, ② 가 ① 보다 먼저 나온다. 안: ② 를 장애 절로 옮기거나 번호를 뗀다 | 절의 차례와 제목을 바꾸는 일이다 | 제안 |

- 대조해 그대로 둔 것: 정책이 없으면 모두 막힘("a default-deny policy is used") · 우회하는 주체("Superusers and roles with the BYPASSRLS attribute always bypass … Table owners normally bypass row security as well, though a table owner can choose to be subject to row security with ALTER TABLE ... FORCE ROW LEVEL SECURITY") · 정책 조건이 먼저 평가되고 leakproof 함수만 예외 · 트랜잭션 밖의 `SET LOCAL`("emits a warning and otherwise has no effect") · PERMISSIVE 는 OR · RESTRICTIVE 는 AND · 사용자 변수의 두 조각 이름("Custom options have two-part names") · `@TenantId`(`@since 6.0`).
- 질문과 정답: 열한 질문의 번호와 정답이 맞물린다. 질문 11 의 답은 `[Claude 추가]` 에 있다. 질문의 글은 질문 2 하나만 바뀌었다.
- 문장 다듬기: 0줄.

갈래별 수 — 사실 4 · 질문정답 1 · 낡음 1 · 이해 2 · 문장 0줄 · 구조 제안 1 · 사실 제안 2 · 확인하지 못함 0.

### resp-protocol

본 것: `2-summary.md` 101줄 · `1-question.md` 16줄 · `3-answer.md` 44줄.

대조한 출처: Redis 문서의 RESP protocol spec · XADD · 글이 기준 소스로 든 ci-cd 의 `internal/shared/logger.go`. 직렬화의 요소 수와 길이는 `respArray` 를 작은 스크립트로 옮겨 다시 셌다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:27 · :30 | 사실 | "`XADD logs * level info line hi`는: `*8\r\n` ← 요소 8개짜리 배열" → "`XADD logs MAXLEN ~ 10000 * level info line hi`는: `*10\r\n` ← 요소 10개짜리 배열" | 아래 줄들이 `MAXLEN` · `~` · `10000` 을 싣는데 머리의 명령에는 없었고, 어느 쪽으로 세어도 8 이 아니다(없으면 7 · 있으면 10). 기준 소스의 주석과 호출: "RESP: XADD <stream> MAXLEN ~ 10000 * level <level> line <line>" · `respArray("XADD", logger.stream, "MAXLEN", "~", "10000", "*", "level", level, "line", line)` — 열 개. 옮긴 스크립트의 출력도 `*10\r\n$4\r\nXADD\r\n$4\r\nlogs\r\n$6\r\nMAXLEN\r\n…` | 고침 |
| `2-summary.md`:40 · `3-answer.md`:27 (정답 5) | 사실 | "응답은 `$19\r\n1787...-0\r\n`" → "`$15\r\n1787...-0\r\n`(… 밀리초 시각 13자리 + `-0` = 15바이트)" | 엔트리 id 의 꼴은 "`<ms>-<seq>` (for example, `1526919030474-55`)" — <https://redis.io/docs/latest/commands/xadd/>. `1787…` 로 시작하는 밀리초 시각은 13자리이고 `-0` 을 붙이면 15바이트다 | 고침 |
| `3-answer.md`:27 (정답 5) | 질문정답 | "응답은 **읽지도 파싱하지도 않고 버린다**" → "**한 번 읽기만 하고 파싱하지 않고 버린다**" | 질문 5 와 정리 글은 "읽기만 하고 버린다"이고 기준 소스도 `_, _ = connection.Read(buffer) // 응답은 확인만` 이다 | 고침 |
| `2-summary.md`:91 | 사실 | "RESP는 사람이 `telnet`으로도 칠 수 있을 만큼 단순한 게 설계 목표였다(디버깅 용이)." 뒤에 "공식 문서가 꼽는 목표는 셋이다 — 구현하기 쉽고, 파싱이 빠르고, 사람이 읽을 수 있다. 실제로 `telnet`에서 칠 때는 `*`·`$`를 붙이지 않고 공백으로 나눈 한 줄(인라인 명령)로도 보낼 수 있다." 를 덧붙임 | "RESP is a compromise among the following considerations: Simple to implement. Fast to parse. Human readable." · "Sometimes you may need to send a command to the Redis server but only have `telnet` available. While the Redis protocol is simple to implement, it is not ideal for interactive sessions … For this reason, Redis also accepts commands in the inline command format." — <https://redis.io/docs/latest/develop/reference/protocol-spec/>. 원문은 telnet 을 설계 목표로 들지 않는다 — 앞 문장은 질문 6 이 묻는 것이라 두고 출처의 말을 곁에 붙였다 | 고침 |
| `1-question.md`:10 (질문 6) | 구조 | "RESP가 사람이 `telnet`으로도 칠 수 있을 만큼 단순하게 설계된 목적은" — 출처의 목표는 "사람이 읽을 수 있다"이고 telnet 은 인라인 명령의 까닭으로 나온다. 안: "RESP 의 설계 목표 셋은" 으로 | 질문의 글을 바꾸는 일이고, 지금의 글로도 정리 글에서 답이 나온다 | 제안 |
| `3-answer.md`:23 (정답 4) | 확인하지 못함 | "소켓에 쓰는 30줄이면 끝" — 정리 글에 없는 수 | 기준 소스의 줄 수를 세지 않았다(호출부와 `respArray` 는 확인) | 확인하지 못함 |

- 대조해 그대로 둔 것: 다섯 타입의 첫 글자 · 길이를 앞세운 벌크 문자열("RESP is binary-safe and uses prefixed length to transfer bulk data") · RESP3("Redis 6.0 introduced experimental opt-in support of RESP3's features") · 정답 2 의 `*5`(다섯 요소 — 스크립트로 셈) · Go 의 `len(part)` 가 바이트 수라 한글에도 맞는다("한글" = 6바이트).
- 질문과 정답: 여섯 질문의 번호와 정답이 맞물린다.
- 문장 다듬기: 0줄.

갈래별 수 — 사실 3 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 1.

### semaphore

본 것: `2-summary.md` 83줄 · `1-question.md` 16줄 · `3-answer.md` 46줄.

대조한 출처: Python 문서의 asyncio Synchronization Primitives · 글이 기준 소스로 든 llm 래퍼의 `usecase/rewrite.py`. 글의 코드 꼴을 Python 3.12.3 에서 돌렸다 — `Semaphore(2)` 에 셋을 넣으면 둘이 들어가고 셋째는 `locked()` 가 참이라 바로 거절되며, 블록 안에서 예외가 나도 끝난 뒤의 값이 2 로 돌아온다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `3-answer.md`:25 (정답 4) | 이해 | "검색은 LLM(rewrite) 없이도 동작한다" → "검색은 LLM(검색어를 다시 써 주는 일 — rewrite) 없이도 동작한다" | "rewrite" 가 정리 글에 없고 풀이 없이 나왔다. 기준 소스의 `rewrite_messages(query)` 가 검색어를 다시 쓰는 일이다 | 고침 |
| `2-summary.md`:15 · :71 | 구조 | "카운터가 1이면 뮤텍스와 사실상 같다" · "뮤텍스는 N=1인 특수 경우" — 뮤텍스에는 잠근 쪽만 풀 수 있다는 소유의 뜻이 붙는 구현이 많다(세마포어는 누구나 올릴 수 있다). 안: "왜 필요한가"에 차이 한 줄 | "사실상"이라는 한정어가 있어 틀린 문장은 아니고, 원고에 없는 설명을 더하는 일이다 | 제안 |

- 대조해 그대로 둔 것: `locked()` — "Returns True if semaphore can not be acquired immediately." · `acquire()` — "If the internal counter is greater than zero, decrement it by one and return True immediately." — <https://docs.python.org/3/library/asyncio-sync.html>. 기준 소스도 `if sem.locked(): # 대기 없이 즉시 거절` 의 꼴이다. "거절까지 7.7ms"는 그때의 실측 기록이라 그대로 두었다.
- 질문과 정답: 여섯 질문의 번호와 정답이 맞물린다.
- 문장 다듬기: 0줄.

갈래별 수 — 사실 0 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 03 의 검사

- `check_notes.py --all`: 고치기 전 901 PASS / 0 FAIL → 고친 뒤 901 PASS / 0 FAIL. `check_question_form.py --all` · `gen_area_readme.py --check` · 글 검사기의 시험 묶음(387) 통과. 동기화 스크립트의 시험 묶음(35)은 실제 HTTP 연결의 시간을 재는 `MainOverHttpTest` 만 기계가 바쁠 때 떨어졌고(다른 시험은 모두 통과), 다시 돌려 전부 통과한 것을 한 번 보았다 — 글과 무관하다.
- 불변식 1: 다섯 주제 모두 `origin/main` 과 견준 제목 줄의 차이 0 · 질문 수(12 · 6 · 11 · 6 · 6)와 정답 번호 수가 고치기 전과 같다 · 파일 목록이 같다. `1-question.md` 는 postgres-rls 의 질문 2 한 줄만 바뀌었다(전제가 공식 문서와 어긋남).
- 다음 묶음이 알아야 할 것: ① "하나만 걸면 뚫린다" 꼴의 단정은 생략했을 때의 기본 동작을 문서에서 확인한다(생략하면 다른 식이 대신 쓰이는 경우가 있다). ② 프로젝트의 코드를 기준 소스로 든 짧은 글은 예시 명령 · 요소 수 · 응답의 길이가 코드와 어긋나 있기 쉽다 — 코드를 열어 세어 본다. ③ "~ 는 애초에 못 한다"는 문장은 그 뒤에 들어온 기능이 있는지 저장소의 태그로 확인한다. ④ 원본 노트의 경로가 저장소 밖 절대 경로로 남은 곳이 있다. ⑤ 원고를 옮긴 목록에서 마지막 항목만 "~ 등이 대표적이다"로 끝나는 끊긴 문장.

## 묶음 04 (storage-media-workload ~ timeseries-resolution-tiers) — 기준 `2f9b8e91`

다섯 주제 모두 `4-study.md` 가 없어 세 파일씩 보았다. 받은 원문(제조사 데이터시트 열 · "The Tail at Scale" · Spark · CPython · Go · Envoy · gRPC · BookKeeper · Thanos · VictoriaMetrics · ClickHouse 의 저장소 글 · Kafka 3.9 발표 글 · KIP-1150)은 저장소에 싣지 않았다.

### storage-media-workload

본 것: `2-summary.md` 231줄 · `1-question.md` 31줄 · `3-answer.md` 53줄.

대조한 출처: 글이 「수치 출처」에 단 데이터시트 가운데 열(Seagate Exos X24 · Exos M · Exos 2X18 · WD Ultrastar DC HC580 · He10 · Toshiba MG · Samsung PM893 · PM9A3 · WD·SanDisk SN655 · Kioxia CM7)을 PDF 로 받아 글자로 견주었다. 계산값(회전 대기 · QD1 상한 · 격차의 배수 · PCIe 상한의 비율)은 다시 셈했다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:99 | 사실 | "HAMR(Seagate Mozaic)은 28\~32TB 드라이브로 나와 있다" → "24\~32TB 드라이브로 나와 있다" | Exos M 데이터시트(DS2045-4)의 용량 줄이 "32TB · 30TB · 28TB · 24TB" 넷이고 머리말이 "Mozaic 3+ technology" 다 — <https://www.seagate.com/content/dam/seagate/en/content-fragments/products/datasheets/exos-m-v1-2/exos-m-v1-2-dsmDS2045-4-2504US-en_US.pdf>. 같은 글의 101줄 · 「수치 출처」 · 정답 6 도 24TB 를 넣어 넷으로 적는다 | 고침 |
| `2-summary.md`:228 | 이해 | "링크는 맨 아래 "수치 출처"에." → "링크는 바로 위 「수치 출처」에." | 이 문장이 든 「실행 환경」이 「수치 출처」의 아래에 있다 | 고침 |
| `2-summary.md`:183 | 이해 | "OP 소진과 SLC 캐시 고갈이 겹친 것이다(nand-flash 8절)" → "(nand-flash 3절·8절)" | nand-flash 의 8절(Garbage Collection)은 빈 블록 고갈과 OP 를 다루고, SLC 캐시의 고갈은 3절에 있다(같은 글의 74줄도 "nand-flash 3절"로 가리킨다) | 고침 |
| `2-summary.md`:114 | 확인하지 못함 | "수십 TB급 콜드 데이터의 단가는 아직 HDD가 앞선다(시점에 따라 다름, 확인 필요)" | 용량당 가격은 데이터시트에 없고 1차 출처라 할 값을 찾지 못했다. 글이 스스로 한정해 두어 그대로 두었다 | 확인하지 못함 |

- 대조해 그대로 둔 것: Exos X24 `168/550` · 285MB/s · Exos M 네 용량 모두 `170 / 350` · `4.16ms` · Exos 2X18 `304/560` · 554MB/s · HC580 `212`(QD=32) · 298MB/s · 인터페이스 600MB/s · EAMR · He10 탐색 `8.0/8.6` · Toshiba MG `4.2` · `8.5` · 204\~260MB/s · PM893 550MB/s · 98 KIOPS · SN655 읽기 890K\~1100K · 6,800MB/s · 지연 78\~125µs(각주 "Average random read latency at 4KiB, QD=1") · 쓰기 29K\~135K(정답 5 의 "2.9만\~13.5만") · PM9A3 580\~1,100 KIOPS(QD32) · Kioxia CM7 14,000MB/s · 2,700 KIOPS. 셈: 60,000 / 7,200 / 2 = 4.17ms · 1,000 / 12.17 = 82 · 6.8 / 7.88 = 86% · 14 / 15.75 = 89% · 170 / 24 = 7.1 · 170 / 32 = 5.3.
- 질문과 정답: 열한 질문의 번호와 정답이 맞물린다. 질문 11 은 연결 질문이라 답의 절반(시계열을 해상도로 가르는 쪽)이 이 정리 글이 아니라 `timeseries-resolution-tiers` 에 있다 — 질문이 그 글을 링크로 밝혀 두어 그대로 두었다.
- 문장 다듬기: 0줄.

갈래별 수 — 사실 1 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 1.

### straggler

본 것: `2-summary.md` 180줄 · `1-question.md` 16줄 · `3-answer.md` 31줄.

대조한 출처: Dean · Barroso 의 "The Tail at Scale"(공저자의 자리에 있는 PDF — CACM 의 쪽은 막혀 받지 못했다) · Apache Spark 저장소의 설정 정의와 옮겨 가기 안내 · Envoy 저장소의 outlier detection 글과 `route_components.proto` · gRPC 제안 A6. 0.99^N 의 표는 다시 셈했다(0.99^1000 = 0.0043%).

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:175 | 낡음 | "(Spark 기본 `spark.speculation.multiplier` 1.5배, 최소 실행 시간 조건 포함 — 세부 기본값은 확인 필요)" → "(… 기본값은 3.x까지 1.5배였고 4.0부터 3배다 — … `spark.speculation.quantile`도 0.75에서 0.9로 … 최소 실행 시간 조건 `spark.speculation.minTaskRuntime`은 100ms)" | "Since Spark 4.0, Spark performs speculative executions less aggressively with `spark.speculation.multiplier=3` and `spark.speculation.quantile=0.9`. To restore the legacy behavior, you can set `spark.speculation.multiplier=1.5` and `spark.speculation.quantile=0.75`." — <https://github.com/apache/spark/blob/master/docs/core-migration-guide.md>. 설정 정의(`core/…/internal/config/package.scala`)도 branch-3.5 는 `createWithDefault(1.5)` · `0.75`, branch-4.0 과 master 는 `3` · `0.9`, `minTaskRuntime` 은 `100` 이다 | 고침 |
| `2-summary.md`:174 | 사실 | "outlier detection — 연속 5xx·지연 이상치를 보이는 호스트를 …" → "연속 5xx를 내거나 성공률이 다른 호스트보다 뚜렷이 낮은 호스트를 …(느린 응답은 타임아웃으로 실패가 되어야 잡힌다 — 지연 시간 자체를 재는 감지기는 없다)" | Envoy 의 감지 종류는 Consecutive 5xx · Consecutive Gateway Failure · Consecutive Local Origin Failure · Success Rate · Failure Percentage 다섯이고 지연을 재는 종류는 없다. 타임아웃은 "Various locally originated problems are detected: timeout, TCP reset, ICMP errors, etc." 로 실패에 든다 — <https://github.com/envoyproxy/envoy/blob/main/docs/root/intro/arch_overview/upstream/outlier.rst> | 고침 |
| `2-summary.md`:140 | 이해 | 원본 노트의 저장소 밖 절대 경로 → `db-engine-lab/docs/study/Straggler.md` | 공개 저장소에 개인 PC 의 경로가 남아 있었다. 같은 글의 「출처」가 이미 이 꼴로 적는다 | 고침 |

- 대조해 그대로 둔 것: hedged request 의 5% — "defer sending a secondary request until the first request has been outstanding for more than the 95th-percentile expected latency … This approach limits the additional load to approximately 5%" · 낮은 우선순위 — "can be further reduced by tagging them as lower priority" · tied request 의 서로 취소(모두 "The Tail at Scale") · gRPC 의 `hedgingDelay` · `maxAttempts`("gRPC retries do not provide a mechanism to specifically mark a method as idempotent") · Envoy 의 `hedge_on_per_try_timeout`.
- 질문과 정답: 여섯 질문의 번호와 정답이 맞물린다. 질문 5 의 "다섯 가지"는 ⑤ 의 네 줄 가운데 넷째 줄이 둘(GC 튜닝 · 힙 밖으로 빼기)이라 다섯으로 세어진다. 정답 3 의 "ISR에서 빠질 때까지"는 정리 글에 없는 덧붙임이지만 틀리지 않아 두었다.
- 문장 다듬기: 0줄.

갈래별 수 — 사실 1 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### striping

본 것: `2-summary.md` 179줄 · `1-question.md` 16줄 · `3-answer.md` 31줄.

대조한 출처: Apache BookKeeper 저장소의 프로토콜 글과 개념 글 · Apache Kafka 3.9.0 발표 글 · KIP-1150 의 위키 쪽. E=5 · Qw=3 의 순환 배치 그림은 손으로 다시 돌려 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:156 | 사실 | "Bookie들을 읽어 "Qa 정족수에 도달한 마지막 entry"까지를 확정 지점으로 닫는다" → "Bookie들이 본 가장 큰 LAC부터 앞으로 한 entry씩 읽어 가며 읽히는 entry를 그 write quorum 전체에 다시 복제하고, 더 읽히지 않는 자리에서 ledger를 닫는다(그래서 옛 writer가 ack를 받지 못한 entry도 어느 Bookie에 남아 있었다면 닫힌 ledger에 들어갈 수 있다)" | "the client asks all bookies for the highest last add confirmed value they have seen … takes the highest response as the entry id to start reading forward from. It then starts reading forward in the ledger, one entry at a time, replicating all entries it sees to the entire write quorum for that entry. Once it can no longer read any more entries, it updates the state in the metadata to `CLOSED`" · "when you get a ledger fenced message for an entry, it doesn't mean that the entry has not been written. It means that the entry may or may not have been written, and this can only be determined after the ledger is recovered." — <https://github.com/apache/bookkeeper/blob/master/site3/website/docs/development/protocol.md> | 고침 |
| `2-summary.md`:157 | 사실 | "Qa가 Qw의 과반이어야 하는지 등 정족수 간 교집합 조건은 버전별 기본값이 달라 (확인 필요)" → "프로토콜 문서가 요구하는 조건은 E ≥ Qw ≥ Qa뿐이라 Qa가 Qw의 과반일 필요는 없다 — 대신 fencing과 recovery가 write quorum마다 (Qw − Qa) + 1대의 응답을 기다려, 어떤 ack quorum과도 한 대는 겹치게 만든다" | 같은 글: "**E >= Qw >= Qa** … If that condition does not hold, then the ledger creation operation will fail." · "By ensuring we have received a response from at last (Qw - Qa) + 1 bookies in each write quorum, we ensure that, if the old writer is alive and tries to add a new entry there will be no write quorum in which Qa bookies will accept the write." | 고침 |
| `2-summary.md`:172 | 낡음 | "정식 도입 버전은 (확인 필요)" → "Kafka 3.6에 early access(운영이 아닌 환경에서 시험하는 용도)로 들어왔고 3.9에서 production-ready가 됐다" | "Tiered Storage is an early access feature. It is currently only suitable for testing in non production environments." — <https://kafka.apache.org/blog/2023/10/10/apache-kafka-3.6.0-release-announcement/> · "Tiered storage is a feature that has been under development since Kafka 3.6. … Tiered storage is now production-ready in Kafka 3.9." — <https://kafka.apache.org/blog/2024/11/06/apache-kafka-3.9.0-release-announcement/> | 고침 |
| `2-summary.md`:174 | 낡음 | "최근에는 … "diskless" 계열 제안(KIP-1150 등, 확인 필요)도 논의된다" → "… 제안(KIP-1150 Diskless Topics)도 채택(Accepted)됐다(구현의 세부는 따로 표결하는 하위 KIP-1163·1164에서 다룬다)" | "Current state: Accepted" · "For details on the planned implementation, please see the integral follow-up KIPs: KIP-1163: Diskless Core KIP-1164: Diskless Coordinator Each of these KIPs will have its own discussion and voting." — <https://cwiki.apache.org/confluence/display/KAFKA/KIP-1150%3A+Diskless+Topics>. 같은 영역의 `kafka-why-fast` 도 같은 뜻으로 적는다 | 고침 |
| `3-answer.md`:15 (정답 3) | 질문정답 | "응답 시간은 6ms 수준을 유지하고" → "응답 시간은 빠른 두 대가 응답하는 시간 그대로이고(200ms를 기다리지 않는다)" | 6ms 는 이 정리 글에 없는 수다(`straggler` 의 그림에 있는 값) | 고침 |
| `2-summary.md`:138 | 이해 | 원본 노트의 저장소 밖 절대 경로 → `db-engine-lab/docs/study/Striping.md` | 공개 저장소에 개인 PC 의 경로가 남아 있었다 | 고침 |

- 대조해 그대로 둔 것: 저널에 먼저 쓰고 응답 — "Before any update to a ledger takes place, the bookie ensures that a transaction describing the update is written to non-volatile storage" · 인덱스를 늦게 반영하는 sync 스레드 · LAC 까지만 읽기 — "Another client can also read entries in the ledger up as far as the last add confirmed, as we guarantee that all entries thus far have been replicated on Qa nodes" · ensemble change 가 새 fragment 를 메타데이터에 더하는 꼴("It creates a new fragment with this ensemble, starting from the first message that has not been acknowledged to the client").
- 질문과 정답: 여섯 질문의 번호와 정답이 맞물린다. 정답 3 의 `replica.lag.time.max.ms` 는 정리 글에 없는 덧붙임이지만 틀리지 않아 두었다.
- 문장 다듬기: 0줄.

갈래별 수 — 사실 2 · 질문정답 1 · 낡음 2 · 이해 1 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### thrashing

본 것: `2-summary.md` 202줄 · `1-question.md` 16줄 · `3-answer.md` 35줄.

대조한 출처: CPython 의 `Objects/listobject.c` · Go 의 `src/runtime/slice.go` · OpenJDK 의 `ArrayList.java`. 확장 `size == capacity → ×2` · 축소 `size <= capacity/4 → /2` 규칙을 작은 스크립트로 옮겨 C = 16 · 64 · 1024 에서 돌려 보았다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:178 · `3-answer.md`:35 (정답 6) | 사실 | "축소 직후 size = C'/2이므로 다음 resize까지 최소 C'/2번의 연산이 보장된다" → "… 다음 확장까지는 C'/2번의 추가가, 다음 축소까지는 C'/4번의 삭제가 있어야 한다 — 어느 쪽이든 다음 resize까지 최소 C'/4번의 연산이 보장된다" | 축소 직후(size = C'/2)에 삭제만 이으면 size 가 C'/4 가 되는 C'/4번째에 다시 축소된다. 돌린 결과: C' = 16 → 4번 · 64 → 16번 · 1024 → 256번(추가만 이으면 C'/2 + 1번째에 확장). C'/4 도 C' 에 비례하므로 amortized O(1) 이라는 결론은 그대로다 | 고침 |
| `2-summary.md`:166 | 낡음 | "[Hysteresis](../Hysteresis/) (작성 예정)" → "(작성 예정)" 을 뗌 | 그 주제가 같은 폴더에 있다 | 고침 |
| `2-summary.md`:176 | 이해 | "**분할상환(amortized) O**(1)이다" → "**분할상환**(amortized) O(1)이다" | 굵은 글씨의 닫는 표시가 `O` 와 `(1)` 사이에 박혀 있었다. 처음에는 `O(1)` 뒤로 옮겼으나, 닫는 `**` 의 앞이 `)` 이고 뒤가 바로 한글이면 CommonMark 가 굵은 글씨로 읽지 않아 별표가 화면에 그대로 나온다(front 가 쓰는 micromark 로 돌려 확인). 그래서 굵게 하는 자리를 낱말까지로 줄였다 | 고침 |
| `2-summary.md`:29 ~ 38 · `1-question.md`:6 (질문 2) | 구조 | "절반 이하가 되면 줄인다"는 규칙이면 capacity = 32 · size = 16 은 이미 줄었어야 할 상태라, 거기서 한 개를 지워 15 가 될 때 줄어든다는 시나리오와 한 칸 어긋난다. 안: 규칙을 "절반 미만이 되면"으로 적거나 시나리오를 size = 17 에서 시작한다 | 원고의 시나리오와 질문 2 의 글을 바꾸는 일이고, 경계에서 오가면 재할당이 되풀이된다는 뜻은 그대로 읽힌다 | 제안 |

- 대조해 그대로 둔 것: CPython — `new_allocated = ((size_t)newsize + (newsize >> 3) + 6) & ~(size_t)3` · "If the newsize falls lower than half the allocated size, then proceed with the realloc() to shrink the list"(지금의 main 은 작은 리스트는 줄이지 않는 조건이 하나 더 붙었다) · Go — "Transition from growing 2x for small slices to growing 1.25x for large slices"(경계 256) · Java `ArrayList` 의 1.5배(`oldCapacity >> 1` 을 더함)와 `trimToSize()`.
- 질문과 정답: 여섯 질문의 번호와 정답이 맞물린다. 질문 6 의 답은 `[Claude 추가]` A 에 있다.
- 문장 다듬기: 0줄.

갈래별 수 — 사실 1 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0줄 · 구조 제안 1 · 확인하지 못함 0.

### timeseries-resolution-tiers

본 것: `2-summary.md` 304줄 · `1-question.md` 29줄 · `3-answer.md` 89줄.

대조한 출처: ClickHouse 저장소의 `AggregateFunction` 자료형 · AggregatingMergeTree · `CREATE VIEW` 글 · Thanos 의 compactor 글 · VictoriaMetrics 의 문서. SQL 예는 돌리지 못해(이 PC 에 ClickHouse 가 없다) 문서의 꼴과 읽어서 견주었다.

| 파일:줄 | 갈래 | 앞 → 뒤 또는 제안의 안 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:203 | 사실 | "VictoriaMetrics        다운샘플링 주기 설정" → "… 다운샘플링 주기 설정 (Enterprise — 구간마다 마지막 샘플 하나만 남긴다)" | "VictoriaMetrics Enterprise supports multi-level downsampling via `-downsampling.period=offset:interval` command-line flag. This command-line flag instructs leaving the last sample per each `interval` … while the rest of samples are dropped." — <https://github.com/VictoriaMetrics/VictoriaMetrics/blob/master/docs/victoriametrics/README.md>. 표의 머리가 "같은 원리의 구현"인데 이 방식은 min · max · sum · count 를 저장하지 않는다 | 고침 |
| `2-summary.md`:194 | 이해 | "위 §3의 "머지 가능한 스케치"" · "§3의 "avg는 sum/count로"" → "위 「계층적 재집계(rollup of rollup)가 성립하는가 — 함수별 정리」의 …" · "같은 표의 …" | 원고의 절 번호라 이 글에는 그 번호의 절이 없다 | 고침 |
| `2-summary.md`:269 · :270 · :303 | 낡음 | "형제 주제 `clickhouse-mergetree`(이 배치에서 함께 이관) … *(지금은 텍스트 참조)*" · "`lsm-merge-model`(이 배치에서 함께 이관) … *(지금은 텍스트 참조)*" → 두 글로 가는 링크 · 「출처」의 "아직 이관 전인 것은 텍스트로 두었다"를 뗌 | 두 글이 지금 `cs/systems/clickhouse-mergetree` 와 `cs/data-structure/lsm-merge-model` 에 있다 | 고침 |
| `2-summary.md`:281 | 이해 | "나중에 합쳐도 정확한 근사 자료구조" → "나중에 합쳐도 정확도가 유지되는 근사 자료구조" | "정확한 근사"가 앞뒤가 맞지 않았다. 같은 글의 141줄이 이미 뒤의 꼴로 적는다 | 고침 |

- 대조해 그대로 둔 것: 매개변수가 있는 집계 함수의 자료형 — "`AggregateFunction(quantiles(0.5, 0.9), UInt64)`" · `-State` 로 넣고 `-Merge` 로 읽는 꼴(`sumState` → `sumMerge`) · MV 가 삽입 때만 도는 것 — "Materialized views in ClickHouse are implemented more like insert triggers. If there's some aggregation in the view query, it's applied only to the batch of freshly inserted data."(지금은 `TO` 를 쓴 뷰에도 `POPULATE` 로 과거 데이터를 채울 수 있다는 대목이 있으나, 따로 채워야 한다는 글의 말과 어긋나지 않는다) · Thanos 의 `AggrChunk`(count · sum · min · max · counter). avg of avgs 의 예는 다시 셈했다((10×100 + 1000×200) / 1010 = 199.0).
- 질문과 정답: 열 질문의 번호와 정답이 맞물린다. 질문 9 · 10 의 답은 `[Claude 추가]` 에 있고 정답이 그 자리를 밝힌다.
- 문장 다듬기: 0줄.

갈래별 수 — 사실 1 · 질문정답 0 · 낡음 1 · 이해 2 · 문장 0줄 · 구조 제안 0 · 확인하지 못함 0.

### 묶음 04 의 검사

- `check_notes.py --all`: 고치기 전 901 PASS / 0 FAIL → 고친 뒤 901 PASS / 0 FAIL. `check_question_form.py --all` · `gen_area_readme.py --check` · 글 검사기의 시험 묶음(387) · 동기화 스크립트의 시험 묶음(35) 통과.
- 불변식 1: 다섯 주제 모두 `origin/main` 과 견준 제목 줄의 차이 0 · 질문 수(11 · 6 · 6 · 6 · 10)와 정답 번호 수가 고치기 전과 같다 · 파일 목록이 같다. `1-question.md` 는 한 줄도 바뀌지 않았다.
- 다음 묶음이 알아야 할 것: ① `[Claude 추가]` 절의 "(확인 필요)"는 대개 출처 한 번으로 풀린다 — 기본값은 저장소의 설정 정의와 옮겨 가기 안내를 함께 본다(판이 오르며 바뀐 값이 있다). ② "다음 resize 까지 최소 n 번" 같은 하한은 한쪽(추가)만 세고 다른 쪽(삭제)을 빠뜨리기 쉽다 — 규칙을 작은 스크립트로 돌려 본다. ③ "같은 원리"로 묶은 제품 표는 제품마다 문서를 열어 방식이 정말 같은지 본다. ④ `db-engine-lab` 의 원본 노트를 가리키는 저장소 밖 절대 경로가 `kafka-why-fast` · `lsm-tree` · `nand-flash` 에 아직 남아 있다(앞선 묶음의 주제 — 이번에는 건드리지 않았다). ⑤ "이 배치에서 함께 이관 … 지금은 텍스트 참조"는 `clickhouse-mergetree` 의 관련 자료에도 남아 있다.
