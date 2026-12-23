# ai-engineering/27-quantization-and-model-formats — 양자화와 모델 파일 형식 — 정리 (힌트)

## 해결하는 문제

[08편](../08-kv-cache-and-inference-memory/2-summary.md)은 GPU 메모리를 "가중치(고정) + KV 캐시(요청마다 자란다)"로 나누고, 가중치를 `파라미터 수 × 2바이트(fp16)`로 놓았다.
이 편은 그 "2바이트"를 바꾸는 일을 다룬다. 가중치 하나에 쓰는 비트를 줄이면 무엇을 얻고 무엇을 잃는지, 줄인 가중치가 어떤 파일에 담겨 오는지, 내 GPU에는 어느 등급이 맞는지를 본다.
[24편](../24-fine-tuning-vs-rag-decision/2-summary.md)이 QLoRA를 설명하며 한 줄로 넘긴 양자화의 정의도 여기서 푼다.
여러 요청을 한 GPU에 태우는 스케줄링은 [09편](../09-inference-serving-and-batching/2-summary.md)으로 넘어간다.

8B(80억 파라미터) 모델을 VRAM 8 GiB짜리 GPU에 올리려 한다.

```text
  VRAM 8 GiB(예시)
  ├──────────────────────────────────────────┤
  F16     ████████████████████████████████████████████████████████████████████████████  14.96 GiB  ✗ 들어가지 않는다
  Q8_0    ████████████████████████████████████████                                       7.95 GiB  ✗ KV 캐시 몫이 없다
  Q4_K_M  ███████████████████████                                                        4.58 GiB  ✓ 남는 곳에 KV 캐시
  (Llama-3.1-8B, llama.cpp quantize README의 표)
```

- 원래 가중치(16비트)는 14.96 GiB라 들어가지 않는다. 가중치당 약 4.9비트로 줄인 파일은 4.58 GiB다.
- 줄인 만큼 모델의 답이 원래와 달라진다. 얼마나 달라지는지는 숫자로 잴 수 있다.

쉬운 예: 키를 0.1 mm까지 적은 명부.
- 1 cm 단위로 반올림해 다시 적으면 장부가 얇아진다. 사람마다 최대 0.5 cm의 오차가 생긴다.
- 반마다 "이 반의 기준 키"를 한 줄 적고 차이만 적으면, 같은 칸 수로 더 촘촘하게 적을 수 있다.

똑같은 구조다.\
명부의 키 = 가중치, 반올림 단위 = 스케일, 반 = 블록, 기준 키를 적은 줄 = 블록마다 따로 두는 스케일(그만큼 비트가 더 든다).

실무 예:
- llama.cpp 문서: Llama 3.1 8B는 원본 32.1 GB, `Q4_K_M`으로 줄이면 4.9 GB다. 70B는 280.9 GB → 43.1 GB다(quantize README "Memory/Disk Requirements").
- k-quants를 넣은 PR: 30B 모델의 2비트 양자화는 16 GB GPU에 다 올라가고 다른 등급은 올라가지 않아 추론 성능 차이가 컸다고 적었다(llama.cpp PR #1684).

## 동작·원리

### 1. 가중치당 비트 — 크기는 곱셈이다

```text
  가중치 크기(바이트) = 가중치 수 × 가중치당 비트(bpw) ÷ 8

  8,030,261,312개 × 16.0005 bpw ÷ 8 = 14.96 GiB   (F16)
  8,030,261,312개 ×  4.8944 bpw ÷ 8 =  4.58 GiB   (Q4_K_M)      — 실험 B · D
```

- *양자화(quantization)*: 실수 가중치를 더 적은 비트로 적을 수 있는 값으로 근사해 저장하는 것. llama.cpp 문서의 말로는 가중치의 정밀도를 낮춰(예: 32비트 부동소수 → 4비트 정수) 크기를 줄이고 추론을 빠르게 할 수 있지만 정확도 손실이 생길 수 있다(quantize README 첫 문단).
  - 흔한 오해: "모델을 다시 학습시키는 일이다." 이 편이 다루는 방식은 학습이 끝난 가중치를 변환하는 것이다(GPTQ 초록은 이를 one-shot weight quantization이라 부른다). 학습 과정에 양자화를 함께 넣는 방식도 있다(Jacob 외 2017 초록 — 양자화 뒤의 정확도를 지키도록 학습 절차를 함께 설계).
- *가중치당 비트(bits per weight, bpw)*: 파일의 텐서 바이트를 가중치 수로 나눈 값. 형식의 이름에 든 숫자(4)와 다르다(3절·4절).
- *fp16*: IEEE 754 binary16. 부호 1비트 · 지수 5비트 · 정밀도 11비트(저장은 10비트)이고, 약 6.1e-05부터 6.5e+04까지를 온전한 정밀도로 나타낸다(Python `struct` 문서의 `e` 형식 설명). 부동소수의 구조는 [architecture/03](../../architecture/03-floating-point-ieee754/2-summary.md)이 단일 출처다.
- 32비트에서 16비트로 가는 것은 같은 부동소수 틀에서 자릿수를 줄이는 일이다. 8비트 아래로 가면 틀을 바꾼다 — 정수 몇 개와 그것을 실수로 되돌리는 스케일로 적는다(2절).

### 2. 스케일과 정수 — 줄이고 되돌리기

```text
  저장: q = round(w ÷ d)          되돌리기: w' = d × q            (스케일만)
        q = round((w − m) ÷ d)              w' = d × q + m        (스케일 + 최솟값)

  4비트 · 스케일만(d = 묶음의 최대 절댓값 ÷ 7):
  q   −7 −6 −5 −4 −3 −2 −1  0  1  2  3  4  5  6  7
       ├──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┤      눈금 간격 = d
     −max                    0                    max     오차는 최대 d ÷ 2
```

- 가중치 묶음마다 *스케일* `d`를 하나 정하고, 가중치마다 작은 정수 `q`만 적는다. 읽을 때 `d × q`로 되돌린다.
- llama.cpp는 이 두 꼴을 "type-0"(`w = d * q`, d는 블록 스케일)과 "type-1"(`w = d * q + m`, m은 블록 최솟값)이라 부른다(PR #1684 "How").
  - 최솟값 m을 함께 두면 눈금이 0을 중심으로 놓이지 않고 그 묶음의 실제 범위(m부터)에 놓인다. 묶음의 값이 한쪽으로 치우쳐 있어도 눈금을 낭비하지 않는다(식에서 나오는 해석).
- 비트가 b면 정수의 가짓수는 2^b다. 비트를 하나 빼면 눈금 간격이 약 두 배가 되고 오차도 약 두 배가 된다(실험 A: 8비트 0.0053 → 6비트 0.0216 → 4비트 0.0960).
- 스케일은 **묶음에서 가장 큰 값**이 정한다. 묶음이 크면 큰 값 하나가 눈금을 넓혀, 나머지 작은 가중치가 전부 0 근처의 눈금 몇 개로 뭉개진다.
- 그래서 묶음을 작게 나누고(블록) 블록마다 스케일을 둔다. 대가는 스케일을 적을 비트다 — 32개마다 16비트 스케일이면 가중치당 0.5비트가 더 든다.

### 실험: 비트 수와 스케일의 범위에 따른 오차 (실험 A)

```python
# quant_error.py 핵심
def quantize(weights, bits):
    top = 2 ** (bits - 1) - 1
    scale = max(abs(value) for value in weights) / top or 1.0
    return [scale * max(-top, min(top, round(value / scale))) for value in weights]

def by_block(weights, bits, block=32):
    restored = []
    for start in range(0, len(weights), block):
        restored += quantize(weights[start:start + block], bits)
    return restored
```

(실험, Python 3.12.3 · Linux x86_64, 2026-12-23 — 표준 라이브러리만, 결정적 계산. 가중치의 분포 N(0, 0.02)는 예시)

```text
[A] 가중치 4096개 N(0, 0.02), seed 27 — 상대 RMS 오차 = RMS(w - w') / RMS(w)
  fp16(binary16) 왕복                     0.000210
    비트      텐서 하나에 스케일 1개       블록 32개마다 스케일     블록 쪽 가중치당 비트
     8                   0.0085                 0.0053                8.5
     6                   0.0351                 0.0216                6.5
     5                   0.0731                 0.0446                5.5
     4                   0.1566                 0.0960                4.5
     3                   0.3655                 0.2269                3.5
     2                   0.9146                 0.6586                2.5
  (참고) 원래 가중치에서 4비트·블록 스케일로 0 이 된 가중치 518개 / 4096
[A'] 같은 가중치의 1000번 칸 하나를 1.0 으로(표준편차의 50배) — 4비트
  텐서 하나에 스케일 1개: 0.7896   0 이 된 가중치 4093개 / 4096
  블록 32개마다 스케일  : 0.0994   0 이 된 가중치 543개 / 4096
[A''] fp16 의 끝
  1.0001 → 1.0   1.001 → 1.0009765625   65504.0 → 65504.0
  65536.0 → OverflowError: float too large to pack with e format
```

- 관찰 1: fp16 왕복의 오차(0.00021)는 8비트 정수(0.0053)의 약 1/25다. 16비트까지는 "거의 그대로"이고, 손실의 본론은 8비트 아래에서 시작한다.
- 관찰 2: 같은 비트에서 블록마다 스케일을 두면 오차가 준다(4비트: 0.1566 → 0.0960). 비용은 가중치당 0.5비트다.
- 관찰 3: 큰 값 하나(A′)가 들어오면 텐서 전체에 스케일 하나를 쓴 쪽은 4096개 가운데 4093개가 0이 된다. 블록 쪽은 그 값이 든 블록 하나만 거칠어지고 나머지는 그대로다(0.0960 → 0.0994).
- 관찰 4: fp16은 1 근처에서 간격이 2^-10(약 0.001)이라 1.0001은 1.0이 되고, 65504를 넘는 값은 담지 못한다(A″).
- 이 실험은 무작위 가중치의 **값 오차**만 본다. 모델의 답이 얼마나 달라지는지는 6절에서 잰다.

### 3. 블록마다 스케일 — 4.5비트가 나오는 셈

```text
  Q4_K 슈퍼블록 하나 = 가중치 256개 = 블록 8개 × 32개            (ggml-common.h block_q4_K)
  ┌────────┬────────┬───────────────────────┬─────────────────────────────────────┐
  │ d      │ dmin   │ scales[12]            │ qs[128]                             │
  │ fp16   │ fp16   │ 블록 8개의 스케일·최솟값 │ 가중치 256개 × 4비트                  │
  │ 2바이트 │ 2바이트 │ 각 6비트 → 12바이트     │ 128바이트                            │
  └────────┴────────┴───────────────────────┴─────────────────────────────────────┘
  2 + 2 + 12 + 128 = 144바이트 → 144 × 8 ÷ 256 = 4.5 bpw
```

- `Q4_K`는 type-1(`w = d × q + m`) 4비트 양자화다. 블록마다의 스케일과 최솟값을 다시 6비트로 양자화하고, 그것을 되돌릴 스케일 둘(`d` · `dmin`)만 fp16으로 슈퍼블록에 하나씩 둔다(PR #1684 · `ggml-common.h`의 주석 "Effectively 4.5 bits per weight").
- 같은 셈으로 다른 형식의 bpw가 나온다(구조체 크기 ÷ 가중치 수, 계산).

| 형식 | 묶음 | 되돌리는 식 | 블록 바이트 ÷ 가중치 수 | bpw |
|---|---|---|---|---|
| `Q4_0` | 32개 · fp16 스케일 | `d × q` | 18 ÷ 32 | 4.5 |
| `Q4_K` | 8 × 32개 · 스케일과 최솟값 6비트 | `d × q + m` | 144 ÷ 256 | 4.5 |
| `Q6_K` | 16 × 16개 · 스케일 8비트 | `d × q` | 210 ÷ 256 | 6.5625 |
| `Q8_0` | 32개 · fp16 스케일 | `d × q` | 34 ÷ 32 | 8.5 |

- `Q4_0`과 `Q4_K`는 둘 다 4.5 bpw다. `Q4_0`은 스케일 하나에 16비트를 쓰고, `Q4_K`는 같은 비트로 블록마다 스케일과 최솟값을 둘 다 둔다(각 6비트).
- 같은 크기에서 손실이 다르다. LLaMA 3 8B 측정에서 `q4_0`(4.34 GiB)의 KL은 0.0719, `q4_K_S`(4.37 GiB)는 0.0431이다(llama.cpp perplexity README의 표, imatrix 없음). 재는 법은 6절.

### 4. 이름 읽기 — Q4_K_M은 섞음이다

```text
  Q 4 _ K _ M
  │ │   │   └ 섞음의 크기: S(작게) · M(가운데) · L(크게)
  │ │   └──── k-quants 계열(슈퍼블록)
  │ └──────── 가중치 하나의 정수 비트
  └────────── 양자화한 형식
```

- 파일의 등급 이름은 텐서 형식 하나가 아니라 **텐서마다 다른 형식을 섞는 규칙**의 이름이다.
- PR #1684의 정의: `Q4_K_S`는 모든 텐서에 `Q4_K`를 쓴다. `Q4_K_M`은 `attention.wv`와 `feed_forward.w2` 텐서의 절반에 `Q6_K`를, 나머지에 `Q4_K`를 쓴다. 출력층 `output.weight`는 모든 등급에서 6비트로 둔다(PR 당시의 정의).
- 실제 파일에서 확인: Llama 3.1 8B의 `Q4_K_M` 파일은 텐서 292개 가운데 `Q4_K`가 193개, `Q6_K`가 33개(`attn_v` 16개 · `ffn_down` 16개 · `output.weight`), `F32`가 66개(정규화 가중치 등 작은 텐서)다. 평균은 4.8944 bpw다(실험 B).
- 그래서 "4비트 모델"의 크기를 `가중치 수 × 4 ÷ 8`로 잡으면 모자란다. 4.8944 ÷ 4 ≈ 1.22배다(계산).
- `IQ`로 시작하는 등급과 *imatrix*(importance matrix — 양자화의 최적화에 쓰는 중요도 자료)도 있다. 문서는 imatrix로 정확도 손실을 줄일 수 있다고 적는다(quantize README). 같은 `q4_K_M`의 KL이 imatrix 없이 0.0313, 있으면 0.0282다(perplexity README의 표).
- 섞음을 끄거나 바꾸는 옵션도 있다: `--pure`(섞음을 끄고 양자화하는 텐서를 같은 형식으로 — 모든 텐서를 양자화한다는 뜻은 아니다) · `--output-tensor-type` · `--token-embedding-type`(quantize README). 같은 이름의 파일이라도 만든 사람의 옵션에 따라 속이 다를 수 있다.

### 5. GGUF — 파일 하나에 메타데이터와 텐서

```text
  GGUF v3 파일 (기본 리틀 엔디언)
  ┌──────────────────────────────────────────────────────────────┐
  │ magic "GGUF"(4바이트) · version uint32 = 3                     │
  │ tensor_count uint64 · metadata_kv_count uint64               │
  ├──────────────────────────────────────────────────────────────┤
  │ metadata_kv[]  키(문자열) · 값의 타입 · 값                      │
  │   general.architecture · general.file_type · llama.block_count│
  │   tokenizer.ggml.tokens(어휘) · tokenizer.chat_template …     │
  ├──────────────────────────────────────────────────────────────┤
  │ tensor_infos[]  이름 · 차원 · 형식(ggml_type) · 오프셋          │
  ├──────────────────────────────────────────────────────────────┤
  │ (ALIGNMENT의 배수까지 0x00 채움)                               │
  ├──────────────────────────────────────────────────────────────┤
  │ tensor_data[]  텐서마다 ALIGNMENT의 배수 자리에서 시작           │
  └──────────────────────────────────────────────────────────────┘
```

- *GGUF*: GGML 계열 실행기(llama.cpp 등)로 추론할 모델을 담는 이진 파일 형식. 명세가 내건 목표는 파일 하나로 배포 · 확장 가능 · `mmap` 호환 · 적은 코드로 읽기 · 모델을 읽는 데 필요한 정보를 모두 담기다(GGUF 명세 "Specification").
- 앞선 형식과의 차이는 하이퍼파라미터를 타입 없는 값의 목록이 아니라 **키-값 메타데이터**로 둔 것이다. 새 키를 더해도 기존 파일과의 호환이 깨지지 않는다(같은 절).
- 텐서 데이터는 `general.alignment`의 배수 자리에 놓는다. 이 값은 8의 배수여야 하고, 적혀 있지 않으면 32로 본다(명세). 정렬된 자리에 있어야 파일을 메모리에 그대로 매핑해 쓸 수 있다(명세의 GGJT 설명 — `mmap`에는 정렬이 필요하다). `mmap`은 [os/14](../../os/14-mmap-and-page-cache/2-summary.md).
- `general.file_type`은 "텐서 대부분의 형식"을 적는 열거값이다(예: `MOSTLY_Q4_K_M = 15`). 명세는 이 값이 선택 사항이고 텐서의 형식에서 추론할 수 있다고 적는다. 텐서 하나하나의 실제 형식은 `tensor_infos`에 있다.
- 메타데이터에는 토크나이저의 어휘와 채팅 템플릿도 들어간다(`tokenizer.ggml.tokens` · `tokenizer.chat_template`). 그래서 파일 하나로 모델이 돈다.
- 견줄 형식 둘:
  - *safetensors*: 앞 8바이트가 헤더 길이 N, 이어서 N바이트의 JSON 헤더(텐서마다 `dtype` · `shape` · `data_offsets`), 그 뒤가 텐서 바이트다(safetensors README "Format"). Hugging Face 문서는 safetensors를 "텐서만 담는 형식"으로, GGUF를 텐서와 표준화한 메타데이터를 함께 담는 형식으로 견준다(Hub 문서 "GGUF").
  - pickle(PyTorch의 기본 저장 방식): 읽을 때 임의의 코드가 실행될 수 있다(safetensors README "Pickle: Unsafe, runs arbitrary code"). 역직렬화의 위험은 [security/23](../../security/23-deserialization-and-parser-attacks/2-summary.md).

### 실험: 공개 GGUF 파일의 머리 읽기 (실험 B)

Llama 3.1 8B Instruct의 `Q4_K_M` 파일(공개 저장소 `bartowski/Meta-Llama-3.1-8B-Instruct-GGUF`, 4,920,739,232바이트)에서 앞 16 MiB만 HTTP Range로 받아 명세의 구조체 차례대로 읽었다.

```python
# gguf_head.py 핵심 — 형식마다 (블록 바이트, 블록의 가중치 수): ggml-common.h의 구조체 크기
BLOCK = {0: (4, 1), 1: (2, 1), 2: (18, 32), 8: (34, 32), 12: (144, 256), 13: (176, 256), 14: (210, 256), 30: (2, 1)}
version, tensor_count, kv_count = reader.unpack("<I"), reader.unpack("<Q"), reader.unpack("<Q")
for _ in range(tensor_count):
    name = reader.string()
    dims = [reader.unpack("<Q") for _ in range(reader.unpack("<I"))]
    tensor_type, offset = reader.unpack("<I"), reader.unpack("<Q")
```

(실험, Python 3.12.3 · Linux x86_64, 2026-12-23 — 표준 라이브러리만. 저장소 커밋 `bf5b95e9`의 파일)

```text
[B] GGUF 파일의 앞 16 MiB
magic=b'GGUF' version=3 tensor_count=292 metadata_kv_count=33
  general.architecture = llama
  general.file_type = 15
  general.quantization_version = 2
  general.alignment = (없음)
  llama.block_count = 32
  llama.context_length = 131072
  llama.embedding_length = 4096
  llama.attention.head_count = 32
  llama.attention.head_count_kv = 8
  tokenizer.ggml.tokens = array[128256]
  tokenizer.chat_template = string[4614자]
metadata 끝 오프셋 = 7,823,572바이트
tensor_infos 끝 = 7,840,907 → 정렬(32) 뒤 tensor_data 시작 = 7,840,928
  Q4_K  텐서 193개  가중치 6,498,025,472   3.404 GiB  (4.5000 bpw)
  Q6_K  텐서  33개  가중치 1,531,969,536   1.170 GiB  (6.5625 bpw)
  F32   텐서  66개  가중치       266,304   0.001 GiB  (32.0000 bpw)
  합계  텐서 292개  가중치 8,030,261,312  4.575 GiB  평균 4.8944 bpw
  머리 + 텐서 데이터 = 4,920,739,232바이트
```

- 관찰 1: `general.file_type = 15`는 `MOSTLY_Q4_K_M`이다. 속은 `Q4_K` · `Q6_K` · `F32`의 섞음이다(4절).
- 관찰 2: 평균 4.8944 bpw는 llama.cpp 문서의 Llama-3.1-8B 표의 `Q4_K_M` 값(4.8944)과 같다. 구조체 크기로 센 "머리 + 텐서 데이터"는 저장소가 알려 준 파일 크기 4,920,739,232바이트와 바이트까지 같다 — 3절의 셈을 독립된 값으로 대조한 것이다.
- 관찰 3: 가중치 앞의 7.8 MB는 메타데이터다. 어휘 128,256개와 채팅 템플릿이 파일 안에 들어 있다.
- 관찰 4: `general.alignment`가 없으므로 32로 읽는다. `tensor_infos`가 끝난 7,840,907에서 32의 배수인 7,840,928까지 21바이트가 채움이다.
- 관찰 5: 층 32 · KV 헤드 8 · 헤드 차원 4096 ÷ 32 = 128을 [08편](../08-kv-cache-and-inference-memory/2-summary.md)의 식에 넣으면 토큰당 KV는 fp16으로 128 KiB다(계산). 용량을 셀 때 필요한 값이 파일 머리에 다 있다.

### 6. 손실을 재는 법 — perplexity와 KL

```text
  같은 글, 같은 위치에서
  원래 모델(FP16)의 다음 토큰 분포  P ──┐
                                      ├─→  KL(P‖Q) = Σ P(x) ln(P(x) ÷ Q(x))   (0이면 두 분포가 같다)
  양자화한 모델의 분포              Q ──┘
  perplexity = exp(정답 토큰의 평균 −ln 확률)  →  ΔPPL = PPL(Q) − PPL(P)
```

- llama.cpp의 `perplexity` 도구는 양자화 손실을 두 수로 잰다. perplexity의 변화와, FP16 모델의 로짓을 기록해 두고 양자화한 모델과 견준 KL 발산이다(perplexity README). perplexity의 정의는 [03편](../03-cross-entropy-and-perplexity/2-summary.md), KL의 정의는 [math/14](../../math/14-information-theory-basics/2-summary.md).
- perplexity는 **정답 토큰 하나의 확률**만 본다. KL은 **분포 전체**가 원래와 얼마나 다른지를 본다. 양자화로 어떤 토큰의 확률은 오르고 어떤 것은 내려 평균이 상쇄되면 perplexity는 거의 그대로일 수 있지만, KL은 0 이상이라 상쇄되지 않는다([math/14](../../math/14-information-theory-basics/2-summary.md)).
- 같은 도구는 "같은 1위"(두 모델이 같은 토큰에 가장 높은 확률을 준 비율)와 정답 토큰 확률의 변화(Δp)의 분위도 낸다. 문서의 읽는 법: 분위가 대칭이면 양자화가 잡음을 더한 것이고, 음수 쪽이 눈에 띄게 크면 모델이 실제로 나빠진 것이다(perplexity README).
- 문서가 붙인 단서 둘: perplexity는 모델끼리, 특히 토크나이저가 다르면 견줄 수 없다. llama.cpp의 값은 구현 세부에 크게 좌우돼 다른 프로젝트의 값과도 견줄 수 없다(같은 문서). 쓰임은 "같은 모델의 FP16 대 양자화"다.

아래는 LLaMA 3 8B의 측정값이다(perplexity README "LLaMA 3 8b Scoreboard" · "LLaMA 2 vs. LLaMA 3" 표에서 imatrix 없는 줄, Wikitext-2 시험셋).

| 등급 | 크기(GiB) | PPL | ΔPPL | 평균 KL | 같은 1위(%) |
|---|---|---|---|---|---|
| `q8_0` | 7.96 | 6.2343 | 0.0027 | 0.0014 | 97.67 |
| `q6_K` | 6.14 | 6.2534 | 0.0217 | 0.0055 | 96.03 |
| `q4_K_M` | 4.58 | 6.4071 | 0.1755 | 0.0313 | 91.90 |
| `q2_K` | 2.96 | 9.7516 | 3.5199 | 0.4451 | 71.14 |

- perplexity의 오름(ΔPPL)은 8비트 0.003, 6비트 0.02, 4비트 0.18, 2비트 3.5다. 손실은 비트에 고르게 늘지 않고 아래쪽에서 가파르다.
- `q4_K_M`은 perplexity가 약 2.8% 올랐을 뿐인데(평균 PPL 비 1.0282) 1위 토큰이 달라지는 위치가 8%다. perplexity만 보면 놓치는 변화다.
- 같은 등급의 손실이 모델마다 다르다. `q4_K_M`의 KL은 LLaMA 2 7B에서 0.0127, LLaMA 3 8B에서 0.0313으로 약 2.5배이고(계산), `q2_K`의 PPL 비는 1.108 대 1.565다(같은 문서의 비교 표).

### 실험: 장난감 모델에서 KL과 perplexity (실험 C)

출력층 가중치(어휘 64 × 은닉 32)만 실험 A의 블록 양자화로 줄이고, 같은 은닉 벡터 2000개에서 원래 분포 P와 양자화한 분포 Q를 견준다. 정답 토큰은 P에서 뽑는다.

```python
# quant_kl.py 핵심
quantized = softmax([sum(a * b for a, b in zip(row, state)) for row in quantized_rows])
nll += -math.log(quantized[answers[step]])
kl += sum(p * math.log(p / q) for p, q in zip(original, quantized) if p > 0.0)
same_top += original.index(max(original)) == quantized.index(max(quantized))
```

(실험, Python 3.12.3 · Linux x86_64, 2026-12-23 — 표준 라이브러리만, 두 번 돌려 출력이 같음. 모델의 크기와 가중치 분포는 예시)

```text
[C] 어휘 64 · 은닉 32 · 2000걸음, seed 27 — 원래(float64) PPL = 7.3270
    비트       PPL   ln(PPL비)    평균 KL(P‖Q)    같은 1위 %
     8    7.3288     0.0002        0.0001       99.1
     6    7.3431     0.0022        0.0014       97.3
     5    7.3843     0.0078        0.0059       93.5
     4    7.5462     0.0295        0.0271       87.5
     3    8.6037     0.1606        0.1510       72.5
     2   25.2380     1.2368        1.2166       38.2
```

- 관찰 1: 비트를 줄일수록 KL이 커지고 같은 1위 비율이 떨어진다. 5비트 아래에서 가파르다 — 실제 모델의 표와 같은 모양이다.
- 관찰 2: `ln(PPL비)`와 평균 KL이 거의 같다(4비트: 0.0295 대 0.0271). 정답을 P에서 뽑았기 때문이다 — 그러면 평균 −ln Q는 교차 엔트로피 H(P, Q) = H(P) + KL(P‖Q)의 표본 추정이다([03편](../03-cross-entropy-and-perplexity/2-summary.md) 2절). 실제 글은 원래 모델의 분포에서 나온 것이 아니라서 이 등식이 성립하지 않고, 두 수를 따로 봐야 한다.
- 관찰 3: 4비트에서 perplexity는 3% 올랐는데(7.3270 → 7.5462) 1위 토큰은 12.5%의 위치에서 바뀌었다. greedy 디코딩이면 그 위치에서 다른 토큰이 나온다([07편](../07-decoding-and-nondeterminism/2-summary.md)).

### 7. GPU 서빙 쪽의 형식 — GPTQ · AWQ · FP8

```text
  W4A16  = 가중치(Weight) 4비트 · 활성값(Activation) 16비트     ← 가중치만 줄인다
  W8A8   = 가중치 8비트 · 활성값 8비트                          ← 계산도 8비트로 한다
```

- GGUF의 등급은 llama.cpp 계열 실행기의 것이다. vLLM 같은 GPU 서빙 엔진은 다른 방법으로 만든 체크포인트를 쓴다. vLLM 문서의 지원 목록에는 FP8 W8A8 · INT4 W4A16 · INT8 W8A8 · GPTQ · AWQ 등이 있다(vLLM "Quantization", 2026-12-23 확인).
- *활성값(activation)*: 층을 지나가는 중간 계산값. 가중치만 줄이면 메모리가 줄고, 활성값까지 줄이면 그 정밀도의 연산을 지원하는 하드웨어에서 계산이 빨라진다.
- *GPTQ*: 근사한 2차 정보로 가중치를 한 번에 양자화하는 방법. 가중치당 3 · 4비트까지 줄이면서 정확도 저하가 미미했다고 한다(Frantar 외, 초록).
- *AWQ*: 가중치가 똑같이 중요하지 않다는 관찰에서 출발한다. 중요한 채널은 가중치가 아니라 활성값의 분포를 보고 고르고, 두드러진 가중치 1%만 보호해도 양자화 오차가 크게 준다고 한다(Lin 외, 초록).
- 두 방법 모두 표본 자료가 필요하다. vLLM 문서는 가중치를 INT4로 줄일 때 표본 자료(calibration data)를 준비하는 단계를 둔다("INT4 W4A16").
- *FP8*: 8비트 부동소수. 인코딩이 둘이다 — E4M3(지수 4비트 · 가수 3비트)와 E5M2(지수 5비트 · 가수 2비트)(Micikevicius 외, 초록). vLLM 문서: E4M3는 ±448까지, E5M2는 ±57344까지 담고, 범위가 넓은 대신 정밀도가 낮다("FP8 W8A8").
  - 같은 문서: FP8 양자화는 모델 메모리를 2배 줄이고 처리량을 최대 1.6배 올리며 정확도 영향은 작다. FP8 연산은 compute capability 8.9 이상(Ada Lovelace · Hopper · Blackwell) GPU에서 지원한다.
  - 그보다 오래된 GPU(Turing · Ampere)에서는 가중치만 FP8인 W8A16으로 돈다(같은 문서). 요청한 활성값 양자화를 돌릴 커널이 없으면 vLLM은 기본적으로 가중치 전용 커널로 폴백하고 경고를 한 번 남긴다. `VLLM_STRICT_QUANT_SCHEME=1`이면 이 폴백을 막는다(vLLM "Quantization").
- KV 캐시도 줄일 수 있다. vLLM은 `kv_cache_dtype="fp8"`로 KV 캐시를 FP8로 저장한다("Quantized KV Cache"). [08편](../08-kv-cache-and-inference-memory/2-summary.md) 식의 원소 바이트 b가 2에서 1이 된다(계산).
- vLLM의 GGUF 지원은 문서가 "highly experimental and under-optimized"라고 적고, 별도 플러그인으로 옮겨졌다(vLLM "GGUF", 2026-12-23 확인). 형식은 실행기와 짝이다.

## 쓰이는 자료구조·알고리즘

| 구조·알고리즘 | 쓰임 | 이어지는 노트 |
|---|---|---|
| 균등 격자로 반올림(스케일 × 정수) | 가중치를 b비트 정수로 | 실험 A, [architecture/03](../../architecture/03-floating-point-ieee754/2-summary.md)(반올림) |
| 고정 크기 블록 · 슈퍼블록 레코드 | 블록마다의 스케일, bpw 계산 | 3절 |
| 비트 패킹(4비트 둘을 한 바이트에) | `qs[QK_K/2]` | [architecture/06](../../architecture/06-byte-order-and-alignment/2-summary.md) |
| 키-값 메타데이터 + 오프셋 표 | GGUF 머리, safetensors의 JSON 헤더 | 실험 B |
| 정렬과 채움 | 텐서 데이터를 `mmap`으로 그대로 쓰기 | [os/14](../../os/14-mmap-and-page-cache/2-summary.md) |
| KL 발산 · 교차 엔트로피 | 양자화 손실의 측정 | [math/14](../../math/14-information-theory-basics/2-summary.md), [03편](../03-cross-entropy-and-perplexity/2-summary.md) |

## 적용 — 풀어나가는 법

### 1. 내 VRAM에 맞는 등급 고르기

1. **증상**: 받은 파일은 VRAM보다 작은데 올리면 메모리가 모자라거나, 문맥이 길어지면 느려지거나 실패한다.
2. **원리**: VRAM에 들어가야 하는 것은 가중치만이 아니다. `가중치 + KV 캐시(문맥 토큰 수 × 토큰당 KV) + 실행 여유`다([08편](../08-kv-cache-and-inference-memory/2-summary.md)).
3. **계산**: 가중치는 `가중치 수 × bpw ÷ 8`(또는 파일 크기). 토큰당 KV는 파일 머리의 층 수 · KV 헤드 수 · 헤드 차원으로 센다(실험 B). 남는 몫을 토큰당 KV로 나누면 들어가는 문맥 토큰 수다.
4. **확인**: 쓰려는 문맥 길이가 그 안에 드는 등급 가운데 가장 높은 비트를 후보로 잡고, 내 작업의 평가셋으로 품질을 본다([19편](../19-llm-evaluation/2-summary.md)).

### 실험: 8 GiB에 8B 모델 올리기 (실험 D)

```python
# vram_fit.py 핵심
weight_bytes = PARAMS * bits_per_weight / 8
kv_pool = VRAM - RESERVE - weight_bytes
tokens = int(kv_pool // KV_PER_TOKEN) if kv_pool > 0 else 0
```

(실험, Python 3.12.3 · Linux x86_64, 2026-12-23 — 결정적 계산. bpw는 llama.cpp quantize README의 Llama-3.1-8B 표, 가중치 수와 KV 구조는 실험 B, VRAM 8 GiB와 여유 1 GiB는 예시 가정)

```text
[D] 가중치 8,030,261,312개 · 토큰당 KV 128 KiB · VRAM 8 GiB(예시) − 여유 1 GiB(예시)
  등급            bpw    가중치 GiB   KV 몫 GiB     들어가는 문맥 토큰
  F16       16.0005      14.96       0.00       가중치부터 넘침
  Q8_0       8.5008       7.95       0.00       가중치부터 넘침
  Q6_K       6.5633       6.14       0.86              7,080
  Q5_K_M     5.7036       5.33       1.67             13,664
  Q4_K_M     4.8944       4.58       2.42             19,861
  Q3_K_M     3.9960       3.74       3.26             26,741
  Q2_K       3.1593       2.95       4.05             33,149
  문맥 131,072토큰(이 모델의 context_length)을 다 채우면 KV 만 16 GiB
```

- 관찰 1: 계산한 가중치 크기는 문서의 표(14.96 · 7.95 · 6.14 · 5.33 · 4.58 · 3.74 · 2.95 GiB)와 같다.
- 관찰 2: `Q8_0`은 파일(7.95 GiB)이 8 GiB보다 작지만 여유를 빼면 KV 몫이 없다. "파일이 VRAM보다 작다"는 조건으로는 모자란다.
- 관찰 3: 등급을 한 단 낮출 때마다 문맥 약 6,000–7,000토큰의 자리가 생긴다. 비트와 문맥 길이를 맞바꾸는 셈이다.
- 관찰 4: 이 모델이 학습된 문맥 길이 131,072토큰을 다 쓰면 KV만 16 GiB다. 모델이 받는 최대 길이와 내 GPU가 담는 길이는 다른 수다.
- 이 계산은 요청 하나, KV가 fp16일 때다. 동시 요청이 여럿이면 KV 몫을 나눠 쓴다([08편](../08-kv-cache-and-inference-memory/2-summary.md) 4절).

### 2. 등급을 고르는 차례

- 먼저 쓰려는 문맥 길이와 동시 요청 수를 정한다. 그것이 KV 몫을 정하고, 남는 것이 가중치의 예산이다.
- 예산 안에서 높은 비트부터 본다. 측정값의 흐름: 6비트(`Q6_K`)는 fp16과의 perplexity 차이가 0.1% 안팎이었고(PR #1684), LLaMA 3 8B의 k-quants에서 KL은 `q4_K_M` 0.031 · `q4_K_S` 0.043, `q3_K_L` 0.087 · `q3_K_M` 0.102 · `q3_K_S` 0.228, `q2_K` 0.445다(perplexity README의 표, imatrix 없는 줄).
- 속도도 등급을 따라 달라진다. llama.cpp 문서의 Llama-3.1-8B 표에서 토큰 생성 속도는 F16 29.17 · Q8_0 50.93 · Q4_K_M 71.93 t/s다. 프롬프트 처리 속도는 923.49 · 865.09 · 821.81 t/s로 반대 방향이다(quantize README — 측정 장비는 표에 적혀 있지 않다).
  - 생성(디코드)은 토큰마다 가중치를 읽어야 해서 가중치가 작을수록 빠르고, 프롬프트 처리(프리필)는 계산이 병목이라 줄인 가중치를 되돌리는 일이 오히려 부담이 된다고 읽을 수 있다([08편](../08-kv-cache-and-inference-memory/2-summary.md) 1절에 비춘 해석 — 문서가 까닭을 적지는 않았다).
- "큰 모델의 낮은 비트"와 "작은 모델의 높은 비트" 가운데 무엇이 나은지는 이 표들로 정해지지 않는다. perplexity는 다른 모델끼리 견줄 수 없으므로(6절), 내 작업의 평가셋으로 정한다([19편](../19-llm-evaluation/2-summary.md)).

### 3. 받은 파일에서 확인할 것

- 머리의 `general.architecture` · `general.file_type`과 텐서의 형식 분포(실험 B의 읽기). 이름이 `Q4_K_M`이어도 옵션에 따라 속이 다를 수 있다(4절).
- 무엇에서 양자화했는가. 원본(16 · 32비트)에서 한 것인지, 이미 양자화한 파일을 다시 줄인 것인지(장애 3).
- `tokenizer.chat_template`이 들어 있는가. 채팅 모델은 이 템플릿대로 프롬프트를 조립해야 한다(명세의 키 설명 — 모델이 기대하는 입력 형식).
- 출처. pickle 꼴의 모델 파일은 읽는 것만으로 코드가 실행될 수 있다(5절). safetensors는 그것을 피하려고 만든 형식이고, GGUF도 명세상 메타데이터와 텐서 바이트로 이루어진다. 그래도 파일을 읽는 프로그램의 결함은 별개의 문제다([security/23](../../security/23-deserialization-and-parser-attacks/2-summary.md)). 공급망의 점검은 [security/25](../../security/25-supply-chain-security/2-summary.md).
- Ollama에 직접 가져올 때: Ollama는 가져오기에서 GGUF를 양자화하지 않는다. 먼저 llama.cpp의 `llama-quantize` 같은 도구로 줄여 둔 파일을 `Modelfile`의 `FROM`에 적는다(Ollama 문서 "Importing a GGUF model", 2026-12-23 확인).

## 장애 시나리오와 대처

### 1. 파일 크기만 보고 등급을 골랐다

- 현상: 7.95 GiB짜리 `Q8_0` 파일을 8 GiB GPU에 올렸다. 짧은 질문은 되는데 문서를 붙여 넣으면 실패하거나 아주 느려진다.
- 보이는 형태: 메모리 부족 오류, 또는 일부가 GPU 밖에서 돌아 토큰 생성 속도가 크게 떨어진다.
- 원인: 가중치가 VRAM을 거의 다 써서 KV 캐시의 몫이 없다(실험 D: KV 몫 0). KV는 문맥 토큰 수에 비례해 자란다.
- 대처: 문맥 길이를 먼저 정하고 `가중치 + KV + 여유`로 센다. 등급을 낮추거나(`Q6_K`면 약 7,000토큰, `Q4_K_M`이면 약 19,900토큰) 문맥 상한을 줄인다.

### 2. 다른 모델의 perplexity와 견줘 등급을 골랐다

- 현상: 모델 A의 `Q4_K_M` perplexity가 모델 B의 `Q8_0`보다 낮다는 표를 보고 A를 골랐다. 내 작업에서는 B가 낫다.
- 보이는 형태: 표의 숫자와 내 작업에서의 품질이 맞지 않는다.
- 원인: perplexity는 토크나이저가 다르면 단위가 다르고, 구현이 다르면 값도 달라진다(perplexity README). 그 숫자가 말하는 것은 "같은 모델에서 FP16 대비 얼마나 변했나"뿐이다.
- 대처: 양자화 손실은 같은 모델의 FP16을 기준으로 한 ΔPPL · KL로 보고, 모델 사이의 선택은 작업 평가셋으로 한다([03편](../03-cross-entropy-and-perplexity/2-summary.md) · [19편](../19-llm-evaluation/2-summary.md)).

### 3. 이미 줄인 파일을 다시 줄였다

- 현상: 원본이 없어 `Q8_0` 파일을 받아 `Q4_K_M`으로 다시 양자화했다. 같은 등급의 다른 파일보다 답이 눈에 띄게 나쁘다.
- 보이는 형태: 파일 크기와 이름은 같은데 품질만 다르다.
- 원인: 반올림 오차 위에 다시 반올림한다. llama.cpp에서 이미 양자화한 텐서를 다시 양자화하려면 `--allow-requantize` 옵션을 줘야 하고, 문서는 16 · 32비트에서 양자화할 때보다 품질이 크게 떨어질 수 있다고 경고한다(quantize README).
- 대처: 16비트나 32비트 원본에서 한 번에 만든다. 받은 파일이 무엇에서 만들어졌는지 확인한다.

### 4. "4비트면 괜찮다"를 모델과 작업을 가리지 않고 믿었다

- 현상: 지난 모델에서 `Q4_K_M`이 문제없어 새 모델도 같은 등급으로 바꿨다. JSON 형식이 깨지는 응답이 늘었다.
- 보이는 형태: 평균 품질은 비슷한데 드문 실패가 는다.
- 원인: 같은 등급의 손실이 모델마다 다르다(`q4_K_M`의 KL: LLaMA 2 7B 0.0127 → LLaMA 3 8B 0.0313). 평균 perplexity가 2.8% 변해도 1위 토큰은 8%의 위치에서 달라진다(6절). 형식이 엄격한 출력은 토큰 하나가 달라져도 깨진다.
- 대처: 모델을 바꿀 때 등급도 다시 평가한다. 회귀 평가에 형식 검사를 넣는다([19편](../19-llm-evaluation/2-summary.md) · [14편](../14-structured-output-and-tool-calling/2-summary.md)).

### 5. W8A8 체크포인트가 다른 방식으로 돌고 있었다

- 현상: FP8 W8A8 모델의 공개 처리량을 보고 장비를 정했는데 실제 처리량이 못 미친다.
- 보이는 형태: 오류는 없다. 시작 로그에 활성값을 양자화하지 않고 돌린다는 경고 한 줄이 있다.
- 원인: GPU가 FP8 연산을 지원하지 않아(compute capability 8.9 미만) vLLM이 가중치 전용 커널(W8A16)로 폴백했다. 정확도는 잃지 않지만 체크포인트를 측정한 방식과 다르다(vLLM "Quantization" · "FP8 W8A8").
- 대처: 시작 로그에 적히는 선택된 커널(대부분의 양자화 형식에서 시작할 때 기록된다 — vLLM "Kernel Backends")과 경고를 확인한다. 조용한 폴백을 막으려면 `VLLM_STRICT_QUANT_SCHEME=1`을 둔다. 용량은 내 장비에서 잰 값으로 잡는다([reliability/22](../../reliability/22-capacity-and-load-testing/2-summary.md)).

## 핵심 문장

- 가중치 크기 = 가중치 수 × 가중치당 비트 ÷ 8이고, 양자화는 이 비트를 줄이는 대신 모델의 출력 분포를 원래에서 벗어나게 한다.
- 가중치는 "스케일 × 작은 정수"로 저장되고, 스케일을 블록마다 두면 큰 값 하나가 다른 가중치를 뭉개지 못한다 — 비용은 스케일을 적는 비트다(`Q4_K`는 4비트가 아니라 4.5 bpw).
- `Q4_K_M` 같은 등급 이름은 텐서마다 형식을 섞는 규칙의 이름이다. 실제 평균은 4.89 bpw였고, 속은 파일 머리의 텐서 목록에 있다.
- GGUF는 가중치와 함께 구조 · 어휘 · 채팅 템플릿을 키-값 메타데이터로 담고, 텐서를 정렬된 자리에 두어 `mmap`으로 읽게 한다.
- 손실은 같은 모델의 FP16을 기준으로 ΔPPL과 KL로 잰다. perplexity가 조금 변해도 1위 토큰은 더 자주 바뀌고, 같은 등급의 손실이 모델마다 다르다.
- 등급은 `가중치 + KV 캐시 + 여유 ≤ VRAM`으로 고른다. 파일이 VRAM보다 작다는 것만으로는 모자란다.

## 관련 주제·근거

- 선행
  - [architecture/03-floating-point-ieee754](../../architecture/03-floating-point-ieee754/2-summary.md) — 부동소수의 구조와 반올림
  - [03-cross-entropy-and-perplexity](../03-cross-entropy-and-perplexity/2-summary.md) — perplexity · 교차 엔트로피 = 엔트로피 + KL
  - [08-kv-cache-and-inference-memory](../08-kv-cache-and-inference-memory/2-summary.md) — KV 캐시 크기 식 · 가중치 + KV의 메모리 산정
- 후속·연결
  - [09-inference-serving-and-batching](../09-inference-serving-and-batching/2-summary.md) — 여러 요청의 스케줄링
  - [24-fine-tuning-vs-rag-decision](../24-fine-tuning-vs-rag-decision/2-summary.md) — QLoRA(4비트로 양자화한 베이스 위의 어댑터 · NF4)
  - [19-llm-evaluation](../19-llm-evaluation/2-summary.md) — 등급을 바꿀 때의 회귀 평가
  - [architecture/21-simd-and-gpu](../../architecture/21-simd-and-gpu/2-summary.md) — GPU의 계산 모델
  - [os/14-mmap-and-page-cache](../../os/14-mmap-and-page-cache/2-summary.md) · [architecture/06-byte-order-and-alignment](../../architecture/06-byte-order-and-alignment/2-summary.md) — 파일 매핑 · 정렬과 바이트 순서
  - [security/23-deserialization-and-parser-attacks](../../security/23-deserialization-and-parser-attacks/2-summary.md) · [security/25-supply-chain-security](../../security/25-supply-chain-security/2-summary.md) — pickle 꼴 모델 파일의 위험
- 문서·소스(2026-12-23 열람)
  - llama.cpp `tools/quantize/README.md`(master `5c9cd370`) — 양자화의 설명 · 옵션(`--allow-requantize` · `--pure` · `--imatrix` · `--output-tensor-type` · `--token-embedding-type`) · "Memory/Disk Requirements"(8B 32.1 GB → 4.9 GB) · Llama-3.1-8B 표(bpw · 크기 · 속도) <https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md>
  - llama.cpp `tools/perplexity/README.md`(같은 커밋) — perplexity와 KL의 쓰임 · 통계의 읽는 법 · "LLaMA 3 8b Scoreboard" · "LLaMA 2 vs. LLaMA 3 Quantization comparison" <https://github.com/ggml-org/llama.cpp/blob/master/tools/perplexity/README.md>
  - llama.cpp PR #1684 "k-quants"(2023-06-05 병합) — type-0 · type-1, `Q4_K` 등의 슈퍼블록 구조와 bpw, 등급별 섞음, 6비트의 perplexity 차이, 16 GB GPU의 예 <https://github.com/ggml-org/llama.cpp/pull/1684>
  - llama.cpp `ggml/src/ggml-common.h` — `block_q4_0` · `block_q8_0` · `block_q4_K` · `block_q6_K` 구조체, `QK_K 256` · `K_SCALE_SIZE 12` · `ggml/include/ggml.h` — `enum ggml_type`(`Q4_K = 12` · `Q6_K = 14`)
  - GGUF 명세(ggml `docs/gguf.md`) — 목표 다섯 · 파일 구조(`gguf_header_t` · `gguf_tensor_info_t`) · 정렬(`general.alignment`, 없으면 32) · `general.file_type` 열거값 · `tokenizer.chat_template` <https://github.com/ggml-org/ggml/blob/master/docs/gguf.md>
  - safetensors README — "Format"(8바이트 헤더 길이 + JSON 헤더 + 텐서 바이트) · 형식 비교(pickle: 임의 코드 실행) <https://github.com/huggingface/safetensors> · Hugging Face Hub 문서 "GGUF" — 텐서만 담는 형식과의 대비 <https://huggingface.co/docs/hub/gguf>
  - vLLM 문서 "Quantization"(지원 목록 · 활성값 양자화의 폴백과 `VLLM_STRICT_QUANT_SCHEME`) · "FP8 W8A8"(E4M3 · E5M2의 범위, 메모리 2배 · 처리량 최대 1.6배, 지원 GPU) · "INT4 W4A16"(표본 자료) · "Quantized KV Cache"(`kv_cache_dtype`) · "GGUF"(실험적 · 플러그인) · "Kernel Backends"(선택된 커널을 시작 로그에 기록) <https://docs.vllm.ai/en/latest/features/quantization/>
  - Ollama 문서 "Importing a model" — GGUF 가져오기에서는 양자화하지 않는다 <https://docs.ollama.com/import>
  - Python 3.12 `struct` 문서 — `e` 형식 = IEEE 754 binary16(부호 1 · 지수 5 · 정밀도 11비트) <https://docs.python.org/3.12/library/struct.html>
- 논문(초록을 열람)
  - Frantar 외, "GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers" (arXiv 2210.17323) <https://arxiv.org/abs/2210.17323>
  - Lin 외, "AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration" (arXiv 2306.00978) <https://arxiv.org/abs/2306.00978>
  - Micikevicius 외, "FP8 Formats for Deep Learning" (arXiv 2209.05433) <https://arxiv.org/abs/2209.05433>
  - Jacob 외, "Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference" (arXiv 1712.05877, 2017-12-15) <https://arxiv.org/abs/1712.05877>
- 실험 목록(Python 3.12.3 · Linux x86_64 · 표준 라이브러리만, 2026-12-23)
  - A · A′ · A″. 비트 수(8 – 2)와 스케일의 범위(텐서 하나 · 블록 32개)에 따른 상대 RMS 오차, 큰 값 하나의 영향, fp16의 간격과 상한 — `quant_error.py`, seed 27
  - B. 공개 GGUF 파일(Llama 3.1 8B Instruct `Q4_K_M`)의 앞 16 MiB를 받아 머리 · 메타데이터 · 텐서 목록 읽기, 형식별 가중치 수와 평균 bpw, 파일 크기 대조 — `gguf_head.py`
  - C. 장난감 출력층(어휘 64 · 은닉 32)의 양자화 비트별 PPL · KL · 같은 1위 비율 — `quant_kl.py`, seed 27
  - D. 8 GiB(예시) VRAM에서 등급별 가중치 크기와 들어가는 문맥 토큰 수 — `vram_fit.py`
