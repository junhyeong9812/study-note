# cs/algorithm — 학습 글 검증 기록

- 무엇을: `cs/algorithm/` 주제의 정리 글 · 질문 · 정답을 끝까지 읽고 여섯 가지(사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장)를 보았다. 이 영역의 첫 다섯 주제에는 `4-study.md` 가 없다.
- 어떻게: 사실은 1차 출처(OpenJDK · CPython · gcc · glibc · PostgreSQL 의 소스와 공식 문서, 논문 · 강의 원문)를 직접 받아 글자 그대로 대조했고, 과제 이식 주제의 수치는 원본 과제 저장소(myway)의 코드 · 테스트와 대조했다. 흐름 그림과 횟수는 같은 알고리즘을 작은 스크립트로 다시 돌려 맞춰 보았다.
- 남긴 것: 받아 둔 원문과 스크립트(`sim.py` · `merge_sim.py` · `hoare.py`)는 저장소에 싣지 않았다. 절의 제목 · 질문의 번호와 수 · 파일 이름은 바꾸지 않았고 질문 글은 한 줄도 고치지 않았다.

## 묶음 01 (2026-12-23 · 기준 `bc4f44ba`)

### 01-algorithm-basics

본 것: `2-summary.md` 258줄 · `1-question.md` 18줄 · `3-answer.md` 67줄(343줄). 원본 `cs/foundations/algorithm-basics/README.md` 251줄도 함께 읽었다.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:30 | 낡음 | (없음) → "이 노트가 말하는 "원본 코드"와 "원본 오류"는 처음 옮긴 원고(2026-09-05)의 것이다. 링크한 원본은 2026-10-05에 그 오류를 고쳤다 — 지금은 `binary_search`의 `data.sort()`가 주석으로 바뀌었고, §1의 예에 조건이 붙었고, §4의 "3번 비교"에 최악 4번이 덧붙었고, 거품 정렬에 조기 종료가 들어 있다." | 이 저장소의 `git log -- cs/foundations/algorithm-basics/README.md`: `258c53ee`(2026-09-05 이관) · `d7fc2deb`(2026-10-05 14:40 "기초 노트 코드 버그·조건" 정정 — `data.sort()` 삭제, `swapped` 조기 종료 추가, §1 예에 조건, §4 "3번 비교"에 "10개에서 최악은 4번" 덧붙임). 노트는 같은 날 13:36 의 `d292d2d1` 에 쓰였다. 링크를 따라가면 노트가 말하는 "원본 오류"가 보이지 않는다. | 고침 |
| 3-answer.md:14 | 사실 | "최악은 … 4번(예: 10을 찾거나 없는 값)" → "(예: 10을 찾거나, 10보다 큰 없는 값을 찾을 때)" | 원본 루프를 그대로 옮긴 `sim.py`: `[1..10]` 에서 없는 값 0 은 3번, 11 은 4번. "없는 값"이 모두 최악은 아니다. | 고침 |
| 1-question.md:8 · 9 · 13 | 질문정답 | 제안: 질문 4 · 5 · 9 의 "원본"을 "고치기 전 원본"으로 | 위와 같은 까닭. 정리 글만 읽으면 풀 수 있어 질문 글은 두었다(불변식 2). | 제안 |
| 2-summary.md:211 | 이해 | 제안: "데이터가 크기 단위로 늘 때마다 다시 잰다"의 "크기 단위"가 무엇인지(자릿수? 10배?) 풀어 쓰기 | 뜻을 하나로 정할 수 없어 고치지 않았다. 정답 8 은 "데이터 증가 때 다시 잰다". | 제안 |
| 2-summary.md:63~79 | 구조 | 제안: 실험 출력의 번호가 `[1]` · `[3]` 다음에 85줄 뒤의 절에서 `[2]` 가 나온다 — 출력 순서대로 절을 두거나 번호를 풀어 쓰기 | 읽는 차례와 출력의 번호가 어긋난다. | 제안 |
| 2-summary.md:120 · 222 | 사실 | "Bloch(2006)는 이 버그가 JDK `Arrays.binarySearch`에 약 9년 있었다고 보고했다. 원소가 2³⁰개 이상인 배열에서 드러난다" | Bloch 원문(2006-06-02) "after lying in wait for nine years or so" · "2<sup>30</sup> or greater (roughly a billion elements)" · "In C this causes an array index out of bounds with unpredictable results" — 글과 같다. | 문제 없음 |

- 확인해서 맞은 것: `Arrays.java` 92~95행의 Javadoc 인용("offers O(n log(n)) performance on all data sets" — `jdk-21.0.12-ga` 태그 기준 92행부터. 지금의 `master` 는 한 줄 당겨져 91행부터) · `DualPivotQuicksort.java` 의 "Switch to heap sort if execution time is becoming quadratic" · `binarySearch` 의 "the results are undefined" · JLS §4.2.2 "The integer operators do not indicate overflow or underflow in any way" · C11 N1570 §6.5 ¶5(범위를 벗어난 결과는 정의되지 않은 동작) · 이진 탐색 비교 횟수 표(`sim.py` 로 3 · 6 · 9 · 19회와 최악 4 · 7 · 10 재현) · 오버플로 값 −397483648(손 계산).
- 문장 다듬기: 1줄. `2-summary.md:24` "이진 탐색은 "가나다순"(정렬)이라는 전제를 대가로 낸다" → "이진 탐색은 빠른 대신 "가나다순"(정렬)이라는 전제가 필요하다".

### 01-elementary-sort

본 것: `2-summary.md` 395줄 · `1-question.md` 146줄 · `3-answer.md` 260줄(801줄). 원본 과제의 `ShellSort.java` · `BubbleSort.java` · `README.md` · `MeasurementTest.java` 와 대조.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:126 | 사실 | "바퀴마다 거의 전 구간을 비교하니 n + (n-1) + ... = n(n-1)/2" → "바퀴마다 남은 구간을 전부 비교하니 (n-1) + (n-2) + ... + 1 = n(n-1)/2" | 산수: n + (n−1) + … + 1 = n(n+1)/2. 기준 코드는 첫 바퀴에 n−1번 비교한다(`for (i = 0; i < end; i++)`, `end = n-1`). 같은 글의 수치 4,950 = 99 + 98 + … + 1. | 고침 |
| 2-summary.md:215 | 사실 | "n/3을 넘지 않는 가장 큰 값에서 시작해" → "gap을 1에서 3배+1씩 키우다가 n/3(정수 나눗셈) 이상이 되면 멈추고, 그 값에서 시작해" | 기준 코드 `while (gap < n / 3) gap = gap * 3 + 1;` — n=7 이면 4(7/3=2 를 넘는다), n=100 이면 40(33 을 넘는다). 같은 줄의 예 "n=7이면 gap = 4 → 1"과도 어긋났다. `sim.py` 로 n 16가지 확인. Sedgewick `Shell.java` 도 같은 식(<https://algs4.cs.princeton.edu/21elementary/>). 원본 과제의 주석이 같은 말을 쓰고 있다(그쪽은 범위 밖). | 고침 |
| 3-answer.md:132 | 사실 | 코드 주석 "크누스: n/3 미만의 최대값에서 시작" → "크누스: n/3 이상이 되는 첫 값에서 시작" | 위와 같다. | 고침 |
| 3-answer.md:154 | 사실 | "시작값은 n/3 을 넘지 않는 크누스 수열의 최대값." → "시작값은 크누스 수열을 1부터 키우다가 처음으로 n/3(정수 나눗셈) 이상이 되는 값이다(n=7이면 4, n=100이면 40)." | 위와 같다. | 고침 |
| 3-answer.md:218 | 질문정답 | "비교 기반 + (셸 제외) 원소가 이웃으로만 움직여 최악 O(n^2)" → "비교 기반이고 (셸 제외) 최악 O(n^2)다 — 버블·삽입은 원소가 이웃으로만 움직이고, 선택은 바퀴마다 남은 구간을 전부 비교한다." | 정리 글 145~157줄: 선택 정렬은 `swap(0, 5)` 로 "5가 멀리 날아감" — 이웃으로만 움직이지 않는다. 정답이 정리 글과 어긋났다. | 고침 |
| 2-summary.md:260 | 사실 | "(uClibc로 알려져 있다 [?])" → "(uClibc-ng `libc/stdlib/stdlib.c`의 `qsort_r` — 주석이 "derived from a public domain shell sort routine"이라고 적고, `qsort`는 이 함수를 부른다)" | uClibc-ng `libc/stdlib/stdlib.c` 738행 "This code is derived from a public domain shell sort routine by Ray Gardner" · 846행 `return qsort_r (base, nel, width, …)`(<https://github.com/wbx-github/uclibc-ng/blob/master/libc/stdlib/stdlib.c>). 확인했으므로 `[?]` 를 근거로 바꿨다(`cs/README.md` §1). | 고침 |
| 2-summary.md:179 | 이해 | "한 원소를 끼우는 단계 — key를 배열 밖으로 빼 들고 …" → 앞에 "8은 앞의 5보다 커서 제자리에 남고, 다음 차례인 2b로 본다."를 넣음 | 바로 위 그림은 "8 차례"라고 해 놓고 아래 그림은 `key = 2b` 로 시작한다 — 8 이 어떻게 됐는지가 빠져 있었다. | 고침 |
| 2-summary.md:258 | 사실 | "선택 정렬 — 쓰기가 비싼 저장 매체 …(플래시 메모리 같은 매체) [?]" | 선택 정렬을 플래시 메모리에 쓴다는 1차 출처를 찾지 못했다. `[?]` 를 그대로 둔다. | 확인하지 못함 |
| 2-summary.md:17 · 47~48 | 구조 | 제안: "해결하는 문제"의 실무 예와 "한눈에" 끝 문단이 같은 말(라이브러리가 짧은 구간을 삽입 정렬로 마무리)을 두 번 한다 — 한쪽으로 모으기 | 겹침. | 제안 |
| 2-summary.md:369~395 | 구조 | 제안: "용어 풀이" 절이 본문의 인용 상자(`>`)와 낱말까지 같은 풀이를 다시 싣는다 — 본문에서 푼 용어는 절에서 빼거나 절을 본문 링크로 | 과제 이식 세 주제(이 주제 · 02-merge-sort · 03-quick-sort)에 공통. | 제안 |
| 2-summary.md:360~367 · 3-answer.md:260 | 구조 | 제안: 관련 자료의 원본 과제 경로가 작성자 기계의 절대 경로다 — 저장소 이름 기준 경로로 | 읽는 사람의 기계에 없는 경로다. 과제 이식 세 주제에 공통. | 제안 |

- 확인해서 맞은 것: 버블 4,950 · 197, 삽입 197 · 197, 쓰기 9,900 · 5,049, 셸 500 · 730, 10배에 106배 · 19배, 다섯 쌍 3,774 · 278(원본 `README.md` · `MeasurementTest.java` 의 단언과 같다) · "n/3 대신 n/2 여도 결과가 같다"(n/3 이상인 첫 값의 다음 항은 3g+1 > n 이라 헛도는 바퀴가 된다) · JDK 7 · 8 의 `INSERTION_SORT_THRESHOLD = 47`(`jdk7u` · `jdk8u` 의 `DualPivotQuicksort.java`) · 팀소트의 이진 삽입 정렬(`TimSort.java` "Small arrays are sorted in place, using a binary insertion sort" · CPython `listsort.txt`) · 크누스 수열 O(N^3/2)(algs4 2.1 Proposition) · 예외 글 "Comparison method violates its general contract!"(`TimSort.java` 782행) · libstdc++ 인트로소트와 마무리 삽입 정렬(`stl_algo.h` `__introsort_loop` · `__final_insertion_sort`) · 셸의 gap=4 그림과 끝 상태(손으로 따라감).
- 문장 다듬기: 2줄. `2-summary.md:336` "정렬은 비교가 일관된다(반대칭 — …, 그리고 "…"인 추이성)를 전제한다" → "정렬은 비교가 일관된다는 것(반대칭 — a<b면 b>a, 추이성 — a<b이고 b<c면 a<c)을 전제한다" · `2-summary.md:356` "전제 위에서 서는 탐색" → "전제 위에 서는 탐색".

### 02-asymptotic-analysis

본 것: `2-summary.md` 291줄 · `1-question.md` 18줄 · `3-answer.md` 57줄(366줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 3-answer.md:52 | 이해 | "… 혼합 삽입 정렬로 바꾼다. 같은 이유로 분할이 깊어지면 힙 정렬로 바꿔 최악 O(n log n)을 지킨다" → "이와 별개로, 분할이 깊어지면 …" | 앞 문장의 이유는 "작은 n 에서는 상수가 작은 쪽이 이긴다"이고, 힙 정렬 전환의 이유는 최악 차수다(`DualPivotQuicksort.java` 208~214행 "Switch to heap sort if execution time is becoming quadratic"). 같은 이유가 아니다. | 고침 |
| 2-summary.md:256 | 문장 | 괄호가 세 겹인 한 문장을 셋으로 나눔(아래 대표 참고) | 뜻과 한정어는 그대로. `HashMap.java` 165~171행 "worst-case O(log n) operations when keys either have distinct hashes or are orderable" · `TreeNode.find` 2034~2039행(비교가 0 이면 양쪽 서브트리를 뒤진다)과 대조. | 고침 |
| 2-summary.md:120 | 사실 | "복사 합은 마지막 확장 직전 용량 C의 약 … 3배 이하 … 3n을 넘지 않는다" | 정수 나눗셈(`old >> 1`)이라 배율이 1.5 에 조금 못 미치는 작은 용량에서 3n 을 엄밀히 넘지 않는지는 증명하지 않았다. 표의 네 값(2.13~2.81)은 `sim.py` 로 재현했고 모두 3 아래다. | 확인하지 못함 |
| 2-summary.md:52 · 284 | 낡음 | 제안: `MAX_INSERTION_SORT_SIZE = 44` 등은 OpenJDK 21 의 값이라고 적혀 있다 — 뒤 판의 값은 보지 않았다 | 글이 판을 못 박아 두어 틀리지 않다. 뒤 판에서 값이 달라졌는지는 이번에 대조하지 않았다. | 제안 |

- 확인해서 맞은 것: `MAX_INSERTION_SORT_SIZE = 44` · `MAX_MIXED_INSERTION_SORT_SIZE = 65` · `size < MAX_MIXED_INSERTION_SORT_SIZE + bits && (bits & 1) > 0` · `MAX_RECURSION_DEPTH`(`jdk21u` `DualPivotQuicksort.java` 61 · 66 · 121 · 185 · 193행) · `ArrayList.grow` 의 `ArraysSupport.newLength(oldCapacity, minCapacity - oldCapacity, oldCapacity >> 1)` · `DEFAULT_CAPACITY = 10` · "amortized constant time" · `HashMap.newHashMap` `@since 19` · 복사 합 표 네 줄과 용량 수열 · 느린 add 의 size 여섯(`sim.py` 로 모두 재현) · n=1,000 의 log2(n!) 와 이론 비율 2.10 · COS226 슬라이드 "Caveat. Cannot identify logarithmic factors with doubling hypothesis" · Θ = classify algorithms, O = develop upper bounds, Ω = develop lower bounds(<https://www.cs.princeton.edu/courses/archive/fall15/cos226/lectures/14AnalysisOfAlgorithms.pdf>) · G1 "Humongous objects are objects larger or equal the size of half a region"(Java 21 GC Tuning Guide) · JEP 180 의 제목 · 28C3 발표자(Klink · Wälde) · `1_610_612_736` = 0.75 × 2³¹.
- 문장 다듬기: 1줄(위 256줄). 앞: "최악이 보장된 구조(`TreeMap`; 트리화된 `HashMap` 버킷 — JEP 180, 단 … 일 때만 O(log n)이고, … 여전히 선형 탐색), 무작위화(…)를 쓴다." → 뒤: "최악이 보장된 구조(`TreeMap`, 트리화된 `HashMap` 버킷 — JEP 180)나 무작위화(무작위 피벗, 키 해시 시드)를 쓴다. 단 트리화된 버킷은 … 일 때만 O(log n)이다. 해시가 같고 비교도 못 하면(…) 여전히 선형 탐색이다."

### 02-merge-sort

본 것: `2-summary.md` 384줄 · `1-question.md` 144줄 · `3-answer.md` 261줄(789줄). 원본 과제의 `TunedMergeSort.java` · `TopDownMergeSort.java` · `README.md` 와 대조.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:253 | 사실 | "무작위·역순에서는 경계 비교가 헛돌아 비교가 조금 늘어난다" → "무작위·역순에서는 경계 비교가 헛돌고 컷오프의 삽입 정렬이 짧은 구간에서 병합보다 비교를 더 써서 비교가 늘어난다" | 기준 코드를 그대로 옮긴 `merge_sim.py`: n=1,000 에서 정렬됨 999 · 5,044, 역순 5,867 · 4,932 로 원본 측정과 같은 값이 나온다. 그 안을 가르면 역순의 늘어난 935번 가운데 경계 비교는 231번뿐이고 나머지 704번은 컷오프의 삽입 정렬(1,752번)이 같은 구간의 병합(1,048번)보다 더 쓴 것이다. 무작위는 늘어난 약 300~360번 가운데 231번이 경계 비교다. "19%"를 "조금"이라 한 것도 뺐다. | 고침 |
| 3-answer.md:180~181 | 사실 | "경계 비교가 한 번도 성립하지 않는 입력(무작위·역순)에서는 그 비교가 전부 헛돌아 비교가 3.6%~19% 늘어난다" → "경계 비교가 거의(무작위) 또는 한 번도(역순) 성립하지 않는 입력에서는 그 비교가 헛돈다. 여기에 컷오프의 삽입 정렬이 짧은 구간에서 병합보다 비교를 더 써서(역순은 삽입 정렬의 최악이다) 비교가 3.6%~19% 늘어난다" | 위와 같다. 무작위 세 시드에서 병합 생략이 2 · 0 · 1번 성립했다("한 번도"가 아니다). 원본 과제 `README.md` 76~77행이 같은 설명을 쓰고 있다(그쪽은 범위 밖). | 고침 |
| 3-answer.md:213 | 사실 | "… 역순에서 +19% — 경계 비교가 성립 안 하면 전부 헛돈다" → "… — 경계 비교가 성립 안 하면 헛돌고, 역순에서는 컷오프의 삽입 정렬이 최악으로 돌아 손해가 더 크다" | 위와 같다. | 고침 |
| 3-answer.md:190 | 질문정답 | "쓰기 = 층수 × 2n 으로 고정(1,000개에서 19,952)" → "쓰기 = 2 × (모든 병합 구간 길이의 합)으로 고정된다 — 대략 층수 × 2n 이고, 1,000개에서는 2 × 9,976 = 19,952" | 층수 10 × 2,000 = 20,000 ≠ 19,952. 정리 글의 표: 매번할당의 총 칸 9,976(= 병합 구간 길이의 합), 쓰기 19,952 = 2 × 9,976. | 고침 |
| 3-answer.md:194 | 이해 | "비교가 최소 쪽(n/2 수준)으로 붙는다" → "(층마다 n/2 수준)" | 역순 1,000개의 비교는 4,932(≈ 500 × 층수)이지 500 이 아니다. | 고침 |
| 2-summary.md:160 · 3-answer.md:78 | 사실 | "자바 라이브러리가 2006년에 고친 그 버그" | Bloch 원문(2006-06-02)은 "It was reported to Sun recently"까지만 적는다. 고친 판과 날짜를 적은 JDK 버그 기록(JDK-5045582)은 403 으로 열지 못했다. | 확인하지 못함 |
| 2-summary.md:298~303 | 이해 | 제안: "비교 하한에 2.4%까지 붙는다"의 8,731 은 무작위 입력 하나의 측정값이고 하한 8,530 은 최악에 대한 것 — 둘의 기준이 다르다는 한 줄 | 병합 정렬의 최악 비교 수와 하한을 견준 것이 아니다. 원본 과제의 설명을 따른 것이라 고치지 않았다. | 제안 |
| 2-summary.md:23~54 · 88~128 | 구조 | 제안: "한눈에"의 묶음 합치기 설명과 "동작 — 병합 한 번"이 같은 내용을 두 번 그린다 — "한눈에"는 그림 하나로 줄이기 | 겹침. | 제안 |

- 확인해서 맞은 것: 하향식 · 매번할당 표(8,731 · 19,952 · 1 · 999 · 9,976), 손본것 표(999 · 0 · 9,042 · 5,867 · 4,932 · 5,044), 1,024개 8,966, 1,000개 8,731 대 8,761, "68개 전부 통과", `CUTOFF = 7`, 삽입 정렬이 인접 교환(원본 `README.md` · 기준 코드) · log2(1000!) = 8,529.4 → 8,530, 8,731/8,530 = 1.024 · `lo + hi` 가 2³¹ 이면 mid = −1073741824 · `List.sort` Javadoc "The default implementation obtains an array containing all elements in this list, sorts the array, and iterates over this list resetting each element" · PostgreSQL `work_mem`("before writing to temporary disk files") 과 `tuplesort.c` 의 `"external merge"` · "balanced k-way merge" · `sort --merge`(coreutils 매뉴얼) · 분할 · 병합 흐름 그림(손으로 따라감).
- 문장 다듬기: 2줄. `2-summary.md:48` "…같은 쌍이 있는데, 보조 배열을 1번 만드는 판과 999번 만드는 판이 달라진다 — 실무에서 자바 … 이 계열이다" → "…같은 쌍이 있는데, 그 쌍도 보조 배열을 1번 만드느냐 999번 만드느냐에서 갈린다. 실무에서는 자바 … 이 계열이다" · `2-summary.md:261` "많은 DB(예: PostgreSQL은 …)가 정렬 메모리를 넘는 결과는 조각을 디스크에 정렬해 두고 …" → "많은 DB는 정렬할 결과가 정렬 메모리를 넘으면 조각을 디스크에 정렬해 두고 k개 조각을 동시에 병합한다(k-way merge — 예: PostgreSQL은 `work_mem`을 넘으면 external merge)".

### 03-quick-sort

본 것: `2-summary.md` 376줄 · `1-question.md` 132줄 · `3-answer.md` 259줄(767줄). 원본 과제의 `MedianOfThreeQuickSort.java` · `ThreeWayQuickSort.java` · `README.md` · `MeasurementTest.java` 와 대조.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:146 | 사실 | 호어 분할 그림 "j: 5, 9 통과(>4), 1 에서 멈춤" → "j: 5 통과(>4), 1 에서 멈춤" | 배열 `[4, 2a, 8, 2b, 9, 1, 5]` 에서 오른쪽 손가락은 5(6번 칸) 다음에 1(5번 칸)을 만난다 — 9(4번 칸)는 1 보다 왼쪽이라 이 바퀴에서 지나갈 수 없다. 기준 코드를 옮긴 `hoare.py` 의 출력: `j passed [5] stop at 1`. | 고침 |
| 2-summary.md:148 | 사실 | "j: 2b 에서 멈춤" → "j: 9 통과, 2b 에서 멈춤" | 같은 출력의 둘째 바퀴: `j passed [9] stop at 2b`. 9 를 지나는 것은 이 바퀴다. | 고침 |
| 2-summary.md:213 | 사실 | "값의 종류가 k개뿐이면 재귀 깊이가 log k에 묶인다" → "…재귀 한 층마다 한 종류가 통째로 빠져 재귀 깊이가 k를 넘지 않는다(피벗이 값의 종류를 고르게 가르면 log k 수준)" | 이 판은 첫 원소가 피벗이다. 피벗이 매번 남은 값 가운데 최솟값이면 한 층에 한 종류씩만 빠진다 — `sim.py`: 정렬된 1,000개에서 k=3 · 8 · 16 의 깊이가 3 · 8 · 16, 무작위에서도 k=3 → 3, k=8 → 5(log₂k 는 1.6 · 3). 원본 과제의 주석이 "log k 에 묶인다"고 쓰고 있다(그쪽은 범위 밖 — 원본 테스트가 단언하는 것은 k=1 의 깊이뿐). | 고침 |
| 3-answer.md:133 | 질문정답 | "… 통째로 빠진다 — 깊이가 **log k** 수준에 묶인다" → "… — 깊이가 **k** 를 넘지 않는다. 피벗이 값의 종류를 고르게 가르면 log k 수준이고, 첫 원소가 피벗이라 그 피벗이 매번 남은 값 가운데 가장 작은 종류가 되면 k 까지 간다(예: 정렬된 1,000개에 k=8 이면 8)" | 위와 같다. 앞 구절("한 층마다 한 종류가 빠진다")이 말하는 상한은 k 다. | 고침 |
| 2-summary.md:167 | 이해 | "재귀 깊이도 정렬된 200개에서 23 vs 로무토 214 — 깊이는 수십만 개면 `StackOverflowError`로 이어진다" → "… 214다(원본 테스트가 비교자 안에서 센 스택 프레임 수라, 재귀 바깥의 프레임 열댓 개가 함께 세어진다). 로무토의 깊이는 원소 수를 따라가므로 수십만 개면 …" | 200개인데 깊이가 214 인 까닭이 글에 없었다. 원본 `MeasurementTest.java` 131행 "깊이는 비교자 안에서 StackWalker 로 잰다" · 245행 `assertEquals(15, depth(new ThreeWayQuickSort(), constant(200)))` — 재귀가 한 겹인 입력에서도 15 다. | 고침 |
| 1-question.md:106 · 3-answer.md:46 · 196 · 245 | 이해 | 제안: 질문 6 · 정답 1 · 6 · 11 의 "깊이 214"에도 같은 풀이 한 줄 | 정리 글에서 한 번 풀었다. 질문 글은 두었다(불변식 2). | 제안 |
| 2-summary.md:19 · 25 · 28 | 구조 | 제안: "분할이 끝나면 피벗이 최종 자리에 앉는다"의 단서가 19줄 용어 풀이 · 25줄 인용 상자 · 28줄 "⚠ 정정" 상자에 세 번 나온다 — 정정 상자를 지우고 용어 풀이 하나로 | 같은 단서가 세 번 겹치고, "정정" 상자는 글의 고친 내력이라 본문에 둘 까닭이 적다. 정정이 끌어 온 CLRS 문제 7-1 은 책을 열지 못해 대조하지 않았다. | 제안 |
| 2-summary.md:104~109 | 이해 | 제안: 로무토 그림의 "j=5:" · "j=2a:" 는 j 가 칸 번호가 아니라 그 칸의 값이다 — "j가 5를 봄"처럼 적기 | 같은 그림의 `swap(0,1)` 은 칸 번호라 두 표기가 섞여 있다. 그림을 다시 그리는 일이라 제안으로. | 제안 |

- 확인해서 맞은 것: 로무토 · 3분할 · 퀵셀렉트 그림(손으로 따라감 — 끝 상태가 글과 같다) · `medianToFront` 뒤의 배열 `[4, 2a, 8, 2b, 9, 1, 5]` · 측정 수치 전부(499,500 · 10,542 · 47배 · 1,872 · 1,464 · 1,428 · 10,431 · 23,974 · 7,212 · 35,456 · 31,995 · 161,944 · 11.7배 · 13.3배 — 원본 `README.md` · `MeasurementTest.java`) · Go 1.19 릴리스 노트 "The sorting algorithm has been rewritten to use pattern-defeating quicksort" · Rust 1.81.0 릴리스 노트 "Replace sort implementations with stable `driftsort` and unstable `ipnsort`"(그 뒤 판의 릴리스 노트에 정렬을 다시 바꿨다는 줄은 없다 — 2026-12-23 에 받은 `RELEASES.md`) · glibc 매뉴얼 "The implementation of qsort attempts to allocate auxiliary memory and use the merge sort algorithm … If the memory allocation fails, qsort resorts to a slower algorithm" · C++ 표준 초안 [sort] "O(N log N) comparisons" · libstdc++ `__introsort_loop` · `__introselect` · `DualPivotQuicksort.java` 40행 "… sort, counting sort and parallel merge sort" · McIlroy, "A Killer Adversary for Quicksort", Software—Practice and Experience 29, 1999(원문 초록).
- 문장 다듬기: 1줄. `2-summary.md:6` "… 정렬하려면(재귀 스택은 평균 O(log n), 최악 O(n) 쓴다) "합칠 때"가 아니라 "쪼갤 때" 일해야 한다 — 기준(피벗) 하나를 …" → "… 정렬하려면 "합칠 때"가 아니라 "쪼갤 때" 일해야 한다(재귀 스택은 쓴다 — 평균 O(log n), 최악 O(n)). 기준(피벗) 하나를 …".

### 묶음 01 의 검사

- `python3 -m unittest discover -s scripts/notes/tests` — 301개 OK
- `python3 -m unittest discover -s scripts/sync/tests` — 35개 OK
- `python3 scripts/notes/check_notes.py --all` — 869 PASS / 0 FAIL(WARN 290건 · 이 다섯 주제의 WARN 은 단정어 3건이고 이번에 더한 줄에는 없다)
- `python3 scripts/notes/gen_area_readme.py --check` — 생성 문서 전부 같음
- 다섯 주제 모두: `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 0줄 · 질문 번호 줄 수(9 · 13 · 9 · 13 · 12)와 정답 `### N.` 수가 고치기 전과 같음 · `1-question.md` 는 다섯 모두 바뀐 줄 0 · 파일 목록 같음.

### 묶음 01 의 교차 대조

수정 스물일곱을 고친 쪽의 근거를 쓰지 않고 다시 확인했다 — 원본 과제의 기준 코드를 새 스크립트로 옮기고(자바 `Random` 을 그대로 흉내 내 시드 42 의 무작위 입력까지 같게), OpenJDK `jdk21u` · uClibc-ng 의 소스를 새로 받았고, 원본 글의 고친 내력은 `git log` 로 보았다. 받아 둔 원문과 스크립트는 저장소에 싣지 않았다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| 03-quick-sort/3-answer.md:133 | 질문정답 | "첫 원소가 피벗이라 정렬된 입력에서는 k 까지 간다" → "첫 원소가 피벗이라 그 피벗이 매번 남은 값 가운데 가장 작은 종류가 되면 k 까지 간다(예: 정렬된 1,000개에 k=8 이면 8)" | 정렬된 입력이라도 늘 k 까지 가지는 않는다. 피벗보다 큰 값을 오른쪽 끝과 바꾸며(`swap(i, gt--)`) 남은 구간의 차례가 섞이기 때문이다. 기준 코드를 옮겨 돌린 깊이: 정렬된 1,000개에서 k=8 · 16 · 32 는 8 · 16 · 32 지만 k=64 는 38, 정렬된 200개에서 k=64 는 23, 서로 다른 값 200개(k=200)는 28. 상한 k 와 "고르게 가르면 log k" 는 맞다. | 바로잡음 |
| 03-quick-sort/2-summary.md:167 | 이해 | "정렬 바깥의 프레임 열댓 개" → "재귀 바깥의 프레임 열댓 개" | 세어지는 덤 프레임에는 `sort(a)` 감싸개와 `CountedArray.compare` 처럼 정렬 쪽 프레임도 들어 있다. 재귀가 한 겹인 3분할(값이 전부 같은 200개)이 15 이므로 덤은 열네 개 남짓이다 — 로무토는 재귀 199겹 + `partition` 1 + 14 = 214, 3중앙값은 8겹 + 1 + 14 = 23 으로 맞는다. | 바로잡음 |
| 01-algorithm-basics/2-summary.md:30 | 낡음 | 원본이 고친 것의 목록에 "§4의 "3번 비교"에 최악 4번이 덧붙었고" 를 더함 | `d7fc2deb` 는 같은 노트 143줄이 말하는 §4 의 "3번 비교" 도 고쳤다(`git show d7fc2deb -- cs/foundations/algorithm-basics/README.md`). 목록에서 빠져 있었다. | 바로잡음 |

- 다시 확인해서 맞은 것(나머지 스물넷): 버블 비교 합 (n−1)+…+1(역순 100개 4,950 · 정렬됨 99) · 셸 시작값(n=7 → 4, 100 → 40, 1,000 → 364 — 모두 n/3 이상인 첫 값) · 선택 정렬은 이웃으로만 움직이지 않음 · uClibc-ng `stdlib.c` 738행 "derived from a public domain shell sort routine" 과 846행 `return qsort_r (…)` · `DualPivotQuicksort.java` 208~211행 "Switch to heap sort if execution time is becoming quadratic" · `HashMap.java` "worst-case O(log n) operations when keys either have distinct hashes or are orderable" · 손본 병합의 수(정렬됨 999 · 0, 무작위 9,042 · 17,326, 역순 5,867 · 19,168, 하향식 8,731 · 4,932 · 5,044 · 19,952, 1,024개 8,966 — 원본 테스트의 단언과 모두 같다)와 그 안의 몫(역순: 경계 비교 231 + 삽입 정렬 1,752 − 같은 구간의 병합 1,048 = 935, 무작위: 경계 비교 231 + 삽입 정렬 1,362 − 병합 1,274 에서 병합 생략 두 번의 몫을 뺀 311) · 무작위 시드 1 · 2 · 3 · 7 · 42 에서 병합 생략 1 · 3 · 3 · 1 · 2번("거의") · 쓰기 2 × 9,976(병합 구간 길이의 합) = 19,952 · 호어 분할 그림의 두 바퀴 · 3분할 깊이의 상한 k · 이진 탐색 `[1..10]` 에서 0 → 3번, 11 · 10 · 4 → 4번 · 원본 글의 내력(`258c53ee` 2026-09-05 · `d7fc2deb` 2026-10-05 14:40 · 노트 `d292d2d1` 같은 날 13:36). 이해 · 문장 갈래 열하나는 위의 167줄 하나를 빼면 뜻 · 수치 · 한정어가 그대로다(갈래별: 사실 12 · 질문정답 3 · 낡음 1 · 이해 4 · 문장 7).

### 이 영역의 다음 묶음이 알아야 할 것

- **과제 이식 주제(형식 = 과제 이식)는 원본 과제의 주석 · README 를 그대로 옮긴 설명이 틀린 곳**이 있다 — 이번에 셋(셸의 "n/3 을 넘지 않는 가장 큰 값" · 3분할의 "깊이가 log k 에 묶인다" · 손본 병합의 "경계 비교가 헛돌아 19% 손해"). 수치는 원본 테스트가 단언으로 못 박아 두어 맞고, **수치를 풀이하는 문장**이 틀린다. 기준 코드를 작은 스크립트로 옮겨 수치가 그대로 나오는지 먼저 맞춘 뒤 풀이를 따져 보면 잡힌다.
- **손으로 그린 단계 그림**(손가락이 어느 값을 지나 어디서 멈추나)은 끝 상태는 맞고 중간 줄이 틀릴 수 있다(호어 분할). 기준 코드대로 한 줄씩 따라가 본다.
- **원고를 이어받은 주제**(01-algorithm-basics 꼴)는 "원본의 오류"를 말하는데 링크한 원본이 그 뒤에 고쳐졌을 수 있다 — 원본 파일의 `git log` 를 본다.
- 과제 이식 주제는 "용어 풀이" 절이 본문의 인용 상자를 그대로 되풀이하고, 관련 자료에 원본 과제의 절대 경로가 있다 — 주제마다 따로 적지 말고 영역의 제안 하나로 모으면 된다.
- 이 영역의 첫 다섯 주제에는 `4-study.md` 가 없었다.
- **확인하지 못한 채 둔 것(다섯 주제 공통)**: CLRS · Sedgewick 책의 장 · 절 번호(2.1 · 2.2 · 3.1 · 5장 · 7.2 · 8.1 · 9.2 · 17.1~17.4 · 문제 7-1)는 책을 열 수 없어 대조하지 않았다. 글이 스스로 단 실험 기록(시간 · GC 로그)은 그때의 판으로 돌린 결과라 다시 돌리지 않았다(Docker 를 쓰지 않는다 · 이 기계의 JDK 는 8).
