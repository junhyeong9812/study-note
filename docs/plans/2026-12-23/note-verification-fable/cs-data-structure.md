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
