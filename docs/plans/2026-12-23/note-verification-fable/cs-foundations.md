# cs/foundations — 학습 글 검증 기록

- 무엇을: `cs/foundations/` 주제의 파일(`2-summary.md` · `1-question.md` · `3-answer.md` · 있으면 `4-study.md`)을 끝까지 읽어 사실 · 질문과 정답 · 이해 · 최신성 · 설명 구조 · 문장을 보았다.
- 어떻게: 의심되는 사실은 1차 출처를 직접 받아 글자로 대조했다. 받아 둔 원문은 저장소에 싣지 않았다.
- 지킨 것: 절의 제목 · 질문과 정답의 번호와 수 · 파일 목록은 바꾸지 않았다. 질문의 글은 고치지 않았다. 구조를 바꾸는 일은 제안으로만 남겼다.

## 묶음 01 (three-virtues) — 2026-12-31

기준: `origin/main` b7b9fd2e(작업 트리의 머리는 b782cfc3 — 두 머리 사이에 이 주제의 변경은 없다). 검사기 `check_notes.py --all` 은 시작 전 901 PASS / 0 FAIL, 끝난 뒤에도 같다.

대조한 출처:

- Perl 저장소 `cpan/perlfaq/lib/perlglossary.pod`(blead, 2026-12-31 에 받음) — `laziness` · `impatience` · `hubris` 세 항목과 머리의 "derived from the Glossary of Programming Perl, Fourth Edition". <https://github.com/Perl/perl5/blob/blead/cpan/perlfaq/lib/perlglossary.pod>
- Larry Wall, "Diligence, Patience, and Humility"(*Open Sources*, O'Reilly, 1999 — 출판사가 공개한 전문). <https://www.oreilly.com/openbook/opensources/book/larry.html>

### three-virtues

본 것: `2-summary.md` 348줄 · `1-question.md` 33줄 · `3-answer.md` 64줄(합 445줄). `4-study.md` 는 없는 주제다.

| 파일:줄 | 갈래 | 앞 → 뒤 | 근거 | 판정 |
|---|---|---|---|---|
| `2-summary.md`:6 | 이해 | "Wall은 **일부러** 그렇게 골랐다" → "Perl을 만든 래리 월(Larry Wall — 아래에서는 Wall 또는 월)은 **일부러** 그렇게 골랐다" | 글의 첫 문단에 성만 나오고 누구인지는 300줄 뒤의 「한 문단 요약」에야 나온다. 본문은 "Wall"(6 · 45 · 49줄)과 "월"(81줄부터)을 섞어 쓰는데 같은 사람이라는 말이 없었다. | 고침 |
| `2-summary.md`:25 | 이해 | "겨누는 대상을 90도 돌리면" → "겨누는 방향을 90도 돌리면" | 돌리는 것은 대상이 아니라 방향이다. 같은 글 201줄 · 297줄이 "화살의 방향만 90도 돌린다"로 적는다(논리). | 고침 |
| `2-summary.md`:328 | 이해 | "요청 100개 중 99번째로 느린 응답 시간" → "응답 시간을 빠른 순으로 줄 세웠을 때 100개 중 99번째 값(요청의 99%가 이 시간 안에 끝난다)" | "99번째로 느린"은 글자대로 읽으면 느린 쪽에서 99번째, 곧 둘째로 빠른 값이다. 99번째 백분위수의 뜻(값의 99%가 그 아래)과 반대로 읽힌다(논리). | 고침 |
| `2-summary.md`:291 | 문장 | "이 미덕들은 모든 도메인에 맞지 않는다" → "이 미덕들이 모든 도메인에 맞는 것은 아니다" | 앞의 꼴은 "어느 도메인에도 맞지 않는다"로도 읽힌다. 바로 뒤 문장(금융 · 규제 도메인의 예)이 일부 부정임을 보여 준다. | 고침 |
| `1-question.md`:25 | 질문정답 | 제안: 질문 11 의 "'이 세 단어는 정의와 함께 써야만 성립한다'는 비판을 어떻게 방어하는가"를 "이 세 단어가 나쁜 문화를 정당화한다는 비판을 어떻게 방어하는가"로. | 따옴표 안의 문장은 정리 글 289줄에서 비판이 아니라 비판에 대한 답이다(비판은 282줄의 "나쁜 문화를 정당화"). 정답 11 은 방어를 바르게 적고 있어 풀 수는 있다 — 질문의 글이 바뀌면 끝냄이 풀리므로 고치지 않았다. | 제안 |
| `2-summary.md`:27 ~ 32 · 194 ~ 198 | 구조 | 제안: 「한눈에」의 과녁 표와 「핵심 — 같은 충동, 다른 과녁」의 표가 같은 세 줄이다 — 「한눈에」에는 감시견 비유만 두고 표는 「핵심」 절 한 곳에 둔다. | 같은 표가 두 번 나온다(겹침). 절의 내용을 옮기는 일이라 고치지 않았다. | 제안 |
| `2-summary.md`:339 | 사실 | "*Programming Perl* 초판(1991) 서문/용어집에서부터 등장했고" | 초판의 원문을 열지 못했다(공개된 전문이 없다). `cs/engineering-practice/18-engineering-virtues` 도 같은 문장을 확인하지 못한 것으로 적어 두었다. 글을 고치지 않았다. | 확인하지 못함 |
| `2-summary.md`:347 | 사실 | "*Programming Perl* 3판 용어집(607p 부근)" | 3판의 쪽수를 책으로 대조하지 못했다. 글을 고치지 않았다. 덧붙여, 지금의 `perlglossary` 는 머리에 4판 용어집에서 가져왔다고 적는다 — 3판에서 온 옛 판과는 낱말 몇 개가 다르지만 글의 요지 번역에는 영향이 없다. | 확인하지 못함 |

- 대조해 맞은 것: 나태의 요지(81줄 — "go to great effort to reduce overall energy expenditure" · "labor-saving programs that other people will find useful" · "document what you wrote so you don't have to answer so many questions" · "the first great virtue") · 조바심의 요지(119줄 — "The anger you feel when the computer is being lazy" · "don't just react to your needs, but actually anticipate them. Or at least that pretend to" · "second") · 자만심의 요지(156줄 — "Excessive pride, the sort of thing for which Zeus zaps you" · "write (and maintain) programs that other people won't want to say bad things about" · "third") · 공동체의 세 미덕(254줄 — "These are virtues of passion. They are also virtues of an individual. They are not, however, virtues of community. The virtues of community sound like their opposites: diligence, patience, and humility.") · 월의 태도(266줄 — "If you think a single community can't embrace opposing values, then you should spend more time with Perl. After all, there's more than one way to do it.") · 글의 이름과 해(316줄).
- 질문과 정답: 질문 12개와 정답 12개의 번호가 맞고, 정답은 모두 정리 글의 문장에서 나온다. 정답 7 의 "하한선" 풀이는 정리 글에 없는 추론이지만 정답이 스스로 그렇게 밝혀 두었다. 정답 12 의 "근면 · 인내"는 정리 글 291줄의 "성실한 나열 · 보수적인 속도"를 반대짝의 이름으로 옮긴 것이라 어긋나지 않는다.
- 최신성: 시간이 지나 틀릴 문장은 없었다(`perldoc perlglossary` 에 세 항목이 지금도 있다).
- 문장 다듬기: 1줄(위 표의 291줄).
- 갈래별 수: 사실 0 · 질문정답 0(고치지 않고 남긴 제안 하나) · 낡음 0 · 이해 3 · 문장 1 · 구조 제안 1(겹치는 표) · 확인하지 못함 2.
