# architecture/28-memory-errors-and-ecc — 메모리 오류와 ECC: 읽은 값이 쓴 값과 다를 때, 하드웨어가 고치는 것 · 알리는 것 · 말없이 지나가는 것 — 정리 (힌트)

## 해결하는 문제

[11편](../11-memory-hierarchy-and-locality/2-summary.md)과 [12편](../12-cache-organization/2-summary.md)은 DRAM이 느리다는 것만 다뤘다. DRAM에서 읽은 값이 쓴 값과 같다는 것은 묻지 않고 믿었다. [math/14](../../math/14-information-theory-basics/2-summary.md)는 비트 오류를 고치는 부호(해밍 · SECDED)를 수학으로 정의하고, 하드웨어 쪽은 "서버 ECC 메모리가 쓰는 계열이다" 같은 몇 줄로 넘겼다. 이 편은 그 사이를 메운다. DRAM의 비트가 왜 바뀌는지, 부호가 하드웨어의 어디에 놓이는지, 고친 뒤와 못 고친 뒤에 운영체제가 무엇을 하는지, 그리고 그 모든 것을 지나쳐 틀린 값이 디스크까지 가는 길이다. 뒤로는 디스크 쪽의 같은 문제를 다루는 [os/33](../../os/33-data-integrity-checksums/2-summary.md)과, 이런 손상을 고장 모델의 어디에 둘지를 다루는 [distributed/02](../../distributed/02-system-and-failure-models/2-summary.md)로 넘어간다. 읽는 자리는 12편 뒤다.

```text
  쓴 값  0100 0001          읽은 값  0100 1001        비트 하나가 달라졌다
                                        │
            ┌───────────────────────────┼───────────────────────────┐
            ▼                           ▼                           ▼
     고쳐서 넘긴다               못 고친다고 알린다             아무 표시 없이 넘긴다
     (CE — 기록만 남는다)        (UE — 프로세스나 기계가 멈춘다)   (프로그램이 틀린 값으로 계속 돈다)
```

- 메모리는 쓴 값을 그대로 돌려준다고 가정하고 쓰는 장치다. 프로그램에는 그 가정을 확인하는 코드가 없다.
- 가정이 깨졌을 때의 결과는 셋이다. 어느 것이 되는지는 메모리에 검사용 비트가 있는지와, 한 단어 안에서 몇 비트가 바뀌었는지가 정한다.
- 셋째가 가장 나쁘다. 오류도 로그도 없고, 틀린 값이 저장되고 복제된다.

쉬운 예: 전화로 받아 적은 계좌 번호.
- 숫자만 받아 적으면 한 자리를 잘못 들어도 알 길이 없다. 그 번호로 돈을 보낸다.
- 끝에 검산용 숫자가 하나 붙어 있으면 잘못 들었다는 것은 안다. 다시 불러 달라고 한다.
- 검산용 숫자가 넉넉하면 어느 자리가 틀렸는지까지 알아 스스로 고친다. 다만 두 자리를 한꺼번에 잘못 들으면 고치지는 못한다.

똑같은 구조다.\
검산 숫자가 없는 것이 ECC 없는 메모리, 잘못을 아는 것이 오류 검출, 스스로 고치는 것이 오류 정정이다.

실무 예:
- 집에 둔 서버의 파일 하나가 어느 날 열리지 않는다. 디스크 검사는 깨끗하다.
- 서버의 커널 로그에 "정정된 메모리 오류"가 몇 주째 쌓이다가 어느 날 기계가 스스로 재시작한다.
- 공유 호스트에서 권한 없는 프로그램이 메모리를 읽기만 했는데 다른 프로그램의 데이터가 바뀐다.

## 동작·원리

이 절의 실험은 모두 한 PC에서 돌렸다. 노트북이고 CPU는 i7-13700HX, Linux 7.0.0-44, OpenJDK 21.0.5(Temurin), 2027-01-02. 진짜 메모리 오류를 일으키는 실험은 하지 않았다. 부호 · 검사합 · 확률은 프로그램으로 흉내 냈고, 이 PC가 무엇을 보고하는지는 권한 없이 읽을 수 있는 파일만 읽었다.

### 1. 비트는 어디에 담기나 — DRAM 셀과 리프레시

```text
              bitline(세로선)
                 │
  wordline ──────┼──▶ 접근 트랜지스터 ── 커패시터    셀 하나 = 비트 하나
  (가로선)        │                      (충전 = 한 값, 방전 = 다른 값)
                 │
  같은 wordline에 달린 셀들이 행(row) 하나다. 행을 열면 그 행의 셀이 모두 읽히고 다시 채워진다
```

- DRAM은 셀의 2차원 배열이다. 셀 하나는 커패시터 하나와 접근 트랜지스터 하나로 이루어지고, 커패시터가 충전돼 있는지 방전돼 있는지로 비트 하나를 나타낸다(Kim 외 2014, 2.2절).
  - *wordline · bitline*: 셀은 가로선(wordline)과 세로선(bitline)이 만나는 자리에 있다. wordline 하나에 달린 셀들이 행이다. 행의 wordline에 전압을 올리는 것을 그 행을 연다(activate)고 한다.
- 커패시터의 전하는 샌다. 그래서 셀이 값을 지키는 시간(retention time)에는 끝이 있고, 그 전에 전하를 원래 값으로 되돌려야 한다. 이것이 리프레시다.
  - *리프레시(refresh)*: 셀의 전하를 읽어 가득 찬 값이나 빈 값으로 다시 채우는 일. 회로로 보면 행을 여는 것과 같은 동작이다(같은 논문 2.4절).
  - DDR3 규격은 64 ms 이상의 보존 시간을 보장한다. 메모리 컨트롤러는 64 ms 안에 모든 행이 한 번씩 리프레시되게 명령을 낸다. DDR3 랭크 하나에는 64 ms 동안 8,192번, 약 7.8 µs마다 한 번이다(같은 절).
- 칩 하나는 용량도 작고 데이터 선도 적다. 그래서 여러 칩을 묶어 넓은 데이터 폭(보통 64비트)을 만든다. 이 묶음이 랭크(rank)이고, 랭크를 하나 이상 기판에 붙인 것이 모듈(DIMM)이다(같은 논문 2.1절).
- 이 구조에서 비트가 바뀔 자리가 보인다. 값은 아주 작은 전하의 양이고, 주기적으로 다시 채우지 않으면 사라지고, 이웃 셀과 선이 가까이 붙어 있다.

### 2. 왜 바뀌나 — 소프트 오류와 하드 오류

- Schroeder · Pinheiro · Weber(2009)는 메모리 오류를 "하나 이상의 비트가 마지막으로 쓴 것과 다르게 읽히는 사건"으로 정의한다. 원인으로 드는 것은 셋이다. 전기 · 자기 간섭(예: 우주선), 하드웨어의 문제(예: 비트가 영구히 망가짐), 메모리와 프로세서 사이 데이터 경로에서의 손상이다.
  - *소프트 오류(soft error)*: 비트를 무작위로 바꾸지만 물리적 손상은 남기지 않는 오류. 다시 쓰면 그 셀은 멀쩡하다.
  - *하드 오류(hard error)*: 물리적 결함 때문에 같은 자리에서 되풀이되는 오류(예: 한 값에 붙어 버린 비트).
- 같은 논문은 Google의 서버 대부분을 2006년 1월부터 2008년 6월까지 약 2.5년 동안 관찰했다. 메모리는 DDR1 · DDR2 · FBDIMM이다. 기계마다 남긴 "고친 오류(CE)"와 "못 고친 오류(UE)"의 기록을 모았다(용어는 3절).

| 관찰 | 값 | 근거(같은 논문) |
|---|---|---|
| 한 해에 CE를 한 번 이상 겪은 기계 | 약 3분의 1 | 3.1절 |
| 한 해에 CE를 한 번 이상 겪은 DIMM | 8.2% | 3.2절 |
| 한 해에 UE를 겪은 기계 · DIMM | 1.3% · 0.22% | 3.1절 · 결론 1 |
| 오류가 난 DIMM의 상위 20%가 낸 오류 | 전체의 94% 넘게 | 3.2절 |
| CE가 난 달에 UE가 날 확률 | CE가 없던 달의 27배에서 400배 넘게(플랫폼에 따라) | 4.2절 |
| 같은 달에 CE가 먼저 있었던 UE | 65–80% | 4.2절 |

- 읽는 법은 셋이다.
  - 드문 일이 아니다. 기계 셋 가운데 하나가 한 해에 한 번은 겪었다.
  - 고르게 퍼져 있지 않다. 대부분의 DIMM은 오류가 없고, 오류가 난 것 가운데 소수가 거의 전부를 낸다.
  - CE는 UE의 앞선 신호다. 다만 CE가 난 뒤에도 UE가 날 확률 자체는 낮았다(두 플랫폼의 예로 1.7–2.3%. 결론 2는 한 달에 0.1–2.3%라고 적는다). 그래서 "CE가 보이면 바로 바꾼다"는 정책은 멀쩡한 것도 많이 바꾸게 된다(같은 절).
- 논문의 결론 7은 오류의 다수가 소프트 오류는 아닐 것이라는 것이다. 하드 오류나 데이터 경로에서 생긴 오류가 큰 몫이라고 본다. 근거는 둘이다. 스크러버(5절)가 있는 기계에서도 오류 수가 사용률과 함께 올랐고, 한 DIMM 안에서 오류가 서로 강하게 상관돼 있었다. 우주선 같은 원인이라면 시간에 걸쳐 무작위로 일어나야 한다.
- 온도는 실험실에서 오류를 늘리는 수단으로 쓰이지만, 현장의 온도 범위(첫째와 아홉째 십분위 사이 약 20 °C) 안에서는 다른 요인을 고정하면 영향이 작았다(결론 5).
- 한계: 2006–2008년의 한 회사 장비다. 지금의 DDR4 · DDR5에 수치를 그대로 옮기지는 못한다. 방향(드물지 않다 · 몰려 있다 · CE가 앞선다)만 가져간다.

#### 실험 1: 비트 하나가 뜻하는 것 (`FlipEffect.java`)

같은 "비트 하나"가 값의 종류와 자리에 따라 무엇이 되는지 본다. 값을 비트로 바꿔 한 자리를 XOR 했다. 아래는 코드의 핵심만 옮긴 것이다.

```java
long amount = 1000;
print(amount ^ 1L, amount ^ (1L << 40), amount ^ (1L << 63));

long bits = Double.doubleToLongBits(0.1);
print(Double.longBitsToDouble(bits ^ 1L), Double.longBitsToDouble(bits ^ (1L << 52)),
      Double.longBitsToDouble(bits ^ (1L << 62)));

byte[] host = "example.com".getBytes(StandardCharsets.UTF_8);
host[1] ^= 0x01;
```

(실험, OpenJDK 21.0.5 Temurin, 2027-01-02 — 결정적 계산. 출력 네 줄 가운데 세 줄)

```text
long   1000  bit 0 -> 1001   bit 40 -> 1099511628776   bit 63 -> -9223372036854774808
double 0.1  bit 0 -> 0.10000000000000002   bit 52 -> 0.05   bit 62 -> 1.797693134862316E307
text   example.com  one bit in the second byte -> eyample.com
```

- 관찰 1: 같은 한 비트가 1 차이도 되고 약 1.1조 차이도 되고 부호 뒤집힘도 된다. 어느 쪽이 될지는 바뀐 자리가 정한다. 부동소수의 지수 자리(52번 비트)가 바뀌면 값이 절반이 된다. 비트의 자리 뜻은 [03편](../03-floating-point-ieee754/2-summary.md).
- 관찰 2: 세 결과 모두 그 타입의 올바른 값이다. 예외도 형식 오류도 나지 않는다. 글자 하나가 바뀐 호스트 이름도 문법에 맞는 이름이다. 프로그램이 "이상한 값"이라고 알아챌 근거가 없다.

### 3. 어디에 무엇을 더하나 — ECC 메모리

```text
  쓰기   CPU ──64비트──▶ 메모리 컨트롤러 ──72비트──▶ DIMM     검사 비트 8개를 계산해 함께 쓴다
  읽기   CPU ◀──64비트── 메모리 컨트롤러 ◀──72비트── DIMM     다시 계산해 견준다
                               │
                               ├─ 맞다 ─────────────▶ 그대로 넘긴다
                               ├─ 다르고 고칠 수 있다 ─▶ 고쳐 넘기고 CE를 기록한다
                               └─ 다르고 못 고친다 ───▶ UE를 알린다
```

- 리눅스 커널 문서 "Reliability, Availability and Serviceability"(이하 RAS 문서)는 `dmidecode` 출력 두 개로 이것을 보인다. 한 모듈은 `Total Width: 64 bits` · `Data Width: 64 bits`다. 두 폭이 같으므로 오류를 검출 · 정정하는 장치가 없다. 다른 모듈은 `Total Width: 72 bits` · `Data Width: 64 bits`다. 남는 8비트가 검출 · 정정에 쓰인다. 이런 메모리를 ECC 메모리라 부른다.
  - *ECC(Error-Correcting Code) 메모리*: 데이터 비트 옆에 검사 비트를 함께 저장해, 읽을 때 오류를 검출하고 일부는 고치는 메모리.
- 하는 일은 메모리 컨트롤러가 맡는다(같은 문서 "ECC memory" 절). 쓸 때 데이터 폭의 단어에서 검사 비트를 실시간으로 계산해 전체 폭의 부호어를 모듈에 쓴다. 읽을 때 같은 부호로 되돌려 데이터와 신드롬을 얻고, 신드롬으로 오류가 있었는지와 고칠 수 있었는지를 본다.
  - *CE(Correctable Error · Corrected Error)*: 검출했고 고친 오류. 데이터는 손상되지 않았다.
  - *UE(Uncorrected Error · Uncorrectable Error)*: 오류의 수가 부호가 고칠 수 있는 한도를 넘어 고치지 못한 오류.
  - 같은 절은 데이터 폭의 단어가 "오류가 났을 때에도" CPU로 보내진다고 적는다. 못 고친 값이 그대로 쓰이지 않게 막는 것은 UE를 알리는 쪽의 일이다(4절).
- 값은 용량이다. 이 폭(72 대 64)에서는 64비트마다 8비트를 더하므로 12.5%다. Kim 외(2014)는 ECC 모듈이 칩을 더 달아 12.5%의 용량을 더 쓰고, 값이 비싸 소비자용 기계에는 거의 쓰이지 않는다고 적는다(8.1절).
- 어떤 부호인가. Schroeder 외(2009)는 범용 서버의 부호가 대개 SECDED 계열이라고 적는다(2.1절). 한 단어 안의 1비트 오류는 고치고 2비트 오류는 검출만 한다. 부호의 뜻과 최소 거리는 [math/14](../../math/14-information-theory-basics/2-summary.md) 4절이 정의한다. 여기서는 다시 정의하지 않는다.
  - 모듈의 폭으로 가르는 것은 컨트롤러가 확인하는 ECC다. DDR5 규격에는 DRAM이 칩 안에서 스스로 읽어 1비트 오류를 고치고 다시 쓰는 기능(ECS, Error Check Scrub)도 있다(커널 문서 "Scrub Control"). 이 편은 컨트롤러 쪽만 다룬다.
  - 더 센 부호도 있다. 같은 절은 chipkill이라 부르는 계열이 이웃한 4비트까지 고쳐, 4비트 폭 DRAM 칩 하나가 통째로 망가져도 버틴다고 적는다.
- 오류의 기록은 메모리 컨트롤러의 레지스터에 남는다. BIOS나 리눅스의 EDAC 드라이버가 읽고, x86-64에서는 MCA(Machine Check Architecture)로도 받을 수 있다(RAS 문서).

#### 실험 2: 72비트 부호에 비트를 1–4개 뒤집기 (`Secded72.java`)

math/14의 실험은 데이터 4비트짜리 부호(8,4)로 1 · 2비트 오류를 전수 조사했다. 여기서는 메모리의 폭인 데이터 64비트 + 검사 8비트로 같은 짜임의 부호(확장 해밍)를 만들고, 뒤집는 비트를 넷까지 늘렸다. 해독기는 컨트롤러가 하듯 세 가지로 답한다. 아래는 해독기만 옮긴 것이다.

```java
static Report decode(boolean[] w) {          // w[0] = 전체 패리티, w[1..71] = 해밍 부호
    int s = 0;
    boolean par = false;
    for (int p = 0; p < N; p++) if (w[p]) { s ^= p; par ^= true; }
    if (s == 0 && !par) return Report.NONE;  // 오류 없음
    if (par) {                               // 홀수 개가 바뀌었다 → 하나로 본다
        if (s >= N) return Report.UE;        // 신드롬이 단어 밖을 가리킨다
        w[s] ^= true;                        // 신드롬이 가리키는 자리를 뒤집는다
        return Report.CE;
    }
    return Report.UE;                        // 짝수 개가 바뀌었고 신드롬이 0이 아니다
}
```

(실험, OpenJDK 21.0.5 Temurin, 2027-01-02 — 결정적 계산, 72비트에서 고를 수 있는 자리 조합 전부)

```text
code: 64 data bits + 8 check bits = 72, overhead 12.5%
1-bit  patterns        72 | reported CE, data right        72 | reported UE         0 | reported CE, data WRONG         0 | no report, data WRONG      0
2-bit  patterns     2,556 | reported CE, data right         0 | reported UE     2,556 | reported CE, data WRONG         0 | no report, data WRONG      0
3-bit  patterns    59,640 | reported CE, data right         0 | reported UE    14,336 | reported CE, data WRONG    45,304 | no report, data WRONG      0
4-bit  patterns 1,028,790 | reported CE, data right         0 | reported UE 1,017,464 | reported CE, data WRONG         0 | no report, data WRONG 11,326
```

| 바뀐 비트 | 고침(CE) · 값 맞음 | 못 고침(UE) | CE라 하고 값 틀림 | 보고 없이 값 틀림 |
|---|---|---|---|---|
| 1 | 72 (100%) | 0 | 0 | 0 |
| 2 | 0 | 2,556 (100%) | 0 | 0 |
| 3 | 0 | 14,336 (24.0%) | 45,304 (76.0%) | 0 |
| 4 | 0 | 1,017,464 (98.9%) | 0 | 11,326 (1.1%) |

- 관찰 1: 1비트는 전부 고치고 2비트는 전부 "못 고친다"고 알린다. 이름 그대로다(Single Error Correction, Double Error Detection).
- 관찰 2: 3비트 오류의 76%는 "고쳤다(CE)"는 보고와 함께 **틀린 값**이 나간다. 해독기는 홀수 개의 오류를 하나로 보고 신드롬이 가리키는 엉뚱한 자리를 뒤집는다. 바뀐 자리가 넷이 돼 다른 올바른 부호어가 된다. 로그에는 "정정함" 한 줄만 남는다.
- 관찰 3: 4비트 오류의 약 1.1%는 아무 보고도 없이 지나간다. 바뀐 네 자리가 마침 단어를 다른 올바른 부호어로 바꿀 때다. 최소 거리가 4인 부호가 보장하는 것은 3비트까지의 검출이고 그것도 "정정을 하지 않을 때"의 이야기다.
- 이 부호는 실험용으로 짠 것이다. 실제 컨트롤러의 부호 행렬은 제품마다 다르고 RAS 문서도 "해밍 부호나 다른 오류 정정 부호"라고만 적는다. 비율은 부호마다 다르다. 옮겨 갈 것은 모양이다. 한도 안의 오류는 약속대로 다루고, 한도를 넘는 오류는 알릴 수도, 잘못 고칠 수도, 놓칠 수도 있다.

### 4. 고친 뒤와 못 고친 뒤 — CE · UE와 운영체제

```text
  CE ──▶ 데이터는 맞다. 횟수와 자리를 기록한다 ──▶ 계속 돈다

  UE ──▶ 그 페이지가 어디에 쓰이고 있나
          ├─ 쓰이지 않는다 ────────────────────▶ 그 페이지를 다시 쓰지 않게 뺀다
          ├─ 디스크에 같은 내용이 있다(깨끗한 파일 페이지) ▶ 버린다. 다음에 디스크에서 다시 읽는다
          ├─ 프로세스의 하나뿐인 사본이다 ──────▶ 그 프로세스에 SIGBUS
          └─ 커널 자신의 데이터다 ─────────────▶ 멈추거나 다시 시작한다
```

- RAS 문서는 오류를 네 가지로 나눈다. CE와 UE, 그리고 UE가 어디에 났느냐에 따라 치명적(fatal) · 비치명적(non-fatal)이다. UE가 커널의 일부 같은 핵심 자리에 나면 데이터 손상을 막는 믿을 만한 길은 기계를 멈추거나 다시 시작하는 것뿐이다. 쓰이지 않는 자리에 나면 계속 돌 수 있고, 사용자 프로세스에 나면 그 프로세스만 죽이고 다시 띄우게 할 수 있다.
- x86-64에서 이 알림이 오는 길이 machine check다. 커널 문서 "Configurable sysfs parameters for the x86-64 machine check code"는 CPU가 검출한 내부 하드웨어 오류를 machine check가 보고하며, 고치지 못한 오류는 대개 machine check를(흔히 패닉과 함께), 고친 오류는 로그 항목을 만든다고 적는다.
- 리눅스가 UE 난 페이지를 다루는 장치가 hwpoison이다(커널 문서 "hwpoison" · 소스 `mm/memory-failure.c`).
  - *hwpoison*: 하드웨어가 손상됐다고 알린 페이지에 커널이 "독이 든" 표시를 하고, 그 페이지와 엮인 프로세스를 처리하고, 다시 쓰지 않게 하는 장치.
  - 다시 만들 수 있는 페이지는 조용히 처리한다. sysctl 문서는 그 예로 "디스크에 유효한 사본이 아직 있는 페이지"를 들고, 그때는 커널이 어떤 프로그램에도 영향을 주지 않고 처리한다고 적는다. 커널 로그에는 `corrupted page was clean: dropped without side effects`가 남는다.
  - 다른 최신 사본이 없으면 손상이 퍼지지 않게 프로세스를 죽인다(같은 문서). 신호는 잡을 수 있는 `SIGBUS`다. 로그에는 `Sending SIGBUS to <이름>:<pid> due to hardware memory corruption`이 남는다.
  - 언제 죽일지는 둘 가운데 하나다. 기본값(late kill)은 프로세스가 손상된 페이지에 **접근할 때** 죽인다. `vm.memory_failure_early_kill`을 1로 두면 손상을 검출한 즉시 그 페이지를 매핑한 프로세스에 신호를 보낸다. 오류를 스스로 다룰 줄 아는 프로그램(예: 해당 객체만 버리는 프로그램)을 위한 것이고 프로세스마다 `prctl(PR_MCE_KILL)`로도 고른다.
  - 신호의 `si_code`가 둘을 가른다. `BUS_MCEERR_AR`은 손상된 메모리를 실제로 쓰려다 걸린 것(조치가 필요하다), `BUS_MCEERR_AO`는 검출됐지만 아직 쓰지 않은 것(조치는 선택)이다(sigaction(2)).
  - `vm.memory_failure_recovery`를 0으로 두면 회복을 시도하지 않고 메모리 오류마다 패닉한다.
  - 한계도 문서에 적혀 있다. 커널 내부 객체 대부분은 회복하지 못한다.
- 커널이 손상됐다고 본 메모리의 양은 `/proc/meminfo`의 `HardwareCorrupted`에 나온다(커널 문서 "The /proc Filesystem").
- UE까지 가기 전에 손쓰는 길도 있다. `/sys/devices/system/memory/soft_offline_page`에 물리 주소를 쓰면 커널이 그 페이지의 내용을 다른 곳으로 옮기거나 버리고 그 페이지를 다시 쓰지 않는다. 아무것도 죽이지 않는다(커널 ABI 문서 `sysfs-memory-page-offline`). 아직 손상되지 않았지만 정정된 오류가 여러 번 난 페이지를 미리 빼는 데 쓴다(`mm/memory-failure.c`의 주석).

#### 실험 3: 이 PC가 보고하는 것 (`readpc.sh`)

권한 없이 읽을 수 있는 것만 읽었다.

(실험, i7-13700HX 노트북 · Linux 7.0.0-44, 2027-01-02 — 출력 아홉 줄 가운데 여섯 줄)

```text
edac/mc entries:      0 (mc0, mc1, ... = registered memory controllers)
edac modules loaded:  0
MemTotal:       38682528 kB
HardwareCorrupted:     0 kB
vm.memory_failure_recovery = 1
vm.memory_failure_early_kill = 0
```

- 관찰 1: `/sys/devices/system/edac/mc/` 아래에 `mc0` 같은 항목이 없다. 이 커널에 오류 수를 세어 주는 메모리 컨트롤러 드라이버가 붙지 않았다는 뜻이다. ECC 메모리가 아닌 기계에서 보이는 모습이지만, ECC가 있어도 드라이버가 올라오지 않으면 같은 모습이다. 그리고 모듈의 폭을 알려 주는 `dmidecode`는 root가 필요해 돌리지 않았다. 이 PC의 메모리가 ECC가 아니라는 것은 이 출력만으로는 확정하지 못한다.
- 관찰 2: `HardwareCorrupted`가 0이다. 읽는 법에 주의가 필요하다. 이 값은 "커널이 손상됐다고 **알게 된**" 양이다. 검출하는 하드웨어가 없으면 비트가 바뀌어도 0으로 남는다. 0은 "오류가 없었다"가 아니라 "보고된 것이 없다"다.
- 관찰 3: 회복은 켜져 있고(`memory_failure_recovery = 1`) 죽이는 때는 기본값인 late kill이다(`memory_failure_early_kill = 0`).

### 5. 쌓이기 전에 지운다 — 스크러빙

1비트 오류는 읽을 때 고쳐진다. 그런데 오래 읽히지 않는 단어는 고쳐질 기회가 없다. 그 단어에 둘째 오류가 떨어지면 2비트 오류, 곧 UE가 된다.

- Schroeder 외(2009, 2.1절): 메모리 배열의 1비트 소프트 오류는 시간이 지나며 쌓여 다중 비트 오류가 될 수 있다. 이것을 막으려고 하드웨어 스크러버를 둔다. 메모리가 한가할 때 전체를 훑어, 1비트 오류가 있는 단어를 고친 값으로 다시 쓴다. 소프트 오류였다면 그것으로 사라진다.
  - *스크러빙(scrubbing)*: ECC 엔진이 메모리의 자리마다 읽고, 필요하면 고치고, 고친 값을 같은 자리에 다시 쓰는 일(커널 문서 "Scrub Control").
  - 논문의 여섯 플랫폼 가운데 셋에 스크러버가 있었고 속도는 대개 45분에 1 GB였다. 나머지 셋은 접근할 때만 오류를 검출했다.
- 커널 문서 "Scrub Control"은 종류를 둘로 나눈다. DRAM이 한가할 때 도는 배경(patrol) 스크러빙과, 주소 범위를 정해 시키는 요청(on-demand) 스크러빙이다. 이득으로는 CE가 UE로 자라는 것을 줄이는 것과, 아직 할당되지 않은 페이지에서 UE를 찾아 프로그램에 할당되지 않게 빼는 것을 든다.
- EDAC의 sysfs에는 `sdram_scrub_rate`가 있다. 초당 바이트로 최소 속도를 쓰면 컨트롤러가 그 이상의 속도로 맞추고, 읽으면 실제 속도가 나온다. 지원하지 않으면 -1이다(커널 ABI 문서 `sysfs-devices-edac`).
- 디스크의 스크러빙과 같은 생각이다. 읽지 않는 데이터의 손상은 읽을 때까지 숨어 있다([os/33](../../os/33-data-integrity-checksums/2-summary.md)의 스크러빙 절).

#### 실험 4: 스크러빙 주기와 쌓이는 2비트 오류 (`Scrub.java`)

8바이트 단어 2^27개(1 GiB)에 소프트 오류를 무작위로 떨어뜨렸다. 단어들은 스크러버만 읽는다고 두었다(오래 읽히지 않는 데이터). 한 단어에 오류가 둘 모이면 UE로 셌다. 스크러버가 돌면 1비트 오류는 지워진다. 바꾼 것은 스크러빙 주기뿐이다.

(실험, OpenJDK 21.0.5 Temurin, 2027-01-02 — 씨앗 다섯 개의 평균과 범위. 오류의 빈도(틱마다 200개 · 1,000틱)는 (예시)이고 잰 값이 아니다. 현실의 빈도보다 훨씬 높게 잡았다)

```text
words 134,217,728  ticks 1000  flips per tick 200  (total flips 200,000)
scrub every never ticks   corrected(1 flip) avg 199,703.2   words with 2+ flips (UE) avg  148.4  range 129-166
scrub every  500 ticks   corrected(1 flip) avg 199,852.4   words with 2+ flips (UE) avg   73.8  range 54-83
scrub every  100 ticks   corrected(1 flip) avg 199,971.2   words with 2+ flips (UE) avg   14.4  range 11-20
scrub every   10 ticks   corrected(1 flip) avg 199,995.6   words with 2+ flips (UE) avg    2.2  range 1-4
scrub every    1 ticks   corrected(1 flip) avg 200,000.0   words with 2+ flips (UE) avg    0.0  range 0-0
```

- 관찰 1: 오류의 수는 다섯 줄 모두 같다(200,000개). 달라진 것은 같은 단어에 둘이 모이는 횟수다. 한 번도 지우지 않으면 평균 148개, 100틱마다 지우면 14개, 10틱마다 지우면 2개다.
- 관찰 2: 주기를 다섯 배로 줄이면 UE도 약 다섯 배로 준다(500틱 74개 → 100틱 14개). 오류 n개가 단어 m개에 떨어질 때 같은 단어에 둘이 모이는 쌍의 기댓값은 약 n² ÷ 2m이다. 지우지 않을 때 200,000² ÷ (2 × 134,217,728) ≈ 149로 실험과 맞는다. 주기를 나누면 창마다의 n이 줄고, 제곱으로 줄어든 것을 창의 수만큼 더하므로 전체는 주기에 비례한다. 세는 법은 [math/05](../../math/05-counting-and-birthday-bound/2-summary.md).
- 이 모델은 소프트 오류만 본다. 하드 오류는 다시 써도 남는다. 스크러버는 그것을 지우지 못하고 찾아낼 뿐이다.

### 6. 접근하지 않은 칸이 바뀐다 — rowhammer

2절의 원인은 모두 프로그램 밖에서 왔다. 이 절의 오류는 프로그램이 만든다.

```text
  행 N-1   공격 행(aggressor)   ← 이 행을 수십만 번 열고 닫는다
  행 N     피해 행(victim)      ← 접근하지 않았는데 전하가 빨리 샌다 → 다음 리프레시 전에 비트가 바뀐다
  행 N+1   공격 행(aggressor)
```

- Kim 외(2014)가 보인 것: 한 DRAM 행을 되풀이해 열면 **가까운 다른 행**의 데이터가 손상된다. 원인은 wordline의 전압이 되풀이해 오르내리는 것이다. 이웃 행의 일부 셀이 평소보다 빨리 전하를 잃고, 리프레시가 오기 전에 값이 바뀐다(초록 · 3절). 논문은 이것을 교란 오류(disturbance error)라 부른다. 업계의 이름이 row hammer다.
  - 조사한 모듈 129개 가운데 110개에서 오류가 났다. 2012 · 2013년에 만든 모듈은 전부였다. 셀이 작아지고 가까워진 최근 공정의 현상이라는 뜻이다(1절).
  - 적게는 약 139,000번의 접근으로 오류가 났다. 많게는 셀 1,700개 가운데 하나가 취약했다(초록).
- 특별한 권한이 필요 없다. 논문의 코드는 두 주소를 번갈아 읽고 캐시에서 내보내는 것이 전부다(4절). 캐시에서 내보내야 읽기가 매번 DRAM까지 간다([12편](../12-cache-organization/2-summary.md)). 두 주소는 같은 뱅크의 다른 행이어야 한다. 그래야 컨트롤러가 두 행을 번갈아 열고 닫는다. 주소 하나만 읽으면 행을 한 번 열어 둔 채 읽으므로 오류가 나지 않았다(같은 절의 대조 실험).

```text
code1a:
  mov (X), %eax
  mov (Y), %ebx
  clflush (X)
  clflush (Y)
  mfence
  jmp code1a
```

- 메모리 보호가 지키는 것은 "내 주소 공간 밖은 읽고 쓰지 못한다"이다. 이 오류는 그 규칙을 어기지 않고 규칙 아래의 물리 층에서 남의 비트를 바꾼다. Seaborn · Dullien(2015, Google Project Zero)은 이것으로 권한 없는 프로세스가 페이지 테이블 항목의 비트를 뒤집어 자기 페이지 테이블에 쓸 권한을 얻고, 물리 메모리 전체를 읽고 쓰는 데까지 갔다. 시험한 노트북은 모두 ECC가 없는 것이었고 일부에서 비트가 바뀌었다. 피해 행의 양쪽 이웃을 함께 두드리면(double-sided) 더 잘 바뀐다는 것도 이 글이 보였다.
  - 리눅스가 권한 없는 프로세스에게 물리 페이지 번호를 가리는 까닭이 이것이다([os/10](../../os/10-paging-and-tlb/2-summary.md)).
- ECC는 이 오류의 완전한 방어가 아니다. Kim 외(2014)의 표 5에서 한 모듈은 64비트 단어 가운데 오류가 둘인 것이 181,856개, 셋인 것이 2,248개, 넷인 것이 18개였다. 논문은 둘이면 SECDED가 고치지 못하고, 셋 이상이면 검출조차 못 해 조용한 데이터 손상이 될 수 있다고 적고 "SECDED는 교란 오류에 대해 안전장치가 못 된다"고 결론짓는다(6.3절). 실험 2의 셋째 · 넷째 줄이 그 모양이다.
- 막는 길과 그 값.
  - 리프레시를 자주 한다. 피해 셀이 바뀌기 전에 다시 채우는 것이다. 값이 크다. 같은 논문은 모듈이 이미 시간의 1.4–4.5%를 리프레시에 쓰고, 주기를 8.2 ms로 줄이면 11.0–35.0%가 된다고 적는다(8.1절). Project Zero의 글은 노트북 한 대에서 BIOS를 올린 뒤 비트가 바뀌기까지의 시간이 5분 안쪽에서 약 40분으로 늘었다고 적고, 리프레시 빈도를 올린 것으로 짐작한다. 어렵게 만들 뿐 막지는 못했다.
  - 위험한 행의 이웃만 골라 리프레시한다. 논문이 제안한 PARA는 행을 닫을 때마다 낮은 확률로 이웃 행을 리프레시한다. 상태를 두지 않는다(8.2절). 제조사들이 DDR4 세대에 넣겠다고 밝힌 TRR(Target Row Refresh)도 위험한 행의 이웃을 리프레시한다는 생각이다(Frigo 외 2020, 1절 · Project Zero의 글).
  - TRR도 끝이 아니었다. Frigo 외(2020, TRRespass)는 TRR이 달린 DDR4 모듈 42개 가운데 13개에서, 공격 행을 여럿(많게는 19개) 쓰는 방식으로 비트를 바꿨다. 보호 장치를 끄면 약 45,000번의 행 열기로도 바뀌어, DDR3 때의 약 139,000번보다 오히려 약해졌다고 적는다(초록 · 1절).
- 이 PC에서는 돌리지 않았다. 하드웨어를 일부러 오동작시키는 시험이고 결과가 이 PC의 다른 데이터를 망가뜨릴 수 있다.

### 7. 조용한 손상이 되는 길

앞의 절들을 이으면 틀린 값이 아무 표시 없이 저장소까지 가는 길이 넷 보인다.

```text
  값을 만든다 ──▶ 버퍼에 둔다 ──▶ 검사합을 계산한다 ──▶ 페이지 캐시 ──▶ 디스크 ──▶ 복제 · 백업
                    ▲                                    ▲
                 (가) 여기서 바뀌면                    (나) 여기서 바뀌면
                 검사합이 틀린 값을 지킨다              읽을 때 검사합이 잡는다
```

| 길 | 조건 | 왜 조용한가 |
|---|---|---|
| 검출 장치가 없다 | ECC 없는 메모리 | 바뀐 값이 그대로 CPU로 간다. 알리는 주체가 없다 |
| 한도를 넘었다 | ECC가 있지만 한 단어에 3비트 이상 | "고쳤다"는 보고와 함께 틀린 값이 가거나(실험 2), 보고 없이 간다 |
| 보고를 보지 않았다 | CE가 로그에 쌓이는데 아무도 읽지 않는다 | CE 자체는 손상이 아니다. 그 DIMM이 UE로 가는 것을 놓친다 |
| 검사합이 늦었다 | 값이 바뀐 **뒤에** 검사합을 계산한다 | 검사합이 틀린 값에 맞는다. 저장소는 그것을 충실히 지킨다 |

- 넷째가 저장소의 검사합으로 메모리 오류를 막지 못하는 까닭이다. OpenZFS 문서 "Hardware"의 "ECC Memory" 절은 이렇게 적는다. ZFS를 포함해 어떤 파일 시스템의 기법도 비트 뒤집힘을 막지 못한다. 뒤집힘이 검사합 계산 **앞에** 나면 ZFS는 데이터가 손상됐다는 것을 알지 못한다. 계산 **뒤에**, 디스크에 쓰기 전에 나면 검출은 하지만 고치지 못할 수 있다. 그래서 ECC 메모리를 강하게 권한다.
- [os/33](../../os/33-data-integrity-checksums/2-summary.md)의 말로는 검사합이 "그 층 아래"의 손상만 잡는다는 것이다. 메모리는 검사합을 계산하는 층의 위(값을 만든 곳)와 옆(계산하는 동안)에 있다.

#### 실험 5: 검사합의 앞과 뒤 (`ChecksumOrder.java`)

같은 레코드의 같은 비트를 뒤집되 때만 바꿨다. (A)는 CRC-32를 계산한 뒤에, (B)는 계산하기 전에 뒤집는다. 저장한 뒤 다시 읽어 검사한다.

```java
byte[] a = record.getBytes(UTF_8);
long crcA = crc(a);
a[31] ^= 0x08;                 // (A) 검사합을 계산한 뒤에 바뀐다

byte[] b = record.getBytes(UTF_8);
b[31] ^= 0x08;                 // (B) 검사합을 계산하기 전에 바뀐다
long crcB = crc(b);
```

(실험, OpenJDK 21.0.5 Temurin, 2027-01-02 — 결정적 계산)

```text
A flip after checksum   stored={"account":"A-1001","amount":1080}  crc=d9cc7d27  verify on read: MISMATCH
B flip before checksum  stored={"account":"A-1001","amount":1080}  crc=d7df2c9f  verify on read: OK
```

- 관찰 1: 저장된 바이트는 두 경우가 같다. 금액 1000이 1080이 됐다. (A)는 읽을 때 검사합이 맞지 않아 잡힌다. (B)는 검사합이 맞는다. 검사합이 이미 틀린 값으로 계산됐기 때문이다.
- 관찰 2: (B)의 레코드는 그 뒤의 모든 검사를 통과한다. 디스크의 스크러빙도, 복제본 사이의 비교도, 백업의 복원 검증도 "1080"이 맞다고 답한다. 검사합은 값이 맞는지가 아니라 계산한 때와 같은지를 본다.

## 쓰이는 자료구조·알고리즘

- **해밍 부호 · SECDED** — 검사 비트로 오류의 자리를 알아낸다. 최소 거리가 능력을 정한다. [math/14-information-theory-basics](../../math/14-information-theory-basics/2-summary.md)
- **신드롬 = 자리 번호의 XOR** — 실험 2의 해독기는 1인 비트의 자리 번호를 모두 XOR 한다. 하나만 바뀌었으면 결과가 그 자리 번호다. [algorithm/29-bit-manipulation](../../algorithm/29-bit-manipulation/2-summary.md)
- **검사합(CRC)** — 계산한 때의 값과 같은지만 알려 준다. 어디서 계산하느냐가 지키는 범위를 정한다. [os/33-data-integrity-checksums](../../os/33-data-integrity-checksums/2-summary.md)
- **같은 칸에 둘이 모일 확률(생일 문제)** — 스크러빙 주기와 UE의 관계(실험 4). [math/05-counting-and-birthday-bound](../../math/05-counting-and-birthday-bound/2-summary.md)
- **확률로 하는 보호** — PARA는 행마다 횟수를 세는 표를 두지 않고 동전을 던져 이웃을 리프레시한다. 상태가 없는 대신 보장이 확률이다. 횟수를 세는 쪽은 표가 크다.
- **치우친 분포** — 오류가 난 DIMM의 상위 20%가 오류의 94% 이상을 낸다. 평균으로 말하면 대부분의 기계와 나쁜 소수 어느 쪽도 설명하지 못한다. [math/07-probability-and-bayes](../../math/07-probability-and-bayes/2-summary.md)

## 적용 — 풀어나가는 법

### 1. 이 기계가 무엇을 보고하는지 본다

쉬운 예부터. "이 서버에 ECC가 있나?"는 모듈의 폭 두 개로 답한다. 전체 폭이 데이터 폭보다 크면 있다.

같은 구조를 실무로 옮기면 이렇다. 증상은 "설명되지 않는 손상이나 재시작"이고, 원리는 오류가 CE · UE · 보고 없음 셋 가운데 하나로 나온다는 것이고, 확인은 그 셋의 흔적을 차례로 읽는 것이다.

```bash
sudo dmidecode -t memory | grep -E 'Total Width|Data Width|Locator'   # 전체 폭이 더 크면 ECC(예: 72 대 64)
ls /sys/devices/system/edac/mc/                                       # mc0 … 이 있나
grep . /sys/devices/system/edac/mc/mc*/ce_count                       # 고친 오류의 수
grep . /sys/devices/system/edac/mc/mc*/ue_count                       # 못 고친 오류의 수
grep . /sys/devices/system/edac/mc/mc*/dimm*/dimm_ce_count            # 어느 DIMM 인가
grep HardwareCorrupted /proc/meminfo                                  # 커널이 뺀 메모리
journalctl -k | grep -i -E 'edac|machine check|hardware memory corruption'
```

- `ce_count`는 그 컨트롤러에서 난 고친 오류의 합이다. 커널 ABI 문서는 이 값이 DIMM이 나빠지기 시작했다는 이른 신호이고 0이 아닌 값을 감시해 관리자에게 알려야 한다고 적는다. `seconds_since_reset`과 함께 읽으면 시간당 비율이 나온다.
- `dimm_label`은 오류 메시지에 기판의 슬롯 이름이 찍히게 한다. RAS 문서는 어느 모듈을 바꿀지 짚는 일이 메모리에서 특히 어렵다고 적는다. BIOS의 이름이 기판에 인쇄된 이름과 다를 수 있다.
- `mc0`가 없으면 오류를 세어 줄 EDAC 드라이버가 붙지 않은 것이다. ECC가 없어서인지 드라이버만 없는 것인지는 모듈의 폭으로 가른다. ECC가 없는 기계라면 `HardwareCorrupted: 0`은 오류가 없었다는 근거가 되지 못한다(실험 3).
- 이 명령들은 ECC가 있는 서버에서 쓰는 것이다. 이 PC에는 `mc0`가 없어 `ce_count` 아래는 돌리지 못했다.

### 2. CE가 보이면

- 한두 번의 CE는 설계대로 돈 것이다. 데이터는 맞다. 볼 것은 **늘어나는가**와 **한 DIMM에 몰리는가**다.
- 같은 DIMM에서 CE가 되풀이되면 바꿀 후보로 올린다. Schroeder 외(2009)에서 UE의 65–80%가 같은 달의 CE 뒤에 왔다. RAS 문서도 CE를 보이는 모듈을 미리 바꾸면 UE를 줄일 수 있다고 적되, CE가 반드시 UE의 예고인 것은 아니라고 덧붙인다. 반대쪽 숫자도 함께 본다. CE가 난 뒤에도 UE가 날 확률 자체는 낮았으므로, 첫 CE에 바꾸는 정책은 부품을 많이 쓴다. 횟수나 비율의 문턱을 두는 것이 그 사이의 절충이다.
- 바꾸기 전까지는 스크러빙을 켜 두고(5절), 되풀이되는 페이지는 `soft_offline_page`로 뺄 수 있다(4절). 둘 다 root의 일이다.
- 감시에 올린다. `ce_count`가 늘면 알림, `ue_count`가 0이 아니면 바로 확인이다. 알림의 설계는 [reliability/43](../../reliability/43-alerting-and-on-call/2-summary.md).

### 3. ECC가 없는 기계에서 데이터를 지키려면

- 먼저 무엇이 걸려 있는지 가른다. 다시 만들 수 있는 것(빌드 결과 · 캐시)은 틀려도 다시 만든다. 하나뿐인 것(DB · 사진 원본 · 백업의 원본)이 문제다.
- 검사합을 일찍 계산한다. 값을 만든 곳에서 계산해 값과 함께 넘기면, 그 뒤의 버퍼 · 페이지 캐시 · 전송에서 바뀐 것은 읽을 때 잡힌다(실험 5의 A). 저장소가 계산하게 두면 그 앞에서 바뀐 것은 놓친다(B).
- 서로 다른 기계의 사본을 견준다. 같은 기계의 메모리를 거친 사본끼리는 같은 틀린 값을 가질 수 있다.
- 하나뿐인 데이터를 오래 쥐고 있는 기계(DB 서버 · 파일 서버)에는 ECC를 쓴다. OpenZFS 문서의 권고가 이것이다. 값은 모듈과 그것을 받는 기판 · CPU의 값이다.
- 의심되면 메모리를 검사한다. 리눅스에는 부팅 때 메모리를 검사하는 기능이 있고, 돌았다면 `/proc/meminfo`에 `EarlyMemtestBad`가 나온다(커널 문서 "The /proc Filesystem"). 한 번의 통과가 멀쩡하다는 증명은 아니다. 드물게 나는 오류는 검사 한 번에 걸리지 않을 수 있다.

### 4. 증상에서 원인으로

| 증상 | 먼저 볼 것 | 가리키는 곳 |
|---|---|---|
| 로그에 "정정된 오류"가 쌓인다 | DIMM별 `dimm_ce_count`, 늘어나는 속도 | 2절 · 적용 2절 |
| 프로세스가 `SIGBUS`로 죽었다 | 커널 로그의 `hardware memory corruption` | 4절 |
| 기계가 machine check로 재시작했다 | 그 전의 CE 기록, 같은 DIMM인가 | 4절 |
| 검사합은 맞는데 값이 틀리다 | 검사합을 어디서 계산하나, 그 기계에 ECC가 있나 | 7절 |
| 서로 무관한 프로그램이 무작위로 죽는다 | 메모리 검사, 다른 기계에서도 그런가 | 장애 5 |
| 저장소의 스크러빙이 여러 디스크에서 오류를 낸다 | 디스크 하나하나보다 그 기계가 함께 쓰는 것. 메모리도 후보다 | 장애 1 |

## 장애 시나리오와 대처

### 1. ECC 없는 기계에서 저장된 데이터가 조용히 틀렸다

- **현상**: 파일 서버에 넣은 지 몇 달 된 파일이 깨져 있다. 디스크의 자가 진단은 깨끗하다. 같은 서버에서 만든 백업에도 깨진 것이 들어 있다.
- **보이는 형태**: 압축 파일의 해제 실패, 그림의 일부가 깨짐, DB의 행 하나가 말이 안 되는 값. 검사합이 있는 파일 시스템이면 스크러빙이 서로 다른 디스크의 여러 자리에서 오류를 낸다. 검사합을 그 서버에서 계산했다면 오류 없이 틀린 값만 있다.
- **원인**: 쓰는 길의 메모리에서 비트가 바뀌었다. 검사합 계산 앞에서 바뀐 것은 어떤 검사에도 걸리지 않는다(실험 5). 복제와 백업은 틀린 값을 충실히 옮긴다.
- **대처**: 그 기계의 메모리를 검사한다. 나쁜 모듈을 바꾸기 전에 그 기계가 쓴 것은 믿지 않는다. 다른 기계에서 만든 사본과 견줘 되살린다. 그 뒤로는 적용 3절의 차례다.

### 2. CE 로그를 두고 보다가 기계가 재시작했다

- **현상**: 몇 주 전부터 커널 로그에 EDAC의 정정 오류가 찍혔다. 서비스는 멀쩡해 그대로 두었다. 어느 날 기계가 machine check로 멈추고 다시 시작한다.
- **보이는 형태**: `ce_count`가 꾸준히 늘다가 `ue_count`가 오르거나 패닉. 다시 시작한 뒤에는 횟수가 0으로 돌아가 있다(드라이버가 초기화될 때 지워진다).
- **원인**: 하드 오류가 난 DIMM이다. 같은 단어에 오류가 하나 더 겹치면 한도를 넘는다. CE는 그 앞선 신호였다(2절의 표).
- **대처**: CE를 감시 항목으로 올리고 DIMM별 횟수와 비율의 문턱을 정해 바꾼다. 횟수는 재시작하면 사라지므로 주기적으로 바깥에 남긴다. 그때까지는 스크러빙과 페이지 빼기로 시간을 번다.

### 3. 프로세스가 까닭 없이 SIGBUS로 죽었다

- **현상**: DB나 JVM 프로세스가 갑자기 죽는다. 코드 변경도 부하 변화도 없다.
- **보이는 형태**: 종료 신호가 `SIGBUS`. 커널 로그에 `Sending SIGBUS to … due to hardware memory corruption`과 `recovery action for …` 줄. `/proc/meminfo`의 `HardwareCorrupted`가 0이 아니다.
- **원인**: 그 프로세스가 쓰던 페이지에 UE가 났고, 다른 사본이 없어 커널이 프로세스를 죽였다. 커널은 할 일을 한 것이다. 틀린 값으로 계속 도는 것보다 낫다.
- **대처**: 프로세스는 다시 띄운다(그 페이지는 다시 쓰이지 않는다). 애플리케이션 버그로 오해해 코드를 뒤지지 않는다. `SIGBUS`는 없는 파일 영역을 mmap으로 읽을 때도 나므로([os/14](../../os/14-mmap-and-page-cache/2-summary.md)) 커널 로그로 가른다. DIMM을 바꿀 후보로 올린다.

### 4. 읽기만 하는 프로그램이 남의 메모리를 바꿨다

- **현상**: 여러 사용자가 함께 쓰는 호스트에서 권한 없는 코드가 실행된 뒤, 무관한 프로세스의 데이터나 커널의 자료구조가 바뀐다.
- **보이는 형태**: 메모리 보호 위반의 기록이 없다. 접근 제어 로그도 깨끗하다. ECC가 있으면 특정 프로세스가 돌 때 CE가 몰려서 날 수 있다(해석).
- **원인**: rowhammer. 한 행을 되풀이해 열어 이웃 행의 셀을 바꾼다. 주소 공간의 경계를 넘지 않으므로 운영체제의 검사에 걸리지 않는다.
- **대처**: 하드웨어의 보호(TRR · 리프레시를 늘리는 펌웨어)를 최신으로 두되 그것으로 끝났다고 보지 않는다(TRRespass). ECC는 비트가 하나일 때는 고치지만 한 단어에 여럿이면 통과시킨다. 믿지 않는 코드를 같은 물리 기계에서 돌릴지는 격리의 문제다. [security/32](../../security/32-container-and-sandbox-isolation/2-summary.md)

### 5. 서로 무관한 프로그램이 무작위로 죽는다

- **현상**: 한 기계에서만 컴파일러가 내부 오류로 죽고, 압축 해제가 실패하고, 다른 날은 브라우저가 죽는다. 같은 일을 다시 하면 되기도 한다.
- **보이는 형태**: 죽는 자리가 매번 다른 세그멘테이션 폴트, 검사합 불일치, 같은 입력의 해시가 회마다 다름.
- **원인**: 검출 장치 없는 메모리의 오류다. OpenZFS 문서는 비트 뒤집힘의 결과를 넷으로 나눈다. 쓰지 않는 메모리면 아무 일도 없고, 프로그램의 코드가 바뀌면 실행 실패가 나고(커널이면 기계가 죽기 쉽다), 디스크에 쓰는 중인 데이터면 데이터가, 파일 시스템의 구조면 메타데이터가 손상된다.
- **대처**: 소프트웨어를 의심하기 전에 "다른 기계에서도 같은가"를 본다. 그 기계에서만이면 메모리를 검사하고 모듈을 하나씩 빼 가며 가른다. 그 기계가 그동안 쓴 데이터는 의심한다(장애 1).

## 핵심 문장

- DRAM의 비트는 새는 전하다. 우주선 같은 바깥 원인(소프트 오류), 망가진 셀(하드 오류), 이웃 행을 되풀이해 여는 접근(rowhammer)으로 바뀐다. 현장 조사에서 드문 일이 아니었고 소수의 DIMM에 몰려 있었다.
- ECC 메모리는 64비트마다 검사 비트 8개를 더해 1비트 오류는 고치고(CE) 2비트 오류는 알린다(UE). 셋 이상은 잘못 고치거나 놓칠 수 있다.
- CE는 손상이 아니라 신호다. 세고, 몰리는 DIMM을 바꾼다. UE가 나면 커널은 페이지를 빼고 프로세스에 `SIGBUS`를 보내거나 기계를 멈춘다. 틀린 값으로 계속 도는 것을 막는 것이다.
- 스크러빙은 1비트 오류가 같은 단어에 둘 쌓이기 전에 지운다. 주기를 줄이면 그만큼 준다.
- 검사 장치가 없거나, 한도를 넘거나, 검사합이 값이 바뀐 뒤에 계산되면 손상은 조용하다. 검사합은 계산한 때와 같은지만 본다. 그래서 일찍 계산하고, 하나뿐인 데이터를 쥔 기계에는 ECC를 쓴다.

## 관련 주제·근거

- 선행
  - architecture [11-memory-hierarchy-and-locality](../11-memory-hierarchy-and-locality/2-summary.md) — DRAM이 계층의 어디에 있나 · [12-cache-organization](../12-cache-organization/2-summary.md) — 캐시에서 내보내야 읽기가 DRAM까지 간다
  - math [14-information-theory-basics](../../math/14-information-theory-basics/2-summary.md) — 해밍 거리 · 해밍 부호 · SECDED의 정의와 (8,4) 전수 실험
- 연결
  - architecture [03-floating-point-ieee754](../03-floating-point-ieee754/2-summary.md) — 비트의 자리가 뜻하는 것
  - os [10-paging-and-tlb](../../os/10-paging-and-tlb/2-summary.md) — 물리 페이지 번호를 가리는 까닭 · [14-mmap-and-page-cache](../../os/14-mmap-and-page-cache/2-summary.md) — 페이지 캐시, `SIGBUS`의 다른 원인 · [06-signals](../../os/06-signals/2-summary.md)
  - math [05-counting-and-birthday-bound](../../math/05-counting-and-birthday-bound/2-summary.md) · [07-probability-and-bayes](../../math/07-probability-and-bayes/2-summary.md)
- 후속
  - os [33-data-integrity-checksums](../../os/33-data-integrity-checksums/2-summary.md) — 디스크 쪽의 조용한 손상, 검사합을 두는 자리, 스크러빙
  - distributed [02-system-and-failure-models](../../distributed/02-system-and-failure-models/2-summary.md) — crash 모델 밖의 손상
  - security [32-container-and-sandbox-isolation](../../security/32-container-and-sandbox-isolation/2-summary.md) — 같은 기계에서 믿지 않는 코드를 돌릴 때 · reliability [43-alerting-and-on-call](../../reliability/43-alerting-and-on-call/2-summary.md)
- 문서·소스(2027-01-02에 열어 확인. 커널 문서와 소스는 `master`)
  - Kim 외, "Flipping Bits in Memory Without Accessing Them: An Experimental Study of DRAM Disturbance Errors", ISCA 2014 — 2절(DRAM의 구조 · 리프레시 · 64 ms), 3–4절(원인 · 코드 1a와 대조 실험), 표 5와 6.3절(다중 비트 오류와 SECDED), 8절(막는 길 · 리프레시의 비용 · PARA) <https://people.inf.ethz.ch/omutlu/pub/dram-row-hammer_isca14.pdf>
  - Schroeder · Pinheiro · Weber, "DRAM Errors in the Wild: A Large-Scale Field Study", SIGMETRICS 2009 — 1절(오류의 정의 · 소프트와 하드), 2.1절(SECDED · chipkill · 스크러버), 3.1–3.2절과 표 1(빈도), 4.2절(CE와 UE의 상관), 7절(결론 1 · 5 · 7) <https://www.cs.toronto.edu/~bianca/papers/sigmetrics09.pdf>
  - Seaborn · Dullien, "Exploiting the DRAM rowhammer bug to gain kernel privileges", Google Project Zero, 2015 — PTE 뒤집기, double-sided, 노트북 시험, BIOS 갱신 전후 <https://googleprojectzero.blogspot.com/2015/03/exploiting-dram-rowhammer-bug-to-gain.html>
  - Frigo 외, "TRRespass: Exploiting the Many Sides of Target Row Refresh", IEEE S&P 2020 — 초록과 1절(42개 가운데 13개 · 공격 행 19개 · 45K) <https://download.vusec.net/papers/trrespass_sp20.pdf>
  - Linux 커널 문서 "Reliability, Availability and Serviceability (RAS)" — 오류의 네 갈래, `dmidecode`의 두 예, "ECC memory" 절, EDAC의 목적 <https://github.com/torvalds/linux/blob/master/Documentation/admin-guide/RAS/main.rst>
  - Linux 커널 ABI 문서 `sysfs-devices-edac` — `ce_count` · `ue_count` · `seconds_since_reset` · `sdram_scrub_rate` · `dimm_ce_count` · `dimm_label` <https://github.com/torvalds/linux/blob/master/Documentation/ABI/testing/sysfs-devices-edac>
  - Linux 커널 문서 "hwpoison" — 독이 든 페이지, early kill과 late kill, `PR_MCE_KILL`, 한계 <https://github.com/torvalds/linux/blob/master/Documentation/mm/hwpoison.rst> · 소스 `mm/memory-failure.c`(로그의 글) <https://github.com/torvalds/linux/blob/master/mm/memory-failure.c>
  - Linux 커널 문서 "Documentation for /proc/sys/vm/" — `memory_failure_early_kill` · `memory_failure_recovery` <https://github.com/torvalds/linux/blob/master/Documentation/admin-guide/sysctl/vm.rst>
  - Linux 커널 문서 "Configurable sysfs parameters for the x86-64 machine check code" — machine check가 보고하는 것 <https://github.com/torvalds/linux/blob/master/Documentation/arch/x86/x86_64/machinecheck.rst>
  - Linux 커널 문서 "Scrub Control" — 스크러빙의 뜻 · 두 종류 · 이득 · DDR5의 ECS <https://github.com/torvalds/linux/blob/master/Documentation/edac/scrub.rst>
  - Linux 커널 ABI 문서 `sysfs-memory-page-offline` — `soft_offline_page` · `hard_offline_page` <https://github.com/torvalds/linux/blob/master/Documentation/ABI/testing/sysfs-memory-page-offline> · 커널 문서 "The /proc Filesystem"(`HardwareCorrupted` · `EarlyMemtestBad`) <https://github.com/torvalds/linux/blob/master/Documentation/filesystems/proc.rst>
  - sigaction(2) — `BUS_MCEERR_AR` · `BUS_MCEERR_AO` · madvise(2) — `MADV_HWPOISON`(이 PC의 매뉴얼 페이지)
  - OpenZFS 문서 "Hardware"의 "ECC Memory" 절 — 비트 뒤집힘의 네 결과, 검사합 계산의 앞과 뒤 <https://github.com/openzfs/openzfs-docs/blob/master/docs/Performance%20and%20Tuning/Hardware.rst>
- 실험 목록(i7-13700HX 노트북 · Linux 7.0.0-44 · OpenJDK 21.0.5 Temurin, 2027-01-02)
  - 1. `FlipEffect.java` — `long` · `double` · UTF-8 문자열의 한 비트를 뒤집은 값, 결정적 계산
  - 2. `Secded72.java` — 확장 해밍 (72,64) 부호에 1 · 2 · 3 · 4비트 오류의 모든 자리 조합(72 · 2,556 · 59,640 · 1,028,790가지), 결정적 계산
  - 3. `readpc.sh` — `/sys/devices/system/edac/mc/` · `/proc/meminfo` · `vm.memory_failure_*` · 페이지 빼기 파일의 권한
  - 4. `Scrub.java` — 단어 2^27개에 오류 200,000개, 스크러빙 주기 다섯 가지, 씨앗 다섯 개. 빈도는 예시
  - 5. `ChecksumOrder.java` — 같은 비트를 CRC-32 계산의 앞과 뒤에서 뒤집기, 결정적 계산
  - 돌리지 않은 것: rowhammer 시험(하드웨어를 일부러 오동작시킨다), `MADV_HWPOISON`으로 `SIGBUS` 받아 보기 · `dmidecode` · 페이지 빼기(모두 root), EDAC의 횟수 읽기(이 PC에 `mc0`가 없다), 진짜 메모리 오류의 관찰. JEDEC 규격(DDR3 · DDR4)은 열지 않았다. 64 ms와 TRR은 위 논문과 글이 적은 대로 옮겼다
