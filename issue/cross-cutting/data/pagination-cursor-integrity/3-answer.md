# issue/data/pagination-cursor-integrity — 정답

태그: `silent-failure`

## 정답
<!-- 질문 1:1 대응 -->

1. **이어받기가 다른 집합을 가리켰다.** "모든 브랜치" 쿼리의 결과는 여러 브랜치 커밋이 시간순으로 섞인 목록이다.\
   2페이지를 "1페이지 마지막 커밋의 조상"으로 조회하면, 그 커밋의 조상이 **아닌** 다른 브랜치의 커밋은 이후 어떤 페이지에서도 도달할 수 없다.\
   실측: 708 커밋 중 279 만 도달했다.\
   원리: **DAG 를 선형 목록으로 페이징할 때, 이어받기 쿼리가 첫 쿼리와 다른 집합을 가리키면 가지가 통째로 빠진다.**
   > **DAG(방향 비순환 그래프)** — 커밋 그래프처럼 간선에 방향이 있고 순환이 없는 그래프. "조상"은 한 노드에서 거슬러 도달 가능한 노드들뿐이다.

2. **"전부다"라고 말하는 유실.** 누락 자체보다 나쁜 것은 마지막 페이지가 `truncated=false` 로 **"잘린 것 없음, 이게 전부"를 보증했다**는 점이다.\
   소비자는 이 신호를 믿고 표시를 끝내므로 항의할 근거조차 없다 — 실패가 성공 응답의 모양을 하고 있다.\
   오류가 나는 유실은 고쳐지지만, 성공 신호를 동반한 유실은 발견되지 않는다.

3. **tip 만 검사하는 커서 → 새 조용한 유실.** 모든 페이지가 전체 목록을 읽고 offset 으로 위치만 잡도록 고쳤지만, 커서는 첫 원소(tip)만 같은지 봤다.\
   이미 넘겨준 구간 안에서 브랜치가 삭제되면(tip 은 그대로) 목록이 앞으로 당겨져 offset 이 가리키는 위치가 밀린다.\
   라이브 재현: `page1=[m5, m4, sB]` → 브랜치 삭제 → `page2=[m2, m1]` — **m3 이 존재하는데 어느 페이지에도 없고**, 응답은 `truncated=false`·`next_cursor=null` 이었다.\
   깨지는 조건은 "tip 변경"이 아니라 "**이미 받은 구간의 길이 변경**"이며, 브랜치 삭제·fetch·태그·gc·동률 재정렬이 전부 tip 검사를 통과한다.

4. **양 끝 검사와 잔여 창.** tip 은 앞쪽 변화를, seam(직전 페이지의 마지막 원소 `all[offset-1]`)은 구간 길이 변화를 잡는다.\
   seam 만으로는 부족했다 — 같은 초 타임스탬프 커밋에서 날짜순 정렬이 seam 은 제자리에 두고 **동률 원소끼리만** 재정렬하면 seam 검사를 통과한 채 순서가 바뀐다(seam 은 tip 검사의 상위집합이 아니다).\
   그래서 커서에 둘 다 싣고, 불일치 시 **명시적 에러**를 낸다(조용히 이어붙이지 않는다) — 수정 후 708/708.\
   그래도 양 끝만 비교하고 **내부는 읽지 않으므로**, 양 끝을 보존한 채 내부가 같은 길이로 바뀌는 창이 남는다. 이것은 계약에 "조건부 보장"으로 명시하고 문구를 약화했다.
   > **seam** — 이미 넘겨준 구간과 아직 안 넘긴 구간이 맞닿는 지점의 원소.

5. **필터 뒤 개수로 종료 → 조기 종료.** keyset 스캔이 n 개를 읽어도, 뒤 단계의 삭제 필터가 일부를 떨구면 결과는 n 개보다 적다.\
   이걸 "마지막 페이지"로 판정하면, 삭제 행이 몰린 윈도우에서 **뒤에 남은 데이터 전부를 버리고 종료**한다.\
   정상 데이터에서는 안 보이고 비정형 엣지(삭제가 몰린 구간)에서만 깨지는 결함으로, 교차 리뷰가 잡았다.\
   원리: 커서 전진(다음 `last`)과 종료 판정은 **스캔한 키 윈도우**(마지막으로 스캔한 키·스캔 건수)에서 나와야 한다. 필터는 최종 행에 적용한다.

6. **OR 로 묶은 두 신호.** 생산자가 마지막 페이지에 `truncated=true` 를 "상한만큼 읽었음"의 뜻으로 싣자, 소비자의 OR 판정이 "더 있음"으로 읽어 「더 보기」를 띄웠다.\
   눌러보면 `from == total` 로 조회해 **빈 결과**가 나온다 — 없는 잘림을 지어낸 것이다.\
   두 신호의 의미가 다를 때 OR 은 둘 중 느슨한 쪽의 오류를 그대로 들여온다.\
   교정: 개수(`from + received < total`)를 **정본**으로, 플래그는 개수가 스스로 모순일 때만 보는 **백스톱**으로.

7. **픽스처가 결함을 구조적으로 못 만든다.** 단일 브랜치에서는 모든 커밋이 마지막 커밋의 조상이라 "조상 집합 = 전체 집합"이다 — 1번 결함이 원리상 드러날 수 없고, 테스트는 초록이었다.\
   픽스처는 결함이 성립하는 구조(미머지 브랜치 2개: main 5 + side 4)를 가져야 하고, 대조 기준은 구현과 독립적인 전체 개수(`rev-list --all --count`)여야 한다 — "페이지를 이어붙인 합 == 독립 oracle 의 전체".

## 문제 구조 (추상화 코드)

### 변형 A — 이어받기 쿼리가 첫 쿼리와 다른 집합
```rust
// ① 문제
fn page(cursor: Option<Hash>, n: usize) -> Page {
    let items = match cursor {
        None       => log(&["--all"], n),           // 전체 refs
        Some(last) => log(&[last.as_str()], n),     // last 의 조상만
    };
    let truncated = items.len() == n;
    Page { items, truncated }
}

// ② 고친 코드
fn page(cursor: Option<Cursor>, n: usize) -> Result<Page> {
    let all = log(&["--all"], MAX);                  // 모든 페이지가 같은 집합
    let offset = cursor.map(|c| c.verify(&all)).transpose()?.unwrap_or(0);
    // ...
}
```
무엇이 깨졌나: 다른 브랜치가 2페이지부터 도달 불가, 마지막 페이지는 "잘림 없음".\
같은 구조: 동일 사건을 다른 소비 측에서도 기록 — 그쪽은 페이징 없이 상한 1회 수신으로 회피.

### 변형 B — 넘겨준 구간 검증이 불완전한 오프셋 커서
```rust
// ① 문제
struct Cursor { offset: usize, tip: Hash }
fn verify(&self, all: &[Hash]) -> Result<usize> {
    if all[0] != self.tip { return Err(Changed) }    // tip 만 — 구간 길이 변화는 통과
    Ok(self.offset)
}

// ② 고친 코드
struct Cursor { offset: usize, tip: Hash, seam: Hash }
fn verify(&self, all: &[Hash]) -> Result<usize> {
    // 목록이 줄어 offset 이 범위를 벗어나도 panic 이 아니라 Changed 로
    if self.offset == 0 || all.first() != Some(&self.tip)
        || all.get(self.offset - 1) != Some(&self.seam) {
        return Err(Changed)                          // 명시적 에러
    }
    // 양 끝만 비교, 내부는 보지 않음 → 계약에 "조건부 보장"으로 명시
    Ok(self.offset)
}
```
무엇이 깨졌나: 구간 삭제·재정렬을 커서가 흡수해 조용한 유실; seam 단독은 동률 재정렬을 못 잡음.

### 변형 C — 필터 뒤 개수로 전진·종료
```java
// ① 문제
long last = 0;
while (true) {
    List<Row> rows = scan("WHERE id > :last ORDER BY id LIMIT :n", last, n);
    List<Row> kept = rows.stream().filter(r -> !r.deleted()).toList();
    emit(kept);
    if (kept.size() < n) break;                       // 필터가 떨군 만큼 조기 종료
    last = kept.get(kept.size() - 1).id();
}

// ② 고친 코드
while (true) {
    List<Row> rows = scan("WHERE id > :last ORDER BY id LIMIT :n", last, n);
    emit(rows.stream().filter(r -> !r.deleted()).toList());   // 필터는 최종 행에
    if (rows.size() < n) break;                               // 스캔 건수로 종료
    last = rows.get(rows.size() - 1).id();                    // 마지막 스캔 키로 전진
}
```
무엇이 깨졌나: 삭제가 몰린 윈도우에서 남은 데이터 전체가 조용한 누락.

### 변형 D — 의미가 다른 두 신호의 OR
```ts
// ① 문제
const hasMore = resp.truncated || from + resp.items.length < resp.total;

// ② 고친 코드
const byCount = from + resp.items.length < resp.total;         // 정본
const hasMore = countIsConsistent(resp) ? byCount : resp.truncated;   // 플래그는 백스톱
```
무엇이 깨졌나: 생산자 플래그("상한만큼 읽음")가 "더 있음"으로 해석돼 가짜 잘림 → 빈 결과 조회.

## 검증 기록
- 2026-09-24: 사건 기록 대조·추상화(Claude 초안)

## 방안 비교 — 고정 창(LIMIT)을 읽은 뒤 거르면 창이 줄고 잘림 표시가 거짓이 된다

같은 원리(창의 전진·종료·잘림 판정은 스캔한 키 윈도우에서 나와야 한다 — 변형 C)가 **페이징이 아닌 창 하나**에서 나온 사례다.\
서비스는 사용자의 최근 기록 5,000줄로 일정을 계산하고, 5,001줄을 읽어 5,000 을 넘으면 `truncated: true`("더 오래된 기록이 있어 계산에서 뺐다")를 응답에 싣는다.\
같은 기록 표에 새 종류의 줄이 들어오면서 그 줄을 빼야 하는 읽기가 둘 생겼다.\
하나는 새 종류를 늘 빼야 하는 응답(정적인 거르기 — SQL 을 보내기 전에 조건을 안다), 다른 하나는 그 요청에서 콘텐츠를 읽을 수 없는 주제의 새 종류만 숨기는 응답(동적인 거르기 — 읽은 뒤 애플리케이션이 정한다)이다.

```text
최근 기록 (최신이 아래)                       창 = 최근 5,000 · 5,001 을 읽어 잘림 판정
  ... 기존 4,998줄 ...
  A1  A2                                       ← 기존 항목
  B1  B2                                       ← 새 종류 (최근)

[정적 거르기를 LIMIT 뒤에서]
  SQL: 최근 5,001줄  →  앱: 새 종류를 뺌
  → 새 종류가 창의 자리를 먹어 기존 줄이 창 밖으로 밀림 · 잘림이 일찍 켜짐 · 응답이 이전과 달라짐

[동적 거르기 — 고치기 전]                     [동적 거르기 — 고친 뒤]
  shown = 읽은 줄 - 숨긴 줄                     kept = 읽은 줄의 최근 5,000 - 숨긴 줄
  truncated = shown.size > 5,000               truncated = 읽은 줄 수 > 5,000
  5,002줄 · 그 주제 장애:                        5,002줄 · 그 주제 장애:
    5,000 → truncated=false  (거짓)              truncated=true  (맞음)
    항목 A1 · A2                                 항목 A1 · A2 (창은 줄어든 채)
```

### 방안 A — 정적 거르기를 SQL 의 LIMIT 앞으로 (응답이 그대로여야 하는 읽기에서 적용)
```kotlin
fun recentAttempts(userId: Long, limit: Int, existingOnly: Boolean): List<Attempt> = db.query(
    "SELECT ... WHERE a.user_id = ? AND $VISIBLE" +
        (if (existingOnly) " AND a.number > 0" else "") +      // 거르기를 창 안으로 — 걸러진 줄이 창을 먹지 않는다
        " ORDER BY a.submitted_at DESC, a.attempt_id DESC LIMIT ?",
    userId, limit).asReversed()
```
리뷰어 둘이 설계 단계에서 짚었다 — 거르지 않으면 새 종류마다 "없는 항목" 수가 1씩 오르고, 거르기를 LIMIT 뒤에 두면 새 종류의 기록이 창을 먹어 잘림이 일찍 켜지며 기록이 많은 사용자는 기존 기록이 창 밖으로 밀려 목록까지 달라진다.\
고친 뒤 고장 내기: 이 읽기의 `existingOnly = true` 를 `false` 로 바꾸자 경계 테스트 2개(창 · 응답 동일성)가 실패했다.\
쓰는 곳마다 거르기를 깜빡하지 않게, 빼는 자리는 그 응답 쪽 읽기 한 곳으로 정했다.

### 방안 B — 동적 거르기는 뒤에 두되, 창과 잘림은 읽은 원래 줄로 (장애 때 숨기는 읽기에서 적용)
① 문제 코드
```kotlin
val shown = attempts.filter { contents.isVisible(it.topic, it.number) }   // 장애 주제의 새 종류를 숨김
val kept = shown.takeLast(LIMIT)
val truncated = shown.size > LIMIT                                        // 숨긴 뒤의 수로 판정 → 거짓 "잘리지 않음"
```
② 고친 코드
```kotlin
val kept = attempts.takeLast(LIMIT).filter { contents.isVisible(it.topic, it.number) }   // 창은 읽은 줄에서
val truncated = attempts.size > LIMIT                                                     // 잘림은 읽은 원래 줄 수로
```
"그 요청에서 읽을 수 없는가"는 DB 가 모르는 사실이라 SQL 로 옮길 수 없다.\
리뷰어의 재현: 기존 5,000줄 + 최근 새 종류 2줄 = 5,002줄인 사용자 — 정상일 때 `truncated=true` · 항목 넷, 그 주제가 장애일 때 `truncated=false` · 항목 둘.\
더 오래된 줄을 읽지 않았는데도 "잘리지 않음"이라고 알린 것이다. 고친 뒤에는 창이 줄어든 채로 남지만(숨긴 줄이 자리를 차지) 잘림 표시는 참이다.

### 받아들인 것 — 다른 읽기의 큰 상한
다른 화면의 "접은 기록 50,000줄" 상한에서는 새 종류의 줄이 기존 줄을 밀어낼 수 있다 — 그 화면은 새 종류도 세는 응답이라 거르지 않고 경계에서의 밀림을 받아들였다.

| 방안 | 거르는 조건 | 창 | 잘림 표시 | 맞는 조건 |
|------|-------------|----|-----------|-----------|
| A. SQL 의 LIMIT 앞 | 쿼리 전에 아는 정적 조건 | 줄지 않음 | 참 | 열 값으로 판정할 수 있는 거르기 |
| B. 뒤에서 거르고 원래 줄로 판정 | 읽은 뒤 정해지는 동적 조건 | 줄어듦(숨긴 줄이 자리 차지) | 참 | 요청 시점의 외부 상태로 정하는 거르기 |
| 뒤에서 거르고 거른 뒤로 판정 (선택하지 않은 방법) | 어느 쪽이든 | 줄어듦 | 거짓이 될 수 있음 | 없음 |

**결론**: 거르기의 조건을 쿼리 전에 알면 LIMIT 앞(SQL)에 둔다 — 창도 표시도 지켜진다(A).\
읽은 뒤에야 정해지는 조건이면 창은 줄어드는 것을 받아들이고, 창과 잘림 판정만은 읽은 원래 줄에서 낸다(B — 변형 C 의 "스캔한 윈도우" 규칙과 같다).\
어느 쪽이든 "거른 뒤 개수"로 잘림을 판정하지 않는다 — 그 수는 창이 얼마나 읽혔는지를 말하지 않는다.

검증 기록: 2026-12-10 — 사건 기록·명세의 계약·설계 리뷰와 구현 리뷰 기록(재현 출력 포함)·고치기 전후 코드 대조·추상화. 5,000 · 5,001 · 5,002 · 50,000 과 고장 내기의 실패 수는 기록의 값이다.
