#!/usr/bin/env python3
"""검사기(check_notes.py)의 metadata `확인` 칸 — 내용을 마지막으로 확인한 날.

실행: python3 -m unittest discover -s scripts/notes/tests -v   (저장소 루트에서)

가짜 저장소(test_check_notes_practice.FakeRepository)의 cs 주제 폴더 하나에 metadata.md 를 바꿔 쓰고 `--all` 로 돌린다.

정한 계약(테스트가 고정하는 것):
- `확인` 칸은 없어도 된다(지금의 metadata.md 전부가 그대로 통과).
- 있으면 한 번만, 값은 `—` 또는 `YYYY-MM-DD`(뒤에 ` (…)` 허용) — 기존 초안 · 검수 · 학습 칸과 같은 꼴의 규칙
  (괄호는 없어도 되고, 있으면 안이 비지 않는다 · 없는 날짜는 틀림).
  틀리면 오류 줄 `metadata.md: …` 에 `확인` 과 `YYYY-MM-DD` 가 들어간다.
- 줄의 꼴은 다른 칸과 같다(`| 확인 | 값 |`). `확인` 칸으로 읽히는 줄(앞뒤 공백 · `|` 옆 공백이 달라도) 가운데
  그 꼴이 아닌 줄이 있으면 틀림 — 오류 줄에 `확인` 과 `| 확인 | 값 |`. 꼴이 깨진 줄을 "칸 없음"으로 읽어 통과시키지 않는다.
- 미래의 날짜는 틀림 — 오류 줄에 `확인` 과 `미래`. 오늘은 한국 시각(UTC+9)의 오늘이다 — 글의 날짜는 한국 시각으로 적고,
  검사기를 돌리는 프로세스의 시간대(TZ)와 무관하다. 오늘은 통과 · 내일부터 틀림(여유 없음).
- `확인` 은 단계의 차례 규칙("뒤 단계에 날짜가 있으면 오류")에 들지 않는다. 기존 네 칸의 규칙과 오류 목록은 그대로이고
  (특성 테스트가 bc4f44ba 의 출력과 견준다), `확인` 의 오류는 그 뒤에 덧붙는다 — 단계 칸이 틀린 글에서도 함께 나온다.
- 칸의 차례는 보지 않는다(기존 검사도 보지 않는다) · 모르는 칸(예 `메모`)은 지금처럼 오류가 아니다.
- 틀 templates/metadata.md 는 `확인` 칸을 기존 네 칸 뒤에 담고, 그대로 검사를 통과한다.
"""
import datetime
import importlib.util
import os
import re
import unittest
from unittest import mock

from test_check_notes_practice import CHECKER_SOURCE, LEAF, REPOSITORY_ROOT, PracticeTestCase

TEMPLATE_SOURCE = REPOSITORY_ROOT / 'templates' / 'metadata.md'
HEADER = '# metadata\n\n| 항목 | 값 |\n|---|---|\n'
KOREA_TIME_ZONE = datetime.timezone(datetime.timedelta(hours=9))
FUTURE_LINE = re.compile(r'(?m)^ +metadata\.md: 확인 칸의 날짜가 미래 ')


def korea_today():
    """검사기와 같은 식 — 한국 시각(UTC+9)의 오늘."""
    return datetime.datetime.now(KOREA_TIME_ZONE).date()


def four_rows_and(*raw_lines):
    """바른 네 칸(단계=초안) 뒤에 날것의 줄을 그대로 덧붙인다 — 꼴이 깨진 `확인` 줄을 넣을 때."""
    return metadata_text() + ''.join(line + '\n' for line in raw_lines)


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


class KoreaTodayTests(CheckedDateTestCase):
    """오늘은 한국 시각(UTC+9)의 오늘 — 여유를 두지 않는다. 검사기 프로세스의 TZ 와 무관하다.

    테스트 프로세스와 검사기 프로세스가 자정(한국 시각)을 사이에 두고 날이 갈릴 수 있다. 검사기는 테스트보다 늦게
    오늘을 구하므로 검사기의 오늘 ≥ 테스트의 오늘이다. 그래서
    - "오늘은 통과"는 흔들리지 않는다(검사기의 오늘이 하루 뒤여도 오늘은 미래가 아니다).
    - "내일은 틀림"은 자정을 넘기면 흔들린다(검사기에게 내일이 오늘이 된다). 경계를 바로 보려고 +2일 대신 내일을 쓰고,
      검사기를 돌린 앞뒤의 오늘이 다르면 한 번 더 돌린다 — 두 번 연달아 자정을 넘길 수는 없다.
    """

    def run_with_tomorrow(self):
        for _attempt in range(2):
            today = korea_today()
            tomorrow = today + datetime.timedelta(days=1)
            self.write_metadata(metadata_text(checked=f'{tomorrow.isoformat()} (대조)'))
            return_code, output = self.repository.run_checker()
            if korea_today() == today:
                break
        return return_code, output

    def run_with_today_under(self, time_zone):
        self.write_metadata(metadata_text(checked=f'{korea_today().isoformat()} (대조)'))
        with mock.patch.dict(os.environ, {'TZ': time_zone}):
            return self.repository.run_checker()

    def test_확인_칸이_한국_시각의_오늘이면_통과한다(self):
        self.write_metadata(metadata_text(checked=f'{korea_today().isoformat()} (대조)'))
        self.assert_passes()

    def test_확인_칸이_한국_시각의_어제면_통과한다(self):
        yesterday = korea_today() - datetime.timedelta(days=1)
        self.write_metadata(metadata_text(checked=f'{yesterday.isoformat()} (대조)'))
        self.assert_passes()

    def test_확인_칸이_한국_시각의_내일이면_미래로_틀림(self):
        return_code, output = self.run_with_tomorrow()
        self.assertNotIn('Traceback', output, output)
        self.assertEqual(return_code, 1, output)
        self.assertIn(f'FAIL {LEAF}\n', output, output)
        self.assertRegex(output, FUTURE_LINE, output)

    def test_검사기의_TZ_가_달라도_한국_시각의_오늘은_통과한다(self):
        """TZ=UTC(한국 시각 00~09시에 날이 하루 앞) · Pacific/Kiritimati(UTC+14, 19~24시에 날이 하루 뒤) ·
        지금 시각에서 구한 POSIX TZ(늘 한국 시각의 어제 22~23시) — 마지막 것은 시각과 무관하게 프로세스의
        시간대로 오늘을 구하는 검사기를 잡는다(앞의 둘은 하루 가운데 몇 시간만 날이 갈린다)."""
        korea_hour = datetime.datetime.now(KOREA_TIME_ZONE).hour
        # UTC 기준 7 - korea_hour 시간 앞선 시간대(POSIX TZ 는 부호가 반대) — 현지 시각 = 한국 시각 - (korea_hour + 2)시간
        behind_korea_by_a_day = f'ZZZ{korea_hour - 7:+d}'
        for time_zone in ('UTC', 'Pacific/Kiritimati', behind_korea_by_a_day):
            with self.subTest(time_zone=time_zone):
                return_code, output = self.run_with_today_under(time_zone)
                self.assertNotIn('Traceback', output, output)
                self.assertEqual(return_code, 0, output)
                self.assertRegex(output, r'== \d+ PASS / 0 FAIL', output)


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
        self.write_metadata(metadata_text(checked=f'{korea_today().isoformat()} (오늘)'))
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

    def test_확인_칸의_빈_값이_공백_하나여도_틀림(self):
        self.write_metadata(four_rows_and('| 확인 | |'))
        self.assert_metadata_rejected('확인', '| 확인 | 값 |')

    def test_확인_칸이_미래면_틀림(self):
        self.write_metadata(metadata_text(checked='9999-01-01 (JDK 문서)'))
        self.assert_metadata_rejected('확인', '미래', '9999-01-01')

    def test_확인_칸이_두_번이면_기존_칸처럼_틀림(self):
        self.write_metadata(metadata_text(checked='2026-12-01 (JDK 문서)',
                                          extra_rows=[('확인', '2026-12-02 (JDK 문서)')]))
        self.assert_metadata_rejected('확인', '하나')

    def test_단계_차례가_틀린_metadata_에서_차례의_틀림과_확인_칸의_틀림이_둘_다_나온다(self):
        """`확인` 의 틀림이 기존 단계 차례의 틀림을 가리지 않고, 그 반대도 아니다."""
        self.write_metadata(metadata_text(stage='초안', review='2026-11-01', checked='9999-01-01'))
        self.assert_metadata_rejected('단계가 초안인데 뒤 단계 검수 날짜가 있음')
        self.assert_metadata_rejected('확인', '미래', '9999-01-01')

    def test_단계_칸이_틀린_metadata_에서도_확인_칸의_틀림이_함께_나온다(self):
        self.write_metadata(metadata_text(stage='완료', checked='9999-01-01'))
        self.assert_metadata_rejected('단계 칸은 원고·초안·검수·학습 중 정확히 하나')
        self.assert_metadata_rejected('확인', '미래', '9999-01-01')


# ---------------------------------------------------------------- 3-1. 꼴이 깨진 줄을 "칸 없음"으로 읽지 않는다

class BrokenLineTests(CheckedDateTestCase):
    """엄격한 꼴(`| 확인 | 값 |`)로 읽히지 않는 `확인` 줄 — 칸이 없는 것으로 치면 미래 · 없는 날짜가 그대로 통과한다."""

    def test_꼴이_깨진_확인_줄은_틀림(self):
        broken_lines = {
            '닫는 | 앞에 공백 없음': '| 확인 | 9999-01-01|',
            '빈 값이 공백 하나': '| 확인 | |',
            '이름 뒤 공백 둘': '| 확인  | 9999-01-01 |',
            '앞에 공백': ' | 확인 | 9999-01-01 |',
            '공백 없음': '|확인|2026-13-01|',
            '둘째 | 가 빠짐': '| 확인 9999-01-01 |',
        }
        for description, line in broken_lines.items():
            with self.subTest(description, line=line):
                self.write_metadata(four_rows_and(line))
                self.assert_metadata_rejected('확인', '| 확인 | 값 |')

    def test_바른_확인_줄과_깨진_확인_줄이_함께_있으면_틀림(self):
        self.write_metadata(four_rows_and('| 확인 | 2026-12-01 (JDK 문서) |', '| 확인 | 9999-01-01|'))
        self.assert_metadata_rejected('확인', '| 확인 | 값 |')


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


# ---------------------------------------------------------------- 5-1. 기존 네 칸의 동작은 그대로(특성)

def load_checker():
    specification = importlib.util.spec_from_file_location('check_notes_metadata_checked', CHECKER_SOURCE)
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def rows_text(rows):
    return HEADER + ''.join(f'| {name} | {value} |\n' for name, value in rows)


# `확인` 칸이 없는 metadata 에 대한 bc4f44ba(`확인` 칸 이전)의 metadata_errors 출력 — 그 판의 함수로 한 번 떠서 박았다
# (CI 의 checkout 은 얕아 옛 커밋을 git 으로 꺼낼 수 없다).
CHARACTERIZATION_CASES = {
    '바름': ([('단계', '초안'), ('초안', '2026-10-07 (Claude)'), ('검수', '—'), ('학습', '—')], []),
    '학습까지_바름': ([('단계', '학습'), ('초안', '2026-09-01 (Claude)'), ('검수', '2026-09-10 (사람)'),
                     ('학습', '2026-09-20')], []),
    '초안_칸_없음': ([('단계', '초안'), ('검수', '—'), ('학습', '—')],
                   ['metadata.md: 초안 칸이 정확히 하나가 아님 (0)']),
    '날짜_꼴_틀림': ([('단계', '초안'), ('초안', '2026.10.07'), ('검수', '—'), ('학습', '—')],
                   ['metadata.md: 초안 칸은 `—` 또는 `YYYY-MM-DD` (2026.10.07)']),
    '차례_틀림': ([('단계', '초안'), ('초안', '2026-10-07 (Claude)'), ('검수', '2026-11-01 (사람)'), ('학습', '—')],
                ['metadata.md: 단계가 초안인데 뒤 단계 검수 날짜가 있음']),
    '현재_단계_대시': ([('단계', '검수'), ('초안', '2026-10-07 (Claude)'), ('검수', '—'), ('학습', '—')],
                    ['metadata.md: 단계가 검수인데 검수 날짜 칸이 `—`']),
    '단계_값_틀림': ([('단계', '완료'), ('초안', '2026-10-07 (Claude)'), ('검수', '—'), ('학습', '—')],
                   ["metadata.md: 단계 칸은 원고·초안·검수·학습 중 정확히 하나 (['완료'])"]),
    '꼴_틀림과_차례_틀림': ([('단계', '초안'), ('초안', '2026-02-30'), ('검수', '2026-11-01'), ('학습', '—')],
                        ['metadata.md: 초안 칸은 `—` 또는 `YYYY-MM-DD` (2026-02-30)']),
}


class ExistingFieldsCharacterizationTests(unittest.TestCase):

    def test_확인_칸이_없으면_기존_네_칸의_오류_목록이_고치기_전과_같다(self):
        checker = load_checker()
        for name, (rows, expected_errors) in CHARACTERIZATION_CASES.items():
            with self.subTest(name):
                self.assertEqual(checker.metadata_errors(rows_text(rows)), expected_errors)

    def test_확인_칸이_바르면_기존_네_칸의_오류_목록에_아무것도_더하지_않는다(self):
        checker = load_checker()
        for name, (rows, expected_errors) in CHARACTERIZATION_CASES.items():
            with self.subTest(name):
                content = rows_text(rows + [('확인', '2026-12-01 (JDK 문서)')])
                self.assertEqual(checker.metadata_errors(content), expected_errors)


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
