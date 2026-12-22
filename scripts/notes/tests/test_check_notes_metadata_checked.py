#!/usr/bin/env python3
"""검사기(check_notes.py)의 metadata `확인` 칸 — 내용을 마지막으로 확인한 날.

실행: python3 -m unittest discover -s scripts/notes/tests -v   (저장소 루트에서)

가짜 저장소(test_check_notes_practice.FakeRepository)의 cs 주제 폴더 하나에 metadata.md 를 바꿔 쓰고 `--all` 로 돌린다.

정한 계약(테스트가 고정하는 것):
- `확인` 칸은 없어도 된다(지금의 metadata.md 전부가 그대로 통과).
- 있으면 한 번만, 값은 `—` 또는 `YYYY-MM-DD`(뒤에 ` (…)` 허용) — 기존 초안 · 검수 · 학습 칸과 같은 꼴의 규칙
  (괄호는 없어도 되고, 있으면 안이 비지 않는다 · 없는 날짜는 틀림).
  틀리면 오류 줄 `metadata.md: …` 에 `확인` 과 `YYYY-MM-DD` 가 들어간다.
- 미래의 날짜는 틀림 — 오류 줄에 `확인` 과 `미래`. 오늘은 검사기를 돌린 날이고 시간대 차이로 하루의 여유를 둔다(내일은 통과 · 모레부터 틀림).
- `확인` 은 단계의 차례 규칙("뒤 단계에 날짜가 있으면 오류")에 들지 않는다. 기존 네 칸의 규칙은 그대로.
- 칸의 차례는 보지 않는다(기존 검사도 보지 않는다) · 모르는 칸(예 `메모`)은 지금처럼 오류가 아니다.
- 틀 templates/metadata.md 는 `확인` 칸을 기존 네 칸 뒤에 담고, 그대로 검사를 통과한다.
"""
import datetime
import re
import unittest

from test_check_notes_practice import LEAF, REPOSITORY_ROOT, PracticeTestCase

TEMPLATE_SOURCE = REPOSITORY_ROOT / 'templates' / 'metadata.md'
HEADER = '# metadata\n\n| 항목 | 값 |\n|---|---|\n'


def metadata_text(stage='초안', draft='2026-10-07 (Claude)', review='—', study='—', checked=None, extra_rows=()):
    """단계 · 초안 · 검수 · 학습 네 칸(+ `확인` 칸 · 덧붙일 줄). checked 가 None 이면 `확인` 칸을 두지 않는다."""
    rows = [('단계', stage), ('초안', draft), ('검수', review), ('학습', study)]
    if checked is not None:
        rows.append(('확인', checked))
    rows += list(extra_rows)
    return HEADER + ''.join(f'| {name} | {value} |\n' for name, value in rows)


class CheckedDateTestCase(PracticeTestCase):

    def write_metadata(self, content):
        self.repository.write(f'{LEAF}/metadata.md', content)

    def assert_metadata_rejected(self, *keywords):
        return self.assert_rejected('metadata.md', *keywords)


class TimeZoneSlackTests(CheckedDateTestCase):
    """글은 한국 시각의 날짜로 적고 검사는 UTC 인 CI 에서도 돈다 — 내일까지는 미래로 치지 않고 모레부터 틀림."""

    def test_확인_칸이_내일이면_통과한다(self):
        tomorrow = datetime.date.today() + datetime.timedelta(days=1)
        self.write_metadata(metadata_text(checked=f'{tomorrow.isoformat()} (대조)'))
        self.assert_passes()

    def test_확인_칸이_모레면_미래로_틀림(self):
        day_after_tomorrow = datetime.date.today() + datetime.timedelta(days=2)
        self.write_metadata(metadata_text(checked=f'{day_after_tomorrow.isoformat()} (대조)'))
        self.assert_metadata_rejected('확인', '미래')


# ---------------------------------------------------------------- 1. 칸이 없어도 통과한다

class AbsentFieldTests(CheckedDateTestCase):

    def test_확인_칸이_없는_지금의_metadata_는_통과한다(self):
        self.write_metadata(metadata_text())
        self.assert_passes()

    def test_확인_칸이_없고_단계가_학습까지_찬_metadata_도_통과한다(self):
        self.write_metadata(metadata_text(stage='학습', draft='2026-09-01 (Claude)',
                                          review='2026-09-10 (사람)', study='2026-09-20'))
        self.assert_passes()


# ---------------------------------------------------------------- 2. 꼴이 맞으면 통과

class AcceptedFormTests(CheckedDateTestCase):

    def test_확인_칸이_날짜와_괄호면_통과한다(self):
        self.write_metadata(metadata_text(checked='2026-12-01 (JDK 25 문서)'))
        self.assert_passes()

    def test_확인_칸이_대시면_통과한다(self):
        self.write_metadata(metadata_text(checked='—'))
        self.assert_passes()

    def test_확인_칸의_괄호는_기존_칸처럼_없어도_통과한다(self):
        self.write_metadata(metadata_text(checked='2026-12-01'))
        self.assert_passes()

    def test_확인_칸이_오늘이면_통과한다(self):
        self.write_metadata(metadata_text(checked=f'{datetime.date.today().isoformat()} (오늘)'))
        self.assert_passes()


# ---------------------------------------------------------------- 3. 꼴이 틀리면 실패

class RejectedFormTests(CheckedDateTestCase):

    def test_확인_칸이_날짜가_아니면_틀림(self):
        self.write_metadata(metadata_text(checked='어제 (JDK 문서)'))
        self.assert_metadata_rejected('확인', 'YYYY-MM-DD', '어제')

    def test_확인_칸이_없는_날짜면_틀림(self):
        self.write_metadata(metadata_text(checked='2026-02-30 (JDK 문서)'))
        self.assert_metadata_rejected('확인', 'YYYY-MM-DD', '2026-02-30')

    def test_확인_칸의_날짜_꼴이_다르면_틀림(self):
        self.write_metadata(metadata_text(checked='2026.12.01 (JDK 문서)'))
        self.assert_metadata_rejected('확인', 'YYYY-MM-DD')

    def test_확인_칸의_괄호가_비면_기존_칸처럼_틀림(self):
        self.write_metadata(metadata_text(checked='2026-12-01 ()'))
        self.assert_metadata_rejected('확인', 'YYYY-MM-DD')

    def test_확인_칸이_비면_틀림(self):
        self.write_metadata(metadata_text(checked=''))
        self.assert_metadata_rejected('확인')

    def test_확인_칸이_미래면_틀림(self):
        self.write_metadata(metadata_text(checked='9999-01-01 (JDK 문서)'))
        self.assert_metadata_rejected('확인', '미래', '9999-01-01')

    def test_확인_칸이_두_번이면_기존_칸처럼_틀림(self):
        self.write_metadata(metadata_text(checked='2026-12-01 (JDK 문서)',
                                          extra_rows=[('확인', '2026-12-02 (JDK 문서)')]))
        self.assert_metadata_rejected('확인', '하나')

    def test_단계_차례가_틀린_metadata_에서도_확인_칸의_틀림이_나온다(self):
        """다른 칸의 틀림이 `확인` 의 틀림을 숨기지 않는다(단계 차례의 오류 줄이 함께 나오는지는 정하지 않는다 —
        기존 검사는 꼴의 오류가 있으면 차례를 보지 않는다)."""
        self.write_metadata(metadata_text(stage='초안', review='2026-11-01', checked='9999-01-01'))
        self.assert_metadata_rejected('확인', '미래')


# ---------------------------------------------------------------- 4. 단계의 차례 규칙에 들지 않는다

class StageOrderTests(CheckedDateTestCase):

    def test_단계가_초안이고_검수_학습이_대시여도_확인에_날짜가_있으면_통과한다(self):
        self.write_metadata(metadata_text(stage='초안', checked='2026-12-23 (JDK 25 문서)'))
        self.assert_passes()

    def test_단계가_원고이고_날짜가_모두_대시여도_확인에_날짜가_있으면_통과한다(self):
        self.write_metadata(metadata_text(stage='원고', draft='—', checked='2026-12-23 (JDK 25 문서)'))
        self.assert_passes()

    def test_단계가_확인이면_지금처럼_틀림(self):
        self.write_metadata(metadata_text(stage='확인', checked='2026-12-23'))
        self.assert_metadata_rejected('단계 칸은 원고·초안·검수·학습 중 정확히 하나')

    def test_확인_칸이_있어도_뒤_단계에_날짜가_있으면_지금처럼_틀림(self):
        self.write_metadata(metadata_text(stage='초안', review='2026-11-01 (사람)',
                                          checked='2026-12-23 (JDK 25 문서)'))
        self.assert_metadata_rejected('단계가 초안인데 뒤 단계 검수 날짜가 있음')

    def test_확인_칸이_있어도_현재_단계의_날짜가_대시면_지금처럼_틀림(self):
        self.write_metadata(metadata_text(stage='초안', draft='—', checked='2026-12-23 (JDK 25 문서)'))
        self.assert_metadata_rejected('단계가 초안인데 초안 날짜 칸이 `—`')


# ---------------------------------------------------------------- 5. 칸의 자리 · 모르는 칸

class FieldPlacementTests(CheckedDateTestCase):

    def test_확인_칸이_네_칸_앞에_와도_기존_검사처럼_차례를_보지_않고_통과한다(self):
        content = (HEADER + '| 확인 | 2026-12-23 (JDK 25 문서) |\n| 단계 | 초안 |\n'
                   '| 초안 | 2026-10-07 (Claude) |\n| 검수 | — |\n| 학습 | — |\n')
        self.write_metadata(content)
        self.assert_passes()

    def test_확인_칸이_뒤에_덧붙인_칸들_사이에_있어도_통과한다(self):
        self.write_metadata(metadata_text(extra_rows=[('열쇠', '`java/records`'),
                                                      ('확인', '2026-12-23 (JDK 25 문서)'),
                                                      ('형식', '과제 이식')]))
        self.assert_passes()

    def test_모르는_칸은_지금처럼_오류가_아니다(self):
        self.write_metadata(metadata_text(checked='2026-12-23 (JDK 25 문서)', extra_rows=[('메모', '아무 말')]))
        self.assert_passes()


# ---------------------------------------------------------------- 6. 틀

class TemplateTests(CheckedDateTestCase):

    def test_틀은_확인_칸을_기존_네_칸_뒤에_한_번_담는다(self):
        template = TEMPLATE_SOURCE.read_text(encoding='utf-8')
        names = re.findall(r'^\| (\S+) \| .*? \|\s*$', template, flags=re.M)
        names = [name for name in names if name not in ('항목',)]
        self.assertEqual(names.count('확인'), 1, template)
        self.assertEqual(names[:5], ['단계', '초안', '검수', '학습', '확인'], template)
        self.assertRegex(template, r'(?m)^\| 확인 \| — \|\s*$')

    def test_틀을_그대로_쓴_metadata_는_통과한다(self):
        self.write_metadata(TEMPLATE_SOURCE.read_text(encoding='utf-8'))
        self.assert_passes()


if __name__ == '__main__':
    unittest.main()
