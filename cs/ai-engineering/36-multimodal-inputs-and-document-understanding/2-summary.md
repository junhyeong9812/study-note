# ai-engineering/36-multimodal-inputs-and-document-understanding — 멀티모달 입력과 문서 이해: 이미지 · PDF의 토큰 비용과 해상도, 문서에서 글 · 표를 뽑아 RAG로 넘기기 — 정리 (힌트)

## 해결하는 문제

이 글은 [14편](../14-structured-output-and-tool-calling/2-summary.md) 뒤에 읽는다. [04편](../04-tokenization-and-token-cost/2-summary.md)은 글이 토큰으로 바뀌고 토큰이 비용 · 문맥 한도 · 시간의 단위라는 것을 다뤘다. 그런데 지금의 요청에는 글만 들어가지 않는다. 영수증 사진, 화면 캡처, 계약서 PDF가 함께 들어간다. 이미지도 토큰으로 바뀌지만 세는 법이 글과 다르다. 글자 수가 아니라 픽셀 수가 토큰을 정하고, 크면 서버가 말없이 줄인다. 여기서는 이미지와 PDF를 입력으로 줄 때 토큰이 어떻게 세지는지, 해상도가 읽기 정확도를 어떻게 정하는지, PDF에서 글과 표를 뽑을 때 무엇이 깨지는지를 다룬다. 뽑은 글을 자르고 찾는 일은 [15편](../15-rag-pipeline/2-summary.md)으로 넘어간다. 이 영역은 비전 모델의 학습과 이미지 생성을 다루지 않는다. 그래서 이 글도 **입력으로서의 이미지와 문서**까지만 간다.

운송장 사진을 읽어 코드를 뽑는 기능을 만들었다. 비용을 줄이려고 이미지를 작게 줄여 보냈더니 오류는 없는데 코드가 틀린다. 규정집 PDF를 글로 뽑아 검색에 넣었더니 두 규정이 한 문장으로 섞였고, 스캔한 PDF는 검색에 아예 걸리지 않는다.

```text
  같은 쪽 이미지, 크기만 줄임 (실험 D)
  896×1288  이미지 1,474토큰  코드 12개 가운데 12개 맞음
  448×644          370토큰                    12개 맞음
  314×451          178토큰                     1개 맞음 · 틀린 코드 10개를 그럴듯하게 씀
  같은 PDF, 뽑는 방식만 바꿈 (실험 C)
  두 단 쪽     →  방식에 따라 왼쪽 단과 오른쪽 단이 한 줄로 섞임
  스캔한 쪽    →  뽑힌 글자 0
```

- *멀티모달 입력(multimodal input)*: 글 말고 다른 종류(이미지 · 문서 · 소리)의 입력. 이 글은 이미지와 PDF만 본다.
- *시각 토큰(visual token)*: 이미지의 작은 네모 하나가 차지하는 토큰. 글의 토큰과 같은 문맥 창에 들어가고 입력 토큰으로 과금된다.
  - 흔한 오해: "이미지는 파일이 클수록 비싸다" — 값을 정하는 것은 가로 · 세로 픽셀 수이고 파일 바이트가 아니다(실험 B).
- *글 층(text layer)*: PDF 안에 글자로 들어 있는 내용. 스캔한 PDF에는 쪽의 사진만 있고 글 층이 없다.

쉬운 예: 서류를 팩스로 보낸다.
- 팩스는 종이를 모눈으로 잘라 칸마다 검은지 흰지를 보낸다. 값은 **칸의 수**로 매겨진다. 종이에 글이 한 줄이든 빽빽하든 같다.
- 칸이 굵으면 값은 싸지만 작은 글씨가 뭉개진다. 받는 사람은 뭉개진 숫자를 "8인지 3인지" 짐작해 적는다.
- 같은 내용을 타자로 쳐서 보내면 글자 수만큼만 든다. 대신 표의 줄과 도장 자리는 사라진다.

똑같은 구조다.\
모눈의 칸 = 패치, 칸의 수 = 시각 토큰, 굵은 칸 = 낮은 해상도, 타자로 친 글 = PDF에서 뽑은 글 층이다.

실무 예:
- 모델을 새 것으로 바꾼 달부터 스크린샷을 보내는 기능의 입력 비용이 세 배 가까이 된다.
- 300 DPI로 다시 스캔했는데 작은 글씨의 오독이 그대로다.
- 규정집의 표에서 빈 칸이 사라져 옆 칸의 값이 그 자리의 값으로 답에 나온다.

## 동작·원리

### 1. 이미지는 패치로 잘려 같은 토큰 열에 들어간다

```text
 이미지 ─► [크기 줄이기(한도를 넘으면)] ─► [패치로 자르기] ─► [비전 인코더] ─► [프로젝터] ─┐
                                                                                           ▼
 글 ─────► [토크나이저(04편)] ──────────────────────────────────────► 토큰 열 하나: [이미지 토큰 …][글 토큰 …]
                                                                                           ▼
                                                                                   언어 모델 ─► 출력 토큰
```

- *패치(patch)*: 이미지를 같은 크기의 네모로 자른 조각 하나. Dosovitskiy 외(2020)의 ViT는 트랜스포머를 "sequences of image patches"에 바로 적용해 이미지를 분류했다(초록). 패치 하나가 글의 토큰 하나와 같은 자리를 차지한다.
- 언어 모델에 이미지를 붙이는 꼴은 "비전 인코더 + 언어 모델"이다. LLaVA 논문은 자기 모델을 "connects a vision encoder and LLM"이라고 적는다(초록). 로컬 런타임에서는 이 이음매가 따로 된 파일로 보인다. llama.cpp는 글 모델 파일(`-m`)과 멀티모달 프로젝터 파일(`--mmproj`)을 따로 받는다(`docs/multimodal.md`).
- 요청에서는 이미지가 메시지의 내용 블록 하나다. 보내는 길은 셋이다 — 요청 몸에 base64로 넣기, URL로 가리키기, 먼저 올려 두고 파일 ID로 가리키기(Anthropic "Vision").
- 차례도 결과에 닿는다. Anthropic 문서는 이미지가 글보다 앞에 올 때 가장 잘 동작한다고 적는다(뒤나 사이에 두어도 동작은 한다).
- 모델이 받는 것은 픽셀뿐이다. Anthropic 문서는 이미지의 메타데이터를 읽지도 받지도 않는다고 적고, OpenAI 문서는 원래 파일 이름과 메타데이터를 처리하지 않는다고 적는다. 찍은 날짜나 파일 이름에 기대는 질문은 그 값을 글로 따로 넣어야 한다.
- 이미지 속의 글도 모델에게는 입력이다. OWASP는 무해한 글에 딸린 이미지 안에 악성 프롬프트를 숨기는 경우를 프롬프트 인젝션의 한 시나리오로 든다(LLM01:2025 Scenario #7). 사용자가 올린 이미지와 문서는 [22편](../22-prompt-injection-and-llm-security/2-summary.md)의 신뢰 경계에서 "외부 데이터" 쪽이다.

### 2. 토큰 수는 파일 크기가 아니라 픽셀이 정한다

| 제공자 · 방식 | 세는 법 | 큰 이미지 |
|---|---|---|
| Anthropic | 28×28픽셀 패치 하나 = 시각 토큰 하나. `⌈가로/28⌉ × ⌈세로/28⌉` | 등급의 한도(긴 변 · 토큰 수)에 맞게 줄인다 |
| OpenAI 패치식 | 32×32픽셀 패치 수 × 모델의 곱수(예: 1.2)를 올림 | `detail`과 모델의 패치 예산에 맞게 줄인다. 줄인 뒤 30,000패치를 넘으면 거절 |
| OpenAI 타일식 | 기본 토큰 + 512픽셀 타일 수 × 타일 토큰(예: 85 + 170 × 타일) | 2048 정사각형 안으로, 짧은 변은 768로 줄인 뒤 센다 |
| Gemini(3 · 4 계열) | 픽셀이 아니라 `media_resolution` 단계가 정한다 — 이미지 `low` 280 · `medium` 560 · `high` 1120 | 단계가 토큰의 상한이다 |

- 표는 2026-12-31에 받은 문서의 것이다(Anthropic "Vision" · OpenAI "Images and vision" · Google "Media resolution"). 규칙과 수는 모델과 함께 바뀐다. 쓰기 전에 문서를 다시 본다.
- *해상도 등급(resolution tier)*: Anthropic 문서가 모델을 둘로 나눈 것. 표준 등급은 긴 변 1,568픽셀 · 시각 토큰 1,568개까지, 고해상도 등급(Claude 4.7 이후 모델)은 2,576픽셀 · 4,784개까지다. 둘 가운데 하나라도 넘으면 가로세로 비율을 지키며 줄인다.
- 그래서 **같은 이미지의 값이 모델에 따라 다르다.** 문서는 고해상도 등급이 같은 이미지에 표준 등급의 약 세 배까지 시각 토큰을 쓸 수 있다고 적는다. 문서의 셈 예: 1000×1000픽셀 이미지 1,000장은 입력 100만 토큰당 1달러인 표준 등급 모델에서 약 1.30달러, 4달러인 고해상도 등급 모델에서 약 5.18달러이고, 3840×2160픽셀이면 그 모델에서 약 19.14달러다.
- OpenAI의 `detail`은 `low` · `high` · `original` · `auto`이고 생략하면 `auto`다. 문서는 `low`가 `high`보다 늘 적은 토큰을 쓰는 것은 아니라고 적는다. 모델마다 표를 본다.
- 한도는 세 가지가 따로 있다(Anthropic "Vision"의 Request limits).
  - 바이트: 이미지 하나에 10MB(base64로 옮긴 뒤), 요청 전체에 128MB.
  - 픽셀: 이미지 하나에 8000×8000. 한 요청에 이미지가 20장을 넘으면 더 좁은 한도가 모든 이미지에 걸린다. 문서는 어느 변도 3,000픽셀을 넘지 않게 줄이라고 권한다.
  - 장 수: 요청 하나에 600장(문맥 창이 20만 토큰인 모델은 100장).
- 20장을 세는 데에는 다시 보내는 앞 차례의 이미지와 도구 결과 안의 이미지도 든다. 대화가 길어지면 새로 보낸 것이 한 장이어도 이 한도에 닿는다(장애 6).
- 파일 ID로 가리키면 요청의 바이트가 준다. 문서가 말하는 이득은 페이로드의 크기다. 대화 기록의 이미지는 요청마다 문맥에 다시 들어가므로, 같은 이미지에 되풀이해 묻는다면 프롬프트 캐시를 함께 본다. 이미지가 있고 없고가 바뀌면 캐시가 무효가 된다([12편](../12-prompt-and-semantic-caching/2-summary.md) 2절 · Anthropic "Prompt caching").

### 실험: 같은 이미지, 규칙마다의 토큰

문서의 규칙을 코드로 옮겨 이미지 크기 일곱 가지에 돌렸다. 모델을 부르지 않은 셈이다. Anthropic의 줄이는 규칙은 문서의 참조 구현을 그대로 썼다. "타일식"은 기본 85 · 타일 170, "패치식"은 패치 예산 2,500 · 곱수 1.2로 셌다.

(실험, Python 3.12.3 · Linux x86_64, 2026-12-31 — `image_tokens.py`. 문서의 예 일곱과 같은 값이 나오는지 먼저 확인함)

```text
== 같은 이미지, 규칙마다의 토큰 ==
입력                   픽셀       표준 줄인 뒤    토큰       고해상도 줄인 뒤    토큰     타일식    패치식
아이콘            200x200      200x200      64       200x200      64     255     59
정사각 사진        1000x1000    1000x1000   1296      1000x1000   1296     765   1229
풀HD 화면        1920x1080    1456x819    1560      1920x1080   2691    1105   2448
4K 화면         3840x2160    1456x819    1560      2576x1449   4784    1105   2931
A4 130DPI     1075x1520     924x1307   1551      1075x1520   2145    1105   1959
A4 200DPI     1654x2339     924x1307   1551      1624x2296   4756    1105   2974
A4 300DPI     2480x3508     924x1307   1551      1623x2296   4756    1105   2974
```

- 같은 4K 화면이 규칙에 따라 1,105토큰에서 4,784토큰까지다. "이미지 한 장은 몇 토큰"이라는 수는 모델을 말하지 않으면 뜻이 없다.
- 상한이 있다. 표준 등급에서는 풀HD와 4K가 같은 1,560토큰이다. 더 큰 이미지를 보내도 값은 오르지 않고, 보이는 것도 늘지 않는다.
- 풀HD 화면은 1568×882가 아니라 1456×819로 줄었다. 긴 변의 한도가 아니라 **토큰 수의 한도**가 먼저 걸렸다. 문서도 대부분의 사진과 스크린샷에서 최종 크기를 정하는 것은 토큰 한도라고 적는다("Coordinates and bounding boxes").
- 작은 이미지는 거꾸로다. 200×200 아이콘은 패치로 세면 64토큰인데 타일식으로는 255토큰이다. 타일식에는 크기와 상관없는 기본 토큰이 있다.

### 실험: 파일 바이트와 토큰은 따로 움직인다

글이 찬 A4 쪽(1654×2339, 200 DPI)을 형식 · 압축 · 크기만 바꿔 저장했다.

(실험, Python 3.12.3 · Pillow 10.2.0 · Linux x86_64, 2026-12-31 — `bytes_vs_pixels.py`. 토큰은 Anthropic 표준 등급의 규칙)

```text
저장                         픽셀    파일 KB  base64 KB      줄인 뒤(표준)    토큰
PNG 원본              1654x2339      280        373     924x1307   1551
JPEG q90            1654x2339      897       1195     924x1307   1551
JPEG q20            1654x2339      302        402     924x1307   1551
PNG 미리 줄임            924x1307      604        806     924x1307   1551
JPEG q90 미리 줄임       924x1307      385        513     924x1307   1551
```

- 파일은 280KB에서 897KB까지 세 배가 넘게 갈리는데 토큰은 다섯 줄 모두 1,551이다. 압축은 **요청의 크기와 전송 시간**을 줄이고, 토큰은 줄이지 않는다.
- 미리 줄인다고 파일이 늘 작아지지도 않는다. 글만 있는 쪽은 줄이는 동안 글자 가장자리에 회색이 생겨 PNG가 오히려 커졌다(280 → 604KB).
- base64는 바이트를 3분의 4배로 늘린다. 이미지 하나의 바이트 한도는 이 늘어난 크기에 걸린다.
- 강한 JPEG 압축은 값을 아끼지 못하면서 글씨를 해칠 수 있다. Anthropic 문서는 손실 압축의 흔적이 모델의 성능을 떨어뜨릴 수 있고 강한 JPEG 압축은 글을 읽기 어렵게 만든다고 적는다.

### 3. 해상도 — 줄어들면 작은 글씨가 먼저 사라진다

```text
 A4 한 쪽을 스캔한 해상도        표준 등급이 보는 크기          고해상도 등급이 보는 크기
 100 DPI   827×1169         827×1169   (100 DPI)          827×1169  (100 DPI)
 150 DPI  1240×1754         924×1307   (112 DPI)         1240×1754  (150 DPI)
 300 DPI  2481×3507         924×1306   (112 DPI)         1624×2296  (196 DPI)
 600 DPI  4962×7014         924×1306   (112 DPI)         1624×2296  (196 DPI)
                            └─ 스캔을 올려도 여기서 멈춘다 ─┘
```

- 그림의 수는 실험 A의 스크립트가 같은 규칙으로 낸 것이다. *DPI(dots per inch)*는 1인치에 들어가는 점의 수다. 괄호의 값은 줄인 뒤의 가로 픽셀을 A4의 가로 8.27인치로 나눈 것이다.
- 줄이는 것은 서버다. 오류도 경고도 없다. 그래서 **스캔 해상도를 올려도 모델이 보는 해상도는 상한에서 멈춘다.** 표준 등급에서 A4 한 쪽은 112 DPI쯤이 끝이다.
- 제공자 문서가 적는 한계도 같은 쪽을 가리킨다.
  - Anthropic: 품질이 낮거나 돌아가 있거나 200픽셀 아래로 아주 작은 이미지에서 틀리거나 지어낼 수 있다. 많은 작은 물체의 수 세기와 좌표는 어림이다.
  - OpenAI: 작은 글씨는 이미지 안의 글을 키우라고 적는다. 돌아가거나 뒤집힌 글과 이미지를 잘못 읽을 수 있고, 일본어 · 한국어처럼 라틴 문자가 아닌 글이 든 이미지에서는 성능이 최적이 아닐 수 있다고 적는다.
  - Gemini: 해상도 단계를 올리면 작은 글씨와 세부를 더 잘 읽지만 토큰과 지연이 는다. PDF는 `medium`에서 품질이 대체로 포화하고 `high`로 올려도 표준 문서의 글자 읽기는 거의 나아지지 않는다고 적는다.
- 해상도를 되찾는 길은 픽셀을 더 보내는 것이 아니라 **한 패치가 덮는 종이의 넓이를 줄이는** 것이다.
  - 오려 보낸다. 필요한 영역만 잘라 보내면 같은 토큰으로 글자가 더 크게 들어간다(실험 D).
  - 나눠 보낸다. A4 300 DPI 쪽을 위아래 절반으로 나누면 표준 등급에서 각 절반이 158 DPI로 들어가고 토큰은 1,551 × 2가 된다(실험 A의 마지막 줄).
  - 등급이나 단계를 올린다. 고해상도 등급의 모델, OpenAI의 `detail: "original"`, Gemini의 `media_resolution`이 그 조절 수단이다. 토큰이 함께 오른다.
- 미리 줄여 보내면 얻는 것이 둘 있다. 전송이 빨라지고, 모델이 돌려준 좌표가 내가 가진 이미지에 그대로 맞는다. Anthropic 문서는 지연을 줄이려면 올리기 전에 줄이라고 권하고, 큰 이미지를 말없이 줄이는 대신 오류로 거절하게 하는 설정(`transformations`)도 둔다.

### 실험: 같은 쪽을 줄여 가며 읽히기

무작위 코드 12개(`XDBU-FAMR` 꼴, 16픽셀 고정폭 글꼴)를 적은 896×1288 이미지를 만들고, 크기만 줄여 로컬 비전 모델에 "코드를 인쇄된 그대로 한 줄에 하나씩 적어라"고 시켰다. 마지막 줄은 코드가 있는 왼쪽 열만 오린 뒤 넷째 줄과 비슷한 토큰이 되게 줄인 것이다.

(실험, llama.cpp b13876(`6ea86e84`) CPU 빌드 `-ngl 0 --threads 8` · Qwen2.5-VL 3B `Q4_K_M` + mmproj `Q8_0` · Python 3.12.3 · Pillow 10.2.0 · Linux x86_64, 2026-12-31 — `temperature 0`. 세 번 돌려 수는 같음)

```text
코드 12개: XDBU-FAMR T5ZT-E492 Y3R3-LH9P UM9W-LA29 JP4Z-P9SC R7U6-FRVP LMER-Z5B2 Y9LS-FG7P QYKJ-MF8T TUAV-DVC9 F2HV-42MT WNJU-65GM
글만 보낸 프롬프트: 35 토큰
보낸 이미지                 PNG KB  prompt_tokens   이미지 몫  w*h/784   맞게 읽은 코드 틀리게 쓴 코드
전체 896x1288                30           1509    1474     1472     12/12         0
전체 672x966                 36            853     818      828     12/12         0
전체 448x644                 21            405     370      368     12/12         0
전체 314x451                 13            213     178      181      1/12        10
    틀리게 쓴 코드: 18FM-LA29 3P4Z-P95C F29H-429M LMER-Z502
전체 224x322                  8            133      98       92      0/12         0
글자 열만 오려 195x722           23            219     184      180     10/12         2
    틀리게 쓴 코드: DBJU-FAMR JP4Z-P95C
```

- **토큰은 픽셀을 따라간다.** 이미지 몫(`prompt_tokens`에서 글만 보낸 35토큰을 뺀 값)이 `가로 × 세로 ÷ 784`와 거의 같다. 이 모델도 28픽셀 네모 하나를 토큰 하나로 센다. PNG 파일 크기와는 상관이 없다(30KB가 1,474토큰, 36KB가 818토큰).
- **정확도는 서서히 줄지 않고 어느 크기에서 급락한다.** 448×644까지 12개를 다 읽다가 314×451에서 1개가 됐다. 글꼴 크기가 16 → 8 → 5.6픽셀로 줄어든 자리다.
- **틀릴 때 조용하다.** 314×451에서 모델은 "읽을 수 없다"고 하지 않고 꼴이 맞는 코드 열 개를 적었다. `LMER-Z5B2`를 `LMER-Z502`로 적는 식이다. HTTP 200이고 형식 검사도 지난다. 224×322에서는 줄 번호만 적고 코드를 적지 않았다.
- **오리면 같은 값으로 더 읽는다.** 쪽 전체를 178토큰으로 줄이면 1개, 코드가 있는 열만 오려 184토큰으로 보내면 10개다. 그래도 2개는 틀렸다.
- 작은 모델(3B) 하나와 이미지 하나의 관찰이다. 급락하는 크기는 모델 · 글꼴 · 언어마다 다르다. "이 해상도면 읽힌다"를 가정하지 말고 자기 문서로 재라는 근거로만 쓴다. 틀리게 쓴 코드의 글자는 서버를 띄운 뒤 첫 실행에서 한 글자 달랐다(`F29N` / `F29H`).

### 4. PDF는 그리기 명령이다 — 글 층 · 읽는 차례 · 스캔본

```text
 PDF 쪽의 내용 스트림(실험 C의 two-column.pdf 에서)
   BT /F1 11 Tf  60 760 Td (Refund policy) Tj ET        ← "이 좌표에 이 글자를 그려라"
   BT /F1 11 Tf 320 760 Td (Shipping policy) Tj ET      ← 단 · 문단 · 표라는 말은 없다
   BT /F1 11 Tf  60 744 Td (Refunds are issued within 14 days) Tj ET
   …
 뽑는 도구가 하는 일: 좌표를 보고 줄 · 단 · 읽는 차례를 **짐작한다**
```

- PDF의 쪽은 글자를 어느 좌표에 그릴지 적은 명령의 열이다. 문단 · 단 · 표의 칸 같은 구조는 기본으로 들어 있지 않다. 그래서 글 뽑기는 복원이고, 세 자리에서 깨진다.
- **글자 ↔ 유니코드.** ISO 32000-1은 글꼴이 표준 인코딩을 쓰지 않으면 글리프는 그릴 수 있어도 추가 정보 없이는 유니코드로 바꿀 수 없다고 적는다. 그 정보가 글꼴 사전의 `ToUnicode` 항목이다(9.10.1). 표준의 한 예는 이 항목이 없으면 글리프가 무엇을 뜻하는지 알 길이 없다고 적는다. 화면에는 멀쩡히 보이는데 뽑은 글은 쓸 수 없는 경우다.
- **읽는 차례.** 같은 표준은 내용 스트림에 그려진 차례(page content order)와 논리 구조의 차례가 "logically distinct"이고 같을 수도 다를 수도 있다고 적는다(14.8.2.3.1). 두 단 쪽을 줄마다 왼쪽 · 오른쪽으로 번갈아 그린 파일에서 그린 차례대로 뽑으면 두 단이 한 줄에 섞인다.
- **글 층이 없는 쪽.** 스캔한 PDF는 쪽마다 사진 한 장이다. 뽑을 글자가 없다. 글로 만들려면 *OCR(optical character recognition, 광학 문자 인식)* 이나 비전 모델이 필요하다.
- poppler의 `pdftotext`는 이 짐작을 세 방식으로 한다(매뉴얼 페이지 24.02.0). 기본은 단 · 하이픈 같은 물리적 배치를 "undo"해 읽는 차례로 내고, `-layout`은 원래 배치를 되도록 지키고, `-raw`는 내용 스트림의 차례를 지킨다. 매뉴얼은 `-raw`를 더는 권하지 않는다고 적는다.

### 실험: 같은 PDF를 세 방식으로 뽑기

PDF 셋을 손으로 만들었다. `two-column.pdf`는 두 단을 줄마다 번갈아 그린 쪽, `table.pdf`는 빈 칸이 둘 있는 표, `scanned.pdf`는 첫 파일을 150 DPI 이미지로 만들어 그 이미지만 담은 PDF다.

(실험, poppler `pdftotext` · `pdftoppm` · `pdffonts` 24.02.0 · Python 3.12.3 · Pillow 10.2.0 · Linux x86_64, 2026-12-31 — `make_pdf.py` · `run_c.sh`. 출력의 빈 줄은 뺌)

```text
== two-column.pdf  pdftotext -raw ==
Refund policy Shipping policy
Refunds are issued within 14 days Orders ship within 2 business days.
of the delivery date. Opened items Express orders placed before noon
are refunded at 80 percent of the ship the same day. Remote areas
price paid. add 3 days.
== two-column.pdf  pdftotext -layout ==
Refund policy                        Shipping policy
Refunds are issued within 14 days    Orders ship within 2 business days.
of the delivery date. Opened items   Express orders placed before noon
are refunded at 80 percent of the    ship the same day. Remote areas
price paid.                          add 3 days.
== table.pdf  pdftotext  ==
Plans (USD per month)
Plan
Seats
Storage
Price
Basic
5
10 GB
12
100 GB
49
Team
Scale
200
199
== table.pdf  pdftotext -layout ==
Plans (USD per month)
Plan              Seats   Storage   Price
Basic             5       10 GB     12
Team                      100 GB    49
Scale             200               199
== scanned.pdf ==
pdffonts 가 찾은 글꼴 수: 0
pdftotext 가 뽑은 글자 수(공백 · 쪽 나눔 빼고): 0
two-column.pdf 에서 뽑은 글자 수(같은 셈): 214
파일 크기: two-column.pdf 1146 바이트 · scanned.pdf 60910 바이트
```

- 두 단 쪽은 기본 방식에서만 바르게 나왔다(왼쪽 단 다섯 줄 뒤에 오른쪽 단 다섯 줄 — 출력은 줄였다). `-raw`와 `-layout`은 두 단을 한 줄에 놓는다. 이 줄을 그대로 청크로 자르면 "Refunds are issued within 14 days Orders ship within 2 business days."가 한 문장처럼 들어간다.
- 표는 거꾸로다. 기본 방식은 칸을 한 줄에 하나씩 쏟아 냈고, 빈 칸은 자취가 없다. `Team` 줄은 `100 GB` · `49`가 이름보다 먼저 나왔고, `Scale` 아래의 `200` · `199`는 어느 열의 값인지 알 수 없다. `-layout`은 공백으로 열을 지켜 빈 칸이 보인다.
- 그래서 **한 방식이 모든 쪽에 맞지 않는다.** 단이 있는 글에 맞는 방식이 표를 깨고, 표에 맞는 방식이 단을 섞는다.
- 스캔본은 오류 없이 **글자 0개**다. 파일은 53배 큰데 글꼴이 하나도 없다. 뽑는 단계가 "성공"으로 끝나므로 색인에는 빈 문서가 들어간다(장애 4).

### 5. PDF를 통째로 줄 때 제공자가 하는 일

| 제공자 | 쪽마다 모델에 가는 것 | 쪽 이미지의 토큰 | 한도 |
|---|---|---|---|
| Anthropic | 쪽 이미지 + 뽑은 글 | 쪽마다 최대 1,568(모든 모델에서 표준 등급의 한도로 맞춘다). 글은 쪽마다 보통 1,500 – 3,000토큰 | 요청 128MB · 600쪽(문맥 창이 100만 토큰보다 작으면 100쪽) · 암호가 걸린 파일은 안 됨 |
| OpenAI(Responses) | 쪽 이미지 + 뽑은 글 | `detail`(`low` · `high` · `auto`)이 정한다. `auto`는 GPT-5.6 이후 모델에서 `high` | 파일마다 50MB 미만 · 요청의 파일 합도 50MB |
| Gemini(3 · 4 계열) | 쪽 이미지(2메가픽셀 · 288 DPI로 그린다). 글 층을 함께 보낼지는 모델과 `content_layers`가 정한다 | `low` 약 280 · `medium`(기본) 약 560 · `high` 약 1,120 | 파일 50MB · PDF 1,000쪽 |

- 표는 2026-12-31에 받은 문서의 것이다(Anthropic "PDF support" · OpenAI "File inputs" · Google "Document understanding"). 세 곳 모두 쪽을 이미지로 만들어 모델에 준다. 그래서 표와 도표를 물을 수 있고, 쪽마다 이미지 토큰이 든다.
- 쪽수가 곧 토큰이다. Anthropic의 수로 어림하면 100쪽 PDF는 이미지만으로 최대 156,800토큰이고 글이 15만 – 30만 토큰쯤 더해진다(위 표의 수를 곱한 값). 문서도 작은 글꼴 · 복잡한 표 · 그림이 많은 PDF는 쪽 한도보다 먼저 문맥 창을 채울 수 있다고 적는다.
- 이 값은 **질문할 때마다** 든다. 같은 PDF에 여러 번 묻는다면 프롬프트 캐시가 첫째 수단이다(Anthropic "PDF support"의 Use prompt caching).
- PDF의 쪽 이미지는 서버가 정한 크기로 만들어진다. 작은 글씨가 문제면 제공자의 단계를 올리거나, 쪽을 직접 이미지로 만들어 오려 보낸다(3절).
- 스캔본은 통째로 주면 읽힌다. 쪽 이미지가 가기 때문이다. 다만 출처 표기는 다르다. Anthropic 문서는 모델이 글은 인용할 수 있지만 이미지는 인용할 수 없어서, 뽑을 글이 없는 스캔 PDF는 인용하지 못한다고 적는다("Citations").

### 6. RAG로 넘기는 세 길

```text
 (가) 글 층 뽑기         PDF ─► 글 뽑기 ─► 청킹 ─► 글 임베딩 ─► 색인            질문 때: 글 청크
 (나) 수집 때 옮겨 적기   PDF ─► 쪽 이미지 ─► 모델이 마크다운으로(표 · 도표 설명 포함) ─► 청킹 ─► 색인   질문 때: 글 청크
 (다) 쪽 이미지를 색인    PDF ─► 쪽 이미지 ─► 이미지 임베딩 ─► 색인                   질문 때: 쪽 이미지
```

| 길 | 모델 값을 치르는 때 | 표 · 도표 | 조용히 틀리는 자리 |
|---|---|---|---|
| (가) 글 층 뽑기 | 없음(뽑기는 코드) | 도표는 사라지고 표는 깨질 수 있다 | 읽는 차례 · 빈 칸 · 스캔본의 0글자(실험 C) |
| (나) 수집 때 옮겨 적기 | 쪽마다 한 번(문서가 바뀔 때) | 글로 남는다 | 모델의 오독이 색인에 굳는다(실험 D) |
| (다) 쪽 이미지를 색인 | 질문마다(쪽 이미지 토큰) | 원본 그대로 본다 | 해상도 상한 · 인용할 글이 없다 |

- (다)의 근거는 ColPali 논문이다. 저자들은 글을 뽑는 색인 과정이 "lengthy and brittle"하다고 적고, 문서 쪽의 이미지를 바로 임베딩해 검색하는 방식을 내놓았다(초록).
- 셋은 섞어 쓴다. 쪽마다 고르는 기준은 뽑힌 글자 수와 표 · 도표가 있는가다(적용 2의 코드).
- (나)에서는 모델이 옮겨 적은 글을 글 층과 견준다. 글 층이 있는 쪽이면 옮겨 적은 수 · 코드가 글 층에도 있는지 문자열로 확인할 수 있다. 글 층이 없는 스캔본은 확인할 상대가 없으므로 표본을 사람이 본다.
- 어느 길이든 청크에 **쪽 번호와 문서 ID**를 싣는다. 출처를 쪽으로 돌려줄 수 있어야 하고([15편](../15-rag-pipeline/2-summary.md) 4절), 틀린 답을 뽑기 단계로 귀속할 수 있어야 한다([33편](../33-rag-evaluation/2-summary.md)).

## 쓰이는 자료구조·알고리즘

| 구조·알고리즘 | 쓰임 | 이어지는 노트 |
|---|---|---|
| 격자로 자르기(패치) + 올림 나눗셈 | 시각 토큰 수 = `⌈가로/28⌉ × ⌈세로/28⌉` | 2절, [04편](../04-tokenization-and-token-cost/2-summary.md) 4절 |
| 이분 탐색 | 한도 안에서 가장 큰 크기 찾기(문서의 참조 구현) | 실험 A, 적용 2 |
| 좌표로 묶기(줄 · 단 · 칸의 복원) | PDF 글 뽑기의 읽는 차례 | 4절, 실험 C |
| 문자 코드 → 유니코드 사상표(`ToUnicode`) | 뽑은 글이 깨지는가 | 4절 |
| 접두 일치 캐시 | 같은 이미지 · PDF에 되풀이해 묻기 | [12편](../12-prompt-and-semantic-caching/2-summary.md) 2절 |

## 적용 — 풀어나가는 법

### 1. 증상에서 원인으로

| 증상 | 먼저 볼 것 | 원인 후보 | 절 |
|---|---|---|---|
| 이미지 입력 비용이 모델 교체 뒤 뛰었다 | 사용량의 입력 토큰 · 모델의 해상도 등급 | 같은 이미지가 더 많은 토큰으로 세진다 | 2 |
| 작은 글씨 · 숫자를 그럴듯하게 틀린다 | 보낸 이미지의 픽셀과 줄인 뒤의 크기 | 서버가 줄였다 · 글자 높이가 모자란다 | 3 |
| 좌표가 조금씩 어긋난다 | 좌표를 나눈 기준이 원본인가 줄인 뒤인가 | 토큰 한도 때문에 줄었다 | 2 · 3 |
| 이미지가 많은 대화에서 400 | 요청의 이미지 수 · 가장 큰 변 | 20장을 넘어 좁은 픽셀 한도가 걸렸다 | 2 |
| 뽑은 글에서 두 문단이 섞인다 | 뽑는 방식 · 쪽의 단 수 | 읽는 차례의 짐작이 틀렸다 | 4 |
| 어떤 PDF만 검색에 안 걸린다 | 문서마다 뽑힌 글자 수 | 글 층이 없는 스캔본 | 4 |
| 표의 값이 옆 칸 것으로 나온다 | 뽑은 글에서 그 표 | 빈 칸이 사라졌다 | 4 |
| PDF를 넣은 요청이 문맥 초과 | 쪽수 × (이미지 + 글 토큰) | 쪽마다 이미지 토큰이 든다 | 5 |

### 2. 보내기 전에 크기와 값을 세고, 쪽마다 길을 고른다 (Java 21)

```java
record Size(int width, int height) {
    int tokens() {                       // 28px 패치 하나 = 시각 토큰 하나
        return ceilDiv(width, 28) * ceilDiv(height, 28);
    }
}

record Tier(int maxEdge, int maxTokens) {
    static final Tier STANDARD = new Tier(1568, 1568);
    static final Tier HIGH = new Tier(2576, 4784);

    boolean fits(Size size) {
        return ceilDiv(size.width(), 28) * 28 <= maxEdge
                && ceilDiv(size.height(), 28) * 28 <= maxEdge
                && size.tokens() <= maxTokens;
    }

    Size resized(Size size) {            // 긴 변을 이분 탐색해 한도 안의 가장 큰 크기를 찾는다
        if (fits(size)) return size;
        if (size.height() > size.width()) {
            Size turned = resized(new Size(size.height(), size.width()));
            return new Size(turned.height(), turned.width());
        }
        double aspect = (double) size.width() / size.height();
        int low = 1, high = size.width();
        while (low + 1 < high) {
            int middle = (low + high) / 2;
            if (fits(new Size(middle, Math.max((int) Math.rint(middle / aspect), 1)))) low = middle;
            else high = middle;
        }
        return new Size(low, Math.max((int) Math.rint(low / aspect), 1));
    }
}

enum Route { TEXT_ONLY, TEXT_AND_IMAGE, IMAGE_ONLY }

record Page(int number, int extractedChars, boolean hasTableOrFigure) {
    Route route() {
        if (extractedChars == 0) return Route.IMAGE_ONLY;          // 글 층이 없다: 스캔본
        return hasTableOrFigure ? Route.TEXT_AND_IMAGE : Route.TEXT_ONLY;
    }
}
```

(실험, JDK 21.0.5 temurin, 2026-12-31 — `ImageBudget.java`. `resized`는 Anthropic 문서의 참조 구현을 옮긴 것이고 실험 A와 같은 값을 낸다)

```text
A4 300DPI 2480x3508 -> 표준 924x1307 · 고해상도 1623x2296
A4 쪽 이미지 1551토큰 x 100쪽 = 155100토큰 -> 입력 100만 토큰당 4달러면 $0.62, 질문 50개에 다시 보내면 $31.02
쪽 1: 뽑힌 글자 2140, 표 · 그림 없음 -> TEXT_ONLY
쪽 2: 뽑힌 글자 1830, 표 · 그림 있음 -> TEXT_AND_IMAGE
쪽 3: 뽑힌 글자 0, 표 · 그림 없음 -> IMAGE_ONLY
쪽 4: 뽑힌 글자 96, 표 · 그림 있음 -> TEXT_AND_IMAGE
이미지로 보내는 쪽의 토큰: 4653 (네 쪽 모두 이미지로 보내면 6204)
```

- 보내기 전에 줄인 뒤의 크기와 토큰을 알 수 있다. 규칙이 문서에 있기 때문이다. 정확한 값은 응답의 사용량이나 토큰 세기 API로 확인한다(Anthropic 문서는 이미지와 PDF를 base64로 보내 셀 수 있다고 적는다).
- 100쪽의 이미지 값은 한 번에 0.62달러지만 질문 50개에 되풀이해 보내면 31달러다(요율은 2절 문서의 예에 나온 값). 비싼 것은 한 장이 아니라 **되풀이**다.
- 쪽마다 길을 고르는 규칙은 단순하게 시작한다. 뽑힌 글자가 0이면 이미지로만, 표나 도표가 있으면 글과 이미지를 함께, 나머지는 글만. 쪽 4처럼 글자가 조금만 뽑힌 쪽은 표지나 도표 쪽일 수 있으므로 임계값을 두고 본다(쪽의 네 줄은 설명을 위해 만든 예시).

### 3. 이미지 · 문서 입력을 붙일 때의 순서

1. **모델의 규칙을 적어 둔다.** 해상도 등급이나 `detail` · `media_resolution`의 기본값, 이미지 하나의 토큰 상한, 요청의 바이트 · 픽셀 · 장 수 한도. 모델을 바꿀 때 이 줄을 다시 확인한다.
2. **읽혀야 하는 가장 작은 글자를 잰다.** 원본에서의 픽셀 높이에 줄어드는 비율을 곱한다. 자기 문서 표본에 정답을 달아 해상도별 정확도를 재고(실험 D의 꼴), 급락하는 크기보다 여유 있게 잡는다.
3. **직접 줄이고 오린다.** 서버가 줄이기 전에 한도에 맞게 줄이고, 작은 글씨가 있는 영역은 오려 따로 보낸다. 쪽은 바로 세운다.
4. **뽑은 글을 믿기 전에 센다.** 문서마다 쪽수와 뽑힌 글자 수를 남기고, 쪽당 글자가 0에 가까운 문서를 따로 모은다. 표가 있는 쪽은 열 수가 줄마다 같은지 본다.
5. **모델이 읽은 값은 검증한다.** 코드 · 금액 · 날짜는 형식 검사만으로는 오독을 잡지 못한다(실험 D). 검사 숫자 · 합계 맞추기 · 글 층과의 비교처럼 내용을 보는 검사를 붙인다. 구조를 강제하는 법은 [14편](../14-structured-output-and-tool-calling/2-summary.md).
6. **되풀이를 줄인다.** 같은 문서에 여러 번 묻는다면 캐시를 쓰거나, 수집 때 한 번 글로 옮겨 검색으로 필요한 쪽만 보낸다(6절).

## 장애 시나리오와 대처

### 1. 모델을 바꾼 뒤 이미지 입력 비용이 몇 배가 된다

- 현상: 코드와 이미지는 그대로인데 스크린샷 기능의 입력 비용이 모델을 바꾼 날부터 뛴다.
- 보이는 형태: 요청당 입력 토큰이 많게는 세 배쯤. 오류는 없다.
- 원인: 새 모델이 더 높은 해상도 등급이다. 전에는 1,560토큰으로 줄던 4K 화면이 4,784토큰으로 들어간다(실험 A).
- 대처: 필요한 해상도를 정하고 보내기 전에 그 크기로 줄인다. 이미지 토큰을 사용량에서 따로 집계해 모델 교체 전후를 견준다([23편](../23-llm-observability-and-cost/2-summary.md) 2절).

### 2. 스캔 해상도를 올렸는데 작은 글씨가 여전히 틀린다

- 현상: 영수증 · 운송장의 코드나 금액이 가끔 틀린다. 300 DPI로 다시 스캔해도 같다.
- 보이는 형태: HTTP 200. 값의 꼴은 맞다(자릿수 · 하이픈). 한두 글자가 다르다.
- 원인: 서버가 한도에 맞게 줄인다. 표준 등급에서 A4 한 쪽은 스캔 해상도와 상관없이 112 DPI쯤으로 들어간다. 글자가 몇 픽셀로 줄면 모델은 모른다고 하지 않고 그럴듯한 값을 적는다(실험 D).
- 대처: 필요한 영역을 오려 보내거나 쪽을 나눈다. 해상도 등급 · 단계를 올린다. 읽은 값에 내용 검사를 붙이고, 검사가 없는 값은 사람 확인으로 보낸다.

### 3. 두 단 문서에서 뽑은 글이 섞여 두 규정이 한 답에 나온다

- 현상: "환불은 며칠 안에 되나"에 "영업일 2일"처럼 다른 규정의 수가 섞인 답이 나온다.
- 보이는 형태: 검색된 청크에 서로 다른 절의 문장이 한 줄로 이어져 있다. 출처 표기는 맞는 문서를 가리킨다.
- 원인: 글을 뽑을 때 읽는 차례의 짐작이 틀려 두 단이 한 줄에 놓였다(실험 C의 `-raw` · `-layout`). 청킹은 그 줄을 그대로 잘랐다.
- 대처: 뽑은 글을 쪽 이미지와 나란히 놓고 표본을 본다. 단이 있는 문서는 단을 푸는 방식으로 뽑고, 표가 있는 쪽은 따로 다룬다. 뽑기 도구나 옵션을 바꾸면 다시 색인한다([18편](../18-index-freshness-and-reembedding/2-summary.md)).

### 4. 스캔본 PDF가 빈 문서로 색인돼 검색에 걸리지 않는다

- 현상: 어떤 문서에 대한 질문만 "자료에 없다"고 답한다. 파일은 분명히 올라가 있다.
- 보이는 형태: 수집 작업은 성공으로 끝났다. 그 문서의 청크 수가 0이거나 쪽 번호만 있다.
- 원인: 글 층이 없는 스캔본에서 뽑힌 글자가 0이다. 뽑기는 오류를 내지 않는다(실험 C).
- 대처: 문서마다 쪽당 뽑힌 글자 수를 재고 0에 가까우면 실패로 센다. 그런 쪽은 OCR이나 비전 모델로 옮겨 적는 길로 보낸다(6절의 나). 글자 수 검사를 수집의 품질 검사에 넣는다([data-engineering/10](../../data-engineering/10-data-quality-and-data-observability/2-summary.md)).

### 5. 표의 빈 칸이 사라져 값이 옆 칸의 것으로 읽힌다

- 현상: "Team 요금제의 좌석 수"를 물으면 저장 용량이나 값이 답으로 나온다.
- 보이는 형태: 뽑은 글에서 표가 칸마다 한 줄로 쏟아져 있거나, 빈 칸이 있는 줄만 칸 수가 적다.
- 원인: PDF에는 "빈 칸"이 없다. 그리지 않았을 뿐이다. 읽는 차례로 뽑으면 열의 자리가 사라진다(실험 C).
- 대처: 표가 있는 쪽은 배치를 지키는 방식으로 뽑거나 쪽 이미지를 함께 준다. 청크로 만들 때는 행마다 머리글을 붙인다([15편](../15-rag-pipeline/2-summary.md) 장애 1). 옮겨 적게 할 때는 빈 칸을 빈 칸으로 적으라고 시키고 열 수를 검사한다.

### 6. 대화에 쌓인 스크린샷 때문에 요청이 거절된다

- 현상: 화면을 보며 일하는 에이전트가 수십 걸음 뒤부터 실패한다. 새로 보낸 것은 스크린샷 한 장이다.
- 보이는 형태: 400 `invalid_request_error`. 메시지가 이미지가 많은 요청의 픽셀 한도를 말한다. 또는 요청 크기 초과.
- 원인: 요청마다 대화 기록 전체가 다시 간다. 앞 차례의 이미지와 도구 결과 안의 이미지도 20장에 세지고, 넘으면 더 좁은 픽셀 한도가 모든 이미지에 걸린다(2절).
- 대처: 스크린샷을 보내기 전에 줄인다(문서의 권고는 어느 변도 3,000픽셀 이하). 오래된 이미지를 기록에서 덜어 낸다([29편](../29-context-engineering-and-agent-memory/2-summary.md)). 파일 ID로 가리켜 요청의 바이트를 줄인다.

## 핵심 문장

- 이미지는 패치로 잘려 글과 같은 토큰 열에 들어간다. 토큰 수를 정하는 것은 픽셀 수와 모델의 규칙이고, 파일의 바이트가 아니다.
- 한도를 넘는 이미지는 서버가 말없이 줄인다. 스캔 해상도를 올려도 모델이 보는 해상도는 상한에서 멈추므로, 작은 글씨는 오리거나 나눠서 보낸다.
- 해상도가 모자라면 모델은 모른다고 하지 않고 꼴이 맞는 값을 적는다. 읽은 코드 · 금액에는 내용을 보는 검사를 붙인다.
- PDF는 그리기 명령이다. 글 뽑기는 읽는 차례 · 표의 칸 · 글 층의 유무에서 오류 없이 깨지므로, 쪽당 뽑힌 글자 수를 세고 표본을 쪽 이미지와 견준다.
- PDF를 통째로 주면 쪽마다 이미지 토큰과 글 토큰이 질문할 때마다 든다. 되풀이해 묻는 문서는 캐시하거나, 수집 때 글로 옮겨 필요한 쪽만 보낸다.

## 관련 주제·근거

- 선행
  - [04-tokenization-and-token-cost](../04-tokenization-and-token-cost/2-summary.md) — 토큰 = 비용 · 문맥 한도의 단위
  - [14-structured-output-and-tool-calling](../14-structured-output-and-tool-calling/2-summary.md) — 읽은 값을 구조로 받고 검증하기
- 후속·연결
  - [15-rag-pipeline](../15-rag-pipeline/2-summary.md) — 뽑은 글의 청킹 · 검색 · 출처
  - [12-prompt-and-semantic-caching](../12-prompt-and-semantic-caching/2-summary.md) — 같은 이미지 · PDF에 되풀이해 묻기
  - [18-index-freshness-and-reembedding](../18-index-freshness-and-reembedding/2-summary.md) — 뽑는 방식을 바꾼 뒤의 재색인
  - [22-prompt-injection-and-llm-security](../22-prompt-injection-and-llm-security/2-summary.md) — 이미지 · 문서 속 글도 외부 데이터
  - [23-llm-observability-and-cost](../23-llm-observability-and-cost/2-summary.md) — 토큰 종류별 집계
  - [data-engineering/10-data-quality-and-data-observability](../../data-engineering/10-data-quality-and-data-observability/2-summary.md) — 수집의 품질 검사
- 문서(2026-12-31 열람)
  - Anthropic — "Vision"(보내는 길 셋 · 이미지를 글 앞에 · 한도 · 28픽셀 패치 · 해상도 등급 표 · 셈 예 · 품질 안내 · 한계 · 메타데이터) <https://platform.claude.com/docs/en/build-with-claude/vision> · "Coordinates and bounding boxes"(줄이는 규칙 · 참조 구현 · A4 130 DPI의 예 · `transformations`) <https://platform.claude.com/docs/en/build-with-claude/vision-coordinates> · "PDF support"(쪽 이미지 + 글 · 쪽마다의 토큰 · 한도 · 캐시) <https://platform.claude.com/docs/en/build-with-claude/pdf-support> · "Citations"(이미지와 스캔 PDF는 인용하지 못함) <https://platform.claude.com/docs/en/build-with-claude/citations> · "Prompt caching"(이미지 유무가 바뀌면 무효) <https://platform.claude.com/docs/en/build-with-claude/prompt-caching> · "Token counting"(이미지 · PDF) <https://platform.claude.com/docs/en/build-with-claude/token-counting>
  - OpenAI — "Images and vision"(`detail` · 패치식과 타일식의 규칙 · 곱수 표 · 30,000패치 · 한계) <https://developers.openai.com/api/docs/guides/images-vision> · "File inputs"(PDF는 글 + 쪽 이미지 · PDF의 `detail` · 50MB) <https://developers.openai.com/api/docs/guides/file-inputs>
  - Google — "Media resolution"(단계별 토큰 표 · 권장 설정) <https://ai.google.dev/gemini-api/docs/media-resolution> · "Document understanding"(288 DPI · 쪽마다의 토큰 · `content_layers` · 한도) <https://ai.google.dev/gemini-api/docs/document-processing> · "Image understanding"(Token calculation) <https://ai.google.dev/gemini-api/docs/image-understanding>
  - llama.cpp `docs/multimodal.md`(master `2836c22f`) — `libmtmd` · `--mmproj` <https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal.md>
  - OWASP Top 10 for LLM Applications 2025, LLM01 Prompt Injection — Scenario #7 Multimodal Injection <https://genai.owasp.org/llmrisk/llm01-prompt-injection/>
  - `pdftotext(1)` 매뉴얼 페이지(poppler 24.02.0) — 기본 · `-layout` · `-raw`
- 표준
  - ISO 32000-1:2008(PDF 1.7, Adobe 공개본) — 9.10.1(글 뽑기와 `ToUnicode`) · 14.8.2.3.1(page content order) <https://opensource.adobe.com/dc-acrobat-sdk-docs/pdfstandards/PDF32000_2008.pdf>
- 논문(초록만 열람)
  - Dosovitskiy 외, "An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale"(arXiv 2010.11929, 2020) <https://arxiv.org/abs/2010.11929>
  - Liu 외, "Visual Instruction Tuning"(LLaVA, arXiv 2304.08485, 2023) <https://arxiv.org/abs/2304.08485>
  - Faysse 외, "ColPali: Efficient Document Retrieval with Vision Language Models"(arXiv 2407.01449, 2024) <https://arxiv.org/abs/2407.01449>
- 실험 목록(Python 3.12.3 · Pillow 10.2.0 · poppler 24.02.0 · JDK 21.0.5 · Linux x86_64, 2026-12-31)
  - A. 문서의 규칙으로 이미지 크기 일곱 가지와 A4 스캔 해상도 여섯 가지의 토큰 세기(`image_tokens.py` — 모델 호출 없음)
  - B. 같은 쪽 이미지를 형식 · 압축 · 크기만 바꾼 파일 바이트와 토큰(`bytes_vs_pixels.py`)
  - C. 손으로 만든 PDF 셋(두 단 · 표 · 스캔본)을 `pdftotext`의 세 방식으로 뽑기(`make_pdf.py` · `run_c.sh`)
  - D. 무작위 코드 12개의 이미지를 줄여 가며 로컬 비전 모델에 읽히기(`vision_lab.py` — llama.cpp b13876 `6ea86e84` 배포 바이너리 · CPU · Qwen2.5-VL 3B `Q4_K_M`, 공개 저장소 `ggml-org/Qwen2.5-VL-3B-Instruct-GGUF` 커밋 `5037fcf1`)
  - E. 크기 · 값 · 쪽의 길을 세는 Java 코드(`ImageBudget.java`)
  - 돌리지 않은 것: Anthropic · OpenAI · Gemini API의 호출(실제 청구 토큰 · 줄이기 · 400 오류 · PDF 처리 · 인용 · 캐시), OCR 도구, 쪽 이미지 임베딩 검색. 문서와 논문을 인용했다
