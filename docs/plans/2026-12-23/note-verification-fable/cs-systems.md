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
