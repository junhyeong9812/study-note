#!/usr/bin/env python3
"""질문 글의 꼴 검사(check_question_form.py) — 사이트의 퀴즈가 질문 글과 정답 글을 쪼갤 수 있는가.

실행: python3 -m unittest discover -s scripts/notes/tests -v   (저장소 루트에서)

규칙의 정본은 backend `QuizSplitter` 다. 판정은 form_errors 로 직접 보고, 폴더 훑기와 exit code 는 검사기를 임시 폴더의
가짜 저장소로 복사해 돌려서 본다(검사기는 자기 파일 위치에서 저장소 루트를 정한다).
"""
import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECKER_SOURCE = Path(__file__).resolve().parents[1] / 'check_question_form.py'
specification = importlib.util.spec_from_file_location('check_question_form', CHECKER_SOURCE)
checker = importlib.util.module_from_spec(specification)
specification.loader.exec_module(checker)

QUESTION = '# 제목 — 질문\n\n## 질문\n\n1. 첫째 (예측)\n\n- 무엇인가?\n\n2. 둘째 (왜)\n\n## 복습 기록\n'
ANSWER = '# 제목 — 정답\n\n### 1. 첫째\n\n본문\n\n### 2. 둘째\n\n본문\n'


class FormErrorsTests(unittest.TestCase):

    def assert_error(self, question_text, answer_text, *keywords):
        errors = checker.form_errors(question_text, answer_text)
        self.assertEqual(1, len(errors), errors)
        for keyword in keywords:
            self.assertIn(keyword, errors[0])

    def test_번호가_맞으면_오류가_없다(self):
        self.assertEqual([], checker.form_errors(QUESTION, ANSWER))

    def test_0번부터_시작해도_된다(self):
        self.assertEqual([], checker.form_errors(QUESTION.replace('2. ', '0. '), ANSWER.replace('### 2.', '### 0.')))

    def test_질문_절이_없으면_틀림(self):
        self.assert_error(QUESTION.replace('## 질문\n', ''), ANSWER, '`## 질문` 절이 없음')

    def test_질문_절의_이름은_정확히_질문이다(self):
        self.assert_error(QUESTION.replace('## 질문\n', '## 퀴즈\n'), ANSWER, '`## 질문` 절이 없음')

    def test_모든_질문이_제목_꼴이면_번호_질문이_없다(self):
        text = QUESTION.replace('1. 첫째', '### 1. 첫째').replace('2. 둘째', '### 2. 둘째')
        self.assert_error(text, ANSWER, '번호 질문')

    def test_질문_하나만_제목_꼴이면_그_번호의_질문이_없다(self):
        self.assert_error(QUESTION.replace('2. 둘째', '### 2. 둘째'), ANSWER, '질문', '[2]')

    def test_정답이_모자라면_그_번호를_낸다(self):
        self.assert_error(QUESTION, ANSWER.replace('### 2.', '#### 2.'), '정답', '[2]')

    def test_질문의_번호가_겹치면_틀림(self):
        self.assert_error(QUESTION.replace('2. 둘째', '2. 둘째\n2. 또 둘째'), ANSWER, '1-question.md: 겹친 번호 [2]')

    def test_정답의_번호가_겹치면_틀림(self):
        self.assert_error(QUESTION, ANSWER + '\n### 2. 또 둘째\n', '3-answer.md: 겹친 번호 [2]')

    def test_질문_절_밖의_번호_줄은_질문이_아니다(self):
        self.assertEqual([], checker.form_errors(QUESTION + '\n1. 복습한 날\n', ANSWER))

    def test_묶음_제목은_질문_절을_끝내지_않는다(self):
        self.assertEqual([], checker.form_errors(QUESTION.replace('2. 둘째', '### B. 개념\n\n2. 둘째'), ANSWER))

    def test_들여쓴_번호_줄과_빈칸_없는_번호_줄은_질문이_아니다(self):
        self.assertEqual([], checker.form_errors(QUESTION.replace('- 무엇인가?', '  1. 하나\n1.5 배'), ANSWER))

    def test_코드_울타리_안의_번호_줄과_제목은_세지_않는다(self):
        for opening, inner, closing in (('```text', '~~~', '```'), ('~~~', '```', '~~~'),
                                        ('````', '```', '````'), ('   ```', '~~~java', '   ```')):
            fenced = f'{opening}\n{inner}\n1. 줄\n## 제목\n### 2. 줄\n{closing}'
            with self.subTest(opening=opening):
                # 두 글을 따로 본다 — 둘 다 똑같이 잘못 세면 번호의 짝이 맞아 버린다.
                self.assertEqual([], checker.form_errors(QUESTION.replace('- 무엇인가?', fenced), ANSWER))
                self.assertEqual([], checker.form_errors(QUESTION, ANSWER.replace('본문', fenced)))

    def test_뒤에_백틱이_있는_백틱_줄은_울타리가_아니다(self):
        self.assertEqual([], checker.form_errors(QUESTION.replace('- 무엇인가?', '```코드``` 는 무엇인가?'), ANSWER))

    def test_한_단계_제목도_질문_절을_끝낸다(self):
        self.assertEqual([], checker.form_errors(QUESTION.replace('## 복습 기록\n', '# 부록\n\n3. 절 밖의 줄\n'), ANSWER))

    def test_질문_절의_제목은_정확히_두_단계다(self):
        for heading in ('# 질문', '#  질문', '### 질문'):   # 빈칸이 둘이면 앞 두 글자를 뗀 것이 `질문` 이라 단계를 봐야 갈린다
            with self.subTest(heading=heading):
                self.assert_error(QUESTION.replace('## 질문', heading), ANSWER, '`## 질문` 절이 없음')

    def test_샵_뒤에_빈칸이_없으면_제목이_아니다(self):
        # 제목으로 읽으면 질문 절이 끝나 2번이 사라지고, 정답 2의 몸이 비게 된다.
        self.assertEqual([], checker.form_errors(QUESTION.replace('- 무엇인가?', '#태그\n##태그'), ANSWER))
        self.assertEqual([], checker.form_errors(QUESTION, ANSWER.replace('본문', '#태그 하나')))

    def test_닫히지_않은_울타리는_파일과_여는_줄을_낸다(self):
        self.assert_error(QUESTION + '\n```text\n닫지 않음\n', ANSWER, '1-question.md: 13행', '닫히지 않음')
        self.assert_error(QUESTION, ANSWER + '\n```text\n닫지 않음\n', '3-answer.md: 11행', '닫히지 않음')

    def test_더_짧은_줄이나_글이_붙은_줄은_울타리를_닫지_않는다(self):
        for opening, not_closing in (('````', '```'), ('```', '~~~')):
            with self.subTest(opening=opening, not_closing=not_closing):
                self.assert_error(QUESTION, ANSWER + f'\n{opening}\n{not_closing}\n', '닫히지 않음')

    def test_글이_붙은_줄은_울타리를_닫지_않고_안의_여는_줄로_잡힌다(self):
        errors = checker.form_errors(QUESTION, ANSWER + '\n```\n``` 끝\n')
        self.assertEqual(2, len(errors), errors)
        self.assertIn('12행의 여는 울타리가 11행', errors[0])
        self.assertIn('닫히지 않음', errors[1])

    def test_울타리_안에_같은_길이의_여는_줄이_있으면_틀림(self):
        for opening, inner, closing in (('```', '```sql', '```'), ('```text', '```sql', '```'), ('~~~', '~~~ sql', '~~~'),
                                        ('````', '````sql', '````')):
            fenced = f'{opening}\n\n{inner}\nSELECT 1;\n{closing}'
            with self.subTest(opening=opening, inner=inner):
                self.assert_error(QUESTION.replace('- 무엇인가?', fenced), ANSWER, '1-question.md: 9행', '7행에서 연')
                self.assert_error(QUESTION, ANSWER.replace('첫째\n\n본문', f'첫째\n\n{fenced}'), '3-answer.md: 7행', '5행에서 연')

    def test_더_긴_울타리나_다른_글자의_울타리_안의_여는_줄은_된다(self):
        for opening, inner in (('````', '```sql'), ('~~~', '```sql'), ('```', '~~~sql')):
            fenced = f'{opening}\n{inner}\n{opening}'
            with self.subTest(opening=opening, inner=inner):
                self.assertEqual([], checker.form_errors(QUESTION.replace('- 무엇인가?', fenced), ANSWER))

    def test_몸이_빈_정답은_제목에_답이_있어야_한다(self):
        for title in ('', ' 둘째', ' 둘째 (왜)'):
            with self.subTest(title=title):
                self.assert_error(QUESTION, ANSWER.replace('### 2. 둘째\n\n본문', f'### 2.{title}'), '몸이 비었', '[2]')
        self.assertEqual([], checker.form_errors(QUESTION, ANSWER.replace('### 2. 둘째\n\n본문', '### 2. 답은 셋이다')))

    def test_주석만_있는_정답은_빈_정답이다(self):
        text = ANSWER.replace('### 2. 둘째\n\n본문', '### 2. 둘째\n\n<!-- 나중에\n쓴다 -->')
        self.assert_error(QUESTION, text, '몸이 비었', '[2]')

    def test_구분선만_있는_정답은_빈_정답이다(self):
        for line in ('---', '***', '___', ' - - -', '-----  '):
            with self.subTest(line=line):
                self.assert_error(QUESTION, ANSWER.replace('첫째\n\n본문', f'첫째\n\n{line}'), '몸이 비었', '[1]')

    def test_구분선이_아닌_줄은_정답의_몸이다(self):
        for body in ('--', '-*-', '--- 끝', '    ---', '```text\n---\n```'):
            with self.subTest(body=body):
                self.assertEqual([], checker.form_errors(QUESTION, ANSWER.replace('첫째\n\n본문', f'첫째\n\n{body}')))


class DroppedTextTests(unittest.TestCase):
    """쪼갤 때 어느 질문 · 정답에도 들지 않는 글."""

    def assert_dropped(self, question_text, answer_text, *keywords):
        self.assertEqual([], checker.form_errors(question_text, answer_text))   # 번호의 짝은 맞는다 — 짝만 세면 놓친다
        dropped = checker.dropped_text(question_text, answer_text)
        self.assertEqual(1, len(dropped), dropped)
        for keyword in keywords:
            self.assertIn(keyword, dropped[0][1])

    def assert_kept(self, question_text, answer_text):
        self.assertEqual([], checker.dropped_text(question_text, answer_text))

    def test_맞는_글에는_버려지는_글이_없다(self):
        self.assert_kept(QUESTION, ANSWER)

    def test_첫_번호_줄_앞의_코드와_표는_버려진다(self):
        for material in ('```sql\nSELECT 1;\n```', '| 열 |\n|---|\n| 1 |', '### A. 과제\n\n```text\n지문\n```'):
            with self.subTest(material=material):
                self.assert_dropped(QUESTION.replace('1. 첫째', f'{material}\n\n1. 첫째'), ANSWER, '첫 번호 줄 앞')

    def test_첫_번호_줄_앞의_안내_글과_주석은_된다(self):
        for text in ('이 장에는 문제집이 없다.', '<!-- 안내\n\n```text\n보기\n```\n-->', '### A. 과제'):
            with self.subTest(text=text):
                self.assert_kept(QUESTION.replace('1. 첫째', f'{text}\n\n1. 첫째'), ANSWER)

    def test_마지막_질문의_몸_안의_절_제목은_그_아래의_글을_버린다(self):
        for heading in ('## 자료', '# 자료'):
            for text in ('```text\n표\n```', '- 무엇인가?', '### 작은 제목\n\n글'):
                with self.subTest(heading=heading, text=text):
                    self.assert_dropped(QUESTION.replace('## 복습', f'{heading}\n\n{text}\n\n## 복습'), ANSWER, f'`{heading}`', '질문 절을 끝내')

    def test_질문_절_뒤의_정해진_절과_빈_절은_된다(self):
        for section in ('## 실습\n\n### 실습 1. 만들기\n\n글', '## 실행 환경\n\n글', '## 자료\n\n---'):
            with self.subTest(section=section):
                self.assert_kept(QUESTION.replace('## 복습', f'{section}\n\n## 복습'), ANSWER)

    def test_질문_절_밖의_코드는_보지_않는다(self):
        self.assert_kept('# 제목\n\n```text\n그림\n```\n\n' + QUESTION + '\n```text\n그림\n```\n', ANSWER)

    def test_질문의_몸_안의_제목은_그_아래의_글을_버린다(self):
        for heading in ('### 자료', '#### 자료'):
            with self.subTest(heading=heading):
                self.assert_dropped(QUESTION.replace('- 무엇인가?', f'{heading}\n\n- 무엇인가?'), ANSWER, f'`{heading}`')

    def test_마지막_질문의_몸_안의_제목도_잡는다(self):
        self.assert_dropped(QUESTION.replace('2. 둘째 (왜)', '2. 둘째 (왜)\n\n### 자료\n\n- 무엇인가?'), ANSWER, '`### 자료`')

    def test_질문_절이_파일의_끝이어도_잡는다(self):
        self.assert_dropped(QUESTION.replace('## 복습 기록\n', '### 자료\n\n- 무엇인가?\n'), ANSWER, '`### 자료`')

    def test_질문들_사이의_묶음_제목은_된다(self):
        for group in ('### B. 개념', '### B. 개념\n\n<!-- 안내 -->', '### B. 개념\n\n---'):
            with self.subTest(group=group):
                self.assert_kept(QUESTION.replace('2. 둘째', f'{group}\n\n2. 둘째'), ANSWER)

    def test_정답의_몸_안의_번호_없는_제목은_그_아래의_글을_버린다(self):
        for heading in ('# 까닭', '## 까닭', '### 까닭'):
            with self.subTest(heading=heading):
                self.assert_dropped(QUESTION, ANSWER.replace('본문\n\n### 2.', f'본문\n\n{heading}\n\n글\n\n### 2.'),
                                    f'`{heading}`', '1번 정답')

    def test_마지막_정답의_세_단계_제목도_잡는다(self):
        for ending in ('', '\n## 실행 검증\n\n두 번 돌렸다.\n'):
            with self.subTest(ending=ending):
                self.assert_dropped(QUESTION, ANSWER + '\n### 까닭\n\n글\n' + ending, '`### 까닭`', '2번 정답')

    def test_정답들_사이의_묶음_제목과_네_단계_제목은_된다(self):
        for heading in ('### B. 개념', '### B. 개념\n\n---', '## 둘째 묶음', '#### 까닭\n\n글'):
            with self.subTest(heading=heading):
                self.assert_kept(QUESTION, ANSWER.replace('### 2.', f'{heading}\n\n### 2.'))

    def test_빈_묶음_제목_뒤의_맺음_절은_된다(self):
        self.assert_kept(QUESTION, ANSWER + '\n### B. 개념\n\n## 실행 검증\n\n두 번 돌렸다.\n')

    def test_정답_앞의_절과_맺음_절은_된다(self):
        ending = '\n## 실습 정답\n\n### 실습 1. 만들기\n\n글\n\n## 실행 검증\n\n두 번 돌렸다.\n'
        self.assert_kept(QUESTION, ANSWER.replace('### 1.', '## 정답\n\n안내\n\n### 먼저\n\n글\n\n### 1.') + ending)


class CommandTests(unittest.TestCase):

    def setUp(self):
        temporary_directory = tempfile.TemporaryDirectory(prefix='check-question-form-')
        self.addCleanup(temporary_directory.cleanup)
        self.root = Path(temporary_directory.name)
        (self.root / 'scripts' / 'notes').mkdir(parents=True)
        shutil.copy(CHECKER_SOURCE, self.root / 'scripts' / 'notes')
        for root in checker.QUIZ_ROOTS:
            self.add_topic(f'{root}/area/01-topic')

    def add_topic(self, folder, question_text=QUESTION, answer_text=ANSWER):
        directory = self.root / folder
        directory.mkdir(parents=True, exist_ok=True)
        for name, text in (('1-question.md', question_text), ('3-answer.md', answer_text)):
            if text is not None:
                (directory / name).write_text(text, encoding='utf-8')

    def run_checker(self, *arguments):
        completed = subprocess.run(
            [sys.executable, str(self.root / 'scripts' / 'notes' / 'check_question_form.py'), *arguments],
            cwd=self.root, capture_output=True, text=True, encoding='utf-8', timeout=60)
        return completed.returncode, completed.stdout + completed.stderr

    def test_모두_맞으면_0으로_끝나고_뿌리마다_수를_낸다(self):
        code, output = self.run_checker('--all')
        self.assertEqual(0, code, output)
        for root in checker.QUIZ_ROOTS:
            self.assertIn(f'{root} 1 PASS / 0 FAIL', output)

    def test_뿌리마다_틀린_글을_잡는다(self):
        for root in checker.QUIZ_ROOTS:
            with self.subTest(root=root):
                self.add_topic(f'{root}/area/01-topic', QUESTION.replace('1. 첫째', '### 1. 첫째'))
                code, output = self.run_checker('--all')
                self.assertEqual(1, code, output)
                self.assertIn(f'FAIL {root}/area/01-topic\n', output)
                self.add_topic(f'{root}/area/01-topic')

    def test_두_파일_가운데_하나가_없으면_틀림(self):
        self.add_topic('languages/go/syntax/02-no-answer', answer_text=None)
        self.add_topic('languages/go/syntax/03-no-question', question_text=None)
        code, output = self.run_checker('--all')
        self.assertEqual(1, code, output)
        self.assertIn('3-answer.md 없음', output)
        self.assertIn('1-question.md 없음', output)

    KNOWN = 'cs/api-design/22-case-order-point'   # 첫 번호 줄 앞의 코드 1건
    BEFORE_FIRST = QUESTION.replace('1. 첫째', '```text\n지문\n```\n\n1. 첫째')

    def test_버려지는_글은_틀림이고_이미_알려진_폴더에서만_WARN_이다(self):
        self.add_topic(self.KNOWN, self.BEFORE_FIRST)
        for arguments in (['--all'], [self.KNOWN], [f'{self.KNOWN}/'], [str(self.root / self.KNOWN)]):
            with self.subTest(arguments=arguments):
                code, output = self.run_checker(*arguments)
                self.assertEqual(0, code, output)
                self.assertIn('WARN ', output)
        self.add_topic('languages/area/01-topic', self.BEFORE_FIRST)
        code, output = self.run_checker('--all')
        self.assertEqual(1, code, output)
        self.assertIn('FAIL languages/area/01-topic\n', output)

    def test_알려진_폴더도_종류나_건수가_다르면_틀림(self):
        other_kind = QUESTION.replace('2. 둘째', '### 자료\n\n글\n\n2. 둘째')
        more = self.BEFORE_FIRST.replace('1. 첫째', '### A. 과제\n\n| 표 |\n\n1. 첫째')
        both = self.BEFORE_FIRST.replace('2. 둘째', '### 자료\n\n글\n\n2. 둘째')
        for name, text in (('다른 종류', other_kind), ('늘어난 건수', more), ('종류가 더해짐', both)):
            with self.subTest(name=name):
                self.add_topic(self.KNOWN, text)
                code, output = self.run_checker(self.KNOWN)
                self.assertEqual(1, code, output)
                self.assertIn('KNOWN_DROPPED 에 적힌 것', output)

    def test_알려진_폴더를_고치면_목록에서_빼라고_한다(self):
        self.add_topic(self.KNOWN)
        code, output = self.run_checker('--all')
        self.assertEqual(1, code, output)
        self.assertIn('KNOWN_DROPPED 에서 뺀다', output)

    def test_알려진_폴더도_쪼갤_수_없으면_틀림(self):
        self.add_topic(self.KNOWN, self.BEFORE_FIRST.replace('2. 둘째', '### 2. 둘째'))
        code, output = self.run_checker(self.KNOWN)
        self.assertEqual(1, code, output)
        self.assertIn('WARN ', output)   # 버려지는 글은 적힌 그대로다 — 틀린 까닭은 번호의 짝이다

    def test_실습_폴더_안의_글은_보지_않는다(self):
        self.add_topic('languages/area/01-topic/practice/01-problem', '질문 꼴이 아닌 글\n')
        code, output = self.run_checker('--all')
        self.assertEqual(0, code, output)

    def test_주제가_하나도_없는_뿌리는_틀림(self):
        shutil.rmtree(self.root / 'languages')
        code, output = self.run_checker('--all')
        self.assertEqual(1, code, output)
        self.assertIn('FAIL languages', output)

    def test_폴더를_주면_그_폴더만_본다(self):
        self.add_topic('cs/area/02-wrong', '질문 절이 없는 글\n')
        self.assertEqual(0, self.run_checker('cs/area/01-topic')[0])
        self.assertEqual(1, self.run_checker('cs/area/02-wrong')[0])

    def test_인자가_없으면_사용법을_내고_실패한다(self):
        code, output = self.run_checker()
        self.assertEqual(1, code)
        self.assertIn('사용법', output)


if __name__ == '__main__':
    unittest.main()
