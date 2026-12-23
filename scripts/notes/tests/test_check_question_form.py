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
                                        ('````', '```', '````'), ('   ```', '```java', '   ```')):
            fenced = f'{opening}\n{inner}\n1. 줄\n## 제목\n### 2. 줄\n{closing}'
            with self.subTest(opening=opening):
                # 두 글을 따로 본다 — 둘 다 똑같이 잘못 세면 번호의 짝이 맞아 버린다.
                self.assertEqual([], checker.form_errors(QUESTION.replace('- 무엇인가?', fenced), ANSWER))
                self.assertEqual([], checker.form_errors(QUESTION, ANSWER.replace('본문', fenced)))

    def test_뒤에_백틱이_있는_백틱_줄은_울타리가_아니다(self):
        self.assertEqual([], checker.form_errors(QUESTION.replace('- 무엇인가?', '```코드``` 는 무엇인가?'), ANSWER))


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
