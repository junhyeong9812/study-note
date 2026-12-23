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

## 묶음 02 (2026-12-23 · 기준 `7e842463`)

이 다섯 주제에도 `4-study.md` 가 없다(세 파일씩 보았다). 03 은 실험 글, 04 ~ 07 은 과제 이식 글이다. 과제 이식 넷은 원본 과제의 기준 코드를 작은 스크립트(`b2_heap_sim.py` · `b2_bsearch_sim.py` · `b2_param_sim.py`)로 옮겨, 원본 테스트가 단언한 수가 그대로 나오는 것을 먼저 맞춘 뒤 풀이 문장을 따졌다. 받아 둔 원문과 스크립트는 저장소에 싣지 않았다. Java 21 · Node 22 의 실험 기록은 다시 돌리지 못해(이 기계는 JRE 8 뿐이고 `javac` 가 없다) 출력과 "관찰" 줄의 수를 읽어서 대조했다.

### 03-recursion

본 것: `2-summary.md` 425줄 · `1-question.md` 19줄 · `3-answer.md` 74줄(518줄).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:359 | 이해 | "축소가 안 된다(이진 탐색에서 `search(lo, mid)`인데 `mid == hi`가 되는 경우)" → "(이진 탐색에서 `mid + 1` 대신 `search(a, key, mid, hi)`로 부르면 `mid == lo`일 때 구간이 그대로다)" | 같은 글 「적용 1」의 코드는 `mid = lo + (hi - lo) / 2` 이고 `lo < hi` 일 때만 계산하므로 `mid < hi` 가 늘 성립한다 — 글의 코드로는 `mid == hi` 가 될 수 없다. 구간이 줄지 않는 실제 꼴은 `hi - lo == 1` 에서 `mid == lo` 인데 아래쪽 끝을 `mid` 로 두는 것이다. | 고침 |
| 2-summary.md:21 | 이해 | "똑같은 구조다." → "위의 폴더 크기와 똑같은 구조다." | 무엇과 같은지 가리키는 말이 없었다(앞 문단은 인형, 그 앞은 폴더 크기). | 고침 |
| 2-summary.md:141 | 이해 | "꼬리 호출 제거(tail call elimination, TCO)" → "(tail call elimination — 흔히 tail call optimization, 줄여서 TCO라 부른다)" | TCO 는 tail call **optimization** 의 머리글자다. 풀어 쓴 영어와 줄임말이 어긋나 있었다. | 고침 |
| 2-summary.md:233 | 질문정답 | (없음) → "호출 수를 C(n)이라 하면 C(n) = C(n−1) + C(n−2) + 1이라 피보나치 수처럼 자란다." | 질문 5 "그 수는 어디서 나오나"의 답(정답 5 의 점화식)이 정리 글에 없었다. 글의 코드 `fib` 를 그대로 세면 C(30) = 2·fib(31) − 1 = 2,692,537 로 실험 출력과 같다. | 고침 |
| 2-summary.md:75 · 394 · 415 | 사실 | (그대로) `-Xss` 기본값 Linux/x64 1024KB · Linux/AArch64 2048KB | Oracle JDK 21 `java` 문서 원문: "Linux/x64: 1024 KB · Linux/Aarch64: 2048 KB · macOS/x64: 1024 KB · macOS/Aarch64: 2048 KB" · "This option is similar to -XX:ThreadStackSize." <https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html> | 문제 없음 |
| 2-summary.md:23 · 373 · 417 | 사실 · 낡음 | (그대로) Jackson 2.15 의 `maxNestingDepth` 기본 1000 · 예외 문구 두 판 · CVE-2025-52999 | jackson-core PR #943 본문("default: 1000 … The StackoverflowError issue happens in jackson-databind but this change in jackson-core stops it from happening unless you increase … to a high number", 2.15 브랜치) · 태그 `jackson-core-2.15.0` 과 `2.16.0` 의 `StreamReadConstraints.validateNestingDepth` 문구가 글과 글자까지 같다 · NVD 설명("prior to 2.15.0 … StackoverflowError … defaulting to an allowable depth of 1000"). | 문제 없음 |
| 2-summary.md:174 | 사실 | (그대로) 소스 실행기가 실행기 몫 프레임만큼 트레이스 끝을 잘라 낸다 | jdk21u `com/sun/tools/javac/launcher/Main.java` 490 ~ 493행: `int invocationFrames = e.getStackTrace().length; … Arrays.copyOfRange(targetTrace, 0, targetTrace.length - invocationFrames)`. | 문제 없음 |
| 2-summary.md:144 | 사실 | (그대로) Kotlin `tailrec` 의 조건 | Kotlin 문서 Functions: "a function must call itself as the last operation it performs. You cannot use tail recursion when there is more code after the recursive call, within try/catch/finally blocks, or on open functions." | 문제 없음 |
| 2-summary.md:176 · 422 | 낡음 | (그대로) Node v22.23.2 | nodejs.org 배포 목록에 v22.23.2(2026-07-28)가 있다. 실험 날짜(2026-10-05)의 `node:22-alpine` 이 그 판이었는지는 다시 돌리지 못했다. | 문제 없음 |
| 2-summary.md:276 · 414 | 사실 | CLRS 3판 2.3 · 4장 · 문제 7-4 의 번호 | 책을 열 수 없었다. | 확인하지 못함 |

실험 출력과 "관찰" 줄은 맞는다: 깊이 비 2.05 ~ 2.67(글 "2.1~2.7배") · `fat` / `thin` = 0.48 · 호출 수 331,160,281 / 2,692,537 = 123.0 · 메모 호출 2n − 1.

갈래별 수: 사실 0 · 질문정답 1 · 낡음 0 · 이해 3 · 문장 0 · 구조 제안 0 · 확인하지 못함 1

### 04-heap-sort

본 것: `2-summary.md` 367줄 · `1-question.md` 122줄 · `3-answer.md` 256줄(745줄). 원본 과제의 `README.md` · 기준 코드 셋 · `MeasurementTest.java` 와 대조. `b2_heap_sim.py`(java.util.Random 을 옮겨 같은 시드로)에서 원본 테스트의 수가 모두 그대로 나왔다(1,878 · 18,803 · 2,177 · 1,982 · 7,987 · 999 · 235,322 · 226,580 · 124,144 · 83,512 · 17,583 · 16,857 · 15,965 · 17,151).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:294~296 | 사실 | "전체만 재면 상향식 16,857 vs 하향식 17,151로 1.7% — 구성 단계의 4배 차이가 정렬 단계(양쪽 동일)에 묻힌다" → "무작위에서 … 1.7% — 구성 단계의 차이(1,878 vs 2,177, 16%)가 양쪽이 같은 코드로 도는 정렬 단계(약 15,000번)에 묻힌다. 오름차순의 4배 차이도 전체로는 17,583 vs 22,462, 28%로 줄어 보인다(22,462는 기준 코드를 다시 돌려 센 값 — 원본 측정에는 없다)" | 1.7% 는 무작위 입력의 값이고(구성 차이는 299번, 16%), 4배는 오름차순 입력의 값이다 — 두 입력의 수를 한 문장에 이어 붙였다. 스크립트: 무작위 1,000개의 정렬 단계는 14,979 대 14,974("동일"이 아니라 같은 코드), 오름차순 전체는 17,583 대 22,462. 원본 `README.md` 가 같은 문장을 쓴다(그쪽은 범위 밖). | 고침 |
| 2-summary.md:61 | 사실 | "전체만 재면 1.7% 차이로 묻히고 1단계만 따로 재야 4배 차이가 드러난다" → "전체만 재면 묻히고(무작위 1,000개에서 1.7%) 1단계만 따로 재야 오름차순 입력의 4배 차이가 그 크기대로 드러난다" | 위와 같다. | 고침 |
| 3-answer.md:199 | 사실 | "전체 합에서는 묻힌다(1.7%)" → "(1.7% — 무작위 입력의 값이고, 4배는 오름차순 입력의 구성 단계 값이다)" | 위와 같다. | 고침 |
| 2-summary.md:168 · 3-answer.md:187 | 사실 | "10배 늘리니 정확히 10배" → "거의 정확히 10배(10.01배)" | 18,803 / 1,878 = 10.012. 원본 테스트는 `assertEquals(10, big / small)` — 정수 나눗셈이다. | 고침 |
| 2-summary.md:219 | 사실 | "같은 값의 순서가 뒤집힌다 — 안정 X (위에서 2b가 2a를 추월했다)" → "뒤집힐 수 있다 — 안정 X. 가장 작은 예: `[2a, 2b, 1]` … 결과가 `[1, 2b, 2a]` … (위 예는 구성 때 2b가 2a를 앞질렀다가 정렬 단계에서 한 번 더 뒤집혀 끝이 `2a, 2b`로 돌아온다)" | 스크립트로 글의 예 `[5, 2a, 8, 2b, 9, 1, 4]` 를 끝까지 돌리면 `[1, 2a, 2b, 4, 5, 8, 9]` — 입력의 순서가 그대로다. 글의 예는 불안정을 보이지 못한다. `[2a, 2b, 1]` 은 같은 코드에서 `[1, 2b, 2a]` 가 나온다. | 고침 |
| 2-summary.md:253 | 사실 | "(재귀 없음·추가 메모리 0이 커널 환경에 맞는다 — `lib/sort.c` 머리 주석)" → "(머리 주석이 스스로를 "fast, small, non-recursive"라 적고, 퀵 정렬은 스택 사용과 더 큰 코드를 치른다고 견준다 — 재귀 없이 작은 코드가 커널 환경에 맞는다)" | 원문: "A fast, small, non-recursive O(n log n) sort for the Linux kernel … Quicksort manages … at the expense of stack usage and much larger code to avoid quicksort's O(n^2) worst case." "추가 메모리 0"은 머리 주석에 없다. <https://raw.githubusercontent.com/torvalds/linux/master/lib/sort.c> | 고침 |
| 2-summary.md:140 | 이해 | "교환, 5는 한 층 더 내려가 멈춤" → "한 층 내려가 멈춤" | 5 는 9 와 바뀌어 한 층 내려간 자리(자식 2b · 2a)에서 바로 멈춘다. "더"가 한 번 더 내려간 것처럼 읽힌다. | 고침 |
| 2-summary.md:311 | 이해 | "꼭대기로 보낸 최댓값이 도로 올라와" → "맨 뒤로 보낸 최댓값이" | 최댓값은 맨 뒤로 보낸다(같은 항목의 원인 줄). `[2, 1]` 로 확인: 크기를 안 줄이면 `[2, 1]` 로 되돌아간다. | 고침 |
| 2-summary.md:304 | 이해 | "*캐시 미스*: CPU가 가까운 메모리를 미리 못 가져와 먼 메모리를 기다리는 일" → "읽으려는 데이터가 CPU 캐시에 없어서 훨씬 느린 주 메모리에서 가져오기를 기다리는 일" | "가까운 메모리 · 먼 메모리"가 무엇인지 글에 없다. | 고침 |
| 3-answer.md:188 | 이해 | "멀리 내려갈 수 있는(깊이 큰) 노드일수록 개수가 적다" → "(위쪽에 있는)" | 멀리 내려갈 수 있는 것은 깊이가 **작은** 노드다. 정리 글 166행은 "(위쪽)"으로 맞게 적고 있다. | 고침 |
| 1-question.md:99 | 질문정답 | 제안: 질문 6 의 일곱째 "전체만 재면 1.7% 차이인데 1단계만 재면 4배인 것이 …"에 두 수의 입력(무작위 · 오름차순)을 밝히기 | 두 수는 저마다 맞아 질문 글은 두었다(불변식 2). 정리 글과 정답에는 밝혔다. | 제안 |
| 2-summary.md:287 | 구조 | 제안: 비교 표의 3진 · 오름차순 칸 "—"을 채우기 — 기준 코드로 세면 1,494 | 원본 측정에 없는 값이라 표에는 넣지 않았다. | 제안 |
| 2-summary.md:248 · 249 · 250 · 255 | 사실 | (그대로) libstdc++ 의 깊이 한도 2·log₂ n · `PriorityQueue(Collection)` 의 세 갈래 · `DelayQueue` | gcc `stl_algo.h` `std::__lg(__last - __first) * 2` · jdk21u `PriorityQueue.java` 195 ~ 210행(`SortedSet` → `initElementsFromCollection` · `PriorityQueue` → `initFromPriorityQueue` · 그 밖 → `initFromCollection`)과 725행 `heapify()`("This classic algorithm due to Floyd (1964) is known to be O(size)") · `DelayQueue.java` 의 `new PriorityQueue<E>()`. | 문제 없음 |
| 2-summary.md:335 | 사실 | CLRS 3판 6장 · 6.3 · 6.5 의 번호 | 책을 열 수 없었다. | 확인하지 못함 |

문장 다듬기: 3줄 — "퀵 정렬 같은 "나쁜 입력"이 없다" → "퀵 정렬의 "나쁜 입력" 같은 것이 없다" · 용어 풀이 "마지막 층 왼쪽까지 빈틈없이 채워진 트리" → "마지막 층만 왼쪽부터 채우고 그 위는 빈틈없이 찬 트리"(정리 글 352행 · 정답 37행).

그 밖에 스크립트로 맞춰 본 것(문제 없음): 구성 그림 · 정렬 단계 그림의 배열 · 시작 인덱스를 n − 1 로 잡아도 1,878 · 746 그대로 · 등호를 빼면 같은 값 1,000개에서 교환 994 · 내림차순 999(세 판) · 하향식 오름차순 7,987 = Σ⌊log₂ j⌋(j = 2 … 1,000).

갈래별 수: 사실 7 · 질문정답 0 · 낡음 0 · 이해 4 · 문장 3 · 구조 제안 2 · 확인하지 못함 1

### 05-non-comparison-sort

본 것: `2-summary.md` 360줄 · `1-question.md` 150줄 · `3-answer.md` 513줄(1,023줄). 원본 과제의 `README.md` · 기준 코드 셋 · `MeasurementTest.java` · `SorterContractTest.java` 와 대조. 이 주제의 수는 코드에서 손으로 따라 맞췄다(읽기 3n · 8n, 쓰기 2n · 4n · 8n, 칸 수 1,000 + 256 × 4 = 2,024, MSD 의 할당 1 + 141 × 2 = 283 · 칸 1,000 + 141 × 513 = 73,333).

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:280 · 3-answer.md:389 | 사실 | "범위 0~100이면 상위 두 바이트가 전부 0이라 (첫 두 통과에서) 아무것도 안 갈라진다" → "상위 세 바이트가 전부 0이라 마지막 자리에 닿을 때까지 / 첫 세 통과에서" | 키가 100 이하면 256 미만이라 위 세 바이트가 모두 0 이다. 측정 8,000 = 네 통과 × 2 × 1,000 도 셋째 통과까지 한 덩어리로 남아야 나온다(둘째 통과 뒤에 갈라졌다면 8,000 이 되지 않는다). 같은 정답 글 238행은 "상위 세 자리가 전부 0"이라 적고 있어 글 안에서도 어긋났다. 원본 `README.md` 가 "상위 두 바이트"라 쓴다(그쪽은 범위 밖). | 고침 |
| 2-summary.md:291 | 사실 | "`OutOfMemoryError: Requested array size exceeds VM limit`, 또는 `max - min`이 int를 넘어 `NegativeArraySizeException`" → "`OutOfMemoryError: Java heap space`(칸 수가 배열 길이 한도, 곧 int 최댓값 바로 아래를 넘을 때만 `Requested array size exceeds VM limit`), 또는 `max - min + 1`이 int를 넘어 …" | jdk21u `klass.cpp` `Klass::check_array_allocation_length`: `if (length > max_length) { report_java_out_of_memory("Requested array size exceeds VM limit"); … } else if (length < 0) { THROW_MSG(…NegativeArraySizeException…) }` · `arrayOop.hpp` `max_array_length` 는 `align_down(max_jint - header_size(type), MinObjAlignment)`. 그 한도 아래의 큰 배열은 힙이 모자라 나는 보통의 `Java heap space` 다. 이 저장소의 `languages/java/syntax/05-arrays` 실험 기록도 `Integer.MAX_VALUE` 는 앞의 문구, `MAX_VALUE − 2` 는 `Java heap space` 로 적고 있다. 기준 코드는 `int range = max - min + 1`. | 고침 |
| 2-summary.md:232 · 3-answer.md:337 | 사실 | "키 읽기 절반 이하(4,048 대 8,000)" → "절반쯤" | 4,048 / 8,000 = 50.6% — 절반을 조금 넘는다. | 고침 |
| 3-answer.md:427 | 사실 | "하한 `log2(n!)`은 n이 클 때의 점근적 하한이라, 구간이 10~20개로 짧아진 뒤의 비교는 …" → "하한 `log2(k!)`은 구간 길이 k가 작으면 작은 수라(k=16이면 45번), …" | log₂(n!) 은 n 마다 성립하는 하한이지 큰 n 에서만 성립하는 것이 아니다(같은 글 105행이 n = 1,000 에 8,530 을 든다). log₂(16!) = 44.25. | 고침 |
| 2-summary.md:40 · 273 | 이해 | 제안: 계수 정렬의 "1번 훑고 끝 · 통과 횟수 1"과 "키 읽기 3n"이 나란히 있다 — "통과"가 원소를 옮기는 횟수라는 한 줄 | 원본 표의 낱말을 따른 것이라 고치지 않았다. 범위 구하기 · 세기 · 옮기기로 배열을 세 번 훑는다. | 제안 |
| 2-summary.md:238 | 사실 | (그대로) NVIDIA CUB `DeviceRadixSort` | NVIDIA/cccl `cub/cub/device/device_radix_sort.cuh` 의 `struct DeviceRadixSort`. | 문제 없음 |
| 2-summary.md:325 | 사실 | CLRS 3판 8.1 ~ 8.4 의 번호 | 책을 열 수 없었다. | 확인하지 못함 |

그림(계수 · LSD · MSD 의 단계)과 908배 · 36배 · 128배 · 3,000칸 · 8GB · 하한의 3분의 1 은 다시 계산해 맞았다. 정답이 든 테스트 이름(`wideKeyRange` · `extremeValues` · `isStable` · `matchesLibrarySort` · `keepsSatelliteData`)과 `Sorter` 주석 인용도 원본에 있다.

갈래별 수: 사실 6 · 질문정답 0 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 1 · 확인하지 못함 1

### 06-binary-search

본 것: `2-summary.md` 354줄 · `1-question.md` 119줄 · `3-answer.md` 478줄(951줄). `practice/` 는 보지 않았다. 원본 과제의 `README.md` · 기준 코드 둘 · `MeasurementTest.java` 와 대조, `b2_bsearch_sim.py` 로 1,000개의 모든 키를 다시 셌다.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:176~178 | 사실 | "없는 값을 찾을 때는 한 번을 더 본다(10 대 11) — 구간을 다 좁힌 뒤 "정말 그 값인가"를 물어야 하기 때문" → "lowerBound로 파생한 find는 구간을 다 좁힌 뒤 한 번을 더 본다 … 이 확인은 있는 값에도 없는 값에도 똑같이 든다. 원본 측정의 "있는 값 10번 대 없는 값 11번"은 고른 키(500과 1)의 경로 길이가 달랐던 것이다 — 1,000개에서 lowerBound는 22개 키에서 9번, 978개 키에서 10번 비교하고, 있는 값도 대부분 11번이 든다" | 기준 코드의 반열린 `find` 는 `i < size` 이면 있는 값이든 없는 값이든 같음 비교를 한 번 한다. 스크립트: 있는 값 1,000개의 비용은 10번 22개 · 11번 978개, 없는 값(홀수 1,000개)도 10번 22개 · 11번 977개 · 9번 1개(끝을 넘는 키 1,999). 원본 테스트는 키 500(10번)과 키 1(11번) 둘만 쟀다 — 같은 테스트의 "최악 11"이 있는 값에서 나온 것이기도 하다. 수치는 맞고 풀이가 틀린 꼴. | 고침 |
| 3-answer.md:205 · 240~244 | 사실 | 그림의 "이 마지막 1번이 측정의 "10 대 11" 이다" → "이 마지막 1번은 있는 값에도 똑같이 든다(위 [4])" · 질문별 답을 위와 같게 | 위와 같다. 같은 그림의 `find(6)` 이 [4]에서 이미 확인 1번을 치른다. | 고침 |
| 1-question.md:60 · 3-answer.md:240 | 질문정답 | "없는 값을 찾을 때 비교를 한 번 더 하는(10 대 11) 이유는?" → "파생 find 가 구간을 다 좁힌 뒤에도 비교를 한 번 더 하는 이유는(측정의 "10 대 11"은 이 한 번의 차이가 아니다)?" | 질문의 전제("없는 값이면 한 번 더")가 틀렸다 — 위 근거. 번호 · 자리 · 묻는 내용(마지막 확인의 까닭)은 그대로 두고 전제만 바로잡았다. | 고침(질문 글) |
| 2-summary.md:170 · 3-answer.md:226 | 사실 | "평균 비교 8 대 10 — 약 20% 싸다" → 뒤에 "(원본 테스트가 정수 나눗셈으로 소수점을 버린 값이다. … 버리지 않고 세면 8.99 대 10.98, 약 18%)" | 원본 테스트 `assertEquals(10, halfOpenSum / n)` · `assertEquals(8, closedSum / n)` — `long` 나눗셈. 스크립트: 합 10,978 과 8,987. 버린 평균만 보면 반열린의 평균 10 이 최악 11 보다 한참 작아 보인다(실제는 10.98). | 고침 |
| 2-summary.md:103 | 질문정답 | "이 한 칸 차이가 무한 루프와 정답을 가른다"(반열린 판의 절) → "정답과 오답을 가른다(닫힌 판에서는 같은 한 칸이 정답과 무한 루프를 가른다 — 아래)" | 같은 글 293행과 정답 121 · 129행이 "반열린에서는 오답, 닫힌에서는 무한 루프"라고 적는다. 반열린 `[lo, hi)` 에서 `hi = mid - 1` 은 구간을 늘 줄이므로 끝나고, 답 후보를 버려 오답이 난다. | 고침 |
| 1-question.md:27 | 질문정답 | 제안: 질문 1 의 코드 블록 안 TODO 주석 "이 한 칸 차이가 무한 루프와 정답을 가른다"는 원본 뼈대의 글자 그대로다 — 블록 아래에 "반열린 판에서는 오답"이라는 한 줄 | 원문 인용이라 고치지 않았다. | 제안 |
| 2-summary.md:48~54 | 이해 | 제안: "한눈에"의 그림이 20 의 양쪽을 다 "버림"으로 그린다 — 한 번의 비교는 한쪽만 버린다는 것이 드러나게 두 단계로 나누기 | 끝 상태(20 의 덩어리만 남는다)로 읽으면 틀리지는 않아 두었다. | 제안 |
| 2-summary.md:285~287 · 3-answer.md:465 | 사실 | (그대로) 9년 · 2³⁰ · `>>> 1` | Bloch 2006 원문: "after lying in wait for nine years or so" · "arrays whose length (in elements) is 2^30 or greater (roughly a billion elements)" · "int mid = (low + high) >>> 1". | 문제 없음 |
| 2-summary.md:317 | 사실 | CLRS 3판 연습 2.3-5 의 번호 | 책을 열 수 없었다. | 확인하지 못함 |

그 밖에 맞춰 본 것(문제 없음): 반열린 · 닫힌 `lowerBound` 의 단계 그림 · `firstTrue(0, 6, i >= 4)` 의 단계 · 10억 + 20억의 넘침 · 10억 구간 30번 · n = 1,000 에 10번 · 1,000,000 에 20번(키 3) · 정답이 인용한 `Searcher` · `CountedArray` 주석과 `threshold = 1_500_000_007`.

갈래별 수: 사실 5 · 질문정답 2 · 낡음 0 · 이해 0 · 문장 0 · 구조 제안 2 · 확인하지 못함 1

### 07-parametric-search

본 것: `2-summary.md` 353줄 · `1-question.md` 162줄 · `3-answer.md` 564줄(1,079줄). 원본 과제의 `README.md` · 기준 코드 넷 · `MeasurementTest.java` · `ParametricSearchTest.java` 와 대조, `b2_param_sim.py` 로 판정 횟수를 다시 셌다.

| 파일:줄 | 갈래 | 앞 → 뒤 (또는 제안) | 근거 | 판정 |
|---|---|---|---|---|
| 2-summary.md:90 | 질문정답 | "후보가 long이라 `(lo + end) / 2`는 더 쉽게 넘친다" → "후보는 배열 인덱스가 아니라 값이라 처음부터 아주 클 수 있어서, `(lo + end) / 2`는 06번보다 쉽게 넘친다(원본 테스트는 lo = 5×10^18, hi = 6×10^18을 준다 — 합이 long 최댓값 약 9.2×10^18을 넘는다)" | 질문 1 의 둘째 "왜 06번보다 쉽게 나는가"의 답이 정답에만 있었다. "long 이라 더 쉽게"만으로는 거꾸로 읽힌다(long 은 int 보다 넘치기 어렵다). 원본 `ParametricSearchTest.java` 110 ~ 111행이 그 두 값을 준다. | 고침 |
| 2-summary.md:106~108 | 질문정답 | (없음) → "10^18 구간도 60번이다(log2(10^18) ≈ 59.8)." · "판정을 뒤집어 푸는 lastTrue도 판정 횟수는 firstTrue와 같다(측정: 0~1000에서 둘 다 10번)." | 질문 1 의 여덟째 · 아홉째("(측정치)")의 답이 정답에만 있었다. 원본 테스트: `assertEquals(60, calls[0])` · `assertEquals(10, probesFirst[0])` 과 "비용도 같다". | 고침 |
| 2-summary.md:107 | 이해 | (없음) → "같은 범위라도 경계가 어디냐에 따라 한 번 차이가 난다 — 10억 범위는 29~30번이라, 아래 나무 자르기 측정은 30번이다." | 글이 같은 10억 범위에 "29번"(106행)과 "30번"(146 · 282행)을 설명 없이 함께 적는다. 둘 다 원본 테스트의 값이고 범위도 `lastTrue(0, 999_999_999, …)` 로 같다 — 경계의 자리만 다르다. 스크립트: 그 범위에서 판정 횟수는 29 또는 30 뿐이다(무작위 경계 2만 개). | 고침 |
| 2-summary.md:193 | 사실 | "같은 자리에 집이 여럿이면 간격 1로도 못 놓아 전부 거짓" → "같은 자리에 집이 여럿이라 서로 다른 자리가 공유기 수보다 적으면(예: 집 `[5, 5]`에 2대) …" | 집이 겹쳐도 서로 다른 자리가 넉넉하면 놓인다(예: `[1, 1, 5]` 에 2대는 간격 4). 정답 335행이 든 예가 `[5, 5]` 에 2대다. | 고침 |
| 2-summary.md:305 · 3-answer.md:550 | 사실 | "1~64대면 6번 / 6회" → "6~7번 / 6~7회" | 스크립트: `firstTrue(1, 64, …)` 의 판정 횟수는 경계에 따라 6 또는 7. | 고침 |
| 3-answer.md:93 | 사실 | "06번에서는 인덱스가 20억 근처라야 int 합이 넘쳤다" → "두 인덱스의 합이 약 21억을 넘어야(원소 약 10억 개 이상)" | 06 의 글과 Bloch 원문은 2³⁰(약 10억) 개부터라고 적는다. | 고침 |
| 3-answer.md:199 · 204 | 사실 | 제안: "넘친 합은 음수로 뒤집힌다" → "음수 같은 엉뚱한 값이 된다" | 여러 번 넘치면 양수로 돌아올 수도 있다. 흔한 설명이라 두었다. | 제안 |
| 2-summary.md:242 | 사실 | "… 부하 테스트 도구의 "자동 램프업" [?]" | 글이 스스로 `[?]` 를 달아 둔 줄이다. 가리키는 도구가 적혀 있지 않아 대조할 출처를 정하지 못했다. | 확인하지 못함 |
| 2-summary.md:241 | 사실 | (그대로) 백준 2805 · 2110 · LeetCode 410 | acmicpc.net 의 제목 "2805번: 나무 자르기" · "2110번: 공유기 설치" · LeetCode 의 410 "Split Array Largest Sum". | 문제 없음 |
| 2-summary.md:322 | 사실 | CLRS 3판 연습 2.3-5 의 번호 | 책을 열 수 없었다. | 확인하지 못함 |

그 밖에 맞춰 본 것(문제 없음): 세 문제의 단계 그림(정답의 `mid` 한 줄씩) · 위끝 20 에서 4번 · 10억에서 30번 · `x == 3 || x >= 70` 이 70 을 답함 · 3,300만 배 · 300 대 300만.

갈래별 수: 사실 4 · 질문정답 2 · 낡음 0 · 이해 1 · 문장 0 · 구조 제안 1 · 확인하지 못함 2

### 묶음 02 의 검사

- `python3 -m unittest discover -s scripts/notes/tests` — 301개 OK
- `python3 -m unittest discover -s scripts/sync/tests` — 35개 OK(처음 한 번은 1개가 실패했고 다시 두 번 돌려 모두 OK — 이 묶음은 스크립트를 고치지 않았다. 나란히 도는 다른 작업과 겹친 것으로 보이나 원인은 보지 못했다)
- `python3 scripts/notes/check_notes.py --all` — 869 PASS / 0 FAIL(WARN 290건 · 고치기 전과 같은 수)
- `python3 scripts/notes/gen_area_readme.py --check` — 생성 문서 전부 같음
- 다섯 주제 모두: `git diff origin/main -- <주제> | grep -E '^[-+]#{1,6} '` 0줄 · 질문의 번호 줄(`^N.`)과 정답의 `#` 줄이 `origin/main` 과 같음 · 질문 줄 수(10 · 49 · 55 · 42 · 59)가 고치기 전과 같음 · 파일 목록 같음. `1-question.md` 는 06 의 한 줄만 바뀌었다(위 표).

묶음 02 의 합: 본 줄 4,316 · 사실 22 · 질문정답 5 · 낡음 0 · 이해 8 · 문장 3 · 구조 제안 6 · 확인하지 못함 6. 수는 고친 자리(파일:줄)로 셌다 — 한 줄에 두 자리를 적은 표의 줄은 둘로 센다. "구조 제안"에는 구조가 아닌 갈래의 제안도 함께 셌다.

### 묶음 02 의 교차 대조

고친 것 모두(사실 22 · 질문정답 5 · 이해 8 · 문장 3)를 고친 쪽의 스크립트를 쓰지 않고 다시 확인했다 — 원본 과제의 기준 코드(힙 셋 · 이진 탐색 둘 · `ParametricSearch` · `RouterPlacement` · MSD)를 새 스크립트로 옮겨 원본 테스트의 수(1,878 · 18,803 · 2,177 · 16,857 · 17,151 · 17,583 · 합 10,978 과 8,987 · 29 · 30 · 60 · 10)가 그대로 나오는 것을 먼저 맞췄고, `lib/sort.c` 머리 주석과 jdk21u `klass.cpp` · `arrayOop.hpp` 를 새로 받았다. 받아 둔 원문과 스크립트는 저장소에 싣지 않았다.

- 글의 수정은 모두 맞았다: 무작위 정렬 단계 14,979 대 14,974 · 오름차순 전체 17,583 대 22,462 · `[5, 2a, 8, 2b, 9, 1, 4]` 의 끝이 입력 순서와 같고 `[2a, 2b, 1]` 은 `[1, 2b, 2a]` · 3진 오름차순 구성 1,494 · 범위 0 ~ 100 에서 위 세 바이트가 0 · log₂(16!) = 44.25 · `firstTrue(1, 64, …)` 6 ~ 7번 · 0 ~ 999,999,999 의 `lastTrue` 29 ~ 30번 · `[5, 5]` 에 2대는 -1, `[1, 1, 5]` 에 2대는 4.
- 바로잡음 하나(기록 글만): 06 의 근거 칸 "없는 값도 … 11번 978개" — 홀수 키 1,000개는 10번 22개 · 11번 977개 · 9번 1개다. 글에는 이 수가 들어가지 않아 글은 그대로 둔다.
- `1-question.md` 의 바뀐 줄(06 질문 2 의 일곱째)은 전제("없는 값이면 한 번 더")가 틀린 경우라 불변식 2 에 맞는다 — 번호 · 자리 · 묻는 까닭은 그대로다.

### 이 영역의 다음 묶음이 알아야 할 것 (묶음 02 뒤)

- 앞 묶음의 꼴이 그대로 되풀이된다 — **과제 이식 주제는 원본의 `README.md` · 테스트 주석을 옮긴 풀이가 틀린다**. 이번의 꼴 셋: ① 서로 다른 입력에서 잰 두 수를 한 문장에 이어 붙임(04 의 "1.7% 와 4배") ② 키 둘만 잰 값을 일반 규칙으로 풀이함(06 의 "없는 값은 한 번 더") ③ 정수 나눗셈으로 버린 평균 · 비(06 의 "8 대 10" · 04 의 "정확히 10배"). 원본 테스트에서 `a / b` 로 단언한 값은 버림을 의심한다.
- **정답에만 있는 측정값**: 질문 끝에 "(측정치)"가 붙은 줄은 정리 글에 그 수가 있는지 하나씩 찾아본다(07 에서 둘).
- 같은 범위의 이분 횟수가 글 안에서 한 번 차이로 두 값이 나오면(29 · 30) 둘 다 맞을 수 있다 — 경계의 자리에 따라 ⌊log₂⌋ 와 ⌈log₂⌉ 사이를 오간다.
- 글 안의 예가 주장을 실제로 보이는지 끝까지 돌려 본다(04 의 안정성 예는 끝 상태가 입력 순서와 같았다).
- 이 기계에는 `javac` 가 없다(JRE 8 만) — Java 코드는 파이썬으로 옮겨 센다. `java.util.Random` 은 선형 합동식 그대로 옮기면 같은 시드에서 같은 수가 나온다.
