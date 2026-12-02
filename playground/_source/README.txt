playground/_source — study-site 의 원본 항목 데이터

이 폴더는 옛 학습 사이트 study-site(Code Playground)의 항목 데이터를 그대로 보존한 것이다.
study-site 저장소의 data/ 폴더를 바이트까지 같게 복사했다(2026-12-02 · JSON 89개 · 7,347,142바이트 —
갈래 폴더 7개의 JSON 88개와 분류 목록 categories.json). study-site 저장소에서는 이 파일들이
크기 때문에 .gitignore 로 빠져 있어 git 에 없었고, 여기가 git 에 남는 유일한 사본이다.

playground 의 주제 폴더는 이 데이터를 재료로 만들었다. 주제의 metadata.md 「원본」 칸이 가리키는
data/<갈래>/<파일>.json 이 이 폴더의 <갈래>/<파일>.json 이고, 그 칸의 「N번째」는 파일 안 항목의 차례다.

이 폴더의 파일은 고치지 않는다. 주제의 글에서 틀린 곳을 고치더라도 여기는 원본으로 둔다 —
글이 원본과 어디서 갈라졌는지를 나중에 비교할 수 있어야 하기 때문이다.

학습 사이트는 .md 파일만 글로 읽는다. 이 안내를 README.md 가 아니라 README.txt 로 둔 것도 그래서다 —
.md 로 두면 사이트의 목록에 「_source」라는 주제로 떠서, 사이트에서 보이지 않는 JSON 을 가리키는 빈 주제가 된다.
폴더의 안내는 상위의 playground/README.md 에 있다.
