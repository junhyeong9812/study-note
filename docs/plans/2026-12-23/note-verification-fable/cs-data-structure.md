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

## 묶음 04 (2026-12-23)

기준 `origin/main` a6b11ef7(작업 트리의 시작 `eeaed1ed`). 이 다섯 주제에도 `4-study.md` 가 없어 세 파일씩 보았다. 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과, `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같음), 영역 표 생성기 `--check` 통과. 기본 경로에 `javac` 가 잡히지 않아 원본 과제의 구현은 작은 파이썬 스크립트로 옮겨 다시 돌렸고, 난수가 걸리는 곳은 `jjs` 로 진짜 `java.util.Random` 을 불러 확인했다.

### 14-union-find

본 것: `2-summary.md` 684줄 · `1-question.md` 30줄 · `3-answer.md` 893줄 = 1,607줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:120 | 사실 | 경로 압축 그림의 "before (union 6번으로 만들어진 모양)" → "union 4번으로" | 그림의 배열은 `parent [1][2][3][4][4]` — 원소 다섯의 사슬이고 `union(i, i-1)` 네 번으로 만들어진다 | 고침 |
| 3-answer.md:426 · 427 | 사실 | 걸음 수 표(n = 1024)의 "크기만 켬 + 같은 크기 짝짓기 … 약 `n log2 n`" → "`(n/2) log2 n` = 5,120", "둘 다 켬 … 첫 라운드만 `n log n`, 이후 약 `2n`" → "첫 라운드 2,036(약 `2n`), 이후 1,023(약 `n`)" | 실린 `find` · `union` 을 옮겨 같은 짝짓기 순서로 세면 깊이의 합이 5,120(= 1024 x 10 / 2)이다. 압축을 켜면 첫 훑기에서 2,036 걸음, 둘째 훑기에서 1,023 걸음이다(다시 셈). 표의 머리가 "n = 1024, 직접 측정" 이라 수로 적었다 | 고침 |
| 3-answer.md:805 | 사실 | "`largeChain` 이 n = 100,000 으로 그것(재귀 깊이 17)을 실제로 확인한다" → 스택이 넘치지 않는 것을 확인할 뿐이고, 그 테스트의 `union(i - 1, i, 1)` 순서는 깊이 1 짜리 별 모양을 만든다고 밝힘 | 원본 과제의 `WeightedUnionFindTest.largeChain` 은 `uf.union(i - 1, i, 1)` 을 차례로 부른다. 실린 `union` 은 크기가 같거나 큰 쪽(늘 뿌리 0)을 위에 두므로 새 원소가 뿌리 밑에 붙는다 — 옮겨 돌리면 최대 깊이 1 · 재귀 깊이 1 이다(다시 셈) | 고침 |
| 3-answer.md:418 | 이해 | "이후 모든 find 가 2 걸음(자기 → 뿌리)이다" → "한 걸음" | 정리 글의 찾기 절이 "다음 find 가 한 걸음이 된다" 고 하고, 같은 정답의 걸음 수는 부모로 한 번 옮기는 것을 1 로 센다(사슬 `find(0)` = 4 걸음) | 고침 |
| 2-summary.md:629 | 문장 | "연산당 상각 O(log² n)" → "연산당 상환 O(log² n)" | 이 글의 용어 풀이와 본문이 amortized 를 "상환" 으로 적는다 | 고침 |
| 2-summary.md:654 · 660–663, 3-answer.md 의 코드 머리 10곳 | 구조 | 저장소 밖 절대 경로(09 와 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 원본 과제의 `ArrayUnionFind` · `MapUnionFind` · `DisjointSet` · `WeightedUnionFind` 인용, README 의 문장과 수("52개 중 49개" · "52개 중 6개" · "우주의 원자 수보다 큰 n 에서도 4"), 테스트의 수(`chainStaysFast` 20만 · 20 라운드 · 3칸 간격 = 1,333,340 번, `withoutCompressionStaysDeep` 999, `bothOffIsSlow` 2만, `matchesNaive` 3000, `agreesWithIntVersion` 2000, `beyondCacheRange` 1000~1099, `matchesGroundTruth` 200개 · 4000 스텝 · seed 8888). 다시 돌린 것: 정리 글의 구조 그림(`parent [0,0,0,2,4,4,4,6]` · `treeSize [4,1,2,1,4,1,2,1]`), 가중치 그림(`weight [0,3,13,5]` → `find(3)` 뒤 18), `arbitraryMergeOrder` 의 덤프(`parent [0,0,0,0,0,4,4,6]` · `weight [0,1,11,12,112,1,11,1]` · 깊이 `[0,1,1,1,1,2,2,3]`)와 틀린 순서의 `diff(0,7)` = 12 · 차례로 물으면 일곱 값이 다 맞는 것 · `repeatedFindIsStable` 의 별 모양 · 틀린 순서가 `matchesGroundTruth` 의 step 216 에서 처음 어긋나는 것(`jjs` 로 확인) · n = 1024 · 16384 짝짓기의 최대 깊이 10 · 14.
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): Tarjan 의 O(m α(n)) · Holm–de Lichtenberg–Thorup 2001 의 O(log² n) · CLRS 3판 21장 · Sedgewick 4판 1.5 · 글이 스스로 잰 시간(49 ms · 338 ms).
- 갈래별 수: 사실 3 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 1 · 구조 제안 1 · 확인하지 못함 0.

### 15-b-tree

본 것: `2-summary.md` 757줄 · `1-question.md` 32줄 · `3-answer.md` 1,275줄 = 2,064줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:471 | 이해 | "[B] 와 [C] 는 결과 트리가 똑같은데 반환값만 1 과 1 로 갈린다" → "결과 트리도 반환값(1)도 똑같다 — 다만 시작 i 가 각각 1 과 2 였으므로 [B] 는 i 그대로, [C] 는 i-1 이다" | 실린 `fill` 은 [B] 에서 `return i`(= 1), [C] 에서 `return i - 1`(= 1)이다 — 두 값이 같으므로 "갈린다" 가 성립하지 않는다 | 고침 |
| 2-summary.md:660 | 이해 | "`BTree.removeFrom` — 잎 / 내부 노드 / 선행자 / 후속자 / 병합의 네 경우" → "잎에서 지우기와 내부 노드의 세 갈래(선행자 / 후속자 / 병합), 네 경우" | 다섯을 늘어놓고 넷이라 적혀 있었다. 실린 `removeFrom` 은 잎 하나와 내부 노드의 세 갈래다(정답 5번의 그림 [a][b][c]) | 고침 |
| 2-summary.md:295 · 305 · 750 | 이해 | "후행자(successor)" → "후속자(successor)" | 같은 정리 글의 전체 흐름 [4] · 질문 5 · 정답 5 가 모두 "후속자" 다 — 한 글 안에서 같은 것에 이름이 둘이었다 | 고침 |
| 2-summary.md:722 · 728–731 | 구조 | 저장소 밖 절대 경로(09 와 같은 꼴) | 공개 저장소 | 제안 |
| 2-summary.md:638 | 낡음 | "NTFS 의 디렉터리 인덱스도 B-트리 계열이다 [?]" — 글이 스스로 `[?]` 로 둔 곳 | 1차 출처를 열지 않았다 | 확인하지 못함 |
| 2-summary.md:686, 3-answer.md:1262 | 사실 | "InnoDB 문서는 무작위 삽입이면 페이지가 1/2~15/16 찬다고 설명한다" | MySQL 참조 문서(「The Physical Structure of an InnoDB Index」)를 받으려 했으나 안내 화면만 돌아와 원문을 열지 못했다. 고치지 않았다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): SQLite 파일 형식 문서 — "\"Table b-trees\" use a 64-bit signed integer key and store all data in the leaves. \"Index b-trees\" use arbitrary keys and store no data at all. … An interior page contains K keys together with K+1 pointers to child b-tree pages." <https://www.sqlite.org/fileformat2.html>. 원본 과제의 `BTree` · `BPlusTree` 인용, README 의 수("48개 중 42개" · "48개 중 8개" · "9개가 무너진다" · 84행의 문장 · 표의 27 과 4), 테스트의 수(`wideIsShallow` 차수 100 · 100만 · 4층, `higherDegreeIsShallower` 64 · 2만, `sortedInsertStaysBalanced` 1만 · 30층, `removeFromInternal` 100 · 50, `heldDuringDelete` 차수 3 · 400, `doesNotScanWholeTree` 64 · 30만 · 폭 11 · 2만 번, `noDuplication` 200, `chainSurvivesDeletion` 500 · 250). 다시 돌린 것: t = 2 에 10 ~ 130 을 차례로 넣은 그림(뿌리 `[40 80]` · 잎 `[110 120 130]`), order 4 의 B+트리에 10 ~ 100 을 넣은 그림(손으로), 넣기 · 지우기 그림의 앞뒤, `log2(10^8)` ≈ 26.6 · `log100(10^8)` = 4 · `log256(10^9)` ≈ 3.7.
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): ext4 HTree · Btrfs · WiredTiger · RFC 9562 의 UUIDv7 · Rust `BTreeMap` · Abseil `btree_map` · CLRS 3판 18장 · Bayer–McCreight 1972.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 2.

### 16-red-black-tree

본 것: `2-summary.md` 614줄 · `1-question.md` 33줄 · `3-answer.md` 1,238줄 = 1,885줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:249, 3-answer.md:288–289 · 596 · 601 · 607 · 872 | 사실 | `flipColors` 가 "모든 경로의 검은 링크 수를 함께 +1"(넣기) · "동시에 -1"(지우기) 한다 → 아래 두 링크가 검어지는 만큼 위 링크가 붉어져(지우기는 그 반대) h 를 지나는 경로의 검은 링크 수는 그대로다. 검은 높이가 느는 것은 빨강이 뿌리까지 올라와 `root.color = BLACK` 으로 덮일 때뿐 | 색은 "그 노드로 들어오는 링크" 다. 뒤집기 전 `h 검 + 자식 빨` = 1, 뒤 `h 빨 + 자식 검` = 1. h 를 지나는 경로만 +1 이 되면 h 의 형제 쪽과 어긋나 불변식이 깨진다. 같은 정답의 6번("`h: 검→빨`(-1) 과 `자식: 빨→검`(+1) 이 상쇄")과 4번("뿌리를 검게 … 이때 모든 경로의 검은 링크가 동시에 1 늘어난다 — 트리가 위로 자라는 유일한 지점"), 정리 글의 같은 그림 아래 줄이 이미 그렇게 적는다 | 고침 |
| 3-answer.md:19–23 | 사실 | "1,2,3,4,5 를 순서대로 넣은 레드블랙 트리" 그림 `(2B)` 뿌리 · `(1B)` · `(4B)` 밑에 `(3B)(5B)` → `(4B)` 뿌리 · 왼쪽 `(2R)` 밑에 `(1B)(3B)` · 오른쪽 `(5B)` | 실린 `put` · `balance` 를 옮겨 1 ~ 5 를 넣으면 뿌리 4, 왼쪽 2(빨강)다(다시 셈). 앞의 그림은 1 로 가는 길의 검은 링크가 1, 3 으로 가는 길이 2 라 불변식에도 어긋난다 | 고침 |
| 2-summary.md:127–130 · 143 | 사실 | "G F E 순서로 넣던 중간 모습" `(FB)` 밑에 `(ER)` 과 `(GB)` → "G F 순서로 넣은 모습" `(GB)` 밑에 `(FR)`, 2-3 읽기의 예도 `[ F G ]` 로 | G · F · E 를 넣는 어느 때에도 그 모양은 나오지 않는다 — G, F 뒤에는 `(GB) // (FR)`, E 까지 넣으면 `(FB)` 밑에 `(EB)(GB)` 다(다시 셈). 앞의 그림은 E 쪽과 G 쪽의 검은 링크 수가 달라 불변식에도 어긋난다 | 고침 |
| 2-summary.md:316, 3-answer.md:883 | 사실 | 빌리기(borrow) 예 "1..6 이 든 트리에서 deleteMin, h = 2 인 지점" → "1..4 가 든 트리에서 deleteMin, h = 2(뿌리) 인 지점" | 1 ~ 6 을 넣은 트리는 뿌리 4 · 왼쪽 `(2R)` 밑에 `(1B)(3B)` 라 h = 2 에서 `h.right.left` 가 없다 — 병합 갈래다. 그림의 네 모양(`(2B)` 밑에 `(1R)` · `(4R)` · 그 왼쪽 `(3R)` 부터 `(3R)` 밑에 `(2B)(4B)` 까지)은 1 ~ 4 를 넣은 트리의 `deleteMin` 을 따라가면 글자 그대로 나온다(다시 셈) | 고침 |
| 2-summary.md:32 | 이해 | "규칙 세 개를 지킨다:" → "규칙을 지킨다(뿌리는 검다는 규칙에 더해 다음 셋):" | 같은 정리 글의 머리와 전체 흐름이 "규칙 넷" 이라 한다 | 고침 |
| 3-answer.md:1160 | 이해 | "`min(a..r)` 과 `min(a..l-1)` 을 알아도" → "`min(1..r)` 과 `min(1..l-1)`" | 풀이 없이 나온 `a` 다. 앞 줄의 식이 `prefixSum(r) - prefixSum(l-1)` 이고 정답 15번이 `min(1..r)` 로 적는다 | 고침 |
| 2-summary.md:579 · 585–588 | 구조 | 저장소 밖 절대 경로(09 와 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 원본 과제의 `RedBlackTree` 인용 전부, README 의 수("26개 중 25개" · "26개 중 16개" · "크기 1~6 … 무작위 3000스텝 + TreeMap 대조 2만스텝"), 테스트의 수(`sortedInsertStaysBalanced` 10만 · 상한 33, `otherAdversarialOrders` 5만, `matchesTreeMap` 2만, `shuffled` 5,000, `tinyTreesUnderPressure` 1~6). 다시 돌린 것: A ~ G 를 넣은 완전 이진 트리와 그 추적(rotateLeft 4 · rotateRight 0 · flipColors 4), 오름차순 10만 개의 회전 99,984 번(삽입당 한 번 남짓) · 높이 17, A B C 에서 최솟값을 지우는 병합 예(`(CB) // (BR)`), `2*log2(10^9)` ≈ 60.
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): JDK `HashMap` 의 `TREEIFY_THRESHOLD = 8` · `MIN_TREEIFY_CAPACITY = 64` · Linux 6.6 의 EEVDF 와 6.1 의 maple tree · libstdc++ `_Rb_tree` · CLRS 3판 13 · 14장 · Sedgewick 2008.
- 갈래별 수: 사실 4 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 17-fenwick-tree

본 것: `2-summary.md` 576줄 · `1-question.md` 31줄 · `3-answer.md` 1,096줄 = 1,703줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:135–141 | 사실 | "트리처럼 세워 보면(부모 = i + lowbit(i))" 그림 — `tree[4]` 밑에 `tree[2]` 와 `tree[6]`, 그 밑에 `tree[1] tree[3]` · `tree[5] tree[7]` → `tree[8]` 밑에 `tree[4]` · `tree[6]` · `tree[7]`, `tree[4]` 밑에 `tree[2]` · `tree[3]`, `tree[2]` 밑에 `tree[1]`, `tree[6]` 밑에 `tree[5]` | 그림이 스스로 든 규칙으로 부모를 세면 1→2 · 2→4 · 3→4 · 4→8 · 5→6 · 6→8 · 7→8 이다. 그림 바로 아래 줄도 "tree[6] 의 부모 = 6 + 2 = 8" 이라 적는다 | 고침 |
| 2-summary.md:56 | 사실 | 전체 흐름 [3] 의 마지막 걸음 "tree[8] -> 9 > n 끝" → "16 > n 끝" | 8 + lowbit(8) = 16. 아래 갱신 절의 그림이 "다음 x = 16 > n = 8 -> 끝" 이다 | 고침 |
| 3-answer.md:692 | 사실 | "1억 건을 하나씩 `add` 하면 20억 회, 한 번 훑으면 2억 회 — 재기동 시간이 10배 달라진다" → "쓰기가 약 13.5억 회, 한 번 훑으면 약 2억 회 — 쓰기 횟수가 7배쯤" | 같은 정답의 표가 쓰는 세는 법(n = 100만에서 10,095,616 · 1,999,993 — 다시 세어 일치)으로 n = 1억을 세면 `add` 쪽이 1,352,152,320 회다 | 고침 |
| 3-answer.md:357 | 사실 | "`x += x & -x` 가 … x 가 최소 두 배씩 커지는 효과가 있다" → "그 최하위 1비트가 걸음마다 최소 두 배가 된다" | 7 → 8 처럼 x 는 두 배가 되지 않는다. 두 배가 되는 것은 최하위 1비트다(정리 글: "한 걸음마다 x 의 최하위 1비트 자리가 반드시 위로 올라간다") | 고침 |
| 3-answer.md:154 · 155 | 이해 | "`min(a..r)`" · "`min(a..l-1)`" → "`min(1..r)`" · "`min(1..l-1)`" | 풀이 없이 나온 `a` 다. 바로 아래 그림이 `min(1..4)` · `min(1..2)` 로 적는다 | 고침 |
| 3-answer.md:356 | 이해 | "n 비트 안의 1 은 아무리 많아도 `floor(log2 n) + 1` 개" → "n 이하인 수의 1비트는" | n 은 비트 수가 아니라 원소 수(인덱스의 상한)다 | 고침 |
| 2-summary.md:549 · 555–558, 3-answer.md 의 코드 머리와 각주(1050) | 구조 | 저장소 밖 절대 경로(09 와 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 원본 과제의 `FenwickTree` · `FenwickTree2D` 인용, README 의 수("23개 중 20개" · 30초 제한 · "18-circuit-breaker" 라고 적힌 다음 절), `PrefixSumTree` 주석의 표("구간 갱신" 행), 테스트의 수(`buildMatchesIncremental` 의 n 여덟 가지, `nPlusOne`). 다시 돌린 것: 예 배열 `[3,1,4,1,5,9,2,6]` 의 `tree`(3 4 4 9 5 14 2 31) · `prefixSum(6)` = 25 · `rangeSum(2,6)` = 21, n = 16 의 걸음 수 표 전부(`add` 합 48 = 평균 3.00, `prefixSum` 합 33 = 평균 2.06, `set` 최선 6 = idx 0 · 1 · 3 · 7 · 15, 최악 9 = idx 14), `add` 평균 2.13(n = 15) · 2.88(17) · 2.74(19), 쓰기 횟수 표(15/20 · 31/48 · 1,994/5,060 · 1,999,993/10,095,616), 빈도표 `tree` `0 0 3 3 0 2 0 5 0 1` 과 `findPrefixIndex(4)` = 5 · `(7)` = -1, 3 x 3 격자의 45 · 12 · 28 · 27.
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): Fenwick 1994(Software: Practice and Experience 24(3)) · cp-algorithms "Fenwick Tree" · 글이 스스로 돌린 틀린 2D 변종의 값(22 대신 1).
- 갈래별 수: 사실 4 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 18-bitset

본 것: `2-summary.md` 637줄 · `1-question.md` 33줄 · `3-answer.md` 2,125줄 = 2,795줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:337–346 · 358 · 415 | 사실 | "`list.sort(Comparator.comparingDouble(x -> jaccard(me, x)))` 에 NaN 이 끼면 전순서가 깨져 `IllegalArgumentException`" → `<` · `>` 로 직접 쓴 비교자가 그렇고, `Comparator.comparingDouble` 은 `Double.compare` 를 써서 예외 없이 NaN 을 맨 뒤에 세운다고 고침(용어 풀이와 질문별 답도 "직접 쓴 비교자" 로) | OpenJDK 21 `Comparator.java`: `(c1, c2) -> Double.compare(keyExtractor.applyAsDouble(c1), keyExtractor.applyAsDouble(c2))`. `Double.java` 의 `compareTo` 문서: "{@code Double.NaN} to be equal to itself and greater than all other {@code double} values". NaN 이 섞인 5,000개를 두 비교자로 정렬해 보면 `comparingDouble` 은 끝나고(NaN 이 맨 뒤) `a<b?-1:(a>b?1:0)` 은 "Comparison method violates its general contract!" 로 죽는다(`jjs` 로 돌림) | 고침 |
| 3-answer.md:614–617 · 625 · 652 | 사실 | 순진한 열거의 예 "mask = 0b1000…0001(k = 2) → 21억 번 · 5억 배", 표의 "mask=2^31+1 · 2,147,483,650", 질문별 답의 "21억 번" → "mask = 2^30 + 1 → 약 10억 7천만 번 · 약 2.7억 배", "1,073,741,826", "10억 번 넘게" | 맨 윗자리(31번)가 켜진 32비트 값은 `int` 에서 음수다 — 실린 `enumerateSubsets` 가 `mask < 0` 이면 예외를 던지므로 그 예는 이 메서드에 들어올 수 없다. 음수가 아닌 `int` 에서 같은 꼴의 예는 2^30 + 1 이고 M + 1 = 1,073,741,826 이다 | 고침 |
| 3-answer.md:1329–1331 | 사실 | "`AbstractCollection.removeAll` — 상대가 Set 이면 contains 가 O(1) 이라 순회 방향을 뒤집는다" → "`AbstractSet.removeAll(c)` — `size() > c.size()` 이면 상대를 돌며 remove, 아니면 자기를 돌며 `c.contains`(크기로 가르는 분기)" | OpenJDK 21 `AbstractSet.java`: `if (size() > c.size()) { for (Object e : c) modified |= remove(e); } else { … if (c.contains(i.next())) …`. `AbstractCollection.removeAll` 은 분기 없이 자기를 돌며 `c.contains` 만 묻는다 | 고침 |
| 3-answer.md:1963 · 2080 | 사실 | 표의 "HyperLogLog · ~12KB로 10억 · 상대오차 ~2%" → "표준오차 ~0.81%", 질문별 답의 "킬로바이트 단위로 ~2% 오차" → "킬로바이트 단위(Redis 구현은 12KB)로 표준오차 1% 안쪽" | Redis 문서: "The Redis implementation uses up to 12 KB of memory and provides a standard error rate of 0.81%." <https://redis.io/docs/latest/develop/data-types/probabilistic/hyperloglogs/> — 12KB 와 짝이 되는 오차는 0.81% 다 | 고침 |
| 2-summary.md:70 · 501 · 593, 3-answer.md:2114 | 질문정답 | "켜진 비트가 워드의 1/6 미만이면" · "켜진 비율을 본다 — 워드의 1/6 미만이면" → "0이 아닌 워드가 전체 워드의 1/6 미만이면" · "0이 아닌 워드의 비율을 본다" | 정답 8번: "조건은 '켜진 비트의 1/6' 이 아니라 '0 이 아닌 워드의 1/6' 이다 … 64칸마다 하나씩만 켜도(전체의 1.5%) 엔트리는 15,625개 — 전패다". 식도 `E x 48 < W x 8` 로 워드 수끼리의 비다 | 고침 |
| 2-summary.md:604 · 610–613, 3-answer.md 의 코드 머리 13곳 | 구조 | 저장소 밖 절대 경로(09 와 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 원본 과제의 `WordBitSet` · `SparseBitSet` · `BitSetProblems` 인용, README 의 수("98개 중 82개" · "58비트" · "워드의 1/6 미만" · 변종 세 곳의 "98개가 다 통과"). 다시 센 것: 체의 지우기 횟수 2,122,048(p*p 부터) · 2,197,839(2p 부터) · 차이 75,791, 1000 이하 소수 168개 · 합 76,127 · 역수 합 2.198080, `46341 * 46341` 의 넘침, n = 30 추적, 15,626 워드 = 125,008 바이트, 1억 행의 워드 1,562,500개, 비트맵 크기 표(250KB · 2.1MB · 625KB · 125GB), 손익분기 표(2,604 · 124,992 · 125,040 · 750,000), `mask = 1011` 의 열거 `[11,10,9,8,3,2,1,0]`, `(1L << 64) - 1` = 0, 2^31 비트 = 256MB, 2^64 비트 = 2 엑사바이트.
- 출처를 열지 않고 읽기만 한 문장(의심은 없음): JLS 15.19 의 시프트 규칙 · `java.util.BitSet` 문서의 스레드 안전 문장 · Roaring 의 컨테이너 셋과 4096(Chambi 외 2016 · Lemire 외 2018) · roaringbitmap.org 의 사용처 · PostgreSQL 비트맵 힙 스캔 · Oracle 비트맵 인덱스 · 글이 스스로 잰 값(133ms).
- 갈래별 수: 사실 4 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 04 합계

본 줄 10,054. 고침: 사실 15 · 질문정답 1 · 낡음 0 · 이해 8 · 문장 1(= 25). 구조 제안 5 · 확인하지 못함 2. 질문의 글을 고친 곳 없음. 문장은 읽으며 다듬을 곳을 찾았으나 뜻을 바꾸지 않고 손댈 만큼 어색한 곳이 한 곳뿐이었다.

### 묶음 04 의 출처 대조 (2026-12-23)

고친 25 곳을 출처를 새로 받거나 다시 계산해 맞대었다. 글의 수정 가운데 되돌리거나 바로잡은 것은 없다. 이 기록의 "`javac` 가 없다" 는 틀려서 고쳤다 — SDKMAN 의 JDK 21.0.5 가 있다.

- JDK 21 로 원본 과제의 구현을 컴파일해 돌린 것: 14 의 걸음 수(5,120 · 2,036 · 1,023)와 `largeChain` 의 깊이 1, 16 의 1 ~ 5 · 1 ~ 6 · G F E 를 넣은 트리와 1 ~ 4 의 `moveRedLeft` 앞뒤.
- 따로 짜서 센 것: 17 의 부모 사슬과 n = 1억의 쓰기(1,352,152,320 · 199,999,988), 18 의 NaN 정렬(5,000개씩 200번 — 직접 쓴 비교자는 200번 모두 예외, `comparingDouble` 은 0번).
- 새로 받은 것: OpenJDK `jdk-21-ga` 의 `AbstractSet` · `AbstractCollection` · `Comparator` · `Double`, Redis 의 HyperLogLog 문서. 15 의 셋은 실린 `fill` · `removeFrom` 과 맞대어 읽었다.
- 제안(고치지 않음): 17-fenwick-tree 2-summary.md:57 의 갱신 "걸음 수 <= log n" 은 n = 8 에서 `add(1)` 이 1 → 2 → 4 → 8 네 칸을 고쳐 log2(8) = 3 을 넘는다 — 같은 글 229행의 "<= log2(n)+1" 꼴이 맞다. 68행의 조회 "log n 이하" 도 n = 7 에서 셋이라 같은 꼴이다.

### 다음 묶음이 알아야 할 것

- **그림이 "어떤 입력을 넣은 결과" 라고 적혀 있으면 그 입력을 실제로 넣어 본다.** 이번 묶음에서 그림의 딱지와 그림이 어긋난 곳이 넷이었다(1 ~ 5 를 넣은 레드블랙 트리 · "G F E 중간 모습" · "1..6 에서 deleteMin" · 펜윅의 부모 사슬). 원본 과제의 구현은 SDKMAN 으로 깔린 JDK 21(기본 경로에는 잡히지 않는다)로 그대로 컴파일해 돌릴 수 있다.
- 한 연산이 "모든 경로를 +1 한다" 같은 전역 문장은 같은 글의 다른 절(불변식이 유지되는 까닭 · 높이가 느는 유일한 지점)과 맞대어 본다. 글 안에서 서로 어긋나면 식으로 다시 센다.
- JDK 의 동작을 든 문장(`Comparator.comparingDouble` · `removeAll`)은 OpenJDK 저장소의 소스 한 줄로 확인된다(`gh api` 로 `openjdk/jdk` 의 파일을 받는다). 손으로 쓴 비교자와 라이브러리 비교자를 섞어 적은 곳이 있었다.
- 테스트 이름으로 "실제로 확인한다" 고 적은 문장은 그 테스트의 입력 순서가 정말 그 모양(사슬 · 깊은 나무)을 만드는지 본다 — `union(i - 1, i)` 는 크기로 붙이면 별 모양이다.
- 19-probabilistic-counting 에 HyperLogLog 의 메모리와 오차를 짝지은 문장이 있으면 12KB ↔ 0.81%(Redis) · 1.5KB ↔ 2%(원논문 초록)의 짝을 맞대어 본다.

## 묶음 05 (2026-12-23)

기준 `origin/main` a6b11ef7, 시작한 때의 작업 트리 fc3d026b. 이 다섯 주제에는 `4-study.md` 가 없어 세 파일씩 보았다. 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과, `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같음), 영역 표 생성기 `--check` 통과. 제목 줄 · 질문 번호와 수 · 파일 목록은 `origin/main` 과 같다(기계로 확인). 질문의 글은 고치지 않았다.

원본 과제의 구현을 JDK 21 로 그대로 컴파일해 글의 추적과 수치를 다시 냈다(19-probabilistic-counting · 20-radix-trie · 21-suffix-array). 19-lsm-merge-model 의 시뮬레이션은 글에 실린 두 함수와 설명대로 다시 짜서 돌렸다.

### 19-lsm-merge-model

본 것: `2-summary.md` 316줄 · `1-question.md` 19줄 · `3-answer.md` 66줄 = 401줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:293 | 낡음 | "참고: 원본 「세 가지 증폭의 트레이드오프」 표의 '읽기 증폭 낮음(레벨당 파일 1개)'은 … 가 맞다" → 이 글을 쓸 때(2026-10-05, 고치기 전)의 원본이 그렇게 적었고 지금의 원본은 고쳐져 있다고 밝힘 | 이 저장소의 원본 글 `cs/data-structure/lsm-merge-model/2-summary.md` 가 커밋 d7fc2deb(2026-10-05)로 고쳐져 있다 — 지금은 "낮음(레벨당 run 1개*)" 와 각주 "레벨당 파일 1개가 아니라 sorted run 1개다" 다 | 고침 |
| 2-summary.md:294 | 낡음 | "참고: 원본 「[Claude 추가]」의 '… FTL과 정확히 같다'는 과장이다" → 그때의 원본에 있던 문장이고 지금의 원본은 "같은 발상이다 … 구조까지 같지는 않다" 로 고쳐져 있다고 밝힘 | 같은 커밋. 지금의 원본 286행: "SSD 내부의 FTL(Flash Translation Layer)과 같은 발상이다 … 다만 구조까지 같지는 않다" | 고침 |
| 1-question.md:14 | 구조 | 질문 10 "원본 노트는 '… 정확히 같다'고 적었다" 는 지금의 원본에 없는 문장을 가리킨다 → "고치기 전의 원본 노트는" 으로 바꾸는 안 | 정리 글에 그때의 원본이라고 밝혔으므로 지금도 풀 수 있어 질문의 글은 고치지 않았다 | 제안 |
| 2-summary.md:282 | 사실 | 장애 5 의 "전략 전환 시 전체 재병합" — 글이 스스로 `[?]` 로 둔 곳 | Cassandra 문서의 compaction 개요에서 그 문장을 찾지 못했다(JMX 로 한 노드만 바꿔 보는 대목은 있다) | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): Dostoevsky 논문(<https://nivdayan.github.io/dostoevsky.pdf>) — "an entry gets merged on average T/2, or O(T), times per level", 각주 4 "if the largest level is not filled to capacity, space-amplification may be higher than 1/T, but it is straightforward to dynamically enforce the size ratio", "When the size ratio is set to its lower limit of 2, the performance characteristics for leveling and tiering converge … a tiered LSM-tree degenerates into a log whereas a leveled LSM-tree degenerates into a sorted array", lazy leveling 의 "at most T − 1" · 갱신 O((L+T)/B) · 공간 증폭 O(1/T). RocksDB wiki Compaction: "Classic Leveled … minimizes space amplification at the cost of read and write amplification", "Tiered compaction minimizes write amplification at the cost of read and space amplification", "The per-level write amplification is 1", "Tiered+Leveled has less write amplification than leveled and less space amplification than tiered", `kCompactionStyleNone`. Leveled-Compaction: "90% of data is stored in the last level, 9% data in the second last level". `advanced_options.h`(`level_compaction_dynamic_level_bytes = true` · `max_bytes_for_level_multiplier = 10` · `compaction_style = kCompactionStyleLevel`) · `universal_compaction.h`(`size_ratio(1)` · `min_merge_width(2)` · `max_size_amplification_percent(200)`). Universal Compaction: "the DB will be temporarily double the disk space usage". Compaction Stats: "W-Amp: (total bytes written to level N+1) / (total bytes read from level N)". Prefix-Seek 의 접두사 블룸 필터. Cassandra 문서(latest 는 지금도 5.0 판): "UCS is a good choice for most workloads and is recommended for new workloads", "STCS is the default compaction strategy, because it is useful as a fallback", LCS 의 `sstable_size_in_mb` 160 · `fanout_size` 10 · "needing only approximately 10% of disk" · "not a good choice for write-heavy workloads" · L0 32개.
- 다시 돌린 것: 시뮬레이션의 출력 열두 줄 전부(WA · run 수 · SA — 시드 1 의 `update-heavy` 까지 글자 그대로 나왔다. 레벨 쪽 WA 는 flush 한 번을 더한 값이다), "관찰" 줄의 범위(2.3 ~ 4.7배 · 7 ~ 10개 · 3.47 ~ 4.37).
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 2 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 19-probabilistic-counting

본 것: `2-summary.md` 664줄 · `1-question.md` 34줄 · `3-answer.md` 1,865줄 = 2,563줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:1043–1049 | 사실 | 분모 손계산 "2^-1 x 5개 = 2.5 · 2^-2 x 4개 = 1.0 · 소계 3.501953125"(랭크 1 이 5개, 2 가 4개) → "x 6개 = 3.0 · x 3개 = 0.75 · 소계 3.751953125"(랭크 1 이 6개, 2 가 3개) | 바로 위 표의 랭크가 1 · 1 · 1 · 2 · 1 · 1 · 2 · 9 · 2 · 1 이고(다시 돌려 같은 표), 몇 줄 아래가 "켜진 칸 기여가 3.751953125" · "합계 16377.751953125" 다 | 고침 |
| 3-answer.md:1059 | 사실 | "= 193,601,xxx / 16377.75" → "193,609,7xx" | 0.7212525 x 268,435,456 = 193,609,74x. 결과 11,822 는 그대로다 | 고침 |
| 3-answer.md:1070 | 사실 | "분모는 16377.75 -> 16374.x -> 16371.x" → "16377.75 -> 16370.3 -> 16364.0" | 같은 식(i*7+1)으로 20개 · 30개를 넣어 재면 16370.314… · 16364.001… 이다(다시 돌림). 원소 하나가 분모를 평균 2/3 쯤 줄인다 — "거의 안 움직인다" 는 그대로 맞다 | 고침 |
| 3-answer.md:1805 | 사실 | "노드 수 : 09번은 글자 수만큼 (여기서는 19개쯤)" → "겹치는 접두사를 한 번만 센 글자 수만큼 (여기서는 뿌리 빼고 12개)" | romane · romanus · romulus 의 서로 다른 접두사는 12개다(r ro rom roma roman romane · romanu romanus · romu romul romulu romulus). 20-radix-trie 의 정리 글과 정답이 같은 세 단어를 "노드 12개 (root 제외)" 로 적는다 | 고침 |
| 3-answer.md:399 | 사실 | "프레스토·스파크의 `approx_distinct`" → "프레스토의 `approx_distinct`, 스파크의 `approx_count_distinct`" | Spark SQL 내장 함수 목록(<https://spark.apache.org/docs/latest/api/sql/index.html>)에 `approx_count_distinct` 만 있고 `approx_distinct` 는 없다. Trino 문서의 집계 함수에는 `approx_distinct()` 가 있다 | 고침 |
| 3-answer.md:1535 | 사실 | "레디스의 HyperLogLog 가 실제로 그렇게 한다(sparse → dense 전환)"(정확 집계로 가다가 스케치로 갈아탄다는 문장의 예) → 레디스의 두 단계는 정확 집계가 아니라 레지스터를 런 길이로 줄여 적는 표현이라고 고침 | Redis `src/hyperloglog.c` 머리 주석: "A 'sparse' representation using run length compression …", "The sparse representation encodes registers using a run length encoding" | 고침 |
| 3-answer.md:1733 | 사실 | "README 의 '변종 25개 중 넷이 안 잡혔다' 표가 이 넷이다" → 그 표는 앞의 둘(랭크 상한 · `zeros > 0`)에 "샤드별 스케치 없이 바로 넣기" 와 "레지스터 번호를 하위 p비트로"(동치)를 더한 넷이라고 고침 | 원본 과제 README 의 표 네 줄. 앞 문장이 센 넷(11번 · 18번 · 여기 · 둘 더)과 표의 넷이 다르다 | 고침 |
| 2-summary.md:14 · 532, 3-answer.md:1848 | 질문정답 | "스케치 (CMS / HLL) … 답 = 어림값, 틀려도 한 방향(>= 실제)" · "① 답이 위로만 틀려도 되는지" · 정답 15 "답이 위로만 틀려도 되는가" → 한 방향은 CMS 뿐이고 HLL 은 위아래로 틀린다고 밝힘("답이 어림값이어도 되는지") | 같은 정답의 4번: "HyperLogLog 는 이 성질이 없다 — 조화평균 추정치는 위로도 아래로도 틀린다", 10번 표: "오차 … 양쪽으로. 표준 오차 1.04/sqrt(m)". 글의 실측도 1000개 → 995(아래) · 100,000개 → 101,347(위)다 | 고침 |
| 3-answer.md:642 | 이해 | "(`\|A\|=101,347` 처럼 위로도, 링크 오차로 아래로도)" → "(8번의 `\|A\|=101,347`(실제 100,000) 처럼 위로도, 7번의 995(실제 1000) 처럼 아래로도)" | "링크 오차" 는 글 어디에도 풀이가 없는 깨진 낱말이다. 아래로 틀린 예는 같은 정답 7번의 경우 B 다 | 고침 |
| 3-answer.md:1141 | 이해 | "11,822 배 틀리던 것이 정확히 10 이 된다. 1,182배 개선이다" → "10 을 11,822 라 하던(1,182배 틀리던) 것이 정확히 10 이 된다" | 11,822 는 배수가 아니라 추정치다. 11,822 / 10 = 1,182 | 고침 |
| 3-answer.md:1612 | 이해 | "5번의 실측으로 보면 평균 초과분이 314 여야 할 것이 400 이 된다" → 314 는 행 7개의 값이라고 밝히고 "행 1개의 400 쪽으로 돌아가는 셈" 으로 | 5번의 실측은 "행 1개 400 · 행 7개 314" 다. 이 절은 d = 5 를 말하고 있다(같은 조건으로 다시 재면 행 5개는 326 이다 — 글에는 넣지 않았다) | 고침 |
| 3-answer.md:1815 | 이해 | "… 압축 효과가 줄고, 긴 고유 접미사가 많으면 크게 준다" → "… 노드 수가 크게 줄어든다" | "효과가 줄고 … 크게 준다" 는 무엇이 주는지 읽히지 않는다 | 고침 |
| 2-summary.md:630 · 636–639, 3-answer.md 의 코드 머리 | 구조 | 저장소 밖 절대 경로(앞선 묶음과 같은 꼴) | 공개 저장소 | 제안 |
| 2-summary.md:523, 3-answer.md:1843 | 사실 | "BigQuery(`APPROX_COUNT_DISTINCT`, HLL++)" | BigQuery 문서의 근사 집계 함수 쪽은 `APPROX_COUNT_DISTINCT` 가 HLL++ 라고 적지 않는다("To specify precision with sketches, use … HyperLogLog++ functions"). 같은 알고리즘인지 문서로 확인하지 못했다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): RedisBloom `src/cms.c` 의 `CMS_DimFromProb` — `*width = ceil(2 / error); *depth = ceil(log10f(delta) / log10f(0.5));`. ClickHouse 문서 — `uniq` "uses an adaptive sampling algorithm", `uniqCombined` "a combination of three algorithms: array, hash table, and HyperLogLog with an error correction table", `uniqHLL12` "using the HyperLogLog algorithm". 원본 과제의 `impl/CountMinSketch.java` 35 · 46행, README 의 "96개 중 90개" · "2929배" · 안 잡힌 변종 넷.
- 다시 돌린 것(JDK 21 로 원본 과제의 구현을 컴파일): `heavyHitters` 추적 `[{7,5},{5,4},{1,3}]`, 40만 스트림의 40,125, 샤드 여덟의 166,620, `indexes(7 · 16 · 0)` = `[7,1,1]` · `[7,9,1]` · `[7,4,1]` 과 추정 3 · 5 · 2(행 1개면 10), `mix64(50)` 의 비트와 랭크 9, 10개를 넣은 레지스터 표와 분모 16377.751953125 · raw 11,822, 빈 스케치 raw 11,817, 1000개의 zeros 15,419 · raw 12,299 · 추정 995, p=10 에 2만 개의 zeros 0, 포함배제 표 네 줄(50,425 · 5,502 · 983 · 820)과 겹침 0 의 801, 독 짝의 `0x00000000ABCDEF01` 과 `[1,2,3,4,5]`, 2719 x 5 = 108,760 바이트, 행 1개 400 · 행 7개 314. 손으로 센 것: 폭 · 깊이 표 열 줄, 메모리 배분 표(55.6% · 0.0025% · 117.7배), 비율 표(6.1 · 24 · 244 · 2,441 · 2,929.7), 588배 · 2,930배.
- 갈래별 수: 사실 7 · 질문정답 1 · 낡음 0 · 이해 4 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 20-radix-trie

본 것: `2-summary.md` 542줄 · `1-question.md` 33줄 · `3-answer.md` 2,113줄 = 2,688줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:119 | 사실 | "자식이 하나뿐인 통과점(o, m, a, l, u ...)" → "(r, o, a, l, u ...)" | 바로 위 그림 [A] 에서 `m` 은 `a` 와 `u` 로 갈라지는 갈림길이다. 자식이 하나뿐인 것은 `r` · `o` · `a` · `l` · `u` 다 | 고침 |
| 3-answer.md:465–468 | 사실 | "압축 불변식 덕에 그런 노드는 아래에 키가 최소 2개 있으므로, 지나친 갈림길 수는 담은 키 수를 넘지 않는다" → 한 키까지의 길에 놓인 노드 수는 그 키의 길이를 넘지 않아 O(k·L) 에 든다고 고치고, 앞의 단정은 성립하지 않는다고 반례를 적음 | `b, ab, aab, aaab, aaaa` 를 넣으면 모양이 `a → a → a → {a*, b*}` 다(원본 과제의 구현으로 확인). `autocomplete("", 1)` 은 값 없는 갈림길 셋을 지나 키 하나를 담는다 — 3 > 1 | 고침 |
| 3-answer.md:1078–1080 | 사실 | "리눅스 `fib_trie` 는 … '건너뛸 비트 수'만 정수로 들고, 실제 비트는 키에서 읽는다 … 건너뛴 구간이 실제로 맞는지를 잎에서 한 번 더 확인해야 한다" → 노드마다 키(`t_key key`)와 `pos` · `bits` 를 들고, 건너뛴 비트의 어긋남을 내려가는 노드마다 XOR 한 값으로 확인한다고 고침 | 리눅스 v6.6 `net/ipv4/fib_trie.c`: `struct key_vector { t_key key; unsigned char pos; unsigned char bits; unsigned char slen; … }`, `fib_find_node` 와 `fib_table_lookup` 의 주석 "if (index >= (1ul << bits)) we have a mismatch in skip bits and failed" | 고침 |
| 2-summary.md:409 | 질문정답 | HTTP 라우터 줄에 "(이 노트로 치면 `get` 하강의 변형이다)" 를 더함 | 질문 13(C2)이 "각각 이 노트의 어떤 메서드에 대응하는가" 를 묻고 정답이 "`get`의 변형" 이라 하는데, 정리 글은 리눅스(`RoutingTable`) · etcd(`keysWithPrefix`)만 메서드를 적고 HTTP 라우터에는 적지 않았다 | 고침 |
| 2-summary.md:511 · 517–520, 3-answer.md 의 코드 머리 | 구조 | 저장소 밖 절대 경로(앞선 묶음과 같은 꼴) | 공개 저장소 | 제안 |
| 3-answer.md:1671–1674 | 사실 | 글이 스스로 "README 는 구조 테스트 3개가 깨진다고 적지만 복제해 돌리면 4개" 라고 적은 곳 | 병합을 뺀 변종의 모양(`[0:, 1:r, 2:ub, 3:ic, 4:undus*]`)과 6000스텝 뒤의 수(690 대 703 · 위반 13)는 다시 돌려 같았다. 테스트 묶음 자체는 돌리지 않아 3 과 4 가운데 어느 쪽인지는 가리지 못했다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): `fib_trie.c` 머리의 "IP-address lookup using LC-tries. Stefan Nilsson and Gunnar Karlsson". httprouter README: "it is basically a *compact* prefix tree (or just Radix tree)". gin README: "It uses a custom version of HttpRouter". etcd `server/storage/mvcc/index.go` 의 `tree *btree.BTree[*keyIndex]`. Redis `src/stream.h` 의 `rax *rax; /* The radix tree holding the stream. */`. 원본 과제 README 의 "94개 중 92개" · "94개 중 18개" · "구조 테스트 3개뿐(94개 중 91개 통과)" · 한계 표(60/3 · 27/13 · 13/8 · 26/26).
- 다시 돌린 것: ROMAN 일곱의 노드 누계 1 · 3 · 5 · 7 · 9 · 11 · 13 과 모양(`romanShape`), `autocomplete(t, "rub", 3)` = `[rubens, ruber, rubicon]`, 무작위 2000개의 노드 740 · 키 689, `add("10.1.2.3/16")` 뒤 `add("10.1.0.0/16")` 의 `size()` 1 과 덮어쓰기. 손으로 센 것: 09번식 누계 6 · 8 · 12 · 17 · 18 · 22 · 27, 간선 글자 합 27, car … dog 의 13 대 8, 528 글자, 2n − 1.
- 갈래별 수: 사실 3 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 21-suffix-array

본 것: `2-summary.md` 630줄 · `1-question.md` 35줄 · `3-answer.md` 1,968줄 = 2,633줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:180–181 | 사실 | "임계점은 n = 65,536 부근 — n*(n+1) 이 2^32 를 넘는 순간이다" → "n = 46,341 — n*(n+1) 이 int 최댓값 2^31 - 1 을 넘는 순간이다(46340 x 46341 = 2,147,441,940 은 담기고 46341 x 46342 = 2,147,534,622 는 넘친다)" | `int` 는 2^31 - 1 = 2,147,483,647 을 넘으면 넘친다. n 이 46,341 ~ 65,535 일 때도 곱이 음수로 접혀 이미 틀린다 | 고침 |
| 3-answer.md:469 | 사실 | `a@aa` 표의 순위 3 줄 "sa 2 · 접미사 `a@`" → "`aa`" | `a@aa` 의 자리 2 에서 시작하는 접미사는 `aa` 다(다시 돌려 sa = [1, 3, 0, 2] · lcp = [0, 0, 1, 1]) | 고침 |
| 3-answer.md:275 | 사실 | "(2,5) anana vs nana = 0   min(3,0,0,2)" → "min(0,0,2)" | 같은 절의 식 `LCP(sa[i], sa[j]) = min(lcp[i+1], …, lcp[j])` 로 (2,5)는 lcp[3] · lcp[4] · lcp[5] = 0 · 0 · 2 다. lcp[2] = 3 은 들지 않는다 | 고침 |
| 3-answer.md:1455 | 사실 | "글자 하나가 바뀌면 그 뒤 모든 접미사의 내용이 바뀌고" → "그 자리나 그 앞에서 시작하는 모든 접미사" | 같은 절의 그림: "위치 3 의 'a' 를 바꾸면 ana · anana · banana · nana 네 접미사가 동시에 바뀐다"(시작 자리 3 · 1 · 0 · 2). 13번 답의 그림도 "그 앞 모든 접미사" 다 | 고침 |
| 3-answer.md:1906–1908 | 사실 | 스파스 테이블 그림의 풀이 "위치 하나가 log n 개 구간에 들어 있고 … 고쳐야 할 곳이 정해지지 않는다" → "층 k 마다 최대 2^k 개 구간에 들어 있다(그림은 층마다 하나씩만 그렸다 — 다 합치면 O(n) 칸) … 고칠 칸이 n 에 비례한다" | 스파스 테이블은 모든 시작 자리에 길이 2^k 칸을 둔다 — 자리 i 를 덮는 층 k 의 칸은 시작 자리가 i − 2^k + 1 … i 인 것들이다. 22-sparse-table 정답 9번: "층 k 에는 그 값을 포함하는 칸이 최대 2^k 개다" | 고침 |
| 2-summary.md:475 · 579, 3-answer.md:1966 | 사실 | "부분 문자열 수 49억" · "정답은 약 49억" → "최대 약 50억"(475) · "약 50억(테스트의 무작위 입력에서 4,999,299,684)"(579 · 1966) | 같은 정답 1번: "`hundredThousand` 는 무작위 10만 입력에서 답이 `4,999,299,684` 라고 못 박고" — 49.99억이다 | 고침 |
| 3-answer.md:86 | 이해 | "이미 있음: na, n?" 와 그 아래 "^ 정확히는 "n", "na" 두 개다" 한 줄 → "이미 있음: n, na" 한 줄 | 풀이를 적다 만 줄과 그것을 바로잡는 줄이 같이 남아 있었다 | 고침 |
| 2-summary.md:399 | 이해 | "(… 사전순으로 더 가까우니 겹침이 더 길다)" → "겹침이 그보다 짧지 않다" | 같거나 길다(h − 1 이상)가 맞다 — 정답 8번이 "공유가 h-1 이상이다" 로 적는다 | 고침 |
| 3-answer.md:1882–1883 | 문장 | 삼각형 표의 아래 두 줄이 칸이 밀려 "O(1)    불가능 O(n log n)" 으로 붙어 있던 것을 머리 줄에 맞춤 | 글자는 그대로다 | 고침 |
| 2-summary.md:598 · 604–607, 3-answer.md 의 코드 머리 | 구조 | 저장소 밖 절대 경로(앞선 묶음과 같은 꼴) | 공개 저장소 | 제안 |
| 3-answer.md:1597 | 사실 | "SA-IS … 현재 실무 접미사 배열 라이브러리의 기본값이다" | 넓은 단정이다. 1차 출처를 열지 않았다 | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 원본 과제 README 의 "90개 중 83개" · "35개" · "22개" · "5개" · "4개" · "33번" · "7,412,860번" · "정렬 11번", 예외 문장 둘("빈 패턴은 모든 자리에 있으므로 질문이 되지 않는다" · "구분자로 쓰는 \u0001 이 입력에 들어 있다").
- 다시 돌린 것: banana 의 sa · rank · lcp 와 배가법 두 라운드, Kasai 의 글자 비교 5회, `abcabdbc` 의 sa · lcp 와 답 "ab", `aaa` 와 `a@aa` · `a@a@` 의 sa · lcp, `ab` x 1000 의 7,412,860 과 11 라운드, `a` x 2000 의 lcp 합 1,999,000 · 비교 1,999 · 11 라운드(`a` x 1000 은 10), `find("a")` = [1, 3, 5] 와 찔러보기 6회, 작은 예 여섯(15 · 53 · 54 · 7 · 9 · 12), "anana" · "a". 손으로 센 것: 100000 x 100001 의 넘침(1,410,165,408 → 705,082,704), 범위 밖을 0 으로 본 `aaa` 의 sa [2, 0, 1], 묶지 않은 순위 [3, 1, 4, 2, 5, 0]. 작은 스크립트로 본 것: Kasai 에서 h 가 늘어난 총량이 n 을 넘는 입력이 있는지 — 길이 12 까지의 두 글자 문자열 전부와 무작위 600개에서 한 번도 넘지 않았다("최대 n 번 늘고" 는 그대로 두었다).
- 돌리지 못한 것(글의 값을 그대로 둠): 무작위 1,951개 · 347쌍 · 1,678쌍의 변종 대조, 길이 10만의 구축 시간.
- 갈래별 수: 사실 6 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 1 · 구조 제안 1 · 확인하지 못함 1.

### 22-sparse-table

본 것: `2-summary.md` 634줄 · `1-question.md` 34줄 · `3-answer.md` 1,010줄 = 1,678줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:567, 3-answer.md:999 | 사실 | "`table[k][i]`는 한 원소를 덮는 칸이 층마다 하나씩 있어" → "한 원소를 덮는 `table[k][i]` 칸이 층 k마다 최대 2^k개 있어" | 같은 정답 9번: "한 원소가 층마다 여러 칸에 들어가 있기 때문이다 — 층 k 에는 그 값을 포함하는 칸이 최대 2^k 개다". 정리 글의 표로 세어도 자리 3 은 k = 2 에서 `table[2][0..3]` 네 칸에 든다. 정답 16 은 한 문장 안에서 "층마다 하나씩" 과 "여러 칸" 을 같이 적고 있었다 | 고침 |
| 3-answer.md:167 | 사실 | "n = 1,000 이면 접근 1 도 최악 `1000 x 500 = 50만` 번" → "최악(k = 500) `501 x 500 ≈ 25만` 번" | 같은 절의 식 `(n - k + 1) x k` 와 "k = n/2 일 때 최악이라 n^2/4 규모" — 1000^2 / 4 = 25만이다 | 고침 |
| 3-answer.md:175 | 사실 | "n = 1억이면 접근 3 의 표는 `28 x 10^8` 칸" → "`27 x 10^8` 칸" | floor(log2 10^8) = 26 이라 층이 27 이다. 같은 정답 2번의 "n = 1억이면 표가 27 x 10^8 칸" 과 어긋나 있었다 | 고침 |
| 3-answer.md:43 | 사실 | "04-queue-deque/README.md 68~70줄" → "67~69줄 — 거기서는 최댓값 판 `slidingWindowMax` 다" | 원본 과제의 그 README 67행이 "문제 2번이 함정입니다. `slidingWindowMax` 에 100만 x k=5만 시간 제한이 있습니다" 다(4.75e10 은 72행) | 고침 |
| 2-summary.md:600 · 606–609, 3-answer.md:43 | 구조 | 저장소 밖 절대 경로(앞선 묶음과 같은 꼴) | 공개 저장소 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): 원본 과제 README 의 "90개 중 89개" · "41개" · "87개" · "12개" · "그 하나만" · "18배" · "40,974번", 다른 주제 README 를 줄 번호로 든 곳(11번 58 · 64, 13번 78 ~ 84, 16번 83, 18번 56 · 62, 20번 89, 21번 80, 22번 14 · 93 ~ 99, 23번 6), `impl/SparseTable.java` 의 46 ~ 50 · 83 ~ 86행, 테스트의 `37_798` · `40_974` · `53_248` · `2080` · `{100, 7, 896}`.
- 손으로 다시 센 것: 예 배열 `5 2 9 1 7 4 6 3` 의 `table[1]` · `table[2]` · `table[3]`, Disjoint 표의 세 층(17 12 10 1 7 11 17 20 · 7 2 9 10 11 4 6 9)과 `query(1, 6)` = 29, 슬라이딩 윈도우와 덱의 추적, 전처리 combine 수(n = 16 은 38 · n = 4096 은 40,974 · n = 20만은 3,137,875), 81,950,000 과 1,907배, 손익분기 2,290, 합으로 만든 표의 2 · 10 · 8, 메모리(n = 8 · 16 · 1000 의 32 · 80 · 10,000, 1,000만의 1.92GB, 100만의 160MB), `log[to - from]` 변종이 덮는 까닭.
- 갈래별 수: 사실 4 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 묶음 05 합계

본 줄 9,963. 고침: 사실 20 · 질문정답 2 · 낡음 2 · 이해 6 · 문장 1(= 31). 구조 제안 5 · 확인하지 못함 4. 질문의 글을 고친 곳 없음. 문장은 읽으며 다듬을 곳을 찾았으나 뜻을 바꾸지 않고 손댈 곳이 표의 줄맞춤 하나였다. 받아 둔 출처 원문(Dostoevsky 논문 · RocksDB wiki 와 헤더 · Cassandra 문서 · RedisBloom `cms.c` · Redis `hyperloglog.c` · ClickHouse · BigQuery · Spark · Trino 문서 · 리눅스 `fib_trie.c` · httprouter README · etcd `index.go`)은 저장소에 싣지 않았다.

### 묶음 05 의 출처 대조 (2026-12-23)

고친 31 곳을 출처를 새로 받거나 다시 계산해 맞대었다. 고치기 전 문장이 틀렸다는 판정은 모두 맞았고, 새로 쓴 문장 셋을 바로잡았다(위 표에도 반영).

- 21-suffix-array 3-answer.md:1908 — "고칠 칸이 표의 큰 부분이다" → "고칠 칸이 n 에 비례한다". 가운데 원소를 덮는 칸을 세면 n = 16 에서 54칸 가운데 16칸(30%)이지만 n = 100만에서는 18,951,445칸 가운데 1,000,000칸(5%)이다. 바로 윗줄의 "다 합치면 O(n) 칸" 과도 맞는다.
- 21-suffix-array 2-summary.md:475 — "부분 문자열 수가 약 50억" → "최대 약 50억". 같은 10만 글자라도 `a` 만 이어지면 답이 100,000 이다(원본 과제의 테스트 `hundredThousand`).
- 20-radix-trie 3-answer.md:1081 — 주석이 있는 함수의 이름 `fib_find` → `fib_find_node`·`fib_table_lookup`. v6.6 소스에서 "mismatch in skip bits" 는 이 두 함수에만 있다.
- 원본 과제의 구현을 컴파일해 돌린 것: 19 의 레지스터(랭크 1 이 6개 · 2 가 3개 · 9 가 1개)와 분모 16377.75 · 16370.31 · 16364.00, 1000개의 추정 995 · 10만 개의 101,347, 20 의 반례 모양과 세 단어의 노드 5개, 21 의 `a@aa` · banana 의 sa · lcp 와 4,999,299,684, `int` 넘침의 첫 n = 46,341.
- 새로 받은 것: 리눅스 v6.6 `fib_trie.c`, Redis 7.4 `hyperloglog.c`, Spark SQL 함수 목록, Presto · Trino 의 집계 함수 문서. 19-lsm-merge-model 의 두 줄은 커밋 d7fc2deb 의 앞뒤와 맞대었다.

### 다음 묶음이 알아야 할 것 (묶음 05)

- **손계산 블록의 "몇 개 x 값" 줄을 바로 위 표와 맞대어 센다.** 표는 맞고 그것을 옮긴 셈 줄만 틀린 곳이 있었다(랭크 1 이 6개인데 5개로 셈). 같은 블록의 "합계" 가 표와 맞으면 가운데 줄이 틀린 것이다.
- **같은 수가 한 글 안에서 두 번 나오면 둘을 맞대어 본다**(1억의 층 27 대 28 · 최악 n^2/4 대 "1000 x 500" · 정답 4,999,299,684 대 "약 49억"). 원본 과제 README 의 어림을 그대로 옮긴 수가 본문의 계산과 어긋난다.
- **"내 추론" 이라고 단 일반화 문장은 작은 반례를 찾아 본다.** 실제 시스템을 든 추론(`fib_trie` 가 무엇을 드는가 · Redis HLL 의 sparse 가 무엇인가)은 소스 머리 주석 한 대목으로 가려진다.
- `int` 넘침의 임계를 적은 곳은 2^31 − 1 로 다시 센다(2^32 로 적은 곳이 있었다).
- 한 구조의 성질을 다른 주제의 글이 다르게 적은 곳이 있다(스파스 테이블에서 한 원소를 덮는 칸의 수 — 21번 · 22번의 정리 글은 "층마다 하나", 22번 정답 9번은 "층 k 마다 최대 2^k"). 뒤 주제(23-splay-tree 부터)가 앞 주제를 요약한 문장은 앞 주제의 정답과 맞대어 본다.
- 원본 과제를 "원본" 이라 부르며 그 흠을 짚는 "참고" 줄은 이 저장소의 원본 글이 그 사이 고쳐졌는지 `git log` 로 본다(19-lsm-merge-model · 묶음 01 의 01 번과 같은 꼴).

## 묶음 06 (2026-12-23)

기준 `origin/main` a6b11ef7(앞선 묶음의 커밋 위에서 이어 함). 이 다섯 주제에는 `4-study.md` 가 없어 세 파일씩 보았다. 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과, `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같음), 영역 표 생성기 `--check` 통과. 원본 과제의 구현(23 · 24 · 25-spatial · 26)은 JDK 21 로 그대로 컴파일해 작은 측정 코드로 돌렸다(저장소에 싣지 않았다). 25-ring-buffer 의 실험은 Docker 를 쓰지 못해 다시 돌리지 않았고, 출력과 해석의 수가 맞는지만 읽어서 대조했다.

### 23-splay-tree

본 것: `2-summary.md` 624줄 · `1-question.md` 33줄 · `3-answer.md` 935줄 = 1,592줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:178, 3-answer.md:213 | 사실 | "30 이 두 칸 내려가고 (그 아래에 있던) 25, 35 가 한 칸씩 올라온다" → "30 이 두 칸 내려가고, 찾는 키 10 아래에 있던 5 는 두 칸 · 15 는 한 칸 올라온다" | 바로 위 그림으로 깊이를 세면 25 는 2 → 3, 35 는 1 → 3 으로 내려간다. 올라오는 것은 5(3 → 1)와 15(3 → 2)다. 부모 먼저 순서(대조군)에서는 15 가 3 에 그대로 남으므로, 두 순서가 갈리는 자리도 15 다 | 고침 |
| 3-answer.md:538–545, 576 | 사실 | "`splay` 가 목표 깊이만큼 프레임을 쌓는다 · n 개의 프레임 · 20만 프레임" → "깊이에 비례 · 한 번의 호출이 두 층을 내려가므로 약 n/2 개 · 약 10만 프레임", 스택 프레임 풀이의 예도 `height`(층마다 하나)와 `splay`(두 층에 하나)를 가려 적음 | 원본 과제 `impl/SplayTree.java` 의 재귀가 `h.left.left = splay(h.left.left, key)` 꼴이다(같은 글의 정리 글도 "재귀로 두 층씩 내려가는 것"이라 적는다) | 고침 |
| 3-answer.md:752–756, 935 | 사실 | `SplayTreeSet.add` 변종에서 "같은 것: 회전 수 — 이어지는 `put` 의 splay 는 `cmp == 0` 에서 곧장 반환" → 같은 것은 반환값과 키, 두 배는 새 키의 내려가는 횟수, 회전 수는 정렬 순서로 넣을 때만 같다고 고쳐 적음 | 키가 이미 있으면 변종은 `put` 을 부르지 않고, 없으면 뿌리에 온 것은 이웃이라 `cmp == 0` 이 아니다. impl 로 재면 0..4999 의 임의 키 2만 번(`Random(42)`)에서 회전 301,096 대 341,999, 0..4999 를 순서대로 넣으면 0 대 0 이다. README 의 "답도 회전 수도 같고" 는 정렬 입력에서만 맞는다 | 고침 |
| 3-answer.md:287 | 문장 | "키 1은 깊이 5에서 3으로 … 내려왔다" → "얕아졌다" | 깊이가 줄어 위로 올라온 것을 "내려왔다" 고 적어 방향이 거꾸로 읽혔다 | 고침 |
| 2-summary.md:529 · 591 · 597–600 | 구조 | 저장소 밖 절대 경로(앞선 묶음과 같은 꼴) | 공개 저장소 | 제안 |
| 2-summary.md:503 | 확인하지 못함 | FreeBSD `vm_map` 이 스플레이 트리를 쓴다는 것은 지금의 `sys/vm/vm_map.c`(`vm_map_splay_*`)로 확인했다. "freebsd-hackers 2010 논의" 는 열지 못했다 | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 누적 회전 표(58 · 138 · 302 · 638 · 1,312 · 5,259 대 135 · 527 · 2,079 · 8,255 · 32,895 · 500,499)와 n = 16 의 조회마다 회전 수, 2000개 뒤 `get(0)` 의 높이 1001 · 회전 1999, 501 · 502 · 252 와 누적 999 · 1,001 · 1,252, zig-zig 순서를 뒤집은 변종의 1000/1000/501 · 500,499 · 높이 2000 · 조회당 51.5("50 규모"), 테스트 34개(7 + 14 + 3 + 10), `impl/SplayTree.java` 283줄 · `splay` 49줄, `@Timeout(25)`, `SortedTree` 의 주석, GCC `libiberty` · `libgomp` 의 `splay-tree.c`.
- 스택 넘침의 임계(1만 4천 / 1만 6천)는 원본 README 가 그 기계에서 잰 값이다. 이 PC 의 JDK 21 기본 스택에서는 `get(0)` 이 2만까지 되고 3만에서 넘쳤다 — 글이 "스택 크기에 따라 다르다" 고 이미 적고 있어 그대로 두었다.
- 갈래별 수: 사실 3 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 1 · 구조 제안 1 · 확인하지 못함 1.

### 24-lsm-tree

본 것: `2-summary.md` 730줄 · `1-question.md` 35줄 · `3-answer.md` 1,262줄 = 2,027줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:973 | 사실 | "부분 compaction 을 반복하면 … 누적 쓰기 증폭이 커진다 — 7번의 80,300 이 그 누적이다" → "어느 쪽이든 자주 되풀이하면 … 7번의 80,300 은 전체 compaction(`compact()`)을 100개마다 되풀이한 누적이다" | 원본 과제의 `SpaceAmplificationTest.compactionCostsWrites` 는 `eager.compact()` 를 부른다(전체). 같은 정답 7번도 "100 개마다 compact()" 라고 적는다 | 고침 |
| 3-answer.md:1172, 1174 | 사실 | 15번과 견준 표의 "층 수만큼 (최대 10번)" · "옛 판본이 쌓임 (최대 100배)" → "(10장이면 최대 10번)" · "(100번 갱신하면 최대 100배)" | 10 과 100 은 그 실험의 장 수와 갱신 횟수다. 구조의 상한이 아니다(200번 갱신하면 최대 200배 — memtable 이 갱신을 흡수하면 그보다 작다) | 고침 |
| 3-answer.md:65 | 질문정답 | 질문 1의 "수십~수백 배" 가 HDD 기준이라는 한 줄을 정답에 덧붙임 | 정리 글 630행의 정정("수십~수백 배는 HDD 기준 · SSD 는 격차가 훨씬 작다")과 정답 14번은 이미 그렇게 적는데 정답 1번만 질문의 전제를 그대로 받고 있었다 | 고침 |
| 3-answer.md:1150 | 이해 | "커버리지 100% 여도 이 두 줄은 실행된다 — 실행되지만 `h2 == 0` 가지가 안 타는 것이다" → "`if (h2 == 0)` 의 비교는 호출마다 실행되지만 그 안의 `h2 = 1` 은 한 번도 실행되지 않는다. 줄 커버리지로 재든 분기 커버리지로 재든 그 가지는 0% 로 남는다" | `h2 = 1` 줄이 실행되지 않으면 줄 커버리지가 100% 일 수 없어 앞 문장이 스스로 어긋났다 | 고침 |
| 1-question.md:8 | 구조 | 질문 1의 "순차 쓰기가 임의 쓰기보다 수십~수백 배 빠른 이유는 SSD 에서 무엇 때문인가" 는 정리 글의 정정과 어긋나는 전제를 담고 있다 — "SSD 에서 작은 임의 쓰기가 불리한 이유는" 쯤으로 고치는 안 | 질문의 글이라 고치지 않았다(정답 쪽에 한정을 덧붙임) | 제안 |
| 2-summary.md:695 · 701–704 | 구조 | 저장소 밖 절대 경로 | 공개 저장소 | 제안 |
| 2-summary.md:694 | 확인하지 못함 | "`18-lsm-tree` (선행 `22`, `20` …)" 의 선행 번호 — 생성된 영역 표에는 선행 칸이 없어 맞대지 못했다(23 · 25 · 26번의 같은 줄도 같다) | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 5,500 · 1,051 · 955 · 1,030, 959비트 · 해시 7개 · 키당 9.59비트(1000만 키 약 12MB · 0.1% 는 약 14.4비트), 14,780 = 110 + 1,170 + 13,500, F_1 = 1,280 과 C_1 ~ C_10 의 합 80,300, 95,080 과 6.43배, 임계 4 의 136바이트 · 임계 4096 의 48장, tombstone 9바이트, 대조 테스트의 임계 4종과 연산 비율(45 · 23 · 22 · 5 · 3 · 2), `Resurrection` 의 다섯 케이스, 금지 접두사 목록, 테스트 주석을 옮긴 따옴표들, 예외 메시지, 72개 중 65개.
- 받아서 맞댄 출처: RocksDB wiki 「Write Stalls」(L0 파일 수 · 대기 중 compaction 바이트 · memtable 수) · 「MemTable」("Default: SkipListFactory" · concurrent insert), LevelDB `db/memtable.h`(`SkipList`), Kafka `docs/design/design.md`("A message with a key and a null payload will be treated as a delete from the log … tombstone").
- 갈래별 수: 사실 2 · 질문정답 1 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 25-ring-buffer

본 것: `2-summary.md` 422줄 · `1-question.md` 18줄 · `3-answer.md` 75줄 = 515줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:211 | 이해 | "위 실험 코드는 패딩을 하지 않았다" → "아래 실험 코드는 …" | 가리키는 `SpscBench.java` 는 바로 다음 절에 나온다. 그 위에는 SPSC 실험이 없다 | 고침 |
| 2-summary.md:336 | 이해 | "1절 실험의 `SeqRing.put`과 같은 방식이다" → "`RingFull.java` 실험의 `SeqRing.put`과 …" | 동작 · 원리 1절에도 적용 1절에도 실험이 없다. 실험 목록은 `RingFull.java` 에 "거부 vs 덮어쓰기" 가 있다고 적는다 | 고침 |

- 받아서 글자 그대로 맞댄 것(모두 맞음): 리눅스 `Documentation/core-api/circular-buffers.rst`("the buffer is full when the head pointer is one less than the tail pointer" · head = 생산자 · "Measuring power-of-2 buffers"), `include/linux/io_uring_types.h`(`struct io_uring { u32 head; u32 tail; }` · `sq_ring_mask, cq_ring_mask`), OpenJDK 21u `ArrayBlockingQueue.java`(`if (++putIndex == items.length) putIndex = 0;` · `count` · `notEmpty` · `notFull`) · `ForkJoinPool.java`("roughly similar … Chase and Lev"), Logback 매뉴얼("By default, queueSize is set to 256" · "20% capacity remaining" · "block on appending to a full queue rather than losing the message"), Disruptor 논문("A bit mask of size minus one" · "independent, but concurrently written, variables do not share the same cache-line" · 표 2 의 5,339,256 / 25,998,336), Michael–Scott 1996("restricts concurrency to a single enqueuer and a single dequeuer"), RFC 9293 §3.8.3.
- 다시 센 것: N = 6 마스크의 칸 분포 [16, 16, 0, 0, 14, 14], 순진한 링의 `[5, 6]`, `int` 넘침 줄의 `& 7` · `% 6` · `tail - head = 3`, 125만 바퀴, 292년, 세 열의 범위(512~909 · 1205~2271 · 7025~8191)와 "3배 이상", 유실 비율 43~52%.
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 0 · 확인하지 못함 0.

### 25-spatial-index

본 것: `2-summary.md` 880줄 · `1-question.md` 27줄 · `3-answer.md` 727줄 = 1,634줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:177–178, 256 | 사실 | "트리 높이는 log2(4000) = 약 12다. 45.7 ≈ 12 + 10 + 24" · "높이 12짜리 트리를 내려갔다 올라오며" → 균형이면 약 12 이고 이 테스트의 트리는 높이 26 이라고 밝히고, 근거 없는 세 수의 분해를 뺌 | `PruningTest` 의 `kdOf` 는 임의 순서의 점 4000개를 하나씩 넣는다(일괄 구축이 아니다). impl 로 재면 높이가 26 이다 | 고침 |
| 3-answer.md:377 | 사실 | "높이가 2,044인 트리든 11층짜리 균형 트리든" → "순차 삽입으로 높이가 368이 된 트리든 …" | 같은 테스트의 `circle(1_000_000, 256)` 을 impl 에 넣어 재면 점 2,044개 · 순차 삽입 높이 368 · 일괄 구축 높이 11 · 방문은 둘 다 2,044 다 | 고침 |
| 3-answer.md:412–413 | 사실 | "모든 분할선까지의 `gap`은 최대 4000 … 모든 노드에서 조건이 참" → `gap` 최대 4000 은 x 분할선에 한정하고, y 분할 층은 `gap * gap` 이 10^12 이지만 r 이 그보다 커서 역시 참이라고 덧붙임("모든 노드에서 조건이 참" 은 그대로 둠) | 질의점이 (1001, 1,000,000) 이라 y 로 가르는 층의 `gap` 은 4000 이 아니라 100만이다. impl 의 조건을 세면 y 층 1,126번 · x 층 874번이 모두 참이다 | 고침 |
| 3-answer.md:424 | 사실 | "log2(2000)이 약 11이니 높이의 두세 배 수준" → "그 두세 배 수준" | 그 트리의 높이는 impl 로 재면 45 다(y 층이 통과 층이라). 30 은 log2 n 의 두세 배이지 높이의 두세 배가 아니다 | 고침 |
| 3-answer.md:513 | 사실 | "순서를 섞으면 높이가 1000에서 20 아래로 떨어진다" → "흩어진 순서로 넣으면 높이가 1000이 아니라 22다" | `shuffledInsertIsFine` 의 점 집합을 impl 에 넣으면 높이 22 다(테스트는 `< 40` 만 본다) | 고침 |
| 3-answer.md:547 | 사실 | 비교 표의 `KdTree.build` 삽입 비용 "못 한다(일괄 전용)" → "지을 때는 일괄, 지은 뒤 `insert`는 O(높이)" | `build` 가 돌려주는 것은 보통의 `KdTree` 라 `insert` 가 된다. 같은 정답도 "그 뒤에 `insert`를 하면 다시 깨진다" 고 적는다 | 고침 |
| 3-answer.md:580 | 사실 | "README가 세 가지를 적어 두었다 — 정적으로 쓰거나, 주기적으로 재구축하거나, 그냥 안 지운다" → "적어 둔 것은 둘이다 — 정적으로 쓰거나, 주기적으로 재구축한다" | 원본 README: "실무에서도 대개 정적으로 쓰거나 주기적으로 재구축합니다" | 고침 |
| 3-answer.md:600 | 사실 | "PostGIS의 GiST 인덱스도 대량 삭제 후에는 REINDEX를 권한다" → "PostgreSQL 문서(「Routine Reindexing」)도 B-tree가 아닌 인덱스(PostGIS가 쓰는 GiST 포함)는 부풀기가 잘 연구되지 않았으니 크기를 주기적으로 지켜보라고 적는다" | <https://www.postgresql.org/docs/current/routine-reindex.html> — "The potential for bloat in non-B-tree indexes has not been well researched. It is a good idea to periodically monitor the index's physical size when using any non-B-tree index type." 주기적 재색인을 권하는 문장은 B-tree 의 쓰임새에 붙어 있다. PostGIS 문서의 인덱스 절에도 그런 권고가 없다 | 고침 |
| 3-answer.md:35 | 이해 | "(10, 50)과 (10, 51)은 … 해시값이 1 차이라 어느 버킷에 떨어질지는 사실상 무관하다" → "이 값은 거리를 담지 않는다 — 310쯤 떨어진 (0, 310)과 (10, 0)은 해시값이 310으로 같고 …" | `31 * x + y` 에서 해시값이 1 차이라는 것은 "가깝게 놓인다" 쪽의 예라 문장의 결론과 맞지 않았다. 31·0 + 310 = 31·10 + 0 = 310 | 고침 |
| 2-summary.md:816, 3-answer.md:500 · 720 | 이해 | "113개가 다 통과하고 방문 수 측정 하나만 깨진다" → "113개 가운데 방문 수 측정 하나만 깨진다" | 테스트는 모두 113개(50 + 계약 21 x 3)이고 깨지는 측정이 그 안에 든다. "다 통과" 와 "하나 실패" 가 한 문장에 같이 있을 수 없다(원본 README 의 글이 그렇다 — 정답 500행에 그 사실을 적어 둠) | 고침 |
| 2-summary.md:784 · 843 · 847–850 | 구조 | 저장소 밖 절대 경로 | 공개 저장소 | 제안 |
| 2-summary.md:757 · 759 | 확인하지 못함 | S2(정육면체 면 + 힐베르트 곡선) · H3(육각형) · scikit-learn `KDTree`·`BallTree` 의 서술은 출처를 열지 않았다 | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): README 의 측정표를 impl 로 다시 잼(범위 9,135 / 7,912 · 최근접 4,658 / 5,576 · 10개 11,715 / 8,456 · 질의당 결과 10.1개), 원 위 2,044개, 직선 위 30 · 멀리서 2,000, (i, i) 의 1000 / 10, 예 트리와 삽입 · 범위 조회 추적(방문 3), 쿼드트리 예의 depth 1 → 2 · 잎 1 → 4, 정답이 든 줄 번호(`KdTree.java` 40 · 50 · 105~113 · 122~137 · 158, `QuadTree.java` 117~129 · 157, `KNearest.java` 34~36, `PruningTest.java` 191~200 · 288~296, `TestSupport.java` 20~25, 계약 테스트 125~131), 넘침의 임계(46,341 · 32,768), 20차원의 3.33.
- 받아서 맞댄 출처: PostGIS 문서("PostGIS uses an R-Tree index implemented on top of GiST"), MySQL 서버 소스 `storage/innobase/gis/gis0rtree.cc`("InnoDB R-tree interfaces" — MySQL 매뉴얼 페이지는 받아지지 않아 소스로 확인했다).
- 갈래별 수: 사실 8 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 26-persistent

본 것: `2-summary.md` 758줄 · `1-question.md` 32줄 · `3-answer.md` 932줄 = 1,722줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:9–17 | 이해 | 첫 그림의 "경로 복사" 칸을 다시 그림 — v1 의 [30] 아래에 새 노드 `[40]*` 가 달려 있고 공유를 가리키는 선이 엉켜 있던 것을, v2 쪽에 `[50]* · [30]* · [40]* · [45]*` 와 공유 노드 `(70) · (20)` 을 따로 그리고 범례를 붙임 | 같은 글의 `put(45)` 그림 · 정답 5번의 그림(새 노드 넷 · 공유 20 · 70)과 맞춤 | 고침 |
| 2-summary.md:518 | 사실 | "(a) 네 번 커밋한 상태 — versions [0, 1, 2, 3]" → "세 번 커밋한 상태 (0 번은 처음부터 있는 빈 맵)" | 생성자가 빈 맵을 0번으로 넣는다. impl 로 세 번 `put` 하면 `versionCount() = 4` · `currentVersion() = 3` 이고, 두 번 undo 뒤 `put` 하면 5 · 4 · `redo() = false` 다(그림 (b) · (c)와 맞음) | 고침 |
| 3-answer.md:164, 213 | 사실 | "검증은 명령을 꺼내기 전에 한다" · "명령 파싱은 실행 전에 전부 검증해서 …" → `null` 목록은 맨 처음에, 명령은 꺼내 실행하기 직전에 하나씩 검증하고, 잘못된 명령에서 예외로 끝나 반쯤 만든 목록이 밖으로 나가지 않는다고 적음 | 실린 `replay` 코드가 루프 안에서 명령마다 검사한다(앞의 명령은 이미 실행된 뒤다) | 고침 |
| 3-answer.md:205 | 사실 | "(맵 100만 · 명령 100만) 접근 1은 `Σ s_i ≈ 5 x 10^11` 개" → "명령이 모두 `put` 이면 시점마다 100만 개 이상을 복사하므로 `10^12` 개 이상이 되어" | 맵이 처음부터 100만 개면 시점 하나의 복사가 100만 개 이상이다. 5 x 10^11 은 빈 맵에서 자랄 때의 m^2/2 다 | 고침 |
| 3-answer.md:355 · 371 · 390 · 395 · 397 | 사실 | 가지치기 순회의 방문 수 "새 경로 11 + 옆가지 뿌리 10 = 21" · "약 49배" · (100만 개) "약 41개" → "11 + 9 = 20" · "약 51배" · "약 40개" | 맨 아래 옛 잎을 베낀 노드의 다른 쪽 자식은 비어 있다. impl 에 방문 계수기를 달아 재면 1023개에서 20, 2^20 − 1 개에서 40 이다(공유 1,013 · 새 노드 11 은 그대로) | 고침 |
| 3-answer.md:532 | 사실 | "만든 버전 중 실제로 읽히는 비율이 1/11 을 넘는 순간부터 영속이 이긴다" → 수정 한 번에 영속이 더 만드는 것은 높이만큼(10개), 가변 쪽이 시점 하나를 남기는 값은 맵 전체(약 1,000개)라 약 1% 가 갈림점이라고 적음 | 같은 정답의 수로 세면 수정 100번에 영속의 덤이 1,000개, 통째 복사 한 번이 1,024개 이상이다. 1/11 은 "11배" 를 뒤집은 수일 뿐 갈림점이 아니다. 새 문장은 "노드 수로만 세면 · 여기서는" 으로 한정했다 | 고침 |
| 3-answer.md:649 | 이해 | "07번 AVL 은 회전으로 …" → "16번 레드블랙 트리는 회전으로 높이를 `log n` 규모로 묶지만 …" | 이 영역에 AVL 주제가 없고 07번은 힙이다. 회전을 다룬 것은 16번이다 | 고침 |
| 3-answer.md:807 | 이해 | "22번 트라이가 문자 하나씩 내려갔다면" → "09번 트라이가 …" | 22번은 스파스 테이블이고 트라이는 09번이다 | 고침 |
| 2-summary.md:720 · 724–727 | 구조 | 저장소 밖 절대 경로 | 공개 저장소 | 제안 |
| 2-summary.md:602 · 604 | 확인하지 못함 | Immer 의 구조 공유 · ZFS / Btrfs 의 copy-on-write 서술은 출처를 열지 않았다(React 의 `Object.is` 는 확인) | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 10,317 = 9,217 + 1,100 과 631,126 · 61.2배, 11,000 대 1,000 · 1,100 대 107,350 · 97.6배, 500,500, 2,515 와 239, `{3, …, 13}` 과 1365배, 뿌리 삭제의 9, 따로 지은 255개의 0, 8스레드 · 20라운드 · 버전 2000개, README 의 줄 번호(22 · 32~38), 테스트 61개(15 + 2 + 10 + 12 + 12 + 10), HAMT 의 깊이 어림(100만 개 4층 · 40억 개 7층).
- 받아서 맞댄 출처: Clojure `PersistentHashMap.java`("Phil Bagwell's Hash Array Mapped Trie" · `(hash >>> shift) & 0x01f` · `shift + 5`) · `PersistentTreeMap.java`("Persistent Red Black Tree … See Okasaki, Kahrs, Larsen et al"), Scala 2.13 `immutable/HashMap.scala`("Compressed Hash-Array Mapped Prefix-tree"), React 문서 `useState`("as determined by an Object.is comparison, React will skip re-rendering").
- 스택 넘침의 임계(1만 200 / 1만 300)는 원본 README 가 그 기계에서 잰 값이라 다시 재지 않고 그대로 두었다.
- 갈래별 수: 사실 5 · 질문정답 0 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 06 합계

본 줄 7,490. 고침: 사실 18 · 질문정답 1 · 낡음 0 · 이해 8 · 문장 1(= 28). 구조 제안 5 · 확인하지 못함 4. 질문의 글을 고친 곳 없음(24번 질문 1의 전제는 제안으로 남김). 문장은 읽으며 다듬을 곳을 찾았으나 뜻을 바꾸지 않고 손댈 곳이 한 줄이었다. 받아 둔 출처 원문(FreeBSD `vm_map.c` · RocksDB wiki 둘 · Kafka `design.md` · 리눅스 문서와 헤더 · OpenJDK 21u 소스 둘 · Logback 매뉴얼 · Disruptor 논문 · Michael–Scott 논문 · PostgreSQL · PostGIS 문서 · Clojure · Scala 소스 · React 문서)은 저장소에 싣지 않았다.

### 묶음 06 의 출처 대조 (2026-12-23)

고친 28 곳을 원본 과제의 구현으로 다시 재거나 출처를 새로 받아 맞대었다. 새로 쓴 문장 넷을 바로잡았다(위 표에도 반영).

- 25-spatial-index 3-answer.md:412 — "y 분할 층의 먼 쪽은 빈 자식이다" 가 틀렸다. 삽입이 y 가 같은 점을 왼쪽으로 보내고 질의점은 위쪽에 있어, 비어 있는 것은 가까운 쪽(오른쪽)이고 먼 쪽은 873곳에 자식이 있다. 다 보게 되는 까닭은 r 이 10^12 보다 큰 데 있다(데이터의 x 가 모두 짝수이고 질의점의 x 가 1001 이라 적어도 1 이 더해진다). 질의점의 x 를 1000 으로 바꾸면 y 층에서 거짓이 나와 방문이 2,000 에서 39 로 준다.
- 24-lsm-tree 3-answer.md:1175 — "100번 갱신하면 100배" → "최대 100배". 같은 정답이 임계 4 에서 같은 키를 100번 넣어도 flush 가 없다고 적는다.
- 26-persistent 3-answer.md:164 — `null` 목록의 검사는 루프 앞에 있어 명령의 검사와 나누어 적었다.
- 26-persistent 3-answer.md:205 — `remove` 가 섞이면 맵이 작아지므로 "명령이 모두 `put` 이면" 을 붙였다.
- 다시 잰 것: 회전 301,096 대 341,999 와 정렬 입력의 0 대 0, 높이 26 · 368 · 11 · 45 · 22, 방문 9,135 · 4,658 · 2,044 · 30 · 2,000, 가지치기 순회 20 · 40, 버전 수 4 · 5 와 `redo()` 의 false, 범위 조회의 두 조건을 뺀 변종에서 113개 가운데 `rangeSearch` 하나만 실패.
- 새로 받은 것: PostgreSQL 「Routine Reindexing」(현재 판 19).

### 다음 묶음이 알아야 할 것 (묶음 06)

- **"README 의 측정값으로 검산하면" 뒤에 붙은 풀이는 그 측정의 트리가 어떤 트리인지부터 본다.** 테스트가 하나씩 넣어 만든 트리인데 균형 트리의 높이(log2 n)로 풀이한 곳이 있었다(높이 12 대 26 · 2,044 대 368 · "20 아래" 대 22). 원본 과제의 impl 에 `height()` 한 줄만 물어도 가려진다.
- **README 가 "변종도 ~ 가 같다" 고 적은 문장은 변종을 실제로 만들어 임의 입력으로 한 번 돌린다.** 정렬 입력에서만 맞는 것이 있었다(`SplayTreeSet.add` 변종의 회전 수). README 의 문장을 옮기며 까닭을 지어 붙인 풀이("`cmp == 0` 에서 곧장 반환")가 코드와 어긋난다.
- **방문 수 · 프레임 수 같은 "몇 개" 는 끝의 빈 자식과 한 번에 두 층 내려가는 재귀를 따로 센다**(21 대 20 · n 대 n/2).
- 다른 주제를 번호로 가리키는 풀이 상자("07번 AVL" · "22번 트라이")는 폴더 번호와 맞대어 본다. 이 영역에 AVL 주제는 없다.
- 표 안의 "최대 N" 은 그 실험의 수인지 구조의 상한인지 가려 본다. 원본 README 를 "세 가지" · "다 통과" 처럼 요약한 곳은 README 의 그 문장을 다시 읽는다.
- 27-merkle-tree 는 26번 정답 8번이 git 의 객체 모델을 "내 추론" 으로 적은 것과 이어진다 — 거기서 git 의 해시(SHA-1 · SHA-256 전환)를 적었으면 지금의 git 문서와 맞대어 본다.

## 묶음 07 (2026-12-23)

기준 `origin/main` a6b11ef7(앞선 묶음의 커밋 6372d179 위에서 이어 함). 이 다섯 주제에는 `4-study.md` 가 없어 세 파일씩 보았다. 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과, `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같음), 영역 표 생성기 `--check` 통과. 원본 과제의 구현(27 · 28 · 29-open-addressing)은 JDK 21 로 그대로 컴파일해 작은 측정 코드로 돌렸다(저장소에 싣지 않았다). 26 · 29-concurrent 의 실험은 Docker 를 쓰지 못해 다시 돌리지 않았고, 출력과 해석의 수가 맞는지 읽어서 대조했다.

### 26-timer-structures

본 것: `2-summary.md` 355줄 · `1-question.md` 18줄 · `3-answer.md` 74줄 = 447줄. **문제 없음.**

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:203 · 344 | 확인하지 못함 | 커널 문서 hrtimers 와 LWN 「Reinventing the timer wheel」 은 열지 않았다(글이 인용한 대목은 없고 가리키기만 한다) | — | 확인하지 못함 |

- 받아서 글자 그대로 맞댄 것(모두 맞음): 리눅스 `kernel/time/timer.c` 머리 주석("The vast majority of timeout timers (networking, disk I/O ...) are canceled before expiry" · "We don't have cascading anymore" · "the maximum value observed is 5 days (network connection tracking)" · HZ 1000 의 레벨 표 · `LVL_BITS 6` · `LVL_CLK_SHIFT 3` · `LVL_DEPTH 9`), `include/net/sock.h`(`struct timer_list tcp_retransmit_timer` — 지금의 메인라인에도 그대로다), Varghese–Lauck 1987("we do n/TableSize work on average per tick" · AND 권고(6.1 절) · 100 + 24 + 60 + 60 = 244 와 8.64 million · 11 days 10 hours 24 minutes 30 seconds 와 50 minutes 45 seconds · Scheme 7 과 radix sort), Netty 4.1 `HashedWheelTimer.java`(100 ms · 512 · `remainingRounds = (calculated - tick) / wheel.length` · `INSTANCE_COUNT_LIMIT = 64` · 틱마다 100000 개 · Javadoc 의 세 문장 · `maxPendingTimeouts`), OpenJDK 21u `ScheduledThreadPoolExecutor.java`("down from O(n) to O(log n)" · "by default false") · `PriorityQueue.java` · `Timer.java`("thousands should present no problem") · `FutureTask.java`(`callable = null`), kernelnewbies Linux 4.8, Confluent 블로그(2015-10-28 · OOM 문장 · O(m) · 버킷을 `DelayQueue` 에 · 25000 / 105000 RPS).
- 다시 센 것: 8칸 휠의 칸 7 · rounds 2 · 방문 7 → 15 → 23, 360만 칸, 5만 / 512 ≈ 100, 3회 범위의 6~9배(1904 / 293 · 1862 / 214), 2.5~3.8배(108 → 409 · 428 → 1066 들), 1.1~1.3초, 지연 범위 10~108 · 160~250, 절을 가리키는 번호(1절 · 3절 · 6절 · 장애 2).
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 27-merkle-tree

본 것: `2-summary.md` 656줄 · `1-question.md` 32줄 · `3-answer.md` 866줄 = 1,554줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:105–108 | 사실 | 손계산 표의 "17의 조상" 열 — 4층 0 · 3층 1 · 2층 2 · 1층 4 → 4층 1 · 3층 2 · 2층 4 · 1층 8 | 표의 머리가 적은 규칙("잎 인덱스를 층 수만큼 2로 나누면")대로 17 >> 1 = 8, >> 2 = 4, >> 3 = 2, >> 4 = 1 이다. 한 층씩 밀려 있었다. "서로 다른 조상 수" 열(3)과 합계 27 · 55 는 그대로 맞다 | 고침 |
| 3-answer.md:72 | 사실 | "8층 [1] 은 같다 -> 512..767 블록 256개를 한 번에 버린다" → "256..511" | 8층의 [1] 이 덮는 잎은 256..511 이다. 512..767 은 600 을 품은 [2] 라 다르다(같은 정답의 표도 8층의 다른 조상을 0 · 2 · 3 으로 적는다) | 고침 |
| 3-answer.md:141–142, 168 | 사실 | (건너뛰기를 뺀 변종) "비교 횟수가 55 → 2047 … 전수 비교(1024)보다도 많아진다" → 방문 노드가 2047개가 되고, 그 코드의 `sameNode` 호출은 잎마다 한 번씩 1024번으로 전수 비교와 같아진다 | 실린 변종의 코드는 0층에서만 `sameNode` 를 부른다. impl 에 그 변종을 얹어 재면 1024블록 · 차이 3개에서 비교 1024 · 방문 2047 이다(README 도 "전수는 둘 다 1024번" 이라 적는다) | 고침 |
| 2-summary.md:313 | 사실 | "해시 재계산 = 경로 길이 = height()" → "잎 1 + 경로의 내부 노드 height() 개" 와 승격된 자리는 해시하지 않아 그만큼 적다는 한 줄 | 같은 줄이 1024잎에서 11번이라고 적는데 `height()` 는 10 이다. 테스트의 메시지도 "잎 1개 + 10개의 내부 노드. 높이 + 1 이다" | 고침 |
| 3-answer.md:380–382 | 사실 | "rsync 는 전송 한 번을 위해 짓지만 … 카산드라는 지어둔 트리를 반복되는 repair 에 쓴다" → Dynamo 논문의 노드는 키 범위마다 트리를 유지하고, 카산드라의 전체 repair 는 그때마다 트리를 지어 서로 보내며(데이터가 크면 통째로 보내는 것보다 트리가 작다), rsync 는 머클 트리를 짓지 않는다고 고쳐 적음 | Dynamo 논문 "Each node maintains a separate Merkle tree for each key range" · 카산드라 문서 <https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html> "full repairs where replicas hash their entire dataset, create Merkle trees, send them to each other and sync any ranges that don't match" · rsync 기술 보고서 <https://rsync.samba.org/tech_report/node2.html> "a weak ``rolling'' 32-bit checksum … and a strong 128-bit MD4 checksum"(트리가 없다) | 고침 |
| 2-summary.md:46, 3-answer.md:143 | 이해 | "git 의 커밋, 비트코인 블록, rsync 의 파일 동기화, CT 로그가 전부 이 구조로" → rsync 자리에 Cassandra 의 복제본 복구 · "rsync·카산드라가 이 구조를 쓰는 유일한 이유" → "카산드라 같은 복제본 복구가" | 같은 정리 글 509행이 "rsync 자체는 머클 트리가 아니라 블록별 롤링 체크섬 + 강한 해시" 라고 적는다(위의 rsync 기술 보고서와 맞음). 문제 설명을 옮긴 따옴표(558행)는 원본 그대로 두었다 | 고침 |
| 3-answer.md:367–369 | 이해 | 블록 4개 그림 아래의 "경로 11개만 새로 만든다" · "(해시 2047번)" → "(1024잎이면 11개)" · "(1024잎 규모면 해시 약 2천 번)" | 그림은 블록 4개인데 수는 1024잎의 것이었다(4개면 경로 3 · 해시 7) | 고침 |
| 3-answer.md:757 | 이해 | "홀수 잎(3, 5, 6, 7, 9, 11)에서만 두 규칙이 갈리고" → "2의 거듭제곱이 아닌 잎 수(테스트는 3, 5, 6, 7, 9, 11)에서만" | 6 은 홀수가 아니다. 바로 다음 줄이 "조건은 2의 거듭제곱이지 짝수가 아니다" 라고 적는다 | 고침 |
| 2-summary.md:136 | 낡음 | RFC 6962 풀이에 "2021년에 뒤를 이은 RFC 9162도 같은 접두사를 쓴다" 를 덧붙임 | <https://www.rfc-editor.org/rfc/rfc9162.txt> 머리 "Obsoletes: 6962 … December 2021", 2.1.1 절 "MTH({d[0]}) = HASH(0x00 \|\| d[0])" · "HASH(0x01 \|\| MTH(D[0:k]) \|\| MTH(D[k:n]))". RFC 6962 2.1 절도 같은 식이다 | 고침 |
| 2-summary.md:623 · 627–630 | 구조 | 저장소 밖 절대 경로(앞선 묶음과 같은 꼴) | 공개 저장소 | 제안 |
| 2-summary.md:506 · 508 · 510 | 확인하지 못함 | 이더리움의 머클 패트리샤 트라이 · Riak · IPFS 의 CID 서술은 출처를 열지 않았다 | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 55(= 1 + 2 x 27)와 256블록 · {5, 100, 255} 의 43, 777 의 내려가는 길([0] 같음 → [2] 같음 → [6] 다름)과 비교 11, 64블록 전부 다름의 127, 11 + 2036 = 2047, 100만 잎의 걸음 20(0번 잎 — 마지막 잎은 승격 때문에 12걸음이다), 잎 5개에서 비교가 `1 + 높이` 보다 적은 예, 증명 8개 x 6걸음 = 48, 테스트 79개(15 + 14 + 17 + 15 + 7 + 11), 세 hex 값, `impl/MerkleTree.java` 75행 · 92–93행, `ToyHash` 의 합 3, 테스트 주석을 옮긴 따옴표들.
- 받아서 맞댄 출처: RFC 6962(2.1 절의 접두사 · 3.5 절 Signed Tree Head), 비트코인 코어 `src/consensus/merkle.cpp` 의 주석("if the number of hashes in the list at a given level is odd, the last one is duplicated … (CVE-2012-2459)" · "it will fail to accept further unmodified … versions of the same block").
- 갈래별 수: 사실 5 · 질문정답 0 · 낡음 1 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 28-rope

본 것: `2-summary.md` 654줄 · `1-question.md` 32줄 · `3-answer.md` 652줄 = 1,338줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:115, 497 | 사실 | "1000번의 삽입 중 918번이 32자짜리 잎을 통째로 쪼갰고 나머지 82번은 … 공짜였다" → 839번은 32자짜리 잎을, 120번은 이미 쪼개진 더 짧은 잎(4~31자)을 쪼갰고 41번이 공짜였다 | `scatteredKeystrokes` 의 자리 규칙(`(i * 7919L) % (length + 1)`)을 impl 에 그대로 돌려 삽입마다의 `charsCopiedByLastOp` 를 세었다. 합은 29,376 으로 같다. 918 은 29,376 / 32 의 몫일 뿐이다 | 고침 |
| 3-answer.md:160 | 사실 | 나이브 비교가 "최대 `min(\|a\|,\|b\|) + 1` 번" → "최대 `min(\|a\|,\|b\|)` 번" | 실린 코드의 반복이 `i < n`(n = 짧은 쪽 길이)이다. 4097번은 길이가 4097인 두 문서에서 나온 값이다 | 고침 |
| 3-answer.md:450 | 사실 | (4글자 조각을 앞에 붙이는 코드 아래) "기준선은 같은 일에 5,005,000 글자를 옮긴다" → "10글자 조각을 1000번 이어붙이는 일에 … (`CopyCostTest.repeatedAppend`)" | 5,005,000 과 그 풀이(10 + 20 + … + 10000)는 10글자 조각을 뒤에 붙이는 `repeatedAppend` 의 값이다. 위의 코드(`prependingLeans`)는 4글자 조각이다 | 고침 |
| 2-summary.md:591, 3-answer.md:640 | 사실 | `toString` 의 스택에 `appendRange` 가 반복된다 · "잎 모으기(`appendRange`)" → `appendAll` · "`toString`(`appendAll`)·잎 모으기(`collectLeaves`)" | `impl/Rope.java` 의 `toString` 은 `appendAll` 을 부른다. `appendRange` 는 `substring` 의 것이다(같은 정답 6번은 이미 `appendAll` 로 적는다) | 고침 |
| 2-summary.md:155–156 · 421, 3-answer.md:635 | 사실 | "로프도 s 를 안 센다" 에 "잎 하나에 들어갈 때 — 잎보다 길면 조각내느라 그 길이를 센다" 를 덧붙임 | `buildLeaves` 가 `text.length() > leafMax` 이면 `copied[0] += text.length()` 를 한다. `CopyCostTest.longInsertsGetChunked` 가 32자는 0, 33자는 33, 500자는 500 을 단언한다 | 고침 |
| 3-answer.md:462–463, 2-summary.md:592–593 | 사실 | 재귀인 연산의 목록에 `splitNode`(insert · delete · split)와 `appendRange`(substring)를 더하고, 장애 1의 대처에 "`rebalance()` 도 잎을 재귀로 모으므로 스택 한계를 넘기 전에 부른다" 를 덧붙임 | `impl/Rope.java` 의 `splitNode` · `appendRange` · `collectLeaves` 가 모두 재귀다. 이 PC 의 JDK 21 기본 스택에서 앞에만 붙인 로프로 재면 깊이 2만 5천에서 `toString` 과 `rebalance` 가, 깊이 8천에서 끝 쪽의 `insert` · `delete` · `substring` 이 `StackOverflowError` 였다(넘치는 깊이는 기계와 실행에 따라 달라 글에는 수를 적지 않았다) | 고침 |
| 3-answer.md:576 | 사실 | "29번 이중 해싱이 탐사 횟수는 가장 적은데" → "선형·이차 탐사보다 탐사 횟수는 적은데" | 29번 README 의 표에서 없는 키 4000번이 이중 13,784 · 로빈후드 8,000 · 쿠쿠 8,000 이다(impl 로 다시 재어 같음) | 고침 |
| 3-answer.md:492 | 이해 | "같은 자리를 1000번 치면 잎이 4126개 … 처음의 12보다 크다" → "10만 자 문서(잎 3125개, 깊이 12)의 한가운데를 1000번 치면" | 바로 위까지의 예가 4096자 · 깊이 7 이라 "처음의 12" 가 어디서 왔는지 알 수 없었다. impl 로 재면 처음 깊이 12 · 잎 3125, 뒤에 513 · 4126 · 재균형 뒤 13 이다 | 고침 |
| 2-summary.md:624 · 628–631 | 구조 | 저장소 밖 절대 경로 | 공개 저장소 | 제안 |
| 2-summary.md:523 · 623 | 확인하지 못함 | SGI STL `rope` 를 Boehm 이 만들었다는 것(글도 `[?]` 로 둠 — libstdc++ `ext/rope` 의 머리에는 Silicon Graphics 의 저작권 표시만 있다) · "선행 `09`" | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 4,595,500 · 12,502 · 367, 100,499,500 · 29,376 · 3421 · 32, 공통 접두사의 33 · 4097 · 가운데 쌍의 33 / 2048 · 맨 앞 쌍의 1 과 그 걸음 풀이(`sharedAwarePrefix` 의 코드로 따라감), 8 대 7, 255 · 259 · 247 · 12, 깊이 999 · 잎 1000 · 노드 1999 · 재균형 뒤 10, 깊이 99,999 의 `charAt`, `leafMax` 표 다섯 줄과 4096 x (깊이 + 1), 1,268,928 / 100,000 = 12.7, 테스트 수와 README 의 따옴표.
- 받아서 맞댄 출처: VS Code 블로그 「Text Buffer Reimplementation」(2018-03-23 · "piece tree" · "we choose red-black tree"), Zed 블로그 「Rope & SumTree」, xi-editor `rust/rope`, CodeMirror 안내서("stores this string split by line in a tree-shaped data structure"), GCC `libstdc++-v3/include/ext/rope`(`namespace __gnu_cxx` · `class rope`).
- 갈래별 수: 사실 7 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 29-concurrent-data-structures

본 것: `2-summary.md` 411줄 · `1-question.md` 19줄 · `3-answer.md` 93줄 = 523줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:273 | 사실 | "`ConcurrentLinkedQueue` 가 `ArrayBlockingQueue` 보다 2~3배 느렸다" → "느렸다(위 세 라운드에서 약 2.6~3.3배)" | 실린 출력으로 나누면 3416 / 1323 = 2.58 · 3844 / 1158 = 3.32 · 3284 / 1122 = 2.93 이다 | 고침 |
| 3-answer.md:74 | 이해 | (정답 8번) "6번처럼 예외 없이 원소를 건너뛸 수 있으므로" → "위 `"c"` 삭제처럼" | 정답 6번은 ABA 다. 가리키던 것은 정리 글 6절의 실험이고, 그 내용은 바로 위 줄에 있다 | 고침 |
| 2-summary.md:239 · 396 | 확인하지 못함 | hazard pointer · epoch 기반 회수(글도 `[?]`) · Chase–Lev 논문 본문(글이 "열지 않음" 이라 밝힘) | — | 확인하지 못함 |

- 받아서 글자 그대로 맞댄 것(모두 맞음): Michael–Scott 1996("lock-free but not non-blocking: they do not use locking mechanisms, but they allow a slow process to delay faster processes indefinitely" · 각주 2 · "does not guarantee that the ABA problem will not occur, but it makes it extremely unlikely" · "double-word compare and swap, or else use array indices"), OpenJDK 21u `ConcurrentHashMap.java`("just CASing it to the bin" · "roughly 1 / (8 * #elements)" · `TREEIFY_THRESHOLD = 8` · `MIN_TREEIFY_CAPACITY = 64` · `unused "Segment" class` · "Recursive update" · "short and simple" · "only some entries" · `freqs.computeIfAbsent(key, k -> new LongAdder()).increment()`), `LinkedBlockingQueue.java`("A variant of the "two lock queue" algorithm"), `ConcurrentLinkedQueue.java`, `AtomicStampedReference.java`("boxed" [reference, integer] pairs), `HashMap.java`("not synchronized" · 스택의 1983 · 2137 · 644행이 `root` · `putTreeVal` · `putVal` 의 그 줄), `ArrayList.java`, `ForkJoinPool.java`("roughly similar"), OSTEP 29장의 절 번호와 hand-over-hand · dummy node, jcstress README, sanitizers wiki("placed in quarantine").
- 다시 센 것: 끝난 21번 · 24번 중 3번, 155373~343794, `get+put` 넷, 큐의 9라운드 · 12라운드 범위, stamp 0 → 3, `Cme` 의 두 경우, 절 · 정답을 가리키는 번호들.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 1.

### 29-open-addressing

본 것: `2-summary.md` 884줄 · `1-question.md` 27줄 · `3-answer.md` 515줄 = 1,426줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:690 | 사실 | "hashCode 가 같고 equals 가 다른 키 둘은 … 용량을 키워도 안 된다" → "키 셋은"(둘까지는 두 자리에 하나씩 앉는다) | impl 에 `hashCode` 가 같은 키를 넣어 보면 둘은 고리 없이 들어가고(용량 8 그대로) 셋째에서 재해싱 4번 뒤 예외다(용량 8 → 128, 앞의 두 키는 남는다). 같은 글의 장애 2 · 핵심 문장 · 정답 2번 · README 한계 1 이 모두 "셋" 이다 | 고침 |
| 2-summary.md:468, 3-answer.md:379 | 사실 | "2의 거듭제곱이면 약수가 2 뿐이므로" → "소인수가 2 뿐이므로" | 8 의 약수는 1 · 2 · 4 · 8 이다. 홀수와 서로소가 되는 까닭은 소인수가 2 하나라는 데 있다 | 고침 |
| 3-answer.md:483 | 사실 | "31번 일관된 해싱이 … 정렬 트리(`ceilingKey`)로" → `ceilingEntry` | 원본 과제 31번의 `impl/ConsistentHashRing.java` 129행이 `ring.ceilingEntry(hash.position(key))` 다(`ceilingKey` 는 쓰지 않는다) | 고침 |
| 3-answer.md:57 | 질문정답 | (정답 1번) "러스트 `HashMap`(로빈후드 계열)이 개방 주소법을 쓴다" → "(1.36부터 SwissTable 설계의 hashbrown, 그 전에는 로빈후드 계열)" | 정리 글 47행의 정정과 765행은 이미 그렇게 적는데 정답만 옛 서술이었다. Rust `RELEASES.md` "Version 1.36.0 (2019-07-04) … `HashMap`'s implementation has been replaced with `hashbrown::HashMap` implementation." | 고침 |
| 2-summary.md:45 | 구조 | "러스트 HashMap(로빈후드 계열)이 오픈 어드레싱을 쓴다" 와 "다른 것은 규칙 하나뿐" 이 본문에 남고 바로 아래 정정 상자(47행)가 바로잡는 꼴이다 — 본문 문장을 고치고 상자를 줄이는 안 | 이 저장소의 정정 상자 방식이라 손대지 않았다 | 제안 |
| 2-summary.md:845 · 849–852 | 구조 | 저장소 밖 절대 경로 | 공개 저장소 | 제안 |
| 2-summary.md:767 · 768 | 확인하지 못함 | 쿠쿠 필터(Fan et al., CoNEXT 2014)의 서술 · 패킷 처리 룩업 테이블(글도 `[?]`) | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): impl 로 다시 잰 없는 키 4000번(8,006,000 / 4,001 · 242,520 / 90 · 13,784 / 339 · 8,000 / 2 · 8,000 / 2)과 있는 키 4,000, 8,006,000 의 손계산, 이차의 어림 242,500, 3.45, 1/580 · 1000배 · 14.9배 · 5.86배, `i*i` 가 밟는 칸 12 · 44 · 684 와 삼각수의 64 · 256 · 4096, 13번째 삽입의 예외와 빈칸 52, 용량 8 의 탐사 그림 넷(선형 · 삼각수 · `i*i` · 보폭 5), 로빈후드 예의 거리 합 5 와 최댓값 3 → 2, 쿠쿠의 쫓아내기 예, 재해싱 뒤 용량 16배, 줄 번호(`ProbeSequenceMap.java` 63 · 260, `RobinHoodMap.java` 139–148, `CuckooHashMap.java` 236–240 · 257–284), 상수(`MAX_KICKS 32` · `MAX_REHASH 4` · 0.45 · 0.5 · 8), javadoc 을 옮긴 따옴표들.
- 받아서 맞댄 출처: CPython `Objects/dictobject.c`(`DKIX_DUMMY` · `perturb >>= PERTURB_SHIFT`), abseil 「Swiss Tables Design Notes」("one byte of overhead for every entry" · "a single control bit and the 7 bit H2 hash" · "we use SSE instructions to scan for candidate matches"), OpenJDK 21u `IdentityHashMap.java`("a simple linear-probe hash table" · "alternating keys and values").
- 갈래별 수: 사실 3 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 묶음 07 합계

본 줄 5,288. 고침: 사실 16 · 질문정답 1 · 낡음 1 · 이해 5 · 문장 0(= 23). 구조 제안 4 · 확인하지 못함 5. 질문의 글을 고친 곳 없음. 문장은 읽으며 다듬을 곳을 찾았으나 뜻을 바꾸지 않고 손댈 곳이 없었다. 받아 둔 출처 원문(리눅스 `timer.c` · `sock.h` · Varghese–Lauck 논문 · Netty 소스 · OpenJDK 21u 소스 열 · kernelnewbies · Confluent 블로그 · RFC 6962 · 9162 · 비트코인 코어 `merkle.cpp` · rsync 기술 보고서 · 카산드라 문서 둘 · Dynamo 논문 · VS Code · Zed 블로그 · xi-editor · CodeMirror 안내서 · libstdc++ `ext/rope` · OSTEP 29장 · jcstress README · sanitizers wiki · Rust `RELEASES.md` · abseil 문서)은 저장소에 싣지 않았다.

### 다음 묶음이 알아야 할 것 (묶음 07)

- **정답의 손계산 표는 표의 머리가 적은 규칙으로 한 칸씩 다시 계산한다.** 합계와 결론은 맞는데 가운데 칸이 한 층씩 밀린 표가 있었다(17 의 조상). 그림 옆의 범위("512..767")도 같은 표와 맞대면 드러난다.
- **"N / 크기 = 몇 번" 꼴의 풀이는 몫일 뿐인지 실제 횟수인지 impl 로 센다.** 29,376 / 32 = 918 을 "918번 쪼갰다" 로 읽었는데 실제로는 959번(그중 839번이 32자)이었다.
- **변종을 실은 코드와 그 아래의 수가 같은 것을 세는지 본다.** 건너뛰기를 뺀 변종은 방문이 2047 이고 `sameNode` 호출은 1024 였다. 코드 아래의 "기준선은 같은 일에 …" 도 다른 테스트의 수일 수 있다(4글자 조각의 코드 아래 10글자 조각의 5,005,000).
- **재귀 · 반복을 말하는 문장은 impl 의 메서드 이름과 맞댄다.** `toString` 은 `appendAll`, `substring` 은 `appendRange` 였고, README 가 적지 않은 재귀(`splitNode`)가 더 있었다.
- **정리 글의 정정 상자가 바로잡은 사실을 정답이 옛 서술로 들고 있는지 본다**(Rust `HashMap`). 정리 글 안에서도 앞 절의 한 줄 요약이 뒤 절의 자세한 서술과 어긋난다(rsync 와 머클 트리 · "키 둘" 대 "키 셋").
- 30 · 31번 정답이 29번 · 28번을 번호로 가리키며 요약한 문장("이중 해싱이 가장 적다" 꼴)은 그 주제의 README 표와 맞댄다. 31번은 `ceilingEntry` 를 쓴다.

### 묶음 07 의 출처 대조 (2026-12-23)

고친 23 곳을 원본 과제의 구현(27 · 28 · 29-open-addressing)으로 다시 재거나 출처를 새로 받아 맞대었다. 새로 쓴 문장 둘이 넓어서 좁혔다(위 표에도 반영). 되돌린 것은 없다.

- 27-merkle-tree 2-summary.md:313 — "잎 1 + 경로의 내부 노드 height() 개" 는 경로에 승격된 자리가 없을 때의 수다. 잎 5개(높이 3)의 마지막 잎을 갈면 해시가 2번, 1000개(높이 10)의 마지막 잎은 9번, 1025개(높이 11)의 마지막 잎은 2번이다. 승격된 자리만큼 적다는 줄을 붙였다.
- 27-merkle-tree 3-answer.md:381 — "데이터를 통째로 보내 견주는 것보다 트리가 훨씬 작다" 에 "데이터가 크면" 을 붙였다. 블록이 몇 개 안 되거나 해시보다 작으면 트리가 작지 않다.
- 다시 잰 것: 1024블록 · 차이 3개에서 방문 55 · 비교 55, 건너뛰기를 빼면 방문 2047 · 비교 1024, 8층의 [1] 은 같고 [2] 는 다름. 흩뿌린 삽입 1000번의 839 · 120(4~31자) · 41 과 합 29,376, 한가운데 삽입의 12 · 3125 → 513 · 4126 → 재균형 뒤 13, 넣는 문자열 32 · 33 · 500자의 0 · 33 · 500, 깊이 2만 5천에서 `toString` · `rebalance` · 끝 쪽 `insert` · `delete` 의 `StackOverflowError`. `hashCode` 가 같은 키 둘은 용량 8 에 들어가고 셋째에서 재해싱 4번 뒤 예외(용량 128). 큐의 세 배수 2.58 · 3.32 · 2.93.
- 새로 받은 것: RFC 9162 · 6962, 카산드라 Dynamo 문서, rsync 기술 보고서, Rust `RELEASES.md`(1.36.0).

## 묶음 08 (2026-12-23)

기준 `origin/main` a6b11ef7(앞선 묶음의 커밋 c9cb709d 위에서 이어 함). 이 다섯 주제에는 `4-study.md` 가 없어 세 파일씩 보았다. 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과, `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같음), 영역 표 생성기 `--check` 통과. 원본 과제의 구현(다섯 주제 모두)은 JDK 21 로 그대로 컴파일해 작은 측정 코드로 돌렸다(저장소에 싣지 않았다). 변종(가지치기 한 줄을 뺀 트리 · 빈 부분트리에 0 을 주는 트리 · 삭제에서 `maxEnd` 를 다시 계산하지 않는 트리 · `>>` 를 쓴 점프 해시 · 검은색을 보지 않는 DFS)은 구현을 복사해 한 줄만 바꿔 만들었다.

### 30-interval-tree

본 것: `2-summary.md` 680줄 · `1-question.md` 32줄 · `3-answer.md` 732줄 = 1,444줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:310–312, 3-answer.md:638–640 · 653 | 사실 | "`maxEnd` 가 실제보다 크면 방문 수만 늘고 답은 맞다" → `findAll` 은 방문만 늘지만 한 갈래로만 내려가는 `findAny` 는 그 큰 값을 믿고 왼쪽으로 갔다가 오른쪽의 답을 놓치고 `null` 을 줄 수 있다 | 구현을 복사해 빈 부분트리의 `maxEnd` 를 0 으로 바꾼 변종에 음수 좌표 구간 30개 · 질의 2,000번을 넣으면 `findAll` 은 한 번도 안 틀리고(방문은 1,687번에서 더 많다) `findAny` 는 1,074번 틀린다. 삭제에서 `recomputeMaxEnd` 를 뺀 변종도 `findAll` 0번 · `findAny` 25번 틀린다. "왼쪽에서 못 찾으면 오른쪽에도 없다" 는 왼쪽에 `end > qs` 인 구간이 실제로 있을 때만 성립한다. 같은 정답이 README 의 증상을 "답이 12개인데 null" 로 옮겨 적는다(원본 주석의 "답은 안 빠지고 방문 수만 는다" 를 옮긴 풀이였다) | 고침 |
| 2-summary.md:83 · 556 | 사실 | "두 줄 중 하나만 지워도 방문만 n 으로 뛴다" → "크게 뛴다(측정에서는 질의마다 n 의 절반쯤, 둘 다 지우면 정확히 n)" · "한 줄만 지워도 41만 번대" → "39만~41만 번(왼쪽 줄 412,371 · 오른쪽 줄 392,858)" | 변종 셋을 `PruningTest` 의 시드로 돌리면 구간 4,000개 · 질의 200번에서 왼쪽 줄만 지움 412,371 · 오른쪽 줄만 지움 392,858 · 둘 다 800,000 이다(답은 모두 1,943개). 412,371 / 200 = 2,062 로 n 의 절반이다. 같은 정답 5번의 표가 이미 두 수를 적는다 | 고침 |
| 3-answer.md:210 · 238 | 사실 | (등호를 넣은 스위핑) "항상 딱 하나만 커진다" · "답이 1 커진다" → 이어달리기에서는 하나, 같은 시각에 둘이 끝나고 둘이 시작하면 그 수만큼 | `[0,10)` 둘 · `[10,20)` 둘을 넣으면 정답 2, `starts[i] <= ends[j]` 변종은 4 다(손으로 따라감) | 고침 |
| 3-answer.md:563 | 질문정답 | 표의 `NaiveIntervalStore` 짓는 비용 "O(n) 삽입만" → "O(n^2) 중복확인" 과 풀이 두 줄 | 정리 글 179행이 "insert 는 contains 로 중복을 확인하므로 O(n)" 이라 적고, 같은 표의 트리 줄은 n 개를 짓는 비용(O(n log n))이다. `impl/NaiveIntervalStore.java` 의 `insert` 가 `intervals.contains(iv)` 를 부른다 | 고침 |
| 3-answer.md:680 | 사실 | 31번 칸의 "`ceilingKey` 로" → `ceilingEntry` | 31번 `impl/ConsistentHashRing.java` 129행이 `ring.ceilingEntry(hash.position(key))` 다(묶음 07 이 남긴 말). 06번의 `ceilingKey` 를 말하는 다음 줄은 그대로 두었다 | 고침 |
| 2-summary.md:650 · 654–657 | 구조 | 저장소 밖 절대 경로(앞선 묶음과 같은 꼴) | 공개 저장소 | 제안 |
| 2-summary.md:539 · 649 | 확인하지 못함 | "(bedtools 문서)" 가 가리키는 구간 bin 색인은 문서가 아니라 소스(`src/utils/bedFile/bedFile.h` 의 `_binOffsetsExtended` · "Genome binning constants")에서만 확인했다 · CLRS 14.3 의 장 번호는 책을 열지 않았다 | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 다시 잰 800,000 · 5,229 · 182,017 · 2,688 과 높이 28, 정렬 삽입의 높이 1,000 대 30 · `findAll` 506 대 17(답 5개) · `findAny` 501 대 13, 500개 트리의 500, 좌표 2,000개(시드 2026), `merge` 의 60 → 48 · 80 → 2, 정리 글의 트리 그림 둘(`maxEnd` 값 · 방문 3)과 `insert([25,45))` 의 길, 정답 2번의 스위핑 따라가기(best 2), 153배 · 68배, 테스트 이름과 단언을 옮긴 따옴표들.
- 받아서 맞댄 출처: PostgreSQL 「Range Types」(현재 판 — "EXCLUDE USING GIST (room WITH =, during WITH &&)" · "If the third argument is omitted, '[)' is assumed" · "canonical form that includes the lower bound and excludes the upper bound; that is, [)"), bedtools `intersect` 문서("-sorted … invoke a "sweeping" algorithm that requires position-sorted … input"), 리눅스 `include/linux/interval_tree_generic.h`("Template for implementing interval trees" · `ITSUBTREE … holding last-in-subtree`) · `mm/interval_tree.c`("interval tree for address_space->i_mmap").
- 갈래별 수: 사실 4 · 질문정답 1 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 31-consistent-hashing

본 것: `2-summary.md` 662줄 · `1-question.md` 27줄 · `3-answer.md` 477줄 = 1,166줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:43 | 사실 | "Redis Cluster, CDN, 분산 데이터베이스가 … 바로 이 원(링)을 쓴다" → Memcached 클라이언트(ketama) · CDN · 분산 데이터베이스(Dynamo·Cassandra)로 바꾸고 Redis Cluster 는 해시 슬롯 16384개를 나눠 주는 다른 방식이라고 적음 | Redis 문서 「Scale with Redis Cluster」 "Redis Cluster does not use consistent hashing, but a different form of sharding where every key is conceptually part of what we call a hash slot" · 클러스터 명세 "HASH_SLOT = CRC16(key) mod 16384" (redis/docs 저장소의 원문). 같은 주제의 정답 1번도 Redis Cluster 를 해시 슬롯으로 적는다 | 고침 |
| 3-answer.md:35 | 사실 | (노드 10 → 9 의 모듈로) "우연히 같을 확률이 대략 1/9 … 남는 키 약 11,111, 움직이는 키 약 88,889" → "1/10(두 나머지의 조합 90가지 가운데 9가지) … 약 10,000 · 약 90,000" | 목록에서 한 노드를 빼면 `h % 10` 과 `h % 9` 의 조합 90가지 가운데 같은 노드를 가리키는 것이 9가지다(세어 봄 — 가운데 노드든 맨 뒤 노드든 9). 실측 89,905 · 89,941 은 90,000 쪽에 붙는다 | 고침 |
| 2-summary.md:334–335, 3-answer.md:272 | 질문정답 · 이해 | 정리 글의 "node-0 과 node-1 의 자리가 정확히 1 만큼 떨어진다" → "node-0#0 과 node-1#0 의 자리가 961(= 31 x 31)" · 정답에 961 이 나오는 까닭 두 줄을 덧붙임 | 정답 4번과 `BalanceTest` 는 961 을 단언한다(`assertEquals(961, positions[1] - positions[0])`). 원에 올리는 이름이 `node + "#" + i` 라 다른 글자 뒤에 두 글자가 더 있고 `String.hashCode` 가 글자마다 31 을 곱한다. "정확히 1" 은 `Hashing.java` 의 주석을 옮긴 것이었다 | 고침 |
| 2-summary.md:460 · 482–483 · 651 | 사실 | "`>>` 를 쓰면 … 무한 루프가 된다" → "j 가 뒤로 가서 많은 키의 버킷 번호가 음수나 범위 밖으로 나온다" | `jumpHash` 의 `>>>` 를 `>>` 로 바꾼 변종에 이 주제의 키 2만 개 · 버킷 10 을 넣으면 반복은 모두 끝나고(100만 번 상한에 걸린 것 0), 13,288개가 음수 · 5개가 범위 밖 · 1,152개가 범위 안의 다른 버킷이다. 원본 과제의 주석도 "무한 루프이거나 범위 밖이다" 라고 적는다 | 고침 |
| 3-answer.md:260 | 사실 | (가상 노드 1,000 이 500 보다 나쁜 까닭) "자리가 많아질수록 … 무작위 변동이 다시 드러나는 구간이 있고, 이 데이터셋에서는 500 근처가 바닥이다" → 평균으로는 줄지만 500 → 1,000 의 개선 폭이 작아 이 노드 이름 · 이 키 집합에서 우연히 500 이 더 고르게 나왔다 · 40가지로 다시 재면 36가지에서 1,000 이 더 고르다 | 구현에 노드 이름 접두사 10가지 x 키 접두사 4가지를 넣어 최대/최소 비를 재면 평균이 가상 노드 100 에서 1.37 · 500 에서 1.167 · 1,000 에서 1.112 이고, 40가지 가운데 36가지에서 1,000 이 500 보다 작다. 테스트가 단언하는 것은 이 한 조합의 `at1000 > at500` 뿐이다 | 고침 |
| 2-summary.md:504 | 이해 | "가상 노드 5000개짜리 링이 1.106" → "노드마다 가상 노드 500개, 자리 5000개짜리 링" | 1.106 은 10,288 / 9,301 로 가상 노드 500(자리 5,000)의 값이다(정답 4번의 표) | 고침 |
| 3-answer.md:152 | 이해 | "되감기가 필요한 키를 270개 세어 단언한다" → "자리 6개짜리 링에서" 를 붙임 | 정리 글은 같은 것을 "자리 1000개에 18개" 로 적는다. 270 은 `ConsistentHashRingTest` 가 가상 노드 3 · 노드 2(자리 6)로 만든 링의 값이다. 자리 1,000개의 18 은 다시 재어 같음 | 고침 |
| 2-summary.md:632 · 659–662 | 구조 | 저장소 밖 절대 경로 | 공개 저장소 | 제안 |
| 2-summary.md:551–553 | 확인하지 못함 | Karger 외 1997 · Dynamo 2007 · Maglev(NSDI 2016) 논문 본문과 "저자들이 이후 Akamai 를 세웠다" 는 열지 않았다 | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 다시 잰 모듈로의 노드별 키 수(node-7 10,029 · node-9 9,996), 가상 노드 100 의 최소 8,136 · 최대 12,044 와 1,000 의 9,278 · 10,513, 점프 해시의 반복 횟수 평균 2.93(= 1 + 1/2 + … + 1/10), 테스트가 단언하는 89,905 · 11,161 · 12,044 · 10,288 · 89,941 · 10,039 · 9,827 · 28,682 · 81,566 · 24,226 · 25,678 · 50,096 · 8,649 · `{1, 100, 500}` · `slotCount` 0 의 세 자리 · 메시지의 `node-4`, 2^32 / 8,649 = 496,585, 6% 와 2.9배, README 의 TODO 수(2 · 6 · 2 · 6 = 항목 8개 x 2).
- 받아서 맞댄 출처: libketama README("Hash each server string to several (100-200) unsigned ints" · "placed on a circle called the continuum" · "return the first server in the continuum") · `ketama.c`("40 hashes, 4 numbers per hash = 160 points per server" · `ketama_md5_digest`), 점프 해시 논문 초록(arXiv 1406.2294 — "requires no storage" · "Its main limitation is that the buckets must be numbered sequentially, which makes it more suitable for data storage applications than for distributed web caching"), Cassandra 5.0 `cassandra.yaml` 의 `num_tokens`.
- 갈래별 수: 사실 4 · 질문정답 1 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 32-inverted-index

본 것: `2-summary.md` 805줄 · `1-question.md` 26줄 · `3-answer.md` 958줄 = 1,789줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:744–752 | 사실 | "df(t000) 약 346, df(t001) 그 다음, df(t199) = 2 라고 하자" 와 병합 두 줄의 풀이 → df(t000) = 346 · df(t001) = 352 · df(t199) = 2, `QUERY_ORDER` 는 비교 644(결과 53개) + 39, `SHORTEST_FIRST` 는 첫 병합(비교 231)의 결과가 비어 둘째 병합이 돌지 않는다 | 구현에 `MeasurementTest` 의 말뭉치(시드 31337 · 문서 2,000)를 넣어 재면 t001 의 df 가 t000 보다 크고, `t199 t000` 의 교집합이 0개 · 비교 231 · 방문 233 이다(`intersect` 의 반복 조건이 `!merged.isEmpty()`). `t000 t001` 은 비교 644 · 공통 문서 53개. 합계 231 · 683 은 그대로 맞다 | 고침 |
| 3-answer.md:42–43 | 사실 | 표의 "제일 흔한 낱말 t000" · "제일 드문 낱말 t199" → "흔한 낱말" · "드문 낱말" 과 df 가 제일 큰 낱말이 t000 이 아니라는 두 줄 | 같은 말뭉치에서 df 가 제일 큰 낱말은 t004(360)이고 t001 이 352, t000 이 346 이다. `skewedWord` 는 번호가 작을수록 흔하게 뽑을 뿐이다. 테스트의 딱지도 "흔한 낱말" · "드문 낱말" 이다 | 고침 |
| 2-summary.md:706 | 사실 | TODO 7~12 의 목록 "색인 넣기(`insertSorted`) … 통계(`postingCount` / `positionCount`)" → `index` / `insertSorted` · `intersect` · `search` · `searchPhrase` / `containsPhrase`, 통계 둘은 채워져 있다 | 원본 과제의 `InvertedIndexEngine.java` 에서 TODO 7 이 `index`, 10 이 `search` 이고 `postingCount` · `positionCount` 에는 TODO 가 없다. 같은 정리 글의 함수 제목도 그렇게 달려 있다 | 고침 |
| 2-summary.md:352, 3-answer.md:659 | 사실 | `LinearScanEngine` 의 넣기 "put 하나뿐이다 -> O(1)" → README 의 표는 O(1) 로 적지만 `TreeMap` 의 `put` 이라 O(log 문서 수) | 같은 줄이 `documents` 를 `TreeMap` 이라 적는다. OpenJDK 21u `TreeMap.java` "This implementation provides guaranteed log(n) time cost for the containsKey, get, put and remove operations" | 고침 |
| 2-summary.md:280 | 사실 | 점수 표의 "quantum … 11.73" → 11.74 | 3 x ln(50) = 11.7361 이다(같은 표의 1.53 · 13.82 는 반올림이 맞다) | 고침 |
| 2-summary.md:770 · 802–805 | 구조 | 저장소 밖 절대 경로 | 공개 저장소 | 제안 |
| 2-summary.md:680 · 682, 3-answer.md:519 · 644 | 확인하지 못함 | MySQL 문서의 "inverted index design" 은 문서 서버가 오류 쪽만 돌려주어 받지 못했다 · nori · 건너뛰기 포인터 · WAND 는 출처를 열지 않았다(정답은 "내 추론" 으로 밝힘) | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 다시 잰 df 346 · 2 와 `t198 t199` 의 방문 8(df 7 과 2 — 옮기기 2 + 전진 6), 문서 길이 8~40, 정리 글의 작은 예(포스팅 8 · 위치 9 · df 3 · N 4 · 0.2877 · 0.5754 · 0.8631)와 병합 다섯 걸음, 3 x ln 5 = 4.828313737302301 · ln 2.5 와 그 3배, 40,158 / (37,348 + 40,158) = 51.8%, 테스트 이름과 단언들(`shuffledDocIds` 의 인자 · `AnalyzerMismatchTest` 의 네 가지 · `phraseIsStrictlyNarrower`), 33번 `TreeFileSystem.lookup` 을 옮긴 코드, 35번의 자 이름.
- 받아서 맞댄 출처: Elasticsearch 문서 `standard` 분석기("`stopwords` … Defaults to `_none_`" · "Stop Token Filter (disabled by default)"), SQLite FTS5 문서("FTS5 uses a series of b-trees" · "the keys are document terms or term prefixes and the associated values are "doclists""), PostgreSQL 「Preferred Index Types for Text Search」("GIN indexes are the preferred text search index type. As inverted indexes, they contain an index entry for each word (lexeme), with a compressed list of matching locations").
- 갈래별 수: 사실 5 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 33-filesystem

본 것: `2-summary.md` 745줄 · `1-question.md` 26줄 · `3-answer.md` 934줄 = 1,705줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:652 · 655 | 사실 | "과제(TODO 24개 …)" → 25개 · `TreeFileSystem` 의 TODO 목록 끝의 "등" → `link` | README 가 `Paths` 5 · `TreeFileSystem` 13 · `FlatPathFileSystem` 7 이라 적고, 같은 정리 글의 함수 제목도 TODO 1~25 다. 13번째가 TODO 18 `link` 다 | 고침 |
| 3-answer.md:209 | 사실 | "자식 셋을 얻으려고 항목 342개를 전부 본다" → "자식 넷" | `lsCostsTheWholeMapWhenFlat` 이 `fill(fs, "/a", 4, 3)` 으로 `/a` 아래에 d0~d3 넷을 만든다. 같은 정답 3번도 "답의 크기(자식 4개)" 라 적는다 | 고침 |
| 2-summary.md:681 | 사실 | (지웠는데 용량이 안 준다) "`sizeOf("/")`(실무에서는 `df`)가 그대로다" → "내용이 차지하는 용량(실무에서는 `df`)이 그대로다" | 이 구현의 `size` 는 이름마다 내용 길이를 더하므로 하드 링크 둘 가운데 하나를 `rm` 하면 `size("/")` 는 준다. 그대로인 것은 `Blob` 하나가 차지하는 내용이다. `sizeOf` 는 `private` 이라 경로를 받지 않는다 | 고침 |
| 2-summary.md:630, 3-answer.md:485 | 낡음 | "계층형 네임스페이스를 가진 저장소는 다를 수 있다 [?]" → S3 디렉터리 버킷은 계층형 네임스페이스를 쓰고 객체 하나의 이름을 바꾸는 `RenameObject` 가 있다 · "S3 에는 디렉터리 이름 바꾸기 API 가 아예 없다" → "S3 범용 버킷에는 폴더 이름 바꾸기가 없다(콘솔 문서도 그렇게 적는다)" | AWS 문서 「Organizing objects … by using folders」 "Amazon S3 general purpose buckets have a flat structure instead of a hierarchy" · "Folders can be created, deleted, and made public, but they can't be renamed" · 「Directory buckets」 "Directory buckets use a hierarchical namespace that organizes objects into directories" · API `RenameObject` "Renames an existing object in a directory bucket that uses the S3 Express One Zone storage class" | 고침 |
| 2-summary.md:695 | 이해 | "`find`·`sizeOf`·`rmdir -r`가 멈추지 않거나" → "`find`·`size`·`rmr`" | 계약의 연산 이름은 `size` · `rmr` 이다(`rmdir -r` 은 이 글에도 유닉스에도 없는 꼴) | 고침 |
| 2-summary.md:309 | 이해 | 그림의 "("a" 아래 4 개가 통째로 떨어져 나감)" → ""a" 와 그 아래 3 개" | 그림에서 a 아래는 b · f.txt · g.txt 셋이다 | 고침 |
| 2-summary.md:715 · 742–745 | 구조 | 저장소 밖 절대 경로 | 공개 저장소 | 제안 |
| 2-summary.md:629 · 631 · 714, 3-answer.md:297 | 확인하지 못함 | 리눅스 VFS 의 dentry 캐시 · git 트리 객체 · OSTEP 40장의 번호는 출처를 열지 않았다 | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 테스트 수(34 x 2 + 12 + 7 + 4 = 91), `fill` 이 만드는 항목 수(21 · 85 · 341 · 342 · 344), 22 · 343 · 345 의 셈, 3,200 = 12 x 200 + 800, `cannotGoAboveRoot` 의 다섯 줄, 테스트의 딱지와 메시지들, `MeasurementTest` 주석의 66(정답이 이미 밝힘). JDK 21 의 `Path.of("/..").normalize()` 는 `/`, `Path.of("/ab").startsWith(Path.of("/a"))` 는 false 로 정리 글의 말과 맞다(돌려 봄).
- 받아서 맞댄 출처: 위의 AWS 문서 셋.
- 갈래별 수: 사실 3 · 질문정답 0 · 낡음 1 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 34-dependency-resolver

본 것: `2-summary.md` 549줄 · `1-question.md` 27줄 · `3-answer.md` 939줄 = 1,515줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:361–363 · 466 · 564 | 사실 | (겹친 다이아몬드 18층에서 검은색을 무시하면) "2^18 = 262,144 번" → l0 에서 1 + 2 + … + 2^18 = 524,287 번, r0 에서 또 그만큼 = 1,048,574 번 | `walk` 의 조건을 `c != GRAY` 로 바꾼 변종을 `memoisationKeepsItLinear` 의 그래프(노드 38)에 돌리면 방문이 1,048,574 다(1 · 2 · 3층에서는 6 · 14 · 30 으로 2^(n+2) - 2). "2^18" 은 테스트 주석의 어림이다 | 고침 |
| 2-summary.md:385–386, 3-answer.md:745 · 834 | 사실 | DFS 의 `layers()` 가 "후위 순서를 다시 훑어" 계산한다 → `resolve()` 가 낸 순서(후위를 뒤집은 위상 순서)를 앞에서부터 훑는다 | `impl/DfsResolver.java` 의 `layers()` 가 `List<String> order = resolve();` 뒤 `for (String name : order)` 로 돌며 뒤엣것에 `mine + 1` 을 퍼뜨린다. 앞엣것의 층이 먼저 정해져야 하므로 후위 그대로는 성립하지 않는다(원본 주석의 "후위 순서로 훑으면" 을 옮긴 풀이였다) | 고침 |
| 3-answer.md:691 | 이해 | 순환 측정의 "a -> c, b -> a, c -> b (고리 셋: a -> b -> c -> a 방향)" → "dependsOn(a, c), dependsOn(b, a), dependsOn(c, b) (간선은 a -> b -> c -> a)" | 이 글에서 `->` 는 "먼저 → 나중" 의 간선인데 그 줄만 "기댄다" 방향으로 적혀 간선으로 읽으면 고리가 a → c → b → a 가 된다. 테스트는 `dependsOn` 셋을 부른다 | 고침 |
| 3-answer.md:385 | 이해 | (검은색을 무시한 작은 다이아몬드) "답은 여전히 맞다" → "(후위 목록에 d 를 두 번 넣지만 않으면)" 을 붙임 | 조건만 바꾼 변종은 `[a, c, d, b, d]` 를 내어 개수 검사에 걸린다. 같은 정답 위쪽도 "중복 추가를 막는 코드가 있으면" 이라 적는다 | 고침 |
| 2-summary.md:520 · 546–549 | 구조 | 저장소 밖 절대 경로 | 공개 저장소 | 제안 |
| 2-summary.md:432 | 확인하지 못함 | "npm 은 패키지 간 순환을 허용하고 설치한다" · Gradle 의 순환 오류 — npm 의 `install` 문서에서 그 대목을 찾지 못했고 Gradle 문서는 열지 않았다 | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 다시 잰 칸의 `[root, b, m, z, leaf]` 와 DFS 의 `[root, z, m, leaf, b]`, 다이아몬드의 방문 4 대 5, 정리 글의 칸 표 다섯 걸음과 DFS 따라가기(후위 `[d, b, c, a]`), 순환 예의 진입 차수, 99 → 49 → 24 → 11 → 5 → 2 → 0, 231 / 31 과 87%, 테스트의 단언들(`selfLoopPath` · `completedBranchesAreNotPartOfTheCycle` · `reportsOneCycle` · `messageCarriesThePath` · 층이 같다는 단언), 35번 README 의 512 와 17 · 다섯 구현 · first fit, 35번 계약의 자 이름.
- 받아서 맞댄 출처: Spring Framework 문서 「Dependency Injection」("detects this circular reference at runtime, and throws a `BeanCurrentlyInCreationException`"), Spring Boot 2.6 릴리스 노트("Circular References Prohibited by Default … `spring.main.allow-circular-references`"), Terraform `internal/command/command.go`(`const DefaultParallelism = 10`) · `apply.go` 의 도움말("-parallelism=n  Limit the number of parallel resource operations. Defaults to 10."), Airflow `utils/dag_cycle_tester.py`(`check_cycle` · ":raises AirflowDagCycleException: If cycle is found in the DAG.").
- 갈래별 수: 사실 2 · 질문정답 0 · 낡음 0 · 이해 2 · 문장 0 · 구조 제안 1 · 확인하지 못함 1.

### 묶음 08 합계

본 줄 7,619. 고침: 사실 18 · 질문정답 2 · 낡음 1 · 이해 7 · 문장 0(= 28). 구조 제안 5 · 확인하지 못함 5. 질문의 글을 고친 곳 없음. 문장은 읽으며 다듬을 곳을 찾았으나 뜻을 바꾸지 않고 손댈 곳이 없었다. 받아 둔 출처 원문(PostgreSQL 문서 셋 · bedtools 문서 · 리눅스 소스 둘 · Redis 문서 둘 · libketama 의 README 와 소스 · Elasticsearch 문서 둘 · SQLite FTS5 문서 · AWS 문서 셋 · Spring 문서와 릴리스 노트 · Terraform 소스 둘 · Airflow 소스 · npm 문서)은 저장소에 싣지 않았다.

### 다음 묶음이 알아야 할 것 (묶음 08)

- **"A 가 틀리면 답은 맞고 비용만 는다" 는 문장은 그 값을 쓰는 연산마다 따로 본다.** 요약값이 실제보다 클 때 전부 모으는 쪽(`findAll`)은 답이 맞지만, 한 갈래만 타는 쪽(`findAny`)은 답을 놓쳤다. 원본 과제의 주석을 그대로 옮긴 풀이였고, 변종을 한 줄 바꿔 만들어 임의 입력으로 대조하면 가려진다.
- **테스트 주석의 "2^N 번" · "무한 루프" 같은 어림은 변종을 돌려 수를 센다.** 2^18 은 1,048,574 였고, `>>` 변종은 무한 루프가 아니라 음수 버킷이었다. 한 조합의 측정(가상 노드 1,000 이 500 보다 나쁘다)에 붙인 까닭도 조합을 바꿔 다시 재면 우연인지 드러난다.
- **"제일 흔한" · "그 다음" 처럼 순서를 말하는 딱지는 실제 값을 잰다.** 번호가 작을수록 흔하게 뽑는 규칙이지 t000 의 df 가 제일 크지는 않았다. 병합의 풀이("그 결과 x 다음 리스트")도 첫 병합의 결과가 비어 다음 걸음이 없었다.
- **정리 글의 "TODO N개" 와 목록은 함수 제목에 달린 TODO 번호와 맞댄다**(24 대 25 · 통계 함수가 TODO 목록에 든 것). 정리 글 안의 연산 이름(`sizeOf("/")` · `rmdir -r`)은 계약 절의 이름과 맞댄다.
- 35-allocator 의 정답이 34번을 번호로 가리키며 요약한 문장(자의 수 · "262,144" 같은 수)이 있으면 이 묶음에서 고친 값과 맞댄다. 35번 README 는 "계약 테스트 117개 · 다섯 구현 · first fit 169 / 1,467" 을 적는다.

### 묶음 08 의 출처 대조 (2026-12-23)

고친 28 곳을 원본 과제의 구현이나 따로 짠 스크립트로 다시 재고, 출처를 새로 받아 맞대었다. 새로 쓴 문장 셋이 넓어서 좁혔다(여섯 줄). 되돌린 것은 없다.

- 30-interval-tree 2-summary.md:312, 3-answer.md:642 · 656 — `maxEnd` 가 실제보다 클 때 `findAny` 가 답을 "놓친다" → "놓칠 수 있다". 빈 부분트리에 0 을 주는 변종에 음수 좌표 구간 30개 · 질의 2,000번을 따로 만들어 넣으면 810번 틀리고 나머지는 맞다(`findAll` 은 0번 틀림).
- 31-consistent-hashing 3-answer.md:260 — 500 에서 1,000 으로 갈 때의 개선이 변동에 "묻힌다" → "묻힐 때가 있다". 바로 아랫줄이 40가지 가운데 36가지에서 1,000 이 고르다고 적으므로 늘 묻히는 것이 아니다. 다른 접두사 40가지로 재면 33가지다.
- 31-consistent-hashing 2-summary.md:460 · 651 — `>>` 변종의 버킷 번호가 음수나 범위 밖으로 나온다는 말에 "많은 키" 를 붙였다. 키 2만 개 가운데 13,293개가 그렇고 5,555개는 원래 답과 같다.
- 다시 잰 것: 방문 5,229 · 412,371 · 392,858 · 800,000(답 1,943), 등호 변종의 스위핑 2 · 4, 모듈로 이동 89,905 · 89,941 과 조합 90 가운데 9, WEAK 의 961, 평균 비 1.372 · 1.167 · 1.112, df 346 · 352 · 360 · 2 와 포스팅 37,348, 비교 644 + 39 · 231, 3 x ln 50 = 11.736, 검은색을 무시한 방문 6 · 14 · 30 · 1,048,574.
- 새로 받은 것: AWS 문서 셋(폴더 · 디렉터리 버킷 · `RenameObject`), Redis 「Scale with Redis Cluster」, Cassandra 의 Dynamo 문서, OpenJDK 21u `TreeMap.java`, libketama 의 README("replace how our memcached clients mapped keys to servers").

## 묶음 09 (2026-12-23)

기준 `origin/main` a6b11ef7(작업 트리의 앞선 커밋 66982cd1 위에서 시작). 이번 묶음은 주제 셋이다(35-allocator · 43-ds-symptom-index · 44-ds-incidents) — 셋 다 `4-study.md` 가 없어 세 파일씩 보았다. 검사: 검사기 테스트 335 · 동기화 스크립트 테스트 35 통과, `check_notes.py --all` 873 PASS / 0 FAIL(시작할 때 잰 수와 같음), 영역 표 생성기 `--check` 통과. 제목 줄 · 질문과 정답의 번호와 수(11 · 8 · 9) · 파일 목록은 `origin/main` 과 같다. 질문의 글은 고치지 않았다.

### 35-allocator

본 것: `2-summary.md` 883줄 · `1-question.md` 26줄 · `3-answer.md` 977줄 = 1,886줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:362–375 | 사실 | (버디가 쪼갤 때 앞쪽 반을 내놓으면) "512 는 512 의 배수다. 아직 괜찮다 … 768 은 256 의 배수다. 여기까지도 우연히 맞는다" → 뒤쪽 반의 시작도 늘 그 크기의 배수라 짝 계산은 그대로 성립하고 달라지는 것은 주소다(256 넷이 768 · 512 · 256 · 0 으로 나간다). 앞쪽을 내놓으면서 `address` 를 옮기지 않으면 다음 `allocate` 가 같은 주소를 또 준다 | 정답 구현의 `allocate` 를 작은 스크립트로 옮겨 두 변종을 만들었다. "앞쪽을 내놓고 `address` 를 뒤로 옮기는" 변종은 용량 1024 · 크기 1~100 의 임의 할당 · 해제 400걸음을 씨앗 200개로 돌려 겹침 0 · 전부 돌려준 뒤 통짜 복귀 200번이다. "앞쪽을 내놓고 `address` 를 그대로 두는" 변종은 첫 `allocate(256)` 뒤 두 번째가 같은 주소 0 을 준다. 과제의 TODO 8 주석("반대로 하면 주소가 2의 거듭제곱의 배수가 아니게 되고")은 첫 변종에는 맞지 않는다 — 그렇게 적었다 | 고침 |
| 2-summary.md:812 | 사실 | "삽입 후 이웃과 겹치는지 검사한다" → "목록에 끼우기 전에 뒤쪽 이웃과 겹치는지 검사한다" | `impl/FreeListAllocator.java` 의 `insertAndCoalesce` 가 `free.add(i, block)` 앞에서 `free.get(i).start < block.end()` 하나만 본다 | 고침 |
| 2-summary.md:762 | 낡음 | "슬랩(slab) 계열 할당자(SLAB·현재 기본 SLUB)" → "(지금 리눅스 소스에 있는 구현은 SLUB 하나다)" | 리눅스 `mm/Kconfig`(오늘 받은 master) 의 「Slab allocator options」 에 `config SLUB` / `def_bool y` 만 있고 `config SLAB` 과 고르는 `choice` 가 없다. os 영역의 `11-heap-allocation` 도 같은 말을 적는다 | 고침 |
| 2-summary.md:161–162 | 이해 | "주소가 범위 밖이면 … 예외를 던진다 / 회수는 안 하지만 던지지도 않는다" → 둘째 줄 앞에 "범위 안의 주소면" | 두 줄이 맞붙어 "던진다 / 던지지도 않는다" 로 읽혔다. `BumpAllocator.free` 는 범위 밖에서만 던진다 | 고침 |
| 2-summary.md:171 | 이해 | "ignoredFrees() = 1 로 낭비량만 세어둔다" → "무시한 free 의 횟수만 세어둔다" | `ignoredFrees()` 는 `freeCalls`(불린 횟수)를 돌려준다. 바이트가 아니다 | 고침 |
| 3-answer.md:285 · 823 | 이해 | "덩어리 16개 상태에서 … scanned += 17" → 16바이트 덩어리 16개와 맨 끝의 큰 덩어리 하나(목록 길이 17)임을 밝힘 | `firstFitScansLeast` 는 16바이트 32개를 떼고 짝수 번째 16개를 돌려준다 — 남은 [512, 1024) 까지 자유 블록은 17개다(스크립트로 옮겨 1 대 17 을 다시 잼). "16개" 는 테스트 출력의 딱지다 | 고침 |
| 3-answer.md:531–532 | 이해 | "올림이 안 일어나고, 그러면 버디의 이점이 통째로 사라진다" → 올림이 없어 버디가 치르는 값은 0 이지만, 크기가 전부 같아 빈 자리 목록도 조각이 제각각이 되지 않으니 버디가 앞설 것이 없고, 한 칸 걸러 비우면 짝이 사용 중이라 버디도 못 합친다 | 같은 정답 2번은 "요청이 이미 2의 거듭제곱이면 올림이 안 일어난다. 대가가 0 이 된다" 로 버디가 유리하다고 적는다. 올림은 버디의 값이지 이점이 아니어서 두 문장이 맞서 읽혔다. 두 구현 모두 512 / 16 / 32 인 것은 테스트의 단언 그대로다 | 고침 |
| 3-answer.md:977 | 질문정답 | (C3) "이미 2의 거듭제곱이면 올림이 없어 이점이 사라진다(정답 5번 참고)" → "버디라고 외부 단편화를 피하지는 못한다(16바이트만 오가는 한 칸 걸러 비우기에서는 버디도 똑같이 32조각 — 정답 4번·5번 참고)" | 위와 같은 맞섬. 버디의 그 실험은 정답 4번에 있다 | 고침 |
| 3-answer.md:916 | 질문정답 | "순간적으로 1.5배(2배 확장 시)의 공간이 필요하다" → "옛 배열의 3배(2배 확장 시 — 새 배열 기준으로는 1.5배)" | 가리키는 `01-dynamic-array/3-answer.md` 가 "옛 배열의 3배(2배 확장 시 — 새 배열 기준으로는 1.5배)" 라 적는다. 바로 아랫줄도 "`n` 짜리와 `2n` 짜리를 동시에" 다 | 고침 |
| 3-answer.md:353 | 이해 | 그림의 머리 "(전제가 깨지는 경우)" → "(전제가 정말 깨지는지 따라가 본다)" | 바로 아래에서 짝 계산이 그대로 성립한다고 고쳤는데 머리는 깨진다고 말하고 있었다 | 고침(대조 뒤) |
| 3-answer.md:977 | 질문정답 | "2의 거듭제곱 근처면 … 올림 낭비가 작다" → "같거나 조금 작으면 … (조금 크면 거꾸로다 — 33을 달라면 64를 주어 31이 갇힌다)" | "근처" 에는 거듭제곱 바로 위도 들어가는데 정답 2번의 낭비 표에서 그 자리가 가장 나쁘다(33 → 31, 65 → 63) | 고침(대조 뒤) |
| 1-question.md:9 | 구조 | 질문 3 의 "그 전제가 깨지면(쪼갤 때 앞쪽 반을 내놓으면)" 은 앞쪽을 내놓는 것만으로는 전제가 깨지지 않는다 — "쪼갤 때 주소를 옮기지 않으면" 이나 "헤더를 붙여 주소를 밀면" 으로 바꾸는 안 | 위 첫 줄의 측정. 질문의 글이라 고치지 않았다(정답이 그 경우를 갈라 적는다) | 제안 |
| 2-summary.md:850 · 880–883 | 구조 | 저장소 밖 절대 경로 | 공개 저장소 | 제안 |
| 2-summary.md:760 · 763 · 765 | 확인하지 못함 | glibc `malloc` 의 bin 넷 · HotSpot TLAB · jemalloc · tcmalloc 의 size class 는 출처를 열지 않았다 | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): 테스트 수(21 x 5 + 8 + 4 = 117, + 8 = 125), TODO 1~10, 요청 300개의 실패 169 / 170 / 178 · 덩어리 7 / 7 / 9 · 훑은 횟수 1,467 / 1,886 / 2,519(요청 열을 스크립트로 옮겨 다시 잼 — 셋 다 같다), 512 / 16 / 32 와 `allocate(17)`, 33바이트 16번 · 528 · 496 · first fit 31번, 버디 낭비 표(15 · 31 · 63), 정리 글의 그림들(자유 목록의 분할 · 병합 세 걸음 · 세 전략의 `allocate(10)` · 버디의 `allocate(10)` 과 `free(0)` · 16 XOR 16 = 0, 32 XOR 16 = 48), 예외 메시지 둘, `/proc/buddyinfo` 의 열(커널 문서 "Each column represents the number of pages of a certain order which are available"), 영역 표의 `31-allocator`, 34번이 고친 값과 겹치는 문장 없음.
- 받아서 맞댄 출처: 리눅스 `mm/Kconfig` · `Documentation/filesystems/proc.rst`. 원본 과제의 구현 · 테스트 · README 는 읽어서 맞대었다(저장소에 싣지 않았다).
- 갈래별 수: 사실 2 · 질문정답 3 · 낡음 1 · 이해 5 · 문장 0 · 구조 제안 2 · 확인하지 못함 1.

### 43-ds-symptom-index

본 것: `2-summary.md` 409줄 · `1-question.md` 17줄 · `3-answer.md` 80줄 = 506줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:164 | 사실 | "`toString()`을 부르는 순간 터짐, `appendRange`가 수만 번" → "`appendAll` 재귀가 수만 겹(트레이스에는 1024줄까지만 남는다)" | 원본 과제의 `impl/Rope.java` 에서 `toString()` 이 부르는 재귀는 `appendAll` 이다(`appendRange` 는 `substring` 쪽). 가리키는 28-rope 의 장애 1 도 묶음 07 에서 `appendAll` 로 바로잡혔다. 처음에는 "트레이스에 … 수만 번" 으로 고쳤으나 같은 글의 0-1 실험(트레이스는 1024줄에서 잘린다)과 어긋나 다시 바로잡았다 | 고침 |
| 3-answer.md:25–27 · 2-summary.md:359 | 구조 | 정답 2번은 "덤프 여러 장 → 키 수 → 키 클래스" 순서로 가르고, 정리 글 장애 2 의 대처와 2절 그림은 "키 수 → 덤프 → 공유 여부" 순서다. 질문이 "가장 싼 관찰을 순서대로" 를 물으므로 한쪽으로 맞추는 안(핵심 문장은 덤프를 "가장 싼 구분" 이라 적는다) | 둘 다 성립하는 순서라 어느 쪽이 틀렸다고 할 근거가 없다 | 제안 |

- 대조만 하고 고치지 않은 것(맞음): `이름 k` 로 가리킨 leaf 의 시나리오 번호 전부(1~7절의 예순 남짓 — 가리킨 주제마다 「장애 시나리오와 대처」 의 k번째 제목과 맞대었다), leaf 에서 옮긴 수(19,415~41,224 · 1만 200 / 1만 300 · 19,628 / 19,726 · 688~826 ms · `size()` 400 언저리 · 용량 3 에 키 4개 · 집필 16번 중 2번과 점검 8번 중 1번 · `[a, b, d]`), 44번 실험 A 에서 옮긴 46~68 ms 와 31.7~35.3초, 정답 4번의 커서와 크기, `capacity/4`.
- 받아서 맞댄 출처: OpenJDK 21u `globals.hpp`(`product(intx, MaxJavaStackTraceDepth, 1024, …`) · `globals_linux_x86.hpp`(`ThreadStackSize, 1024`) · `ArrayList.java`("the fail-fast behavior of an iterator cannot be guaranteed" · "on a best-effort basis") · `HashMap.java`(`TREEIFY_THRESHOLD = 8` · `MIN_TREEIFY_CAPACITY = 64` · "Note that this implementation is not synchronized."), JDK 21 `jcmd` 문서(`Thread.print` · `GC.class_histogram` · `GC.heap_dump` · `JFR.start`). 0-1 실험과 적용 3 의 코드는 다시 돌리지 못했다(JDK 21 없음) — 읽어서 대조했다.
- 갈래별 수: 사실 1 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 0.

### 44-ds-incidents

본 것: `2-summary.md` 398줄 · `1-question.md` 18줄 · `3-answer.md` 82줄 = 498줄.

| 파일:줄 | 갈래 | 앞 → 뒤(또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:99 · 284 · 390, 3-answer.md:37 | 낡음 | "Tomcat `maxParameterCount` 기본 10000 등"(판 없이) → 7.0 · 9.0 · 10.1 문서는 기본 10000, 11.0 문서는 1000. 7 의 줄에는 11.0 이 넘는 요청을 거부한다는 말도, 출처 목록에는 세 판의 문서 주소도 붙임 | Tomcat HTTP 커넥터 문서 — 7.0 "Parameter and value pairs beyond this limit will be ignored. … a default of 10000 is used" · 9.0(9.0.125) 과 10.1(10.1.63) "a default of 10000 is used" · 11.0(11.0.30) "Requests that exceed this limit will be rejected. … a default of 1000 is used" | 고침 |
| 2-summary.md:266 | 이해 | (43번 2절은 덤프의 진행 · 멈춤을) "첫 질문으로 둔다" → "둘을 가르는 관찰로 둔다" | 43번 2절의 머리 문장과 그림은 "입력이 외부에서 오는가" 부터 묻고, 덤프는 갈래를 가르는 관찰로 나온다 | 고침 |
| 2-summary.md:172 · 180 | 확인하지 못함 | JDK-6423457 의 등록일 · 종료 판정 · 평가 기록 — bugs.openjdk.org 가 403 을 돌려주었다(글도 평가 기록은 보관 사본으로 읽었다고 적는다) | — | 확인하지 못함 |
| 2-summary.md:35 · 101 | 확인하지 못함 | SipHash 논문의 참고문헌이 발표 제목을 "Efficient …" 로 적는다는 말(논문을 열지 않음) · `String.hashCode` 를 랜덤화하지 않은 까닭(글이 이미 `[?]` 로 표시) | — | 확인하지 못함 |

- 대조만 하고 고치지 않은 것(맞음): advisory 의 설명 · 영향 판 · 수정 판 · 타임라인 · CVE 목록(Java · Python 줄 없음)과 표 두 개, 28C3 발표의 제목과 날짜 · "99% of CPU for several minutes to hours", 실험 A 의 배율 전부(약 5~6.6배 · 2.9~4.8배 · 0.6~5.2배 · 114~125배 · 97~495배 · "2천 배가 넘는다")와 `"Aa"` · `"BB"` 의 2112 · `"AaBB"` 의 2,031,744, 실험 C 의 세 걸음(손으로 따라감), 정답 6번의 그림. 실험 A · B · C 는 다시 돌리지 못했다(JDK 21 · Docker 없음).
- 받아서 맞댄 출처: oCERT-2011-003, JEP 180("will improve collision performance for any key type that implements Comparable" · "can then be removed" · Hashtable 과 WeakHashMap 의 되돌림), Oracle 「Collections Framework Enhancements in Java SE 7」("By default, the threshold is -1" · "The recommended value is 512" · "The value -1 is a synonym for 2147483647"), PEP 456("On strict C89 platforms without a 64 bit data type, or architectures such as SPARC, FNV is selected as fallback" · "Only a proper cryptographic hash function prevents the extraction of secret randomization keys"), Python 언어 레퍼런스("Changed in version 3.3: Hash randomization is enabled by default." · "the worst case performance of a dict insertion, O(n²) complexity") · 명령줄 문서("Specifying the value 0 will disable hash randomization.") · What's New in Python 3.11(`siphash13`), Tomcat 문서 넷, jdk7u `HashMap.java`(`transfer()` 598~614행 · `ALTERNATIVE_HASHING_THRESHOLD_DEFAULT = Integer.MAX_VALUE`), jdk21u `HashMap.java`("preserve order" · `newHashMap` 의 `@since 19`), 28C3 발표 페이지, Paul Tyma 의 글(2009-06-09).
- 갈래별 수: 사실 0 · 질문정답 0 · 낡음 1 · 이해 1 · 문장 0 · 구조 제안 0 · 확인하지 못함 2.

### 묶음 09 합계

본 줄 2,890. 고침: 사실 3 · 질문정답 3 · 낡음 2 · 이해 6 · 문장 0(= 14). 구조 제안 3 · 확인하지 못함 3. 질문의 글을 고친 곳 없음. 문장은 읽으며 다듬을 곳을 찾았으나 뜻을 바꾸지 않고 손댈 곳이 없었다. 받아 둔 출처 원문(리눅스 소스 둘 · oCERT 권고문 · JEP 180 · Oracle 문서 · PEP 456 · Python 문서 셋 · Tomcat 문서 넷 · jdk7u 와 jdk21u 의 소스 넷 · 28C3 발표 페이지 · Tyma 의 글 · `jcmd` 문서)은 저장소에 싣지 않았다. 이 묶음으로 `cs/data-structure/` 의 주제를 모두 보았다.

### 다음 묶음이 알아야 할 것 (묶음 09)

- **과제의 TODO 주석이 말하는 "반대로 하면 깨진다" 는 변종을 실제로 만들어 돌린다.** 버디의 "앞쪽 반을 내놓으면" 은 주소만 달라지고 깨지지 않았다 — 깨지는 것은 주소를 옮기지 않는 다른 변종이었다. 정답이 "우연히 맞는다" 처럼 얼버무린 자리가 그 신호다.
- **색인 글(증상 → leaf)은 가리킨 leaf 가 앞선 묶음에서 고쳐졌는지 본다.** 43번이 옮겨 적은 메서드 이름은 28-rope 가 고쳐지기 전의 것이었다. `git diff origin/main -- <가리킨 주제>` 로 바뀐 줄을 먼저 훑으면 빠르다.
- **판 없이 적힌 기본값은 판마다 문서를 연다.** Tomcat 의 `maxParameterCount` 는 7.0 · 9.0 · 10.1 에서 10000, 11.0 에서 1000 이었다.
- 다른 영역에 알릴 것: `algorithm/12-hash-functions` · `cs/data-structure/05-hashmap` 이 Tomcat 의 파라미터 상한 기본값을 판 없이 적었는지(이번에 훑은 두 글의 정리 글에는 그 낱말이 없었다), `os/11-heap-allocation` 의 SLUB 문장은 오늘의 `mm/Kconfig` 와 맞는다.
- 묶음 밖에 남긴 것: `28-rope/2-summary.md` 의 장애 1 은 "스택 트레이스에 `appendAll` 이 수만 번 반복된다" 고 적는다 — 기본 설정의 트레이스는 1024줄에서 잘리므로(43번의 0-1 실험) "재귀가 수만 겹" 으로 바꾸는 안.
