# cs/data-structure — 학습 글 검증 기록

- 무엇을: `cs/data-structure/` 의 주제를 다섯씩 묶어, 주제마다 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 본다.
- 어떻게: 의심되는 사실은 1차 출처(공식 문서 · 공식 저장소의 소스)를 직접 받아 글자 그대로 대조하고, 수식 · 횟수는 작은 스크립트로 다시 센다. 원본 과제의 코드 · 테스트를 옮긴 풀이는 그 코드와 맞대어 읽는다. JDK 21 · Docker 가 없어 글의 실험은 다시 돌리지 못했다 — 출력과 해석의 수가 서로 맞는지만 읽어서 대조했다.
- 지킨 것: 절의 제목 · 질문과 정답의 번호와 수 · 파일 이름은 그대로다. 질문의 글은 고치지 않았다. 받아 둔 출처 원문은 저장소에 싣지 않았다.

## 묶음 01 (2026-12-23)

기준 `origin/main` a6b11ef7. 이 다섯 주제에는 `4-study.md` 가 없어 세 파일씩 보았다. 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과, `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같음), 영역 표 생성기 `--check` 통과.

### 01-data-structures-basics

본 것: `2-summary.md` 295줄 · `1-question.md` 18줄 · `3-answer.md` 61줄 = 374줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:76 · 291 | 낡음 | "python.org 위키 TimeComplexity" 와 그 주소 → Python 공식 문서 「Time complexity of operations on built-in types」 와 새 주소(위키 쪽이 옮겨졌다고 밝힘). 요약도 새 표에 맞춰 `pop(k)`·`insert(k, x)` O(n − k)(끝이면 분할상환 O(1)) 로 | 위키 주소를 받으면 `../python/language/TimeComplexity.html` 로 넘기는 껍데기만 오고, 그 쪽의 본문은 "Important This page has moved to the official Python documentation: Time complexity of built-in types." 한 줄이다. 새 문서 <https://docs.python.org/3/builtins/time-complexity.html>: "Append ( l.append(x) ) [1] O(1) · Pop ( l.pop(k) ) [1][2] O(n - k) · Insert ( l.insert(k, x) ) [1][2] O(n - k)", "[1] Amortized.", "[2] … operating at the end of the list moves nothing and is O(1).", "If you need to add or remove at both ends, consider using a collections.deque instead." | 고침 |
| 2-summary.md:168 · 268, 3-answer.md:34 · 40 · 42 | 낡음 | "원본 §9 `postorder_traverse` 가 … 부른다" 처럼 지금의 원본을 가리키는 문장 → 실험한 때(2026-10-05, 고치기 전)의 원본이라고 밝힘("원본 오류와 바로잡기" 절 머리에 한 줄을 더하고, 장애 4의 원인과 정답 5 · 6 에 "실험한 때의" 를 넣음) | 이 저장소의 원본 글 `cs/foundations/data-structures-basics/README.md` 가 커밋 d7fc2deb(2026-10-05)로 고쳐져 있다 — 지금은 `self.postorder_traverse(cur.right, func)`, `if removed_node is None: return None`, `insert` 의 `data == cur.data` 가지가 들어 있고 §6 · §8 에 정정 주석이 붙어 있다. 글의 실험 출력(원본 postorder `[4, 5, 2, 3, 6, 7, 1]` 등)은 고치기 전 코드의 결과라 그대로 두었다 | 고침 |
| 2-summary.md:172 | 문장 | "용어가 교재마다 달라진다." → "이 용어는 교재마다 뜻이 다르다." | 뜻을 바꾸지 않는 다듬기 | 고침 |
| 1-question.md:9 · 10 | 구조 | 질문 5 · 6 이 "원본 §9의 후위 순회 코드로 …", "원본 §10 `remove(99)` 가 … 를 낸다" 로 지금의 원본을 가리킨다. 원본이 고쳐져 있어 질문 6 의 끝("설명과 `insert` 코드는 일치하나")은 지금 원본으로는 답이 "일치한다" 가 된다 → 질문에 "고치기 전의" 를 넣는 안 | 정리 글만 읽으면 지금도 풀 수 있어(정리 글에 실험한 때의 원본이라고 밝혔다) 질문의 글은 고치지 않았다 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): Sedgewick 1.3 의 `java.util.Stack` 비판("…may appear to be a bonus, it is actually a curse. We use ADTs … because they limit the types of operations…" — <https://algs4.cs.princeton.edu/13stacks/>) · NIST DADS full binary tree("each node has exactly zero or two children", "Sahni, page 461, and Carrano & Prichard, page 429, define full binary tree the way we define a perfect binary tree") · Java 21 `ArrayList` · `LinkedList` · `ArrayDeque` · `Stack` Javadoc 의 인용 · `ArrayList` 용량 1,215,487(10 에서 1.5배씩 30번 — 손으로 다시 셈) · 실험 출력과 "관찰" 줄의 배수.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 01-dynamic-array

본 것: `2-summary.md` 495줄 · `1-question.md` 225줄 · `3-answer.md` 1,652줄 = 2,372줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:1399–1401 · 1406 | 사실 | 9번(1/2 에서 줄이면) "`add` → size 9 라 꽉 차서 32로 확장 … `remove` → 16으로 축소", 용어 풀이 "32로 늘렸다 16으로 줄이기" → "`remove` → size 8 이 절반이라 8칸으로 축소 … `add` → 꽉 차 있어 16으로 확장", "8로 줄였다 16으로 늘리기" | capacity 16 에서 size 9 는 꽉 찬 것이 아니다. 원본 과제의 테스트 `doesNotThrashAtBoundary` 주석이 "1/2 에서 줄이는 구현이라면 remove 마다 8 로 줄고 add 마다 16 으로 늘어난다" 이고, 1/2 정책을 작은 스크립트로 돌려도 `shrink->8 · grow->16` 이 되풀이된다 | 고침 |
| 2-summary.md:297 | 사실 | Redis 리스트 "연속 메모리 인코딩(listpack, 7.0 이전은 ziplist)으로 두다가 커지면 quicklist" → "listpack — 7.2부터. 3.2부터 7.0까지는 크기와 상관없이 quicklist(그 노드가 7.0부터 listpack, 그 전에는 ziplist)" | redis/redis PR #11303 "Add listpack encoding for list"(2022-11 병합): "When the listpack length or size reaches the `list-max-listpack-size` limit, it will be converted to a quicklist." · 7.2 릴리스 노트 "Significant memory optimization of small list type keys (#11303)" · 7.0 릴리스 노트 "Replace ziplist with listpack in Hash, List, Zset" · 3.2 릴리스 노트 "[NEW] New encoding for the List type: Quicklists." · 7.1 로 나온 판은 없다(저장소의 태그가 7.0 다음에 7.2 다) | 고침 |
| 2-summary.md:46 | 낡음 | `ArrayList` "약 1.5배(`oldCapacity + (oldCapacity >> 1)`)" → "약 1.5배(옛 용량에 `oldCapacity >> 1`, 곧 절반을 더한다)" | openjdk/jdk21u `ArrayList.grow`: `ArraysSupport.newLength(oldCapacity, minCapacity - oldCapacity, /* minimum growth */ oldCapacity >> 1 /* preferred growth */)` — 글의 식은 옛 판의 꼴이다(배율은 같다). CPython `list_resize` 는 `new_allocated = ((size_t)newsize + (newsize >> 3) + 6) & ~(size_t)3;` 로 글과 맞다 | 고침 |
| 3-answer.md:809 · 971–972 | 이해 | 문제 4 "절반을 지우고 위치가 고르게 흩어져 있으면 `m = n/2`, `k ≈ n/2` → `n^2/4`" → `n^2/4` 는 지울 절반이 앞에 몰린 때의 값이고, 고르게 섞여 있으면 뒤에서 돌 때 약 `n^2/8` (차수는 같다) | 정답의 의사코드(뒤에서부터 `remove(i)`)를 스크립트로 옮겨 복사 횟수를 셌다: 짝·홀 번갈아 0.125 n², 무작위 절반 0.122 ~ 0.131 n²(n = 1천 · 1만 · 10만), 앞 절반 0.25 n². 앞에서부터 돌 때만 번갈아 놓인 입력이 0.25 n² 다 | 고침 |
| 3-answer.md:436 · 492 | 이해 | "배열을 세 번 훑으므로 캐시 관점에서 접근 1보다 상수가 크지는 않아도 순회 자체가 3패스다." → "뒤집기를 세 번에 나눠 한다(합쳐서 배열 전체를 두 번 훑는다). 접근 1보다 상수가 크지는 않지만 한 번의 순회로 끝나지는 않는다." 492행의 "접근 2의 3패스 중간 상태" 도 "접근 2의 뒤집기 세 번 사이의 중간 상태" 로 맞춤 | 같은 절이 바로 위에서 "각 원소가 정확히 두 번 자리를 옮긴다(전체 뒤집기 1회 + 부분 뒤집기 1회)" 라고 한다 — 뒤집기는 세 번이지만 훑는 양은 2n 이다 | 고침 |
| 3-answer.md:1215 | 이해 | "실측으로는 원소당 약 2회의 추가 복사" → "실제로는 원소당 2회 미만의 추가 복사" | 바로 위 줄이 총 복사량을 `< 2(n+m)` 으로 계산했고, 이 글에 잰 기록은 없다 | 고침 |
| 3-answer.md:1319 | 이해 | "순간적으로 1.5배(2배 확장 시)의 메모리" → "옛 배열의 3배(2배 확장 시 — 새 배열 기준으로는 1.5배)" | 옛 배열 n 칸 + 새 배열 2n 칸이 함께 살아 있다 — 무엇의 1.5배인지 적혀 있지 않았다 | 고침 |
| 2-summary.md:448 · 454–458 | 구조 | "myway 원본" · "관련 자료" 의 저장소 밖 절대 경로(홈 디렉터리 아래 원본 과제 경로)를 과제 이름과 상대 경로만 남기는 안 | 공개 저장소의 글에 개인 PC 의 경로가 실려 있다. 02-linked-list · 03-stack 에도 같은 꼴이 있다 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 정답의 `DynamicArray` 코드 인용(`ensureCapacity` 의 0 처리 · `maybeShrink` 의 `halved >= DEFAULT_CAPACITY` · `remove` 의 `moved`)과 테스트 이름 · 수치(`mustBeLinear` 100만 건 5초 · `doesNotThrashAtBoundary` 50회 · 리플렉션 실패 글)는 원본 과제의 코드와 같다. 배율별 총 복사량 `n × r/(r−1)`(1.5배 3n · 2배 2n · 3배 1.5n)과 빈 칸 비율은 다시 계산해 맞았다.
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): V8 의 fast elements / 사전 저장 전환 · Go `append` 의 재할당 · "1.5배는 옛 블록 재사용에 유리".
- 갈래별 수: 사실 2 · 질문정답 0 · 낡음 1 · 이해 4 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 02-adt-and-cost-contracts

본 것: `2-summary.md` 321줄 · `1-question.md` 19줄 · `3-answer.md` 62줄 = 402줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:192 | 이해 | `contains` "n=10,000 → 40,000에서 약 3.4~4배" → "약 3.4~4.3배 … 위 출력은 31.85 → 136.77 ms로 4.3배" | 같은 절의 실험 출력이 31.85 ms → 136.77 ms(4.29배)로, 적어 둔 범위 밖이었다. 다른 회차의 값은 다시 잴 수 없어 아래 끝(3.4)은 그대로 두었다 | 고침 |
| 3-answer.md:14 | 질문정답 | "40,000개 3회 범위 `LinkedList` 1682~2098 ms" → "40,000개 5회(집필 3회 + 점검 2회) 범위" | 정리 글이 같은 범위를 "집필 3회 + 사실 점검 재실행 2회" 로 적고, 정답 4번도 "(n=40,000, 5회)" 라고 한다 | 고침 |

- 대조만 하고 고치지 않은 것(맞음): openjdk/jdk21u 소스의 줄 번호와 인용 전부 — `LinkedList.node(int)` 577~591행 · 582행이 앞 절반의 `for` 줄 · `get` 488행 · `ArrayList.add(int, E)` 509~521행 · `batchRemove` 896행 · `BINARYSEARCH_THRESHOLD = 5000` · `SHUFFLE_THRESHOLD` 분기 · `RandomAccess`("fast (generally constant time) random access", "quadratic behavior") · `Collections.binarySearch`("O(n) link traversals and O(log n) element comparisons") · `HashMap` · `TreeMap` · `ConcurrentLinkedQueue`("is NOT a constant-time operation") · `CopyOnWriteArrayList`("making a fresh copy of the underlying array", `clear()` 는 `setArray(new Object[0])`) · `List` 의 "The lists and their subList views implement the RandomAccess interface." 실험 표의 나머지 범위(get 루프 · add(size/2) · ListIterator.add · 덱)는 출력이 범위 안에 든다.
- 글이 스스로 `[?]` 로 둔 한 곳(Sedgewick 책 본문의 성능 목표 문장)은 그대로 두었다.
- 갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 02-linked-list

본 것: `2-summary.md` 874줄 · `1-question.md` 47줄 · `3-answer.md` 1,416줄 = 2,337줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:387 · 391–392 | 이해 | `findMiddle` 추적 그림의 주석 "f 가 s 보다 1 칸 앞" · "f 가 s 보다 1 칸 앞... 이 아니라 s 가 2칸, f 가 4칸 갔다 (항상 2배)" → "s 와 f 가 같은 칸([2])에 있다" · "루프 안에서 s 는 2칸, f 는 4칸 갔다 (f 의 걸음은 항상 s 의 2배)" | 1바퀴 뒤 그림이 `^s,f` 로 둘을 같은 칸에 그려 놓았고(둘 다 2 를 돌려받았다), 둘째 주석은 쓰다 만 문장이 남은 꼴이었다 | 고침 |
| 3-answer.md:1026 | 이해 | "순회하면서 지우는 것이 … 조건부 삭제를 O(n)으로 하는 유일한 방법이다" → "새 리스트를 만들지 않고(추가 공간 O(1)) 조건부 삭제를 O(n)으로 하는 방법이다" | 같은 정답 1번의 접근 2(살릴 것만 새 리스트에 모으기)가 시간 O(n) · 공간 O(n) 으로 나와 있어 "유일" 이 스스로와 어긋난다 | 고침 |
| 3-answer.md:1169 | 이해 | "A 를 B 와 이어 줄 방법이 없다" → "A 를 C 와 이어 줄 방법이 없다" | 그림에서 지울 노드가 B 이고, 끊긴 뒤 이어야 하는 것은 A 와 C 다 | 고침 |
| 2-summary.md:835 · 841–844 | 구조 | 저장소 밖 절대 경로를 과제 이름과 상대 경로만 남기는 안(01-dynamic-array 와 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 정답의 `SinglyLinkedList` 반복자 코드(상태 네 개 · `remove` 의 순서) · 테스트 이름과 수치(`mustBeLinear` 10만 건 5초 · 실패 글 "get(i) 나 remove(i) 로 훑으면 …") · TODO 수(15 · 2 · 3)는 원본 과제의 코드 · README 와 같다. 걸음 수(n(n−1)/2 · 1.5n · 10^10)는 다시 계산해 맞았다.
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): Linux `sk_buff_head` 의 이중 연결 · TCP 재전송 큐의 레드블랙 트리 · JDK 7 이하 `HashMap` 동시 리사이즈의 고리.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 03-stack

본 것: `2-summary.md` 610줄 · `1-question.md` 53줄 · `3-answer.md` 1,939줄 = 2,602줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:220 | 이해 | "100만 겹이면 박싱된 객체가 100만 개 생긴다 — 자바 `Character` 캐시는 0~127 범위라 `(`, `[`, `{` 는 캐시에 걸려 객체가 재사용된다." → "참조가 100만 개 쌓인다 — 다만 … 캐시된 객체가 재사용되고, 박싱 객체가 겹마다 새로 생기지는 않는다." | 한 문장의 앞뒤가 어긋났다. openjdk/jdk21u `Character.valueOf`: `if (c <= 127) { // must cache  return CharacterCache.cache[(int)c]; }` — 세 괄호 문자(40 · 91 · 123)는 모두 캐시 범위다 | 고침 |
| 3-answer.md:334 | 사실 | 후위식 "연산자가 n/3 개쯤 있으니" → "n/2 개쯤" | 이항 연산자만 있는 후위식은 연산자 k 개에 피연산자 k+1 개다 — 그 절의 예 `5 1 2 + 4 * + 3 -` 도 토큰 9개에 연산자 4개다 | 고침 |
| 3-answer.md:1583 | 이해 | "두 배 확장 직후가 최악이라 용량의 최대 절반이 빈 칸이다." → "쌓기만 할 때는 … 절반 가까이가 빈 칸이다(축소가 없으므로 꺼낸 뒤에는 그보다 더 빈다 — 9·12번)." | 9번과 12번이 "`ArrayStack` 은 축소를 하지 않으므로 … 다 꺼내도 용량 262,144칸을 그대로" 라고 한다 — "최대 절반" 은 그 둘과 어긋난다 | 고침 |
| 2-summary.md:570 · 576–579 | 구조 | 저장소 밖 절대 경로를 과제 이름과 상대 경로만 남기는 안(01-dynamic-array 와 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 테스트 이름 · 단언 글 · 수치(`mustBeLinear` 20만 건 5초 · 입력 `values[i] = n - i` · `operandOrderMatters` 의 세 단언)와 README 인용("제약이 복잡도를 결정하는", "세 번째 반복이니 …", "둘이 조용히 어긋납니다", "실제로 확인했습니다") · "README 는 TODO 4개 / 네 메서드라고 적지만 실제는 다섯" 은 원본 과제와 같다. 확장 횟수 16 · 총 복사 262,140 · 2 × 10^10 · 3n 은 다시 계산해 맞았다. 스택 정렬 · shunting yard 의 추적 그림은 코드를 손으로 따라가 맞았다.
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): HotSpot `MaxJavaStackTraceDepth` 1024 · 64비트 Linux 기본 스레드 스택 1MB · JVM 명세 §2.6.2.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 01 합계

본 줄 8,087. 고침: 사실 3 · 질문정답 1 · 낡음 3 · 이해 10 · 문장 1(= 18). 구조 제안 4 · 확인하지 못함 0. 질문의 글을 고친 곳 없음.

### 묶음 01 의 출처 대조 (2026-12-23)

고친 18 곳을 출처를 새로 받거나 다시 계산해 맞대었다. 되돌린 것은 없고 셋을 바로잡았다(위 표에 반영).

- 01-data-structures-basics 2-summary.md:76 — Python list 끝의 `pop`·`insert` 를 "O(1)" 로 적으며 앞 문장에 있던 "분할상환" 이 빠져 있었다 → 되살림.
- 01-dynamic-array 2-summary.md:297 — "7.1까지" → "7.0까지"(7.1 로 나온 판이 없다).
- 01-dynamic-array 3-answer.md:492 — 436행을 고치며 없앤 "3패스" 가 남아 있었다 → 같은 말로 맞춤.

### 다음 묶음이 알아야 할 것

- 01-dynamic-array · 02-linked-list · 03-stack 은 원본 과제(코드 · 테스트 · README)를 옮긴 옛 꼴의 글이다 — 04-queue-deque 뒤로도 같은 꼴이 이어질 것이다. 풀이의 수(스래싱 예 · 복사 횟수 · 연산자 수)는 원본 과제의 테스트 주석과 작은 스크립트로 다시 세어 본다. "원본에 근거 없음 — 내 추론" 이라고 스스로 표시한 문장과 빈 채로 둔 "- 하는 일:" 칸은 학습자가 채우는 자리라 건드리지 않는다.
- 01 · 02(ADT) 가 가리키는 "원본" 글(`cs/foundations/…`)은 그 뒤 고쳐져 있을 수 있다 — "원본이 ~ 라고 쓴다 · ~ 가 난다" 는 문장은 지금의 원본과 맞대어 본다.
- 한 문장 안의 앞뒤 모순 · 추적 그림 주석의 쓰다 만 문장 · 정답 N 과 M 의 어긋남이 긴 정답 글(1,400줄 이상)에 주제마다 두셋씩 있었다. 실험 출력 아래 "범위" 줄은 출력의 값이 그 범위에 드는지 하나씩 나눠 본다.

## 묶음 02 (2026-12-23)

기준 `origin/main` a6b11ef7(앞 묶음의 커밋 위에서 시작). 이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과, `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같음), 영역 표 생성기 `--check` 통과. 이 PC 에는 Java 컴파일러가 없어 원본 과제의 코드는 돌리지 못했다 — 코드를 읽어 작은 Python 스크립트로 옮겨 수를 다시 셌다(아래 "다시 셈"이라고 적은 곳).

### 04-queue-deque

본 것: `2-summary.md` 1,045줄 · `1-question.md` 55줄 · `3-answer.md` 1,302줄 = 2,402줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:905 | 사실 | 문제 2 설명 "테스트에 20만 개 x k=1000 케이스와 시간 제한이 있다" → "100만 개 x k=5만" | 원본 과제의 테스트 `mustBeLinear` 가 `n = 1_000_000`, `k = 50_000`(표시 이름 "100만 x k=5만 을 5초 안에")이고, 같은 정리 글의 과제 절과 정답 2번도 100만 x 5만 · 4.75 x 10^10 으로 적는다. 20만 x 1000 은 원본 과제의 문제 설명 주석에 남은 옛 값이다 | 고침 |
| 2-summary.md:62 · 81, 3-answer.md:1276 | 질문정답 | 전체 흐름 그림 "(wastesSpace: 2048)" · "같은 시나리오에서 용량이 2048까지 는다" · 정답 14번 "같은 시나리오에서 2048" → 1024(README 의 표기는 2048 이라고 밝힘) | 정답 8번과 11번이 코드를 따라가 1024 라고 풀어 둔 것과 어긋났다. 원본 과제의 `ArrayQueue.ensureCapacity`(모자라면 2배)와 `enqueue` 의 `ensureCapacity(head + size + 1)` 를 옮겨 넣고 빼기를 1,000번 돌리면 용량 1024 · head 1000 이다(다시 셈) | 고침 |
| 2-summary.md:964, 3-answer.md:1296 | 이해 | "`addLast`·`pollFirst`로 `head`를 옮겨 둔" → "`addLast`·`removeFirst`로" | 이 글의 `Deque` 계약에는 `pollFirst` 가 없다 — 정리 글의 계약 절이 `removeFirst` · `removeLast` · `peekFirst` · `peekLast` 만 든다 | 고침 |
| 3-answer.md:158 | 사실 | "`Character` 는 -128~127 밖에서 같은 값이라도 다른 객체" → "0~127 밖에서" | openjdk/jdk21u `Character.valueOf`: `if (c <= 127) { // must cache  return CharacterCache.cache[(int)c]; }` — `char` 는 음수가 없고 캐시는 0~127 이다(-128~127 은 `Integer` 의 범위) | 고침 |
| 3-answer.md:409 | 이해 | "k 가 n 에 가까워지면 접근 1은 최악(`k = n/2` 에서 `n^2/4`)에 가까워지는데" → "k 가 n/2 에 가까워지면" | 같은 문장의 괄호가 최악을 `k = n/2` 로 적는다 — 비교 횟수 `(n − k + 1) × k` 는 k = n 에서 n 이다 | 고침 |
| 3-answer.md:573 | 이해 | "한 번 버려진 문자는 다시 들어오지 않는다" → "다시 들어와도 답이 되지 못한다" | 같은 풀이의 코드가 문자마다 `buffer.enqueue(c)` 를 하고, 추적 그림(i=3)과 한계 줄("큐에 같은 문자가 여러 번 들어갈 수 있어")도 다시 들어간다고 적는다 | 고침 |
| 3-answer.md:598 | 이해 | "최악 입력은 중복이 없는 긴 문자열이다" → "맨 앞 문자가 끝까지 유일하게 남는 문자열이다(예: `abbbb…`)" | 이 문제의 입력은 소문자 26자라 중복 없는 문자열은 26자를 넘지 못한다. `abbbb…` 는 맨 앞의 `a` 가 끝까지 남아 큐가 한 번도 줄지 않는다(코드를 손으로 따라감) | 고침 |
| 3-answer.md:919 | 낡음 | "실무 구현(자바 표준 `java.util.ArrayDeque`)이 그렇게 한다(…내 추론)" → "JDK 8 의 `java.util.ArrayDeque` 가 그렇게 했고, JDK 21 의 것은 용량을 2의 거듭제곱으로 묶지 않고 `if (++i >= modulus) i = 0` 꼴의 비교 한 번으로 되감는다" | openjdk/jdk8u `ArrayDeque.java`: "always a power of two", `elements[head = (head - 1) & (elements.length - 1)] = e;` · openjdk/jdk21u `ArrayDeque.java`: `static final int inc(int i, int modulus) { if (++i >= modulus) i = 0; return i; }` — `& (length - 1)` 꼴이 없다 | 고침 |
| 3-answer.md:983 | 이해 | "impl 의 네 구현이 전부 `elements`, `head`, `size` 세 필드만 쓰고" → "배열판 세 구현이" | `LinkedDeque` 의 필드는 `first` · `last` · `size` 다(정리 글의 필드 절) | 고침 |
| 1-question.md:8번 | 구조 | 질문 8이 "용량 2048 과 4 로 나뉘는 이유"라고 README 의 수를 그대로 쓴다 → "README 가 2048 이라고 적은" 을 넣는 안 | 정답 8번이 "README 는 2048 · 코드로는 1024" 라고 풀어 주어 정리 글과 정답만으로 답할 수 있다 — 질문의 글은 고치지 않았다 | 제안 |
| 2-summary.md:998 · 1004–1007 | 구조 | 저장소 밖 절대 경로를 과제 이름과 상대 경로만 남기는 안(앞 묶음과 같은 꼴 — 이 묶음의 다섯 주제에 모두 있다) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): TODO 25 · 테스트 114 · `RecentCounter` 의 경계(`ping(0)` 뒤 `ping(3000)` = 2 · `ping(1)` 뒤 `ping(3001)` · `ping(3002)`) · 10만 번 뒤 3,001개 · `rotate(c, 3_000_000)` · 테스트 이름들 · 950,001 × 50,000 = 4.75 × 10^10 · 복사 4 + 8 + … + 512 = 1,020 · 정답의 추적 그림(단조 덱 · `firstUniqueStream` · 회전)은 코드를 손으로 따라가 맞았다. JDK 21 `ArrayDeque` Javadoc "likely to be faster than Stack when used as a stack, and faster than LinkedList when used as a queue".
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): NIC 디스크립터 링 · printk 링 버퍼 · `io_uring` 의 큐 · Chase–Lev 덱 · 노드당 메모리 "4~5배".
- 갈래별 수: 사실 2 · 질문정답 1 · 낡음 1 · 이해 5 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### 05-hashmap

본 것: `2-summary.md` 866줄 · `1-question.md` 58줄 · `3-answer.md` 1,673줄 = 2,597줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:776 | 사실 | "Ruby도 2011년 HashDoS 공개 뒤 도입" → "Ruby 1.8 계열도 2011년 HashDoS 공개 뒤 도입. 1.9 계열은 해시 구현이 달라 그 공격의 대상이 아니었다" | ruby-lang.org 2011-12-28 공지(CVE-2011-4815): "Affected versions Ruby 1.8.7-p352 and all prior versions. All Ruby 1.9 series are not affected by this kind of attack. They do not share hash implementations with Ruby 1.8 series." · "Our solution is to scramble the string hash function by some PRNG-generated random bits." <https://www.ruby-lang.org/en/news/2011/12/28/denial-of-service-attack-was-found-for-rubys-hash-algorithm-cve-2011-4815/> | 고침 |
| 3-answer.md:497 · 502 | 사실 | `"loveleetcode"` 의 세기 결과 "o=3" · "i=1 'o' -> 3" → "o=2" | `l o v e l e e t c o d e` 에서 `o` 는 1번 · 9번 칸 둘뿐이다(다시 셈 — l 2 · e 4 는 맞다). 답(인덱스 2)은 그대로다 | 고침 |
| 3-answer.md:1192–1198 · 1225 | 이해 | 넣고 지우기 추적 표가 키 0 을 1번 칸에 그리고 "put(1) -> 홈 1 tomb, 기억 -> 2번 EMPTY 에서 확정" 이라 적음 → 키 k 를 k번 칸에(키 0 은 0번), "홈 1 이 EMPTY -> 그 칸에 넣는다" 로. 아래 그림의 "옛:" 줄도 같은 배치로 | `bucketOf(0, 8) = 0` 이다. 그리고 글이 바로 위에 실은 `put` 코드는 기억해 둔 무덤이 있으면 **그 자리에** 넣고 `used` 를 올리지 않는다 — 표의 주석대로라면 `used` 가 1 → 2 로 늘 수 없다. 원본 과제의 `put` · `remove` · `resize` 를 옮겨 돌리면 `[0]` → `[T]` → `[T][1]` → … → `[T][T][T][T]` → 리사이즈 뒤 `[.][.][.][.][4]`, `size` · `used` 열은 글과 같다(다시 셈) | 고침 |
| 3-answer.md:1001 | 이해 | "아주 큰 맵이면 그 순간 메모리가 1.5배로 튄다" → "버킷 배열이 옛 것의 3배(옛 배열 + 2배짜리 새 배열)만큼 잡힌다 — 노드는 재사용하므로 늘지 않는다" | 무엇의 1.5배인지 적혀 있지 않았다. 같은 절이 "노드 객체는 그대로 재사용하고 next 만 다시 잇는다" 고 한다(앞 묶음 01-dynamic-array 의 같은 꼴) | 고침 |
| 2-summary.md:815 · 821–824 | 구조 | 저장소 밖 절대 경로(04 와 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): openjdk/jdk21u `HashMap` — `TREEIFY_THRESHOLD = 8` · `MIN_TREEIFY_CAPACITY = 64` · `if (binCount >= TREEIFY_THRESHOLD - 1) // -1 for 1st` · `(n = tab.length) < MIN_TREEIFY_CAPACITY` 면 `resize()` · `(h = key.hashCode()) ^ (h >>> 16)`. Rust 릴리스 노트 1.36.0(2019-07-04): "`HashMap`'s implementation has been replaced with `hashbrown::HashMap` implementation." Python 문서: "Changed in version 3.3: Hash randomization is enabled by default." CPython 3.13 `Objects/dictobject.c`: `#define USABLE_FRACTION(n) (((n) << 1)/3)` · `perturb >>= PERTURB_SHIFT;` · `DKIX_DUMMY`. 원본 과제의 `LinearProbingHashMap`(리사이즈 식 `size > oldKeys.length * LOAD_FACTOR / 2` · `used + 1 > keys.length * LOAD_FACTOR`) · 줄 번호 인용(`ChainingHashMap.java:104` · `LinkedHashMap.java:80`) · 테스트 이름 · 20개 · 2,000 라운드 · `i * 4001` · 연속 키 1,000개 뒤 용량 2048(다시 셈) · 리사이즈 그림(1 · 9 · 17 · 25 의 갈라짐과 사슬 순서) · `-2147483648 % 7 = -2` · 선형 탐사 비용 `(1 + 1/(1−α))/2` 의 세 값(1.5 · 5.5 · 50).
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): PostgreSQL `buf_table.c` · InnoDB `page_hash` · `nf_conntrack` · JEP 180 의 번호.
- 갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 06-binary-search-tree

본 것: `2-summary.md` 604줄 · `1-question.md` 52줄 · `3-answer.md` 1,390줄 = 2,046줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:188 | 이해 | `keysInRange(35, 65)` 그림의 주석 "20 < 35 -> 20 의 왼쪽 서브트리 전체를 버린다" → "30 <= 35 -> 30 의 왼쪽(20)은 보지도 않는다" | 같은 그림 위의 규칙이 "`node.key > from` 이면 왼쪽 재귀" 이고, 정답 2번의 추적이 "[30 에서] … 20 은 방문조차 하지 않는다" 다. 원본 과제의 `collectRange` 도 `if (cmpFrom > 0) collectRange(node.left, …)` — 가지를 자르는 자리는 20 이 아니라 30 이다 | 고침 |
| 3-answer.md:94 | 사실 | "binarySearch(7) -> 없다 -> 반환 -(1) - 1 = -3 (들어갈 자리 ins = 2)" → "-(2) - 1 = -3" | 바로 아래 줄이 "못 찾으면 -(삽입점) - 1" 이라 하고 삽입점이 2 다 — -(1) - 1 은 -2 다 | 고침 |
| 3-answer.md:984 | 사실 | 테스트 메시지 인용 "노드 40 이 조상 20 보다 작아야 하는데 아니다" → "노드 40 가 조상 20 보다 …" | 원본 과제의 `assertBstProperty`: `"노드 " + node.key + " 가 조상 " + upper + " 보다 작아야 하는데 아니다"` — 따옴표로 옮긴 글이라 글자를 맞췄다 | 고침 |
| 3-answer.md:1385 | 질문정답 | "테스트는 결과뿐 아니라 방문 노드 수를 센다" → "방문 노드 수도 세도록 짠다" | 정리 글의 장애 2 는 권고("테스트는 결과만 보지 말고 방문 노드 수를 센다")인데, 정답은 지금 있는 테스트가 그렇게 한다는 말로 읽혔다. 정답 2번이 "여기에는 성능을 잡아주는 테스트가 없으므로" 라고 한다 | 고침 |
| 3-answer.md:61 | 이해 | "초당 10^9 회를 가정해도 10초가 넘는다" → "10초가 걸린다" | 바로 앞이 10^10 회다 — 10^10 / 10^9 는 10 이다 | 고침 |
| 2-summary.md:563 · 569–572 | 구조 | 저장소 밖 절대 경로(04 와 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 원본 과제의 `BinarySearchTree`(`findNode` · `put` · `remove` · `floorKey` · `ceilingKey` · `collectRange`) 인용 · 테스트 이름과 수(31개 · `(i * 7919) % n` · `(i * 617) % 1000` 에서 높이 50 미만 · `(i * 37) % n` · 경계값 -100 · 100) · `remove(30)` · `remove(50)` 의 추적 · 500,500 · 50배 · 2만 배 · log2(100000) ≈ 16.6. 레드블랙 트리 높이 `2·log2(n+1)` 이하(CLRS 13장의 보조정리 — 책은 열지 않았다).
- 갈래별 수: 사실 2 · 질문정답 1 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 07-heap

본 것: `2-summary.md` 735줄 · `1-question.md` 34줄 · `3-answer.md` 1,482줄 = 2,251줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:850–886 | 이해 | `poll` 의 구멍 메우기 그림을 배열 `[1, 2, 9, 5, 3]` → `[1, 2, 9, 3, 5]` 로 바꾸고 그에 맞춰 (A) · (B) 의 배열과 트리를 고침 | 틀린 방법 (B)가 "자식 중 앞선 것을 끌어올린다" 인데, 옛 그림은 둘째 걸음에서 앞선 자식 3 이 아니라 5 를 끌어올려 구멍을 3번 칸에 남겼다. 규칙대로 3 을 올리면 구멍이 마지막 칸(4번)에 떨어져 "구멍이 가운데에 남는다" 는 설명이 성립하지 않는다. 새 배열은 앞선 자식만 올려도 구멍이 3번 칸에 남고 4번 칸이 차 있다(손으로 따라감). 올바른 방법 (A)의 끝 상태는 `[2, 3, 9, 5]` 로 같다 | 고침 |
| 3-answer.md:830 | 사실 | "`<=` 를 쓰는 것은 같을 때 교환하지 않기 위해서다. 같은 값끼리 계속 맞바꾸면 무한 루프가 된다." → "`<` 로 써도 한 번에 한 층씩 내려가다 잎에서 멈추므로 답은 맞지만, 같은 값끼리 필요 없는 교환을 하게 된다." | 글에 실린 `siftDown` 은 교환할 때마다 `index = best` 로 한 층 내려가고 `left >= size` 에서 끝난다. 그 루프를 옮겨 값이 모두 같은 15칸 배열에 돌리면 `<` 는 교환 3번 뒤 멈추고 `<=` 는 0번이다(다시 셈) | 고침 |
| 3-answer.md:563 · 619 | 사실 | "n = 200,000 (`BinaryHeapTest.mustBeLogarithmic` 의 값) SortedListHeap : 약 2 x 10^10 회 밀기" → "최악 약 2 x 10^10 회(그 테스트의 흩어진 입력으로는 약 1 x 10^10 회)", 질문별 답도 "최악 약" | 2 x 10^10 은 n(n − 1)/2, 곧 오름차순 입력의 값이다. 그 테스트의 입력은 `(i * 7919) % n` 이고, 원본 과제의 `SortedListHeap.insert`(자기보다 작은 것을 모두 민다)로 세면 10,001,206,399 회(약 n²/4)다(다시 셈) | 고침 |
| 3-answer.md:369 | 이해 | 배열 그림의 "빈 칸 (capacity 8)" → "빈 칸" | 그 그림은 인덱스 0~8, 아홉 칸을 그려 놓았다 | 고침 |
| 2-summary.md:74–78 | 구조 | 전체 흐름 [3] 의 그림이 새 원소 0 을 부모(2)와 한 번만 바꾼 상태(`[1]` 아래 `[0]`)에서 끝난다 → 뿌리까지 올라간 끝 상태를 하나 더 그리는 안 | 아래 "삽입 (siftUp)" 절의 추적은 뿌리까지 간다. 그림 한 칸을 더하는 일이라 손대지 않았다 | 제안 |
| 2-summary.md:706 · 712–715 | 구조 | 저장소 밖 절대 경로(04 와 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): golang/go 1.23 `runtime/time.go`: `const timerHeapN = 4`, "The heap is timerHeapN-ary." · openjdk/jdk21u `ScheduledThreadPoolExecutor`: "A DelayedWorkQueue is based on a heap-based data structure" · Linux v6.6 `kernel/sched/fair.c` 의 `pick_eevdf` 와 `rb_add_augmented_cached(&se->run_node, &cfs_rq->tasks_timeline, …)` · v6.6 `sched-design-CFS.rst` "CFS maintains a time-ordered rbtree" · v6.6 `kernel/time/timer.c` "The timer wheel has LVL_DEPTH array levels." 원본 과제의 TODO 01~12 · "48개 중 47개" · "48개 중 13개" · 테스트 이름과 인용 · 499,500 · 449,550 · 49,995,000 · 높이 표(10 → 3 · 1,000 → 9 · 100만 → 19 · 20만 → 17) · `KthLargest` · `MedianFinder` 의 추적 · 49,999.5 · 정리 글과 정답의 siftUp · siftDown 추적(손으로 따라감).
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): LSM 컴팩션의 k-way 병합 · 참조 필드 16바이트(글이 스스로 어림이라고 밝힘).
- 갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### 08-graph

본 것: `2-summary.md` 669줄 · `1-question.md` 37줄 · `3-answer.md` 1,754줄 = 2,460줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:700–715 | 사실 | 음수 간선 예 `0→1 (1) · 0→2 (5) · 1→2 (−10)` 과 "1 을 먼저 확정하고 2 도 확정한다 … 2 를 -9 로 고칠 기회가 없다 -> 답이 틀린다" → `0→1 (5) · 0→2 (2) · 1→2 (−10)` 로 바꾸고 "2 를 먼저 꺼내 확정 … -5 로 고칠 기회가 없다(2 로 남는다)". 그 아래에 "위 그림은 꺼낸 정점을 확정으로 못 박는 교과서 구현의 이야기 — 이 글의 impl 은 2 를 다시 넣어 고치지만 같은 정점을 두 번 처리한다" 한 줄을 더함 | 옛 그래프에서는 거리 1 인 정점 1 이 2 보다 먼저 나와 2 를 -9 로 고친 뒤에 2 가 나온다 — 답이 틀리지 않는다. 확정 표시를 두는 구현과 글의 impl(낡은 항목만 거름)을 둘 다 옮겨 돌렸다: 옛 그래프는 둘 다 `[0, 1, -9]`, 새 그래프는 확정 표시 구현이 `[0, 5, 2]`(틀림), impl 꼴이 `[0, 5, -5]`(2 를 두 번 처리)다(다시 셈) | 고침 |
| 3-answer.md:1581 | 이해 | "매번 새 `ArrayList` 가 생겨 총 2E개의 임시 객체가 만들어진다" → "임시 리스트 V개(담긴 항목은 합쳐 2E개)가 만들어진다" | `neighbors` 는 한 번 부를 때 리스트 하나를 만든다 — V번이면 리스트는 V개다 | 고침 |
| 2-summary.md:637 · 643–646 | 구조 | 저장소 밖 절대 경로(04 와 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): RFC 2328 — 16절 "Calculation of the routing table" · 16.1 "Calculating the shortest-path tree for an area" · "Using the Dijkstra algorithm, a tree is formed from …" <https://www.rfc-editor.org/rfc/rfc2328.txt>. 원본 과제의 `GraphProblems` 네 함수 인용 · 줄 번호 인용(`AdjacencyListGraph.java:76`) · 테스트 이름과 수(62개 · 6정점 그래프의 간선과 기대값 `[0, 1, 1, 2, 3, 2]` · 10만 한 줄 · 20만 정점과 "20만^2 = 400억 칸" · 정점 500 · 1,000 · `2L * (n - 1)`) · BFS · DFS · 위상 정렬 추적 · 40GB · 2,000배 · 2만 배.
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): JVM 기본 스레드 스택 "대략 512KB ~ 1MB" · 손익분기 "V²의 1/8 ~ 1/10"(글이 스스로 어림이라고 밝힘).
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 02 합계

본 줄 11,756. 고침: 사실 9 · 질문정답 2 · 낡음 1 · 이해 12 · 문장 0(= 24). 구조 제안 7 · 확인하지 못함 0. 질문의 글을 고친 곳 없음. 문장은 읽으며 다듬을 곳을 찾았으나 뜻을 바꾸지 않고 손댈 만큼 어색한 곳이 없어 그대로 두었다.

### 다음 묶음이 알아야 할 것

- 이 영역의 과제 이식 글은 **추적 그림이 글에 실린 코드와 어긋나는 곳**이 주제마다 하나씩 나왔다(넣고 지우기 표 · 구멍 메우기 · 범위 조회의 가지치기 자리 · 음수 간선 예). 그림마다 실린 코드를 손이나 작은 스크립트로 한 번 따라가 본다 — 특히 "이러면 틀린다" 를 보이는 예가 정말 틀리는지.
- 원본 과제의 README · 문제 설명 주석이 코드 · 테스트보다 낡은 수를 들고 있는 곳이 있다(2048 대 1024 · 20만 x 1000 대 100만 x 5만). 글이 README 의 수를 옮겼으면 테스트 코드와 맞대어 본다.
- "끝나지 않는다" · "다시 들어오지 않는다" · "유일한" 같은 단정은 실린 코드로 반례를 한 번 찾는다. 수는 최악의 값인지 그 테스트 입력의 값인지 가려 적는다.

## 묶음 03 (2026-12-23)

기준 `origin/main` a6b11ef7(앞 두 묶음의 커밋 위에서 시작). 이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과, `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같음), 영역 표 생성기 `--check` 통과. Java 컴파일러가 없어 원본 과제의 코드는 돌리지 못했다 — 코드를 읽어 작은 Python 스크립트로 옮겨 수를 다시 셌고(아래 "다시 셈"), 난수가 걸린 한 곳은 이 PC 의 JDK 8 에 딸린 `jjs` 로 진짜 `java.util.Random` 을 불러 확인했다. 09-trie 에는 앞선 작업이 커밋하지 않고 남긴 변경이 있었다 — 그대로 믿지 않고 수마다 다시 세어, 맞는 것은 이어 쓰고 문장 셋을 고쳐 썼다.

### 09-trie

본 것: `2-summary.md` 748줄 · `1-question.md` 36줄 · `3-answer.md` 1,881줄 = 2,665줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:1595–1605 · 1620 · 1732–1734 | 사실 | "이 테스트에서 노드 수는 1,923 개 · 슬롯 1,923 x 26 = 49,998 · 쓰는 참조 1,922(노드 하나당 자식 참조 하나, 마지막 노드만 제외)" → "테스트 입력을 그대로 넣어 세면 노드 1,919 개(뿌리 제외) · 슬롯 49,894 · 그 노드들 안의 자식 참조 1,893(= 1,919 − 뿌리의 자식 26). README 는 1,922칸이라고 적는다 — 지금 테스트 입력으로 센 값과 조금 다르다" | 원본 과제의 테스트 `comparedWithMapTrie` 는 `new Random(42L)` 로 20글자 단어를 100개(`TreeSet`) 뽑아 넣고 `countNodes(at.root)`(뿌리의 자식부터 센다)에 26 을 곱한다. 같은 절차를 `jjs` 로 진짜 `java.util.Random(42)` 을 써서 돌리면 노드 1,919 · 뿌리의 자식 26 이다(Python 으로 옮긴 난수기로도 같은 값). "노드 하나당 참조 하나, 마지막만 제외" 는 단어 하나짜리 외길에서만 맞는 셈법이다 — 단어가 100개면 끝 노드가 100개다. 낭비율 96.2% 는 그대로다 | 고침 |
| 3-answer.md:1386–1387 | 사실 | "같은 사전에 `"......"`(점 6개)를 물으면 트라이 전체(약 10만 노드 이상)를 훑는다" → "`"......."`(점 7개)를 물으면 그 길이의 단어가 없어 트라이 전체(약 10만 4천 노드)를 다 훑고서야 false. 점 6개는 첫 가지 `aaaaaa` 에서 바로 참이 나와 일곱 걸음" | 그 테스트의 사전은 6글자 단어 10만 개(`encode(0)` = `aaaaaa`)다. 글에 실린 `search` 를 옮겨 방문 수를 세면 점 6개는 7(첫 가지에서 `return true`), 점 7개는 104,004(노드 104,003 + 뿌리)다(다시 셈) | 고침 |
| 3-answer.md:1403–1411 · 1463 | 사실 | "`"....a"` 는 … 26배씩 퍼진다 … 26^4 = 456,976 배의 차이가 '거르는 시점' 하나에서 난다", 질문별 답 "거르는 시점 하나로 26^4 ≈ 46만 배" → 가지를 못 버린다는 설명은 두고, 배수를 센 값으로: 무작위 5글자 단어 1,000개에서 `"a...."` 120~170 노드 / `"....a"` 약 2,600 노드(15~20배), 10만 개에서 약 8천 / 약 11만(약 14배), 깊이 5 까지 꽉 찬 트라이에서는 두 배쯤 | `"a...."` 는 a 아래 가지를, `"....a"` 는 깊이 4 까지의 모든 노드를 지난다 — 두 방문 수의 비는 26^4 이 될 수 없다(꽉 찬 트라이에서 475,255 대 932,230). 무작위 단어 집합 다섯 벌씩으로 세었다: 1,000개 15.5~20.8배, 10만 개 13.7~14.1배(다시 셈). 뽑기에 따라 달라 범위로 적었다 | 고침 |
| 2-summary.md:637–638 | 사실 | 문제 2 설명 "접두사에 20만 개가 걸려 있는데 … 매번 20만 개를 다 모은다" → 10만 | 원본 과제의 테스트 `stopsEarly` 가 10만 개(`100_000`)를 넣고 표시 이름도 "10만 개가 걸린 접두사에서 10개만 뽑는다" 다. README 와 같은 설명의 뒷줄도 10만이다. 20만은 문제 설명 주석에 남은 옛 값이다(04-queue-deque 와 같은 꼴) | 고침 |
| 2-summary.md:642–644 | 사실 | "개수를 확인할 자리가 셋이다 … 셋 중 하나만 있어도 답은 맞다. 나머지는 헛걸음을 줄일 뿐이다" → "셋 중 어느 하나를 빼도 답은 맞다(하나만 남긴다면 진입부 검사여야 한다 — 뒤의 둘은 혼자서는 k 개를 넘겨 담을 수 있다). 개수를 묶는 것은 진입부 검사이고 나머지는 헛걸음을 줄일 뿐이다" | 원본 과제의 주석도 근거를 "변종으로 하나씩 **빼봤는데** 130개가 다 통과했다" 로 든다 — 하나씩 뺀 실험이지 하나만 남긴 실험이 아니다. `collectUpTo` 를 옮겨 세 검사를 켜고 끄는 여덟 조합을 무작위 사전 2,000개로 돌리면 "단어를 담은 직후" 만 · "자식에서 돌아온 직후" 만 남긴 것은 k 개를 넘겨 틀리고(각각 920 · 471 건), 진입부만 남긴 것과 둘 이상 남긴 것은 모두 맞다(다시 셈) | 고침 |
| 2-summary.md:583 | 낡음 | "Lucene은 용어 사전의 색인에 FST(…)를 쓴다" → "10.2까지 FST 로 두었고, 10.3부터는 용어의 접두사에서 그 용어들이 담긴 디스크 블록으로 가는 트라이로 둔다" | Lucene 9.12 와 10.0 · 10.1 · 10.2 의 `Lucene90BlockTreeTermsWriter` 문서: "TermsIndex (.tip) --> Header, FSTIndex^NumFields Footer … FSTIndex --> FST<byte[]>". Lucene 10.3 `Lucene103BlockTreeTermsWriter` 문서: "TermsIndex (.tip) --> Header, TrieIndex^NumFields Footer … The .tip file contains a separate trie for each field. The trie maps a term prefix to the on-disk block that holds all terms starting with that prefix." <https://lucene.apache.org/core/10_3_0/core/org/apache/lucene/codecs/lucene103/blocktree/Lucene103BlockTreeTermsWriter.html> | 고침 |
| 3-answer.md:1360–1361 · 1454–1455 | 이해 | (B) 최악 "즉 '길이 5짜리 단어가 하나라도 있나'를 묻는 것과 같고, 트라이 전체를 훑는다" → "… 묻는 것과 같다. 맞는 단어를 만나면 거기서 끝나므로, 최악은 그 길이의 단어가 없어 끝까지 훑을 때다". 질문별 답도 "최악에는 … 맞는 단어를 만나면 거기서 끝나고 없으면 깊이 L 까지를 다 훑는다" | 바로 위에 실린 `search` 가 점 가지에서 `if (search(child, …)) return true;` 로 첫 참에서 돌아온다 | 고침 |
| 3-answer.md:1617–1618 | 이해 | "느슨한 하한을 쓴 것은 정확히 26배가 아닐 수 있어서다. … 이므로 이론상 정확히 26배다" → "단언은 느슨한 하한을 쓴다. 이 테스트의 세는 법으로는 … 정확히 26배가 나온다" | 한 항목의 두 문장이 서로 어긋났다. 테스트의 `arraySlots = nodes * 26`, `countEntries` 는 뿌리의 자식부터 모든 맵 엔트리를 세어 `nodes` 와 같다 | 고침 |
| 3-answer.md:458 | 이해 | "시간도 O(n^2) = 10^10 걸음이라 끝나지 않는다" → "10^10 걸음 규모다" | 10^10 걸음은 오래 걸릴 뿐 끝난다 — 못 만드는 까닭은 바로 앞의 메모리(50억 노드)다 | 고침 |
| 3-answer.md:651 · 687 | 이해 | 풀이 "단어 하나에 10배 이상 든다" 와 질문별 답 "단어당 10배 가까이" → 둘 다 "10배 안팎" | 같은 정답 안에서 한쪽은 10배를 넘는다 하고 한쪽은 못 미친다고 했다. 글의 어림(해시맵 60~100바이트 · 트라이 500~1,000바이트)으로는 5~17배다 | 고침 |
| 1-question.md:20 · 21 | 구조 | 질문 11 의 "5만 칸 계산" 과 질문 12 의 연결 이야기는 답이 정답 글에만 있고 정리 글에는 없다(정리 글은 "정답 11번의 5만 칸 계산" 이라고 가리키기만 한다) → 정리 글의 `ArrayTrie` 절에 계산 한 줄(노드 수 x 26)을 더하는 안 | 정리 글만 읽고는 풀 수 없다. 절에 내용을 더하는 일이라 손대지 않았다. 이 영역의 과제 이식 글에 두루 있는 꼴이다 | 제안 |
| 2-summary.md:719 · 725–728 | 구조 | 저장소 밖 절대 경로를 과제 이름과 상대 경로만 남기는 안(앞 묶음과 같은 꼴 — 이 묶음의 다섯 주제에 모두 있다) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 원본 과제의 `TrieProblems` · `WordDictionary` · `MapTrie` 인용, 테스트 이름과 수(`manyWords` 10만 15초 · `prefixesShareNodes` 5개 대 11개 · `ordinalOrder` · `aboveRange` · `deepThenShallow` · `deepBranch` · "130개 중 128개" · "130개 중 13개"), `Trie.java` 주석의 비용표, 서로 다른 부분 문자열 수 표(`abab` 7 · `banana` 15 · `mississippi` 53 · `x` 500개 → 500 — 다시 셈), 100,000 x 100,001 / 2 = 50억, 새 문자열 방식의 복사량 2 x 10^7.
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): 노드 · 엔트리의 바이트 어림(글이 스스로 추론이라고 밝힘).
- 갈래별 수: 사실 5 · 질문정답 0 · 낡음 1 · 이해 4 · 문장 0 · 구조 제안 2 · 확인하지 못함 0.

### 10-lru-cache

본 것: `2-summary.md` 788줄 · `1-question.md` 36줄 · `3-answer.md` 2,056줄 = 2,880줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:1448 | 사실 | `try/finally` 를 빠뜨린 예의 `public put(K key, V value) {` → `public void put(K key, V value) {` | 반환형이 빠져 자바 코드가 아니었다 — 보이려는 것은 `finally` 가 없다는 것 하나다 | 고침 |
| 2-summary.md:721 | 질문정답 | "용량 3에 키 4개를 돌아가며 찍으면 0%, 용량 4면 100%" → "용량 4면 처음 네 번만 놓치고 그 뒤는 전부 맞는다(400번이면 99%)" | 정답 10번이 같은 경우를 "첫 4번만 미스이고 나머지 396번이 전부 적중 → 99%" 로 적는다. 처음 넣을 때의 미스가 있어 100% 는 되지 않는다 | 고침 |
| 2-summary.md:723, 3-answer.md:2039 | 이해 | "워킹 셋이 … 조금이라도 넘치면 매번 '다음에 쓸 것'을 골라 버리는 패턴에 빠진다" · "조금이라도 넘치면 적중률이 절벽으로 떨어진다" → 둘 다 "키를 돌아가며 쓰는 패턴에서는(이면)" 을 붙임 | 0% 는 키를 차례로 도는 입력에서 나오는 값이다(정답 10번의 추적). 같은 정답의 `largeTrace`(키 5,000 · 용량 1,000 · 무작위)는 넘쳐도 0.1~0.4 를 낸다 — 넘치면 늘 그렇다는 단정은 그 예와 어긋난다 | 고침 |
| 3-answer.md:348 | 이해 | "동점일 때 어느 쪽이 버려질지는 비결정적이다" → "`HashSet` 의 순회 순서에 달려 있다" | 실린 코드는 `next > farthest` 로 먼저 만난 쪽을 고른다 — 실행마다 달라지는 것이 아니라 순회 순서가 정한다 | 고침 |
| 3-answer.md:1377 | 이해 | 고리의 예 "(A.next = B, B.next = A)" → "(X.next = Y, Y.next = X)" | 그 그림에서 A · B 는 스레드이고 노드는 X · Y 다 | 고침 |
| 3-answer.md:1409 | 문장 | "힙이 out 될 때까지 리스트에 add" → "힙이 바닥날 때까지 결과 리스트에 add 한다" | 뜻을 바꾸지 않는 다듬기 | 고침 |
| 2-summary.md:756 · 762–765 | 구조 | 저장소 밖 절대 경로(09 와 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): Redis 문서 "Key eviction" — "The Redis LRU algorithm uses an approximation of the least recently used keys … It samples a small number of keys at random", "maxmemory-samples 5", "The reason Redis does not use a true LRU implementation is because it costs more memory." <https://redis.io/docs/latest/develop/reference/eviction/> · redis 8.0 `redis.conf` 의 `# maxmemory-samples 5`. 원본 과제의 `LRUCache` · `LinkedHashMapLRU` · `LRUCacheProblems` 인용, 테스트 이름과 수(`largeTrace` 100만 · 키 5,000 · 용량 1,000 · 0.1~0.4, `capacityLargeEnough` 6/9, `large` 100만 · 2,000, 8스레드 x 2만 x 5회, "108개 중 101개"), `Cache.java` 주석 인용. 추적은 코드를 따라가 다시 셈: `hitRatio(2, {1,2,1,3,1,2})` 2/6 · Belady `{1,2,3,1,2,3}` 2/6 · 0,1,2,3 순환 400번에서 LRU 0 · Belady 미스 136 · 적중 264(0.66) · `deduplicateStream` 의 두 결과(`[1,2,3,4,2]` · `[1,2,3,4,1,2]`) · 맵과 줄 한쪽만 지운 두 경우 · `linkLast` 인터리빙의 끝 상태.
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): InnoDB 버퍼 풀의 중간 지점 넣기 · Linux 6.1 의 MGLRU · Guava 의 세그먼트별 LRU · Caffeine 의 W-TinyLFU 와 접근 기록 버퍼 · OSTEP 22장.
- 갈래별 수: 사실 1 · 질문정답 1 · 낡음 0 · 이해 3 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 11-bloom-filter

본 것: `2-summary.md` 772줄 · `1-question.md` 30줄 · `3-answer.md` 1,940줄 = 2,742줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:65 | 사실 | 전체 흐름 [2] "h1 = 윗 32비트, h2 = 아랫 32비트" → "h1 = 아랫 32비트, h2 = 윗 32비트" | 원본 과제의 `indexes`: `int h1 = (int) h; int h2 = (int) (h >>> 32);` — 같은 정리 글의 "k 개 자리 고르기" 그림도 상위 32 아래에 `h2`, 하위 32 아래에 `h1` 을 그려 놓았다 | 고침 |
| 3-answer.md:586–591 · 629 | 사실 | k 를 바꿔 본 오탐률 표의 k = 10 "(1-0.3499)^10 ≈ 0.0113 (1.1%)" → "(1-0.3523)^10 ≈ 0.0130 (1.3%)", k = 20 "(1-0.1225)^20 ≈ 0.0693 (6.9%)" → "(1-0.1241)^20 ≈ 0.0706 (7.1%)". k = 1 · 3 · 5 · 7 의 가운데 값도 끝자리를 맞춤(결과 9.9% · 1.9% · 1.1% · 1.0% 는 그대로). 질문별 답의 "k=20이면 약 6.9%" → 7.1% | 표가 스스로 든 식 `(1 - e^(-k/9.586))^k` 를 다시 계산: e^(-10/9.586) = 0.3523 → 0.0130, e^(-20/9.586) = 0.1241 → 0.0706(다시 셈). "k = 7 보다 7배 나쁘다" 는 그대로 맞다 | 고침 |
| 3-answer.md:1275 | 사실 | "257 번째 add 에서 올리면 오버플로로 0 이 되어버린다" → 256 번째 | 계수기는 255 번째 add 뒤에 255 다. 256 번째에 올리면 `(byte)(255 + 1)` 이 0 이다 | 고침 |
| 3-answer.md:1367 | 사실 | "`counting(200, 0.5)` … 100개를 넣었으니 비트가 절반쯤 켜져 있다" → "289 비트에 100개를 넣었으니 비트가 3할쯤 켜져 있다 — 1 − e^(−100/289) ≈ 0.29" | 바로 위 줄이 m = 289 · k = 1 로 계산해 두었다. 절반이 켜지는 것은 설계 용량 200개를 다 넣었을 때다 | 고침 |
| 3-answer.md:1525 | 사실 | "p 가 절반이 되면 m 은 약 n x ln2 만큼 늘어난다" → "n / ln2 ≈ 1.44 n 만큼(원소당 약 1.44비트)" | `m = -n ln(p)/(ln2)^2` 에서 p 를 p/2 로 바꾸면 늘어나는 양은 n ln2 / (ln2)^2 = n / ln2 다 | 고침 |
| 2-summary.md:170 | 질문정답 | "floorMod 인 이유 : h1 + i*h2 가 int 오버플로로 음수가 되기 때문이다" → "h1 부터 음수일 수 있고, h1 + i*h2 가 int 오버플로로도 음수가 되기 때문이다" | 정답 5번이 "h1 도 h2 도 32비트 int 이므로 음수일 수 있다 / 곱셈에서 오버플로도 난다" 로 둘을 든다 — i = 0 이면 넘침 없이도 음수다 | 고침 |
| 3-answer.md:1249 | 이해 | "포화가 훨씬 쉽게 일어난다(15만 넘어도 포화)" → "(15를 넘기만 해도 포화)" | "15만" 이 15만(150,000)으로 읽힌다. 원본 과제의 주석 "4비트 계수기 … 최대 15까지밖에 못 센다" 의 뜻이다 | 고침 |
| 1-question.md:10, 2-summary.md:67, 3-answer.md:1914 등 | 구조 | "1% 오탐일 때 원소당 9.586비트" 는 9.58506 을 올려 적은 값이다(정확히는 9.585 — 정답 1번은 이미 "≈ 9.585 비트" 로 계산한다). 질문 4 · 정리 글 · 정답의 9.586 을 한꺼번에 9.585 로 맞추는 안 | −ln(0.01)/(ln 2)^2 = 9.58506(다시 셈). 9.586 은 README 의 값이고 n = 1,000 일 때의 올림(9,586비트)과 테스트 메시지("9.586 은 10 이어야 한다")에도 그대로 쓰인다. 질문의 글에 든 수라 세 파일을 따로 고치면 서로 어긋난다 — 질문의 글은 고치지 않았다 | 제안 |
| 2-summary.md:737 · 743–746 | 구조 | 저장소 밖 절대 경로(09 와 같은 꼴) | 공개 저장소 | 제안 |
| 2-summary.md:651 | 낡음 | 크롬 세이프 브라우징이 블룸 필터에서 해시 접두 집합으로 바뀌었다는 문장 — 글이 스스로 `[?]` 로 둔 곳 | 1차 출처를 열지 않았다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 원본 과제의 `BloomFilter` · `CountingBloomFilter` · `ScalableBloomFilter` 인용, 테스트의 수(`optimalBits` 9586 · 14378 · 4793 · 9,585,059, `optimalHashCount` 7 · 10 · 3, "64개 중 61개", 3,100 까지 필터 5개, 2만 번). 다시 셈: 1.198MB · 과부하 5배 83% · 10배 99.5%(README 의 "90%" 와 다르다는 것은 정답 6번이 이미 밝혀 둠) · 절반만 넣으면 0.025% · `counting(200, 0.5)` 의 m = 289 · k = 1 · `scalable(100, 0.5)` 의 0.498 · 0.249 · 0.623 · 전체 오탐률 상한 2p(p = 0.01 에서 0.0199).
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): Kirsch & Mitzenmacher 2006 · Maggs & Sitaraman 2015 · PostgreSQL `bloom` 확장 · Spark 의 런타임 블룸 필터 조인 · Guava `BloomFilter` 의 murmur3 128비트.
- 갈래별 수: 사실 5 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 12-skip-list

본 것: `2-summary.md` 861줄 · `1-question.md` 30줄 · `3-answer.md` 1,026줄 = 1,917줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:828 · 875 · 911 | 사실 | "`SkipListMap`은 14개 메서드가 전부 한 줄 위임이고, `SkipListSet`도 14개다" · 표의 "14개 메서드 손으로" · "위임 코드가 14줄" → "`SkipListMap`은 메서드 13개 가운데 null 값을 막는 `put` 을 뺀 12개가 한 줄 위임이고, `SkipListSet`도 12개 메서드를 전부 손으로 넘긴다" · "12개 메서드" · "열두어 줄" | 원본 과제의 `SkipListMap` 은 `@Override` 메서드가 13개(그 가운데 `put` 은 null 검사가 있어 한 줄이 아니다), `SkipListSet` 은 12개다 — 정리 글의 계약 목록(OrderedMap 13 · OrderedSet 12)과도 같다. 14 는 `SkipListSet` 의 생성자 둘을 더한 수다 | 고침 |
| 2-summary.md:743 | 낡음 | "Cassandra … 최근 버전에는 트라이 기반 memtable도 선택지로 생겼다 [?]" → "기본 memtable(`SkipListMemtable`)이 `ConcurrentSkipListMap` 기반이다. 5.0부터는 트라이 기반 memtable(`TrieMemtable`)도 표마다 고를 수 있다(기본값은 그대로 스킵 리스트 쪽이다)" | apache/cassandra `cassandra-5.0` 의 `conf/cassandra.yaml`: "SkipListMemtable is the legacy memtable implementation provided by earlier versions of Cassandra. - TrieMemtable is a new memtable that utilizes a trie data structure. … The memtable implementation can be selected per table", `default: inherits: skiplist`. `cassandra-4.1` 의 같은 파일에는 두 이름이 없다. 5.0 의 `SkipListMemtable.java`: `partitions = new ConcurrentSkipListMap<>()` | 고침 |
| 2-summary.md:48 | 이해 | "역이 100만 개여도 … 약 20번만 움직이면 도착한다" → "층이 약 20개이고, … 수십 번(평균 40번쯤)만 움직이면" | 같은 정리 글이 "층마다 평균 두어 칸 전진 × 층수 log n" 이라 하고, 정답 2번 · 3번이 "약 2 * log2(1000000) ≈ 40 걸음" 으로 적는다 — 20 은 층의 수다 | 고침 |
| 3-answer.md:281 | 이해 | "8번 동적 배열의 상환(amortized) O(1)" → "8번(01번 B절) 동적 배열의" | 이 영역의 8번 주제는 그래프다. 같은 정답의 다른 두 곳이 "13번(01번 B절)" · "8번(01번 B절)" 으로 01-dynamic-array 의 질문 번호임을 밝혀 적는다 | 고침 |
| 2-summary.md:830 · 836–839 | 구조 | 저장소 밖 절대 경로(09 와 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): redis 7.2 `server.h`: `#define ZSKIPLIST_MAXLEVEL 32`, `#define ZSKIPLIST_P 0.25 /* Skiplist P = 1/4 */`. 원본 과제의 `SkipList` 인용 전부, 테스트의 수(`inputOrderDoesNotMatter` 2만 · seed 1L, `sortedInsertStaysFast` 10만 · 20라운드, `rangeDoesNotScanAll` 20만 · 폭 11 · 2만 번, `geometricDistribution` 의 세 범위, `respectsMaxLevel` 7L · 20만, seed 20260813L · 42L · 99L, "36개 중 35개" · "36개 중 29개"). 정리 글의 추적(get(19) · put(20) · remove(21) · floor/ceiling(20))과 정답의 추적(get(7) · lastKey · 링크 순서를 뒤바꾼 자기 고리 · level 이 0 이 될 때)은 코드를 손으로 따라가 맞았다. n(n+1)/2 = 5 x 10^9 · 약 1,500배 · 499,500 · 3,200칸 대 약 200칸.
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): Pugh 1990 의 P = 1/4 권고 · Manning 외 2.3절의 skip pointer · LevelDB · RocksDB memtable · `ConcurrentSkipListMap` 의 표시 뒤 제거.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 1 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 13-segment-tree

본 것: `2-summary.md` 779줄 · `1-question.md` 29줄 · `3-answer.md` 915줄 = 1,723줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:539–541 | 사실 | 항등원을 0 으로 둔 최소 트리 "반대로 query(0, 3) 은 node2 가 완전 포함이라 '안 겹침' 가지를 한 번도 안 타서 맞는다. 분할선에 딱 맞는 질문만 골라 테스트하면 이 버그는 영원히 안 보인다" → "query(0, 7) 은 뿌리가 완전 포함이라 … 맞는다. (query(0, 3) 은 node3 [4..7] 이 '안 겹침' 이라 0 이 섞여 틀린다 — 이 배열에서 맞는 것은 전체 구간 하나뿐이다) 전체 구간만 물어 테스트하면 …" | 같은 정답 4번이 `query(0, 3)` 을 "방문 = 1, 2, 3 (node3 은 '안 겹침' 으로 즉시 반환)" 이라고 적는다. 글에 실린 `query` 를 옮겨 그 배열(n = 8)의 모든 구간 36개를 항등원 0 과 `Long.MAX_VALUE` 로 견주면 답이 같은 것은 (0, 7) 하나다(다시 셈) | 고침 |
| 3-answer.md:361–364 | 사실 | 첫째 분기(안 겹침)를 빼면 "질문 구간 밖의 노드도 계속 쪼개 내려가다 결국 리프에서 `tree[node]` 를 반환하므로, 범위 밖 원소가 답에 섞인다 … `ArrayIndexOutOfBoundsException` 이 될 수도 있다" → "(전체 구간 질문만 빼고) 범위 밖 리프에 닿아도 멈출 분기가 없어 같은 구간 `[lo..lo]` 를 끝없이 다시 부른다 — `tree[node]` 는 한 번도 읽지 못하고 `StackOverflowError` 가 난다"(리프에서 값을 돌려주는 분기를 따로 둔 구현이라면 조용히 틀린다는 말을 덧붙임) | 글에 실린 `query` 에는 리프 분기가 따로 없다 — 범위 밖 리프는 완전 포함이 아니라 `mid = lo` 로 다시 쪼개진다. 그 코드를 옮겨 첫 분기만 빼고 `query(2, 6)` 을 돌리면 재귀가 끝나지 않는다. n = 8 의 모든 구간 36개 가운데 끝나는 것은 (0, 7) 하나다(다시 셈) | 고침 |
| 3-answer.md:48–55 | 질문정답 | 점 갱신 그림의 "tree[3] (그대로, 읽지도 않음)" 과 tree[2] 에 표시가 없던 것 → tree[2] 에 "다시 계산", tree[3] · tree[4] · t[11] 에 "그대로, 읽기만" | 정리 글의 갱신 절이 "형제는 값이 그대로라 다시 계산할 필요가 없다 — 읽기만 한다" 고 한다. `tree[1] = combine(tree[2], tree[3])` 은 tree[3] 을 읽고, 뿌리에서 리프까지의 한 줄에는 tree[2] 도 든다 | 고침 |
| 2-summary.md:745 · 751–754 | 구조 | 저장소 밖 절대 경로(09 와 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 원본 과제의 `SegmentTree` · `LazySegmentTree` · `MinMaxSegmentTree` 인용, 테스트의 수(`bothAreLogarithmic` 20만, `matchesNaive` 의 n 여덟 가지, 600 · 500 스텝, "37개 중 35개" · 6개 · 8개). 다시 셈: n = 8 트리의 모든 노드 값 · `update(5, 7)` 뒤 12 · 20 · 29 · `query(2, 6)` = 21(방문 9) · `query(1, 6)` = 22(방문 11) · 배열을 `2n` 으로 잡으면 넘치는 n(6, 그다음 10~14 — n = 5 · 7 의 최대 번호 9 · 13, n = 6 은 13) · `4n` 이면 n = 1~4,999 에서 넘치지 않음(최대 번호가 n 의 3.91배 이하) · 누적합 표 · lazy 의 두 추적(rangeAdd(0, 2, +5) 와 push(2) · 0 배열의 rangeAdd(0, 3, 5)) · 평균의 2.25 대 2 · 3.2GB.
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): cp-algorithms "Segment Tree" · 펜윅 트리의 역원 조건 · 유니온 파인드의 역아커만.
- 갈래별 수: 사실 2 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 03 합계

본 줄 11,927. 고침: 사실 14 · 질문정답 3 · 낡음 2 · 이해 10 · 문장 1(= 30). 구조 제안 7 · 확인하지 못함 1. 질문의 글을 고친 곳 없음. 문장은 읽으며 다듬을 곳을 찾았으나 뜻을 바꾸지 않고 손댈 만큼 어색한 곳이 한 곳뿐이었다.

### 묶음 03 의 출처 대조 (2026-12-23)

고친 30 곳을 출처를 새로 받거나 다시 계산해 맞대었다. 되돌린 것은 없고 둘을 바로잡았다(위 표에 반영).

- 09-trie 2-summary.md:583 — Lucene 의 용어 색인이 FST 인 판을 "9.x까지" 로 적어 10.0 ~ 10.2 가 비어 있었다 → "10.2까지". 10.0 · 10.1 · 10.2 의 `Lucene90BlockTreeTermsWriter` 문서가 모두 "FSTIndex --> FST<byte[]>" 이다.
- 13-segment-tree 3-answer.md:361 — 첫 분기를 빼면 "답이 나오기 전에 죽는다" 가 전체 구간 질문까지 덮었다 → 그 질문은 뿌리에서 바로 끝난다는 예외를 덧붙임.

### 다음 묶음이 알아야 할 것

- **"이러면 어떻게 된다" 를 말로만 적은 변형**(분기 하나를 빼면 · 항등원을 바꾸면 · 검사 하나만 남기면)이 실린 코드와 어긋나는 곳이 주제마다 하나씩 나왔다. 실린 코드를 작은 스크립트로 옮겨 그 변형을 실제로 돌려 본다 — "맞는 경우" 로 든 예가 정말 맞는지도 같이.
- 원본 과제의 README 가 든 수(9.586 · 90% · 1,922 · 14개 · 20만)는 코드 · 테스트로 다시 세면 조금씩 다르다. 글이 README 의 수를 옮겼으면 식이나 테스트 입력으로 다시 세고, 난수가 걸리면 `jjs`(JDK 8 에 딸려 있다)로 진짜 `java.util.Random` 을 불러 확인한다. 질문의 글에 든 수는 고치지 않고 제안으로 남긴다.
- 정리 글의 "전체 흐름" 그림 한 줄이 아래 절의 자세한 그림 · 정답과 어긋나는 꼴(h1 · h2 의 자리 · 용량 4 의 100%)이 있다. 전체 흐름의 줄마다 아래 절과 맞대어 본다. 32-inverted-index 에 Lucene 의 FST 이야기가 있으면 10.3 의 바뀜(용어 색인이 트라이로)을 맞대어 본다.
