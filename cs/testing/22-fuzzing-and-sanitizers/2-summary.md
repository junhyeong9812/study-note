# testing/22-fuzzing-and-sanitizers — 퍼징과 새니타이저: 커버리지가 이끄는 입력 탐색과 실행 중 검사 — 정리 (힌트)

## 해결하는 문제

이 주제는 [14 속성 기반 테스트](../14-property-based-testing/2-summary.md)에서 이어진다(읽는 자리: 14 뒤, 15 앞). 14는 "생성기가 만든 입력 + 성질"을 다뤘고, 생성기가 버그 영역의 입력을 만들지 못하면 성질이 옳아도 못 찾는다는 데서 끝났다. 여기서는 입력을 만드는 쪽을 **실행에서 돌아오는 피드백**으로 이끄는 법(커버리지 유도 퍼징)과, 죽지 않고 지나가는 잘못을 실패로 바꾸는 검사(새니타이저)를 다룬다. 새니타이저가 잡는 잘못의 뜻은 [language/20](../../language/20-undefined-behavior-and-memory-safety/2-summary.md)이, 언어마다 켜는 법은 [C 58번](../../../languages/c/syntax/58-ub-tools-warnings-and-sanitizers/2-summary.md)이 맡고, 이 글은 그 둘을 테스트 방법으로 묶는다.

사람이 고른 입력도, 아무렇게나 만든 입력도 깊은 곳의 결함에는 도달하지 못하기 쉽다.

```text
  입력 "FUZZ" + 길이 + 본문 을 받는 파서. 결함은 머리 4글자를 지난 뒤에 있다.

  사람이 고른 예제      "FUZZ\x03abc"            ✔  (길이를 정직하게 적은 입력만 떠올린다)
  무작위 바이트         9f 03 c1 ...             머리에서 버려짐 — 4글자를 맞힐 확률 1/2³²
  커버리지 유도         "F...." 가 새 분기를 열었다 → 남긴다 → 그것을 조금 바꾼다
                        "FU..." → "FUZ.." → "FUZZ." → 결함이 있는 줄에 도달
```

- *퍼징(fuzzing)*: 프로그램에 입력을 자동으로 만들어 계속 넣으면서 실패하는지 보는 테스트. Go 문서는 "입력을 계속 조작해 버그를 찾는 자동화된 테스트"라고 적는다.
- *오라클(oracle)*: 실행 결과가 잘못인지 가리는 기준. 예제 테스트에서는 기대값이고, 퍼징에서는 "죽었나 · 멈췄나"가 기본이다.
- 이름의 유래: Miller 등(1990)은 전화선 잡음이 섞인 글자가 유닉스 유틸리티를 죽이는 것을 보고, 무작위 글자를 넣는 시험을 했다. 그 글자를 만드는 프로그램의 이름이 `fuzz` 였다. 유틸리티 약 90개를 일곱 가지 유닉스에서 시험했고, 요약은 어느 유닉스에서든 유틸리티의 25 ~ 33%를 죽일 수 있었다고 적는다.

쉬운 예: 네 자리 번호 자물쇠다.
- 그냥 돌리면 10,000가지를 다 해 봐야 한다. 한 자리가 맞을 때마다 "딸깍" 소리가 난다면 자리마다 10번, 모두 40번이면 열린다.

똑같은 구조다.\
"딸깍"이 커버리지다. 입력의 한 부분이 맞아 새 분기가 실행됐다는 신호가 있으면, 탐색은 곱셈(256⁴)에서 덧셈(256 × 4)에 가까워진다.

실무 예:
- 이미지 · 압축 · 직렬화 형식의 파서가 깨진 파일 하나에 프로세스째 죽는다.
- 길이 필드를 믿는 코드가 버퍼 밖을 읽는데, 죽지 않아서 테스트는 통과하고 남의 데이터가 응답에 실린다(Heartbleed 의 모양 — [security/24](../../security/24-memory-safety-exploits/2-summary.md)).
- 인코더와 디코더가 사람이 떠올리지 않은 제어 문자에서만 서로 맞지 않는다.

## 동작·원리

### 1. 퍼징의 세 부품 — 타깃 · 엔진 · 오라클

```text
        ┌──────────── 퍼징 엔진 ────────────┐
        │  말뭉치에서 하나 고름 → 변이        │──입력(바이트열)──▶  퍼즈 타깃 ──▶ 시험할 코드
        │  새 커버리지면 말뭉치에 넣음  ◀─────│◀── 커버리지 ──────  (계측된 빌드)
        └───────────────────────────────────┘                        │
                         ▲                                           ▼
                         └────── 실패(재현 입력을 파일로 남김) ◀── 오라클
                                                    크래시 · 타임아웃 · 새니타이저 보고 · 단언 실패
```

- *퍼즈 타깃(fuzz target)*: 바이트 배열을 받아 시험할 API 를 부르는 함수. libFuzzer 는 `LLVMFuzzerTestOneInput(const uint8_t *Data, size_t Size)` 꼴로 정했고, 문서는 이 함수가 엔진에 의존하지 않아 다른 엔진으로도 돌릴 수 있다고 적는다.
- *퍼징 엔진(fuzzing engine)*: 타깃을 되풀이해 실행하면서 쓸 만한 입력을 찾는 도구. libFuzzer · AFL · honggfuzz 가 그 예다(google/fuzzing 용어집).
  - 흔한 오해: "퍼저"는 한 가지를 가리키지 않는다. 같은 용어집은 이 말이 타깃 · 엔진 · 변이 도구 · 빌드를 다 가리켜 헷갈린다고 적는다. 이 글은 타깃과 엔진으로 나눠 쓴다.
- 오라클은 따로 고른다. Miller 의 기준은 "죽거나 멈추면 실패"였다. 이 기준은 어떤 프로그램에나 걸 수 있지만 죽지 않는 잘못은 보지 못한다. 4절과 5절이 이 오라클을 넓힌다.
- 입력을 만드는 길은 둘이다. *변이 기반*은 가진 입력을 조금씩 바꾸고, *생성 기반*은 입력의 모델(문법)에서 새로 만든다(google/fuzzing "Why fuzz?").

### 2. 커버리지 유도 — 새 길을 연 입력만 남긴다

libFuzzer 문서의 말로는 엔진이 "코드의 어느 영역에 도달했는지 추적하고, 커버리지를 최대화하도록 말뭉치의 입력을 변이"한다. 변이한 입력이 전에 실행된 적 없는 경로를 실행하면 그 입력을 말뭉치에 저장해 다음 변이의 재료로 쓴다.

- *말뭉치(corpus)*: 타깃에 넣을 입력의 모음. 파일 하나가 입력 하나다.
- *계측(instrumentation)*: 컴파일러가 분기마다 "여기를 지났다"를 적는 코드를 끼워 넣는 것. Clang 의 SanitizerCoverage 는 제어 흐름의 간선마다 호출이나 카운터를 넣는다.
- 이 방식을 *그레이박스(greybox)* 퍼징이라고도 부른다. 코드를 전혀 보지 않는 블랙박스와, 무거운 프로그램 분석에 기대는 화이트박스의 사이라는 뜻이다(The Fuzzing Book "Greybox Fuzzing").

무엇을 "새 길"로 치는가가 엔진의 핵심이다. AFL 의 기술 문서는 블록이 아니라 **간선**(어느 분기에서 어느 분기로 갔나)을 센다.

```c
// AFL 이 분기 지점마다 넣는 코드와 같은 뜻(technical_details.txt 1절)
cur_location = <COMPILE_TIME_RANDOM>;
shared_mem[cur_location ^ prev_location]++;
prev_location = cur_location >> 1;
```

- 블록만 세면 `A → B → C → D → E` 와 `A → B → D → C → E` 가 같아 보인다. 간선으로 세면 둘이 구별된다(같은 문서).
- 간선을 지난 횟수도 구간으로 나눠 본다: `1, 2, 3, 4-7, 8-15, 16-31, 32-127, 128+`. 구간이 바뀌면 새 동작으로 치고, 루프가 47번에서 48번이 되는 변화는 무시한다.
- 같은 문서의 측정(GNU patch 2.7.3, 입력 대기열을 한 번 처리)은 피드백의 값을 보여 준다.

| 이끄는 방식 | 도달한 블록 | 도달한 간선 |
|---|---|---|
| 처음 파일 | 156 | 163 |
| 피드백 없음(비슷한 실행 횟수) | 228 | 265 |
| 블록 커버리지 | 855 | 1,130 |
| 간선 커버리지 | 1,452 | 2,070 |
| AFL 모델(간선 + 횟수 구간) | 1,765 | 2,597 |

- 커버리지는 여기서 **탐색의 신호**로 쓰인다. 테스트의 충분함을 재는 수치로 쓸 때의 한계는 [16](../16-coverage-and-its-limits/2-summary.md)의 것 그대로다 — 실행했다는 것과 검증했다는 것은 다르다.

### 3. 말뭉치 — 시드 · 자라는 말뭉치 · 두 가지 줄이기

- *시드 말뭉치(seed corpus)*: 사람이 미리 넣어 두는 입력. libFuzzer 문서는 유효한 입력과 유효하지 않은 입력을 고루 넣으라고 하고, 시드 없이도 돌지만 구조가 복잡한 입력에서는 효율이 떨어진다고 적는다.
- 엔진이 돌면서 찾은 입력은 말뭉치에 더해진다. Go 는 둘을 나눠 둔다 — 시드는 `f.Add` 와 `testdata/fuzz/<이름>/`, 엔진이 키운 것은 `$GOCACHE/fuzz`.
- *사전(dictionary)*: 입력 언어의 키워드나 매직 값의 목록. 엔진이 변이할 때 통째로 끼워 넣는다(libFuzzer `-dict`).

"줄이기"는 서로 다른 두 가지를 가리킨다.

| | 말뭉치 줄이기 | 입력 하나 줄이기 |
|---|---|---|
| 지키는 것 | 말뭉치 전체의 커버리지 | 그 입력이 내는 실패 |
| 줄이는 것 | 파일의 수 | 한 파일의 바이트 수 |
| 도구 | libFuzzer `-merge=1` · `afl-cmin` | libFuzzer `-minimize_crash=1` · `afl-tmin` · Go 의 자동 최소화 |

- 말뭉치 줄이기: AFL 은 지금까지 본 간선을 모두 덮는 더 작은 부분집합을 고른다. 그렇게 고른 "선호" 입력은 보통 원래의 5 ~ 10분의 1 이라고 적는다(4절 "Culling the corpus").
- 입력 하나 줄이기는 [14](../14-property-based-testing/2-summary.md)의 축소와 목적이 같다. 다만 값의 구조를 모르고 **바이트**를 지운다. `afl-tmin` 은 블록 크기를 줄여 가며 지우고, 남은 바이트를 `0` 글자로 바꿔 본다.
- 말뭉치는 회귀 테스트로도 쓴다. 파일을 인자로 주면 libFuzzer 바이너리는 퍼징하지 않고 그 파일들만 다시 실행한다.

### 4. 새니타이저 — 죽지 않는 잘못을 실패로 바꾼다

"죽었나"만 보는 오라클은 버퍼 밖을 **읽기만** 하는 잘못을 통과시킨다. AddressSanitizer 같은 새니타이저는 그런 실행을 그 자리에서 멈추고 보고한다.

- *새니타이저(sanitizer)*: 컴파일할 때 검사 코드를 넣고 런타임 라이브러리를 함께 링크해, 실행 중에 위반을 알리는 도구. 그림자 메모리와 레드존의 원리는 [language/20](../../language/20-undefined-behavior-and-memory-safety/2-summary.md) · [security/24](../../security/24-memory-safety-exploits/2-summary.md), 종류마다 보는 것과 함께 못 켜는 조합은 [C 58번](../../../languages/c/syntax/58-ub-tools-warnings-and-sanitizers/2-summary.md)에 있다.

퍼징과 짝을 이루는 까닭은 서로의 빈 곳이 맞물리기 때문이다.

```text
  새니타이저의 한계: 실행된 경로만 본다        ──▶  퍼징이 경로를 늘린다
  퍼징의 한계: 죽지 않는 잘못은 못 본다        ──▶  새니타이저가 잘못을 종료 코드로 바꾼다
```

값은 든다. Clang 문서가 적는 전형적인 느려짐은 다음과 같다.

| 새니타이저 | 보는 것 | 전형적인 느려짐 |
|---|---|---|
| AddressSanitizer(ASan) | 범위 밖 접근 · 해제 후 사용 | 2배 |
| MemorySanitizer(MSan) | 초기화하지 않은 값의 사용 | 3배 |
| ThreadSanitizer(TSan) | 데이터 레이스 | 5 ~ 15배 |

- ASan 논문(Serebryany 외, USENIX ATC 2012)은 평균 73% 느려지고 메모리를 3.4배 쓴다고 보고한다. 범위를 멀리 벗어난 접근이 다른 유효한 할당 안에 떨어지면 놓칠 수 있다고도 적는다(3.5절).
- Clang 문서는 ASan 런타임이 운영 실행 파일에 링크하라고 만든 것이 아니며 실행 파일의 보안을 해칠 수 있다고 적는다. 새니타이저는 테스트와 퍼징에서 켠다.
- 보고가 곧 실패인 것은 아니다. UndefinedBehaviorSanitizer(UBSan)는 기본으로 보고만 하고 계속 간다([C 58번](../../../languages/c/syntax/58-ub-tools-warnings-and-sanitizers/2-summary.md)). 부호 있는 정수 넘침이 든 타깃을 `-fsanitize=fuzzer,address,undefined` 로 퍼징하니 `runtime error` 를 찍고도 20만 번을 다 돌아 종료 코드 0 이었고 재현 입력도 남지 않았다. `-fno-sanitize-recover=undefined` 를 더하자 그 입력에서 멈춰 `crash-…` 파일을 남기고 1 로 끝났다(실험, clang 18.1.3, 2026-12-31).
- 메모리 안전 언어에서는 오라클이 달라진다. Go 는 패닉과 `t.Fatal`, JVM 은 잡히지 않은 예외가 실패다. Jazzer 는 여기에 SSRF · 경로 조작 · OS 명령 주입 같은 것을 보는 검사("bug detectors")를 더한다(README).

### 실험: 같은 결함, 세 가지 방법 — 무작위 · 커버리지 유도 · 커버리지 유도 + ASan

머리 `FUZZ` 4바이트, 길이 1바이트, 본문을 받는 파서다. 길이 필드를 실제 본문 길이와 견주지 않는다.

```c
// record.c 발췌
int parse_record(const uint8_t *data, size_t size) {
  if (size < 5) return -1;
  if (data[0] != 'F') return -1;
  if (data[1] != 'U') return -1;
  if (data[2] != 'Z') return -1;
  if (data[3] != 'Z') return -1;
  uint8_t claimed = data[4];            // 본문 길이라고 적혀 온 값
  size_t actual = size - 5;             // 실제로 온 본문의 길이
  uint8_t *body = malloc(actual);
  if (actual > 0 && body == NULL) return -1;
  memcpy(body, data + 5, actual);
  unsigned sum = 0;
  for (size_t i = 0; i < claimed; i++)  // 결함: claimed 를 actual 과 견주지 않는다
    sum += body[i];
  free(body);
  return (int)(sum & 0xff);
}
```

(실험, 리눅스 7.0 · clang 18.1.3 · libFuzzer · x86-64, 2026-12-31 — 아래 표는 실행 결과를 모은 것이다)

```text
방법                                    실행 횟수                      결과
무작위 바이트(길이 0~16) + ASan         1억 회 × 시드 3               머리를 지난 입력 0개 · 보고 0건
커버리지 유도, 새니타이저 없음          2,000만 회                    cov 12(계측 지점 13곳) · 보고 0건 · 종료 코드 0
커버리지 유도 + ASan                    17,885 ~ 266,365회(시드 10개) heap-buffer-overflow · 종료 코드 1
```

새니타이저 없는 빌드의 로그(`-seed=1`)에서 커버리지가 한 계단씩 오른다.

```text
#2	INITED cov: 3 ft: 4 corp: 1/1b exec/s: 0 rss: 27Mb
#206	NEW    cov: 4 ft: 5 corp: 2/6b lim: 6 exec/s: 0 rss: 27Mb L: 5/5 MS: 4 ChangeBit-ChangeBit-ChangeBit-InsertRepeatedBytes-
#8909	NEW    cov: 5 ft: 6 corp: 3/12b lim: 16 exec/s: 0 rss: 27Mb L: 6/6 MS: 3 ChangeBit-ChangeBinInt-InsertRepeatedBytes-
#47426	REDUCE cov: 6 ft: 7 corp: 4/16b lim: 16 exec/s: 0 rss: 27Mb L: 5/5 MS: 2 EraseBytes-InsertByte-
#72847	NEW    cov: 7 ft: 8 corp: 5/21b lim: 16 exec/s: 0 rss: 27Mb L: 5/5 MS: 1 ChangeByte-
#73160	NEW    cov: 10 ft: 11 corp: 6/30b lim: 16 exec/s: 0 rss: 27Mb L: 9/9 MS: 3 InsertByte-InsertRepeatedBytes-CrossOver-
#20000000	DONE   cov: 12 ft: 20 corp: 15/72b lim: 16 exec/s: 2857142 rss: 27Mb
```

같은 시드의 ASan 빌드는 73,160번째 실행에서 멈췄다(경로와 스택의 나머지 줄은 줄였다).

```text
==3372605==ERROR: AddressSanitizer: heap-buffer-overflow on address 0x502000245ab4 at pc 0x5a6825b5e55b ...
READ of size 1 at 0x502000245ab4 thread T0
    #0 0x5a6825b5e55a in parse_record record.c:20:12
0x502000245ab4 is located 0 bytes after 4-byte region [0x502000245ab0,0x502000245ab4)
SUMMARY: AddressSanitizer: heap-buffer-overflow record.c:20:12 in parse_record
MS: 3 InsertByte-InsertRepeatedBytes-CrossOver-; base unit: ff190bb13e3ccdd74ecfc6d483171b596a3539ca
0x46,0x55,0x5a,0x5a,0x20,0x96,0x96,0x0,0x3b,
```

- 관찰
  - 무작위 입력은 1억 번을 세 번 돌려도 머리 4글자를 한 번도 맞히지 못했다. 길이가 5 이상일 때 맞힐 확률이 1/2³² 이라 1억 번에서 기대되는 수가 0.02번쯤이다(직접 계산: 10⁸ × 12/17 ÷ 2³²).
  - 커버리지 유도는 말뭉치에 `46…` → `4655…` → `46555a…` → `46555a5a…` 를 차례로 남기며 7만 번대에 머리를 지났다. 무작위 입력을 만드는 쪽은 초당 약 540만 번을 돌렸는데도 못 한 일이다.
  - 새니타이저 없는 빌드는 73,160번째 입력(길이 필드 32, 본문 4바이트)을 "새 커버리지"로 저장하고 지나갔다. ASan 빌드는 **같은 입력**에서 멈췄다.
  - `-minimize_crash=1` 은 9바이트 재현 입력을 6바이트, 5바이트(`46 55 5a 5a 96` — 마지막 바이트는 실행마다 다르다)로 줄이고 더 줄이지 못했다. 이 5바이트를 새니타이저 없는 빌드에 넣으면 종료 코드 0, ASan 빌드에 넣으면 1 이다.
  - 새니타이저 없이 시드 다섯으로 따로 키운 말뭉치를 모은 67개(340바이트, 내용이 겹치는 것 포함)를 `-merge=1` 로 줄이니 14개(71바이트)가 남았다. 그 14개를 ASan 빌드로 다시 실행하니 9개에서 보고가 나왔다.
- 해석: 엔진은 결함을 밟는 입력을 아홉 개나 만들어 놓고도 알리지 못했다. 찾는 일(커버리지)과 알아보는 일(오라클)은 따로다.

### 5. 속성 기반 테스트와 무엇이 다른가

둘 다 입력을 기계가 만든다. 다른 것은 입력을 어디서 얻고 무엇으로 실패를 가리느냐다.

| | 속성 기반 테스트([14](../14-property-based-testing/2-summary.md)) | 커버리지 유도 퍼징 |
|---|---|---|
| 입력을 만드는 법 | 타입 · 도메인의 생성기 | 말뭉치의 바이트 변이 + 커버리지 피드백 |
| 기본 오라클 | 사람이 적은 성질 | 크래시 · 타임아웃 · 새니타이저 |
| 도는 방식 | 테스트 실행마다 정해진 횟수 | 시간 예산을 주고 계속, 말뭉치가 다음 실행으로 이어짐 |
| 재현 | 시드(와 경로) | 실패한 입력 파일 |
| 필요한 이해 | 코드가 어떻게 동작해야 하는지 | 입력을 받는 진입점 |

- Hypothesis 를 만든 MacIver(2016)는 둘을 이렇게 가른다. 퍼징은 코드에 큰 입력 모음을 넣어 실패하는지 보는 것이고, 속성 기반 테스트는 "퍼징했을 때의 실패가, 그 시스템을 곧바로 퍼징해서는 드러나지 않았을 문제를 드러내도록" 테스트를 짜는 것이다. 성질을 생각하는 것은 사람이 하는 몫이고 기계가 하는 몫은 "그저 퍼징"이라고 적는다.
- 그래서 둘은 겹쳐 쓴다. 퍼즈 타깃 안에 성질(왕복 · 두 구현의 비교)을 단언으로 넣으면, 커버리지가 이끄는 입력에 사람이 적은 오라클이 걸린다. google/fuzzing 도 퍼징이 찾는 버그에 "두 구현의 불일치"와 "왕복 일관성"을 넣는다.
- 같은 글은 "퍼징은 기능 요구사항을 직접 시험하는 것을 대신하지 않는다"고 적는다. 예제 테스트가 먼저다.

### 실험: 같은 엔진, 오라클만 바꾸기 — Go 퍼징

문자열을 따옴표로 감싸는 `Quote` 와 되돌리는 `Unquote` 다. `Quote` 가 제어 문자를 `\x` 뒤 **한 자리**로 쓸 때가 있고, `Unquote` 는 두 자리가 아니면 문법 오류를 돌려준다.

```go
// quote_test.go 발췌 — 두 타깃은 같은 호출을 한다
func FuzzNoPanic(f *testing.F) {          // 오라클: 패닉하지 않는다
	f.Add("abc")
	f.Fuzz(func(t *testing.T, s string) {
		Unquote(Quote(s))
	})
}

func FuzzRoundTrip(f *testing.F) {        // 오라클: 어떤 s 든 Unquote(Quote(s)) == s
	f.Add("abc")
	f.Fuzz(func(t *testing.T, s string) {
		got, err := Unquote(Quote(s))
		if err != nil || got != s {
			t.Fatalf("round trip %q: Quote=%q got %q, %v", s, Quote(s), got, err)
		}
	})
}
```

(실험, 리눅스 7.0 · Go 1.27.1 · linux/amd64 · 워커 24, 2026-12-31)

```text
$ go test -run '^$' -fuzz='^FuzzNoPanic$' -fuzztime=30s .
fuzz: elapsed: 30s, execs: 11166529 (622310/sec), new interesting: 59 (total: 60)
PASS

$ go test -run '^$' -fuzz='^FuzzRoundTrip$' -fuzztime=60s .
fuzz: elapsed: 0s, gathering baseline coverage: 1/1 completed, now fuzzing with 24 workers
fuzz: minimizing 36-byte failing input file
fuzz: elapsed: 0s, minimizing
--- FAIL: FuzzRoundTrip (0.04s)
    --- FAIL: FuzzRoundTrip (0.00s)
        quote_test.go:32: round trip "\x00": Quote="\"\\x0\"" got "", quote: syntax error

    Failing input written to testdata/fuzz/FuzzRoundTrip/390ca22614d4ce1a
    To re-run:
    go test -run=FuzzRoundTrip/390ca22614d4ce1a
FAIL

$ go test .            # 퍼징 없이 — 저장된 입력이 회귀 테스트로 돈다
--- FAIL: FuzzRoundTrip (0.00s)
    --- FAIL: FuzzRoundTrip/390ca22614d4ce1a (0.00s)
```

- 관찰
  - 사람이 고른 예제 테스트(빈 문자열 · 따옴표 · 역슬래시 · 줄바꿈)는 통과했다.
  - 패닉만 보는 타깃은 1,116만 번을 돌고 통과했다. 그 사이 결함이 든 줄은 실행됐지만 오류값이 버려졌다.
  - 성질을 건 타깃은 다섯 번 돌려 다섯 번 모두 1초 안에 실패했다. 엔진은 33 ~ 59바이트 입력을 1바이트(`"\x00"` · `"\x03"` · `"\x06"`)로 줄여 파일로 남겼다.
  - `%x` 를 `%02x` 로 고친 뒤 `go test` 는 그 파일을 하위 테스트로 돌려 통과했고, 다시 30초(935만 번) 퍼징해도 실패가 없었다.
- 해석: 엔진도, 타깃이 부르는 코드도 같았다. 달라진 것은 오라클뿐이다. 메모리 안전 언어의 논리 결함에는 새니타이저 자리에 성질이 들어간다.

### 6. 퍼즈 타깃이 갖출 것 — 결정적이고 빠르고 좁게

libFuzzer 문서와 google/fuzzing 의 "What makes a good fuzz target"이 드는 조건이다.

- **결정적이다.** 같은 입력이면 같은 동작을 한다. 입력에 기대지 않는 난수는 같은 입력을 다른 경로로 보이게 해 말뭉치를 부풀린다.
- **빠르다.** 좋은 타깃은 코어 하나에서 초당 1,000번 이상 실행되고, 초당 10번이 안 되면 무언가 잘못된 것이라고 적는다. 로그와 디스크 I/O 를 피한다.
- **어떤 입력에도 스스로 끝내지 않는다.** `exit()` 하지 않고, 전역 상태를 되도록 바꾸지 않는다.
- **좁다.** 형식이 여럿이면 형식마다 타깃을 나눈다.
- **입력 검사가 탐색을 막지 않는다.** 체크섬 · 압축 · 암호가 앞에 있으면 변이한 입력이 거의 다 초입에서 버려진다. libFuzzer 문서는 그런 검사를 끄는 퍼징 전용 빌드를 권하고 매크로 이름 `FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION` 을 제안한다. 압축된 입력처럼 끌 수 없으면 입력의 구조를 아는 변이기를 쓴다(구조 인식 퍼징).

### 실험: 체크섬 뒤의 결함

위 파서 앞에 "마지막 4바이트 = 앞부분의 FNV-1a 32비트" 검사를 둔 타깃이다.

(실험, 같은 환경 · `-max_len=20`, 2026-12-31)

```text
빌드                                         실행 횟수                         결과
체크섬 검사 있음 + ASan                      2,000만 회 × 시드 3               cov 10(계측 지점 19곳) · 보고 0건
검사를 매크로로 끈 퍼징 전용 빌드 + ASan     195,699 · 307,994 · 397,186회    heap-buffer-overflow
```

- 검사가 있는 빌드에서도 엔진은 체크섬이 맞는 입력을 둘(빈 레코드와 16바이트 레코드) 찾았다(시드 1). 로그에는 그 두 줄에 `CMP-` 변이가 찍혔다 — `-fsanitize=fuzzer` 가 켜는 `trace-cmp` 로 비교문의 두 값을 본 것으로 읽었다(해석). 그러나 머리를 한 글자 맞히면 체크섬이 다시 틀려, 커버리지가 계단을 오르지 못했다.

## 쓰이는 자료구조·알고리즘

- **커버리지 맵** — 간선마다 카운터를 두는 고정 크기 배열이다. AFL 은 64 kB 공유 메모리를 `cur ^ prev` 로 찍는다. 값이 겹칠 수 있는 것을 받아들이는 점은 [블룸 필터](../../data-structure/11-bloom-filter/2-summary.md)와 닮았다(AFL 문서: 분기 2,000개면 겹침 1.5%). 간선의 뜻은 [16](../16-coverage-and-its-limits/2-summary.md)의 제어 흐름 그래프.
- **진화 탐색** — 변이 → 실행 → 새 커버리지면 남김. AFL 문서는 입력 하나만 키우는 탐욕 방식이 자기 시험에서는 피드백 없는 퍼징보다 크게 낫지 않았다고 적는다. 그래서 대기열에 여럿을 남긴다.
- **집합 덮개의 탐욕 근사** — 말뭉치 줄이기는 "모든 간선을 덮는 가장 적은 입력"을 찾는 문제다. AFL 은 간선마다 가장 작고 빠른 입력을 골라 덮는다([탐욕법](../../algorithm/23-greedy/2-summary.md)).
- **입력 줄이기** — 블록을 지워 보고 실패가 남으면 채택한다. [engineering-practice/21](../../engineering-practice/21-debugging-methodology/2-summary.md)의 ddmin 과 같은 계열이다.
- **의사난수와 시드** — 변이는 무작위다. libFuzzer 는 `Seed:` 를 찍고 `-seed=N` 으로 고정한다([math/12](../../math/12-randomness-and-prng/2-summary.md)).

## 적용 — 풀어나가는 법

### 1. 어디에 거나

- 믿을 수 없는 입력을 받는 코드: 파서 · 코덱 · 압축 해제 · 프로토콜 · 정규식 · 역직렬화(google/fuzzing 목록).
- 같은 일을 하는 구현이 둘 있는 곳, 왕복이 성립해야 하는 곳. 메모리 안전 언어에서는 이쪽이 주가 된다.
- 순수한 업무 규칙처럼 입력 구조가 타입으로 잘 잡히는 곳은 [14](../14-property-based-testing/2-summary.md)의 생성기가 더 맞다.

### 2. 차례

1. 타깃을 쓴다 — 바이트를 받아 API 를 부르는 함수 하나. 테스트 코드와 같은 저장소에 둔다.
2. 시드 말뭉치를 넣는다 — 기존 테스트의 입력 파일이 첫 재료다.
3. 새니타이저를 켠 빌드로 돌린다(C · C++ 는 ASan 과 UBSan 을 함께 켤 수 있다. UBSan 에는 `-fno-sanitize-recover=undefined` 를 더한다). 메모리 안전 언어면 성질을 단언으로 넣는다.
4. 로컬에서 몇 분 돌려 초당 실행 수와 커버리지가 오르는지 본다.
5. 실패가 나오면 입력을 줄이고, 고치고, **그 입력을 저장소에 넣는다**.
6. CI 에는 둘로 건다 — 변경마다 말뭉치를 다시 실행하고 짧게 퍼징, 밤에는 길게. ClusterFuzzLite 는 이 둘을 "code change fuzzing"과 "batch fuzzing"으로 나눠 제공한다.

### 3. 코드와 명령

```sh
# C (clang) — 타깃 + ASan + UBSan
clang -g -O1 -fsanitize=fuzzer,address,undefined -fno-sanitize-recover=undefined record.c target.c -o fuzz_record
./fuzz_record corpus/ -max_total_time=60          # 60초 퍼징, 새 입력은 corpus/ 에
./fuzz_record corpus/*                             # 퍼징 없이 말뭉치만 재실행(회귀)
./fuzz_record -minimize_crash=1 -runs=100000 crash-<sha1>
./fuzz_record -merge=1 corpus_min/ corpus/         # 커버리지를 지키며 말뭉치 줄이기

# Go — 퍼즈 테스트는 평소의 go test 에서 시드만 돈다
go test -run '^$' -fuzz='^FuzzRoundTrip$' -fuzztime=60s .
```

```java
// Java — Jazzer 의 JUnit 5 통합(README 의 예를 줄였다. 이 글에서 실행하지 않았다)
class ParserTests {
    @FuzzTest
    void fuzzTest_decode(@NotNull String input) {
        assertEquals(input, SomeScheme.decode(SomeScheme.encode(input)));
    }
}
```

- Jazzer 는 libFuzzer 위에 만든 JVM 용 엔진이다. 기본은 저장된 실패 입력만 돌리는 회귀 모드이고 `JAZZER_FUZZ=1` 을 주면 퍼징한다(README, 최신 릴리스 v0.30.0 · 2026-02-24).
- libFuzzer 문서는 원저자들이 새 기능 개발을 멈췄고 중요한 버그만 고친다고 적는다(2026-12-31 확인). 타깃 함수는 엔진과 무관하므로 엔진을 바꿔도 타깃과 말뭉치는 남는다.

### 4. "아무것도 못 찾았다"를 읽는 법

| 물음 | 확인 |
|---|---|
| 커버리지가 오르다 멈췄나, 처음부터 낮았나? | 로그의 `cov:` · Go 의 `new interesting`. 커버리지 리포트로 안 간 곳을 본다 |
| 초당 실행 수가 충분한가? | `exec/s` — 10 아래면 타깃을 고친다 |
| 오라클이 "죽었나"뿐인가? | 새니타이저 빌드인지, 성질 단언이 있는지 |
| 말뭉치가 다음 실행으로 이어지나? | 매번 빈 말뭉치에서 시작하면 같은 얕은 곳만 다시 본다 |

## 장애 시나리오와 대처

### 1. 며칠을 돌렸는데 0건 — 새니타이저 없이 퍼징했다

- **현상**: C 로 쓴 파서를 퍼징 서버에서 일주일 돌렸고 크래시가 없어 안전하다고 보고했다. 뒤에 길이 필드를 속인 입력으로 다른 요청의 데이터가 샌다.
- **보이는 형태**: 퍼저 로그는 `cov:` 가 오르다 멈추고 `DONE`. 종료 코드 0.
- **원인**: 버퍼 밖 읽기는 죽지 않는다. 실험에서 새니타이저 없는 빌드는 2,000만 번 동안 0건이었고, 그 말뭉치 14개 가운데 9개가 ASan 빌드에서는 보고를 냈다.
- **대처**: 퍼징 빌드에 ASan · UBSan 을 켠다(UBSan 은 `-fno-sanitize-recover=undefined` 와 함께). 이미 모은 말뭉치는 버리지 말고 새니타이저 빌드로 다시 실행한다.

### 2. 커버리지가 초반에 멈춘다 — 체크섬 · 압축 · 매직 값

- **현상**: 초당 수십만 번을 도는데 `cov:` 가 처음 몇 분 뒤로 오르지 않는다.
- **보이는 형태**: 커버리지 리포트에서 형식 검사 뒤의 코드가 전부 미실행. 실험의 체크섬 타깃은 2,000만 번에 계측 지점 19곳 가운데 10곳.
- **원인**: 변이한 입력이 검사에서 버려져, 본문을 조금 맞혀도 "딸깍"이 돌아오지 않는다.
- **대처**: 퍼징 전용 빌드에서 검사를 끈다(실험: 20 ~ 40만 번 안에 검출). 유효한 시드와 사전을 넣는다. 압축 · 암호처럼 끌 수 없으면 구조 인식 변이기를 쓰거나 검사 뒤의 함수를 타깃으로 삼는다.

### 3. 저장된 입력이 재현되지 않는다 — 타깃이 결정적이지 않다

- **현상**: 퍼저가 남긴 `crash-…` 파일을 다시 넣으면 통과한다.
- **보이는 형태**: 말뭉치가 커버리지 증가 없이 계속 불어난다. 같은 입력의 경로가 실행마다 다르다.
- **원인**: 타깃이 시각 · 난수 · 앞선 실행이 남긴 전역 상태에 기댄다. libFuzzer 문서는 `rand()` 를 쓰는 해시 테이블을 예로 든다.
- **대처**: 퍼징 빌드에서 난수 시드를 고정하고 시계를 주입한다([10](../10-testing-time-and-concurrency/2-summary.md)). 타깃이 호출마다 상태를 새로 만든다. 가끔만 실패하는 테스트로 다루어 재시도로 덮지 않는다([09](../09-flaky-tests/2-summary.md)).

### 4. 고치고 입력을 버렸다 — 같은 결함이 돌아온다

- **현상**: 퍼징으로 찾은 버그를 고쳤는데 몇 달 뒤 리팩터링에서 같은 줄이 되살아났다.
- **보이는 형태**: CI 는 초록. 퍼징 서버가 며칠 뒤에야 같은 스택으로 다시 보고한다.
- **원인**: 재현 입력이 저장소에 없다. 다음 무작위 탐색이 그 입력을 다시 만든다는 보장이 없다.
- **대처**: 줄인 입력을 시드 말뭉치에 넣고 CI 에서 말뭉치를 다시 실행한다. Go 는 실패 입력을 `testdata/fuzz/` 에 써서 `go test` 가 기본으로 돌리게 한다(실험).

### 5. 얕은 실패 하나가 탐색을 막는다

- **현상**: 퍼저가 시작하자마자 같은 타임아웃이나 메모리 초과로 멈추기를 되풀이한다.
- **보이는 형태**: `timeout-…` · `oom-…` 파일만 쌓인다. libFuzzer 의 기본값은 입력 하나에 1,200초, 메모리 2,048 MB 다. Go 문서는 입력 하나의 제한을 1초로 적지만, Go 1.27.1 에서 무한 루프 타깃은 60초에야 `fuzzing process hung or terminated unexpectedly` 로 실패했다. `-fuzztime=25s` 로 돌리면 멈춘 채로 `PASS` 였다(실험, 2026-12-31 — 소스 `internal/fuzz/worker.go` 의 타이머도 60초).
- **원인**: 쉽게 밟히는 실패가 남아 있으면 엔진이 그 뒤로 가지 못한다. google/fuzzing 은 타임아웃 · OOM · 얕은 버그가 있으면 퍼징이 곧 멈춘다고 적는다.
- **대처**: 얕은 것부터 고친다. 입력 길이를 제한한다(`-max_len`). 바로 고칠 수 없으면 libFuzzer 의 `-fork` 모드(실험적)처럼 OOM 과 타임아웃의 재현 입력을 남기고 계속 도는 방식을 쓴다.

## 핵심 문장

- 퍼징은 타깃 · 엔진 · 오라클 셋으로 이루어지고, 입력을 찾는 일과 잘못을 알아보는 일은 따로다.
- 커버리지 유도는 새 간선을 실행한 입력만 말뭉치에 남겨 변이의 재료로 쓴다. 한 부분씩 맞혀 가므로 무작위로는 못 지나는 검사를 지난다.
- "죽었나"만 보면 죽지 않는 잘못을 놓친다. C · C++ 에서는 새니타이저가, 메모리 안전 언어에서는 성질 단언이 그 자리를 채운다.
- 속성 기반 테스트와의 차이는 입력의 출처(생성기 대 변이 + 피드백)와 기본 오라클(성질 대 크래시)이고, 타깃에 성질을 넣으면 둘이 합쳐진다.
- 말뭉치와 줄인 재현 입력은 저장소에 남긴다. 그것이 다음 퍼징의 출발점이자 회귀 테스트다.
- 통과는 "이 타깃 · 이 오라클 · 이 시간 안에서 못 찾았다"는 뜻이다.

## 관련 주제·근거

- 선행
  - [14-property-based-testing](../14-property-based-testing/2-summary.md) — 성질 · 생성기 · 축소
  - [language/20-undefined-behavior-and-memory-safety](../../language/20-undefined-behavior-and-memory-safety/2-summary.md) — 새니타이저가 잡는 잘못의 뜻 · 그림자 메모리
- 후속·연결
  - [16-coverage-and-its-limits](../16-coverage-and-its-limits/2-summary.md) — 커버리지를 수치로 쓸 때의 한계
  - [15-mutation-testing](../15-mutation-testing/2-summary.md) — 여기의 변이는 입력을, 15의 변이는 코드를 바꾼다
  - [09-flaky-tests](../09-flaky-tests/2-summary.md) · [10-testing-time-and-concurrency](../10-testing-time-and-concurrency/2-summary.md) — 결정적이지 않은 타깃
  - [21-test-incidents](../21-test-incidents/2-summary.md) — CrowdStrike 보고서의 퍼즈 시험
  - [security/24-memory-safety-exploits](../../security/24-memory-safety-exploits/2-summary.md) — over-read · 해제 후 사용의 ASan 보고
  - [os/15-race-conditions](../../os/15-race-conditions/2-summary.md) — ThreadSanitizer 가 보는 것과 못 보는 것
  - [engineering-practice/21-debugging-methodology](../../engineering-practice/21-debugging-methodology/2-summary.md) — 입력 줄이기(ddmin)
  - [C 58번 — 경고와 새니타이저](../../../languages/c/syntax/58-ub-tools-warnings-and-sanitizers/2-summary.md) — 켜는 법 · 종류마다 보는 것 · 함께 못 켜는 조합
  - [data-structure/11-bloom-filter](../../data-structure/11-bloom-filter/2-summary.md) · [algorithm/23-greedy](../../algorithm/23-greedy/2-summary.md) · [math/12-randomness-and-prng](../../math/12-randomness-and-prng/2-summary.md)
- 논문·원저자의 글
  - B. P. Miller, L. Fredriksen, B. So, "An Empirical Study of the Reliability of UNIX Utilities"(1990) — 무작위 입력, 25 ~ 33%, 크래시 · 멈춤 기준 <https://www.paradyn.org/papers/fuzz.pdf>
  - M. Zalewski, "Technical whitepaper for afl-fuzz" — 간선 커버리지, 횟수 구간, GNU patch 측정, 말뭉치 솎기, `afl-tmin` <https://lcamtuf.coredump.cx/afl/technical_details.txt>
  - K. Serebryany 외, "AddressSanitizer: A Fast Address Sanity Checker", USENIX ATC 2012 — 73% · 3.4배 · 3.5절 False Negatives <https://www.usenix.org/system/files/conference/atc12/atc12-final39.pdf>
  - D. R. MacIver, "What is Property Based Testing?"(2016-05-14) — 퍼징과 속성 기반 테스트의 정의 <https://hypothesis.works/articles/what-is-property-based-testing/>
  - A. Zeller 외, 『The Fuzzing Book』 "Greybox Fuzzing" — 블랙박스 · 그레이박스 · 화이트박스 <https://www.fuzzingbook.org/html/GreyboxFuzzer.html>
- 문서
  - LLVM "libFuzzer"(2026-12-31 확인) — 타깃의 조건, 말뭉치, `-merge` · `-minimize_crash` · `-dict` · `-timeout` · `-rss_limit_mb`, 퍼징 전용 빌드, Status <https://llvm.org/docs/LibFuzzer.html>
  - Clang "SanitizerCoverage" · "AddressSanitizer" · "MemorySanitizer" · "ThreadSanitizer" — 간선 계측 · `trace-cmp`, 느려짐 2배 · 3배 · 5 ~ 15배, ASan 의 Security Considerations <https://clang.llvm.org/docs/SanitizerCoverage.html> · <https://clang.llvm.org/docs/AddressSanitizer.html>
  - google/fuzzing "Why fuzz?" · "What makes a good fuzz target" · "Glossary" · "Structure-Aware Fuzzing" <https://github.com/google/fuzzing/tree/master/docs>
  - Go "Go Fuzzing" — 1.18 부터, 시드와 생성된 말뭉치의 자리, 실패 입력의 저장, 타임아웃(문서의 값은 1초 — 실험과 다르다) <https://go.dev/doc/security/fuzz/>
  - Jazzer README(v0.30.0) <https://github.com/CodeIntelligenceTesting/jazzer> · ClusterFuzzLite <https://google.github.io/clusterfuzzlite/>
- 실험 목록(리눅스 7.0 · Ubuntu 24.04 · 24코어, 2026-12-31. 실험 코드는 이 저장소에 싣지 않았다)
  - `record.c` · `target.c` · `blind.c` — clang 18.1.3 `-g -O1`: 무작위 1억 회 × 시드 3(0건), libFuzzer 새니타이저 없이 2,000만 회(0건), `-fsanitize=fuzzer,address` 시드 1 ~ 10(17,885 ~ 266,365회에 검출)
  - 같은 타깃 — `-minimize_crash=1`(9 → 5바이트), 줄인 입력의 두 빌드 재실행(종료 코드 0 · 1), `-merge=1`(67 → 14개)과 ASan 빌드 재실행(9개 보고)
  - `sealed.c` — 체크섬 검사 있음(2,000만 회 × 시드 3, 0건) · 매크로로 끔(195,699 ~ 397,186회)
  - `quote.go` · `quote_test.go` — Go 1.27.1: `FuzzNoPanic` 30초(통과), `FuzzRoundTrip` 5회(모두 1초 안에 실패, 1바이트로 최소화), 고친 뒤 `go test` 와 30초 퍼징(통과)
  - 정수 넘침 타깃 — `-fsanitize=fuzzer,address,undefined` 20만 회(보고하고 종료 코드 0), `-fno-sanitize-recover=undefined` 를 더함(종료 코드 1)
  - 무한 루프 타깃 — Go 1.27.1: `-fuzztime=25s`(통과로 끝남), `-fuzztime=95s`(60초에 실패)
  - 돌리지 않은 것: AFL++ · Jazzer · ClusterFuzzLite · MSan · TSan(문서의 설명을 옮겼다)
