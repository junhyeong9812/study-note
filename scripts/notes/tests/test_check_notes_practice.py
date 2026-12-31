#!/usr/bin/env python3
"""검사기(check_notes.py)의 실습 폴더 규칙 — 주제 폴더 안의 `practice/<두 자리 번호>-<이름>/`.

실행: python3 -m unittest discover -s scripts/notes/tests -v   (저장소 루트에서)

테스트는 임시 폴더에 작은 가짜 저장소를 만들고, 검사기 스크립트를 그 저장소의 `scripts/notes/` 로 복사해
`--all` 로 돌린다(검사기는 자기 파일 위치에서 저장소 루트를 정한다 — 복사하면 가짜 저장소가 루트가 된다).

정한 계약(테스트가 고정하는 것):
- 실습 폴더의 틀린 곳은 주제 폴더의 `FAIL <주제 폴더>` 아래 한 줄씩 나온다 — 줄의 꼴은
  `<주제 폴더 기준 경로>: <까닭>`(예: `practice/01-two-sum/practice.json: language 가 목록 밖 (ruby)`).
- 주제 폴더가 아닌 곳의 `practice/` 는 그 `practice` 폴더의 경로(저장소 루트 기준)로 `FAIL <경로>` 가 나온다.
- 까닭에 들어가는 낱말: 없음 → `없음` · 빔 → `비어` · 이름 → `이름` · 칸 → 그 칸의 이름 · JSON 이 아님 → `JSON` ·
  겹침 → `겹` 과 상대 쪽 폴더 이름(`starter` | `solution`) · 링크 → `링크` · 파일 수 → `200` ·
  파일 하나의 크기 → `256KB` · 합 → `2MB` · 인코딩 → `UTF-8` · Python 테스트 파일 → `test_` ·
  폴더 깊이 → `깊이` 와 `32` · 같은 칸 두 번 → 그 칸의 이름과 `두 번` · title 의 제어 문자 → `제어 문자` ·
  대소문자만 다른 경로 → `대소문자`(겹침이면 `겹` 도).
- 폴더 깊이 = `starter/` · `tests/` · `solution/` 아래의 폴더 조각 수(`starter/a/b/file.py` 는 2). 32까지 받는다.
  넘으면 33번째 폴더의 경로로 한 줄만 내고 그 아래로 내려가지 않는다.
- title 의 제어 문자 = 유니코드 범주 `Cc`(U+0000~U+001F · U+007F~U+009F). 보통 공백 · 한글 · 이모지는 받는다.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
CHECKER_SOURCE = REPOSITORY_ROOT / 'scripts' / 'notes' / 'check_notes.py'
GENERATOR_SOURCE = REPOSITORY_ROOT / 'scripts' / 'notes' / 'gen_area_readme.py'

AREA = 'data-structure'
LEAF_NAME = '01-leaf'
LEAF = f'cs/{AREA}/{LEAF_NAME}'
PRACTICE_NAME = '01-two-sum'
PRACTICE = f'practice/{PRACTICE_NAME}'

ONE_KILOBYTE = 1024
FILE_SIZE_LIMIT = 256 * ONE_KILOBYTE
TOTAL_SIZE_LIMIT = 2 * 1024 * ONE_KILOBYTE
FILE_COUNT_LIMIT = 200

SUMMARY_SECTIONS = ['해결하는 문제', '동작·원리', '쓰이는 자료구조·알고리즘', '적용 — 풀어나가는 법',
                    '장애 시나리오와 대처', '핵심 문장', '관련 주제·근거']


def note_files(relative_leaf):
    """지금의 글 규칙을 통과하는 주제 폴더의 네 파일."""
    title_path = relative_leaf.split('cs/', 1)[1]
    questions = '\n'.join(f'{number}. (왜) 질문 {number}' for number in range(1, 7))
    answers = '\n\n'.join(f'### {number}. 답 {number}\n\n답의 본문 {number}.' for number in range(1, 7))
    summary_body = '\n\n'.join(f'## {section}\n\n{section}의 본문.' for section in SUMMARY_SECTIONS)
    return {
        '1-question.md': f'# {title_path} — 질문\n\n## 질문\n\n{questions}\n',
        '2-summary.md': f'# {title_path} — 시험용 주제 — 정리\n\n{summary_body}\n',
        '3-answer.md': f'# {title_path} — 정답\n\n{answers}\n',
        'metadata.md': ('# metadata\n\n| 항목 | 값 |\n|---|---|\n| 단계 | 초안 |\n'
                        '| 초안 | 2026-10-07 (Claude) |\n| 검수 | — |\n| 학습 | — |\n'),
    }


def code_practice_files(language='python'):
    """꼴이 맞는 code 실습 폴더(실습 폴더 기준 경로 → 내용)."""
    return {
        'problem.md': '# 두 수의 합\n\n정수 목록에서 합이 target 인 두 위치를 돌려준다.\n',
        'practice.json': json.dumps({'language': language, 'kind': 'code',
                                     'title': '두 수의 합', 'time_limit_seconds': 30}, ensure_ascii=False),
        'starter/two_sum.py': 'def two_sum(numbers, target):\n    raise NotImplementedError\n',
        'tests/test_two_sum.py': 'from two_sum import two_sum\n\n\ndef test_basic():\n    assert two_sum([2, 7], 9) == (0, 1)\n',
        'solution/two_sum.py': 'def two_sum(numbers, target):\n    return (0, 1)\n',
    }


def design_practice_files():
    """꼴이 맞는 design 실습 폴더(Java — Python 의 test_*.py 규칙이 닿지 않는다)."""
    return {
        'problem.md': '# 주문 API 의 폴더 구조\n\n주문 API 를 층으로 나눈다.\n',
        'practice.json': json.dumps({'language': 'java', 'kind': 'design', 'title': '주문 API 설계',
                                     'time_limit_seconds': 30}, ensure_ascii=False),
        'starter/src/main/java/order/App.java': 'class App {}\n',
        'tests/src/test/java/order/StructureTest.java': 'class StructureTest {}\n',
        'tests/build.gradle': 'plugins { id "java" }\n',
        'solution/src/main/java/order/App.java': 'class App {}\n',
        'solution/src/main/java/order/api/OrderController.java': 'class OrderController {}\n',
    }


class FakeRepository:
    """임시 폴더의 가짜 글 저장소 — 검사기 · 생성기를 복사해 둔다."""

    def __init__(self, test_case):
        self.temporary_directory = tempfile.mkdtemp(prefix='check-notes-practice-')
        self.root = Path(self.temporary_directory) / 'repository'
        self.outside = Path(self.temporary_directory) / 'outside'
        self.outside.mkdir(parents=True)
        (self.root / 'scripts' / 'notes').mkdir(parents=True)
        shutil.copy(CHECKER_SOURCE, self.root / 'scripts' / 'notes' / 'check_notes.py')
        shutil.copy(GENERATOR_SOURCE, self.root / 'scripts' / 'notes' / 'gen_area_readme.py')
        test_case.addCleanup(self.remove)

    def remove(self):
        for directory_path, directory_names, file_names in os.walk(self.temporary_directory):
            for name in directory_names + file_names:
                full_path = os.path.join(directory_path, name)
                if not os.path.islink(full_path):
                    os.chmod(full_path, 0o755)
        shutil.rmtree(self.temporary_directory, ignore_errors=True)

    def write(self, relative_path, content):
        target = self.root / relative_path
        target.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            target.write_bytes(content)
        else:
            target.write_text(content, encoding='utf-8')
        return target

    def add_leaf(self, relative_leaf=LEAF):
        for name, content in note_files(relative_leaf).items():
            self.write(f'{relative_leaf}/{name}', content)

    def add_practice(self, files, relative_leaf=LEAF, practice_name=PRACTICE_NAME):
        for relative_path, content in files.items():
            self.write(f'{relative_leaf}/practice/{practice_name}/{relative_path}', content)
        return self.root / relative_leaf / 'practice' / practice_name

    def run_checker(self, *arguments):
        environment = dict(os.environ, PYTHONIOENCODING='utf-8')
        completed = subprocess.run(
            [sys.executable, str(self.root / 'scripts' / 'notes' / 'check_notes.py'), *(arguments or ('--all',))],
            cwd=self.root, capture_output=True, text=True, encoding='utf-8', errors='replace',
            timeout=120, env=environment)
        return completed.returncode, completed.stdout + completed.stderr


class PracticeTestCase(unittest.TestCase):
    """주제 폴더 하나 + (필요하면) 실습 폴더 하나를 가진 가짜 저장소에서 시작한다."""

    def setUp(self):
        self.repository = FakeRepository(self)
        self.repository.add_leaf()

    def practice_path(self, relative_path=''):
        return self.repository.root / LEAF / PRACTICE / relative_path

    def assert_passes(self, *arguments):
        return_code, output = self.repository.run_checker(*arguments)
        self.assertNotIn('Traceback', output, output)
        self.assertEqual(return_code, 0, output)
        self.assertRegex(output, r'== \d+ PASS / 0 FAIL', output)
        return output

    def assert_rejected(self, expected_path, *keywords, header=LEAF, arguments=()):
        """exit 1 · 예외로 죽지 않음 · `FAIL <header>` · 오류 줄 가운데 `<expected_path>` 로 시작하고 낱말을 모두 담은 줄.
        실습 폴더의 오류 줄(`practice` 로 시작)은 `<경로>: <까닭>` 꼴이어야 한다."""
        return_code, output = self.repository.run_checker(*arguments)
        self.assertNotIn('Traceback', output, output)
        self.assertEqual(return_code, 1, output)
        self.assertRegex(output, r'== \d+ PASS / [1-9]\d* FAIL', output)
        self.assertIn(f'FAIL {header}\n', output, output)
        error_lines = [line.strip() for line in output.splitlines()
                       if line.startswith('     ') and not line.startswith('     WARN')]
        matching_lines = [line for line in error_lines
                          if line.startswith(expected_path) and all(keyword in line for keyword in keywords)]
        self.assertTrue(matching_lines,
                        f'`{expected_path}` 로 시작하고 {keywords} 를 담은 오류 줄이 없음:\n{output}')
        for line in matching_lines:
            if line.startswith('practice'):
                self.assertRegex(line, r'^practice\S*( \S+)*: \S', f'`<경로>: <까닭>` 꼴이 아님: {line}')
        return output

    def write_practice_json(self, values):
        self.repository.write(f'{LEAF}/{PRACTICE}/practice.json', json.dumps(values, ensure_ascii=False))

    def base_json(self, **changes):
        values = {'language': 'python', 'kind': 'code', 'title': '두 수의 합', 'time_limit_seconds': 30}
        values.update(changes)
        return values


# ---------------------------------------------------------------- 1. 받아들임

class AcceptanceTests(PracticeTestCase):

    def test_실습_폴더가_없는_주제_폴더는_지금처럼_통과한다(self):
        output = self.assert_passes()
        self.assertIn('== 1 PASS / 0 FAIL', output)

    def test_꼴이_맞는_code_실습_폴더가_있어도_통과한다(self):
        self.repository.add_practice(code_practice_files())
        output = self.assert_passes()
        self.assertIn(f'PASS {LEAF}\n', output)
        self.assertIn('== 1 PASS / 0 FAIL', output)

    def test_꼴이_맞는_design_실습_폴더가_있어도_통과한다(self):
        self.repository.add_practice(design_practice_files(), practice_name='02-order-api')
        self.assert_passes()

    def test_code_와_design_실습_폴더가_함께_있어도_통과한다(self):
        self.repository.add_practice(code_practice_files())
        self.repository.add_practice(design_practice_files(), practice_name='02-order-api')
        self.assert_passes()

    def test_code_실습은_solution_이_없어도_통과한다(self):
        files = code_practice_files()
        del files['solution/two_sum.py']
        self.repository.add_practice(files)
        self.assert_passes()

    def test_폴더_이름은_번호_뒤에_소문자_숫자_하이픈_조각을_여럿_가질_수_있다(self):
        self.repository.add_practice(code_practice_files(), practice_name='12-a-b-3')
        self.assert_passes()

    def test_time_limit_seconds_가_없으면_틀림(self):
        self.repository.add_practice(code_practice_files())
        values = self.base_json()
        del values['time_limit_seconds']
        self.write_practice_json(values)
        self.assert_rejected(f'{PRACTICE}/practice.json', 'time_limit_seconds')

    def test_starter_와_tests_와_solution_은_하위_폴더와_md_파일을_가질_수_있다(self):
        files = code_practice_files()
        files['starter/package/module.py'] = 'value = 1\n'
        files['solution/package/module.py'] = 'value = 1\n'
        files['starter/README.md'] = '# 아무 글\n\n```\n펜스 언어 태그 없음\n```\n'
        files['solution/README.md'] = '# 아무 글\n'
        files['tests/sub/test_more.py'] = 'def test_more():\n    assert True\n'
        self.repository.add_practice(files)
        self.assert_passes()

    def test_실습_폴더의_problem_md_는_글_규칙의_대상이_아니다(self):
        files = code_practice_files()
        files['problem.md'] = ('> 머리말 인용문\n\n## 아무 절\n\n- \n\n1. 질문 하나\n2. 질문 둘\n\n'
                               '```\n언어 태그 없는 펜스\n```\n\n항상 반드시 절대\n')
        self.repository.add_practice(files)
        output = self.assert_passes()
        self.assertNotIn('problem.md', output)

    def test_실습_폴더가_있어도_주제_폴더의_글_규칙은_그대로_적용된다(self):
        self.repository.add_practice(code_practice_files())
        (self.repository.root / LEAF / '3-answer.md').unlink()
        self.assert_rejected('3-answer.md 없음')

    def test_실습_폴더가_있어도_주제_폴더의_제목_규칙은_그대로_적용된다(self):
        self.repository.add_practice(code_practice_files())
        self.repository.write(f'{LEAF}/1-question.md',
                              '# 틀린/경로 — 질문\n\n## 질문\n\n' +
                              '\n'.join(f'{number}. (왜) 질문' for number in range(1, 7)) + '\n')
        self.assert_rejected('1-question.md: 제목')

    def test_starter_안의_1_question_md_는_주제_폴더로_세지_않는다(self):
        files = code_practice_files()
        files['starter/1-question.md'] = '# 아무 글\n'
        files['solution/1-question.md'] = '# 아무 글\n'
        self.repository.add_practice(files)
        output = self.assert_passes()
        self.assertIn('== 1 PASS / 0 FAIL', output)

    def test_starter_안의_practice_폴더는_실습_자리로_보지_않는다(self):
        files = code_practice_files()
        files['starter/practice/__init__.py'] = ''
        files['solution/practice/__init__.py'] = ''
        self.repository.add_practice(files)
        self.assert_passes()

    def test_주제_폴더를_인자로_주어도_실습_폴더를_받아들인다(self):
        self.repository.add_practice(code_practice_files())
        self.assert_passes(LEAF)

    def test_주제_폴더를_인자로_주면_그_실습_폴더의_틀린_곳도_잡는다(self):
        self.repository.add_practice(code_practice_files())
        self.write_practice_json(self.base_json(language='ruby'))
        self.assert_rejected(f'{PRACTICE}/practice.json', 'language', arguments=(LEAF,))

    def test_practice_가_주제_폴더가_아닌_영역_폴더에_있으면_틀림(self):
        files = code_practice_files()
        for relative_path, content in files.items():
            self.repository.write(f'cs/{AREA}/practice/{PRACTICE_NAME}/{relative_path}', content)
        self.assert_rejected('', header=f'cs/{AREA}/practice')

    def test_practice_가_cs_바로_아래에_있으면_틀림(self):
        for relative_path, content in code_practice_files().items():
            self.repository.write(f'cs/practice/{PRACTICE_NAME}/{relative_path}', content)
        self.assert_rejected('', header='cs/practice')


# ---------------------------------------------------------------- 2. 예외의 넓이

class ExceptionScopeTests(PracticeTestCase):

    def setUp(self):
        super().setUp()
        self.repository.add_practice(code_practice_files())

    def test_리프_폴더_바로_아래의_md_가_아닌_파일은_지금처럼_틀림(self):
        self.repository.write(f'{LEAF}/run.py', 'print(1)\n')
        self.assert_rejected('비-md 파일 run.py')

    def test_리프_폴더_바로_아래의_practice_아닌_폴더는_지금처럼_틀림(self):
        self.repository.write(f'{LEAF}/experiment/run.py', 'print(1)\n')
        self.assert_rejected('비-md 파일 experiment')

    def test_리프_폴더_바로_아래의_practice_가_파일이면_틀림(self):
        shutil.rmtree(self.repository.root / LEAF / 'practice')
        self.repository.write(f'{LEAF}/practice', 'not a directory\n')
        output = self.assert_rejected('')
        self.assertTrue(any('practice' in line for line in output.splitlines()
                            if line.startswith('     ') and not line.startswith('     WARN')), output)

    def test_practice_바로_아래의_파일은_틀림(self):
        self.repository.write(f'{LEAF}/practice/README.md', '# 실습 목록\n')
        self.assert_rejected('practice/README.md')

    def test_실습_폴더_바로_아래의_정해지지_않은_파일은_틀림(self):
        self.repository.write(f'{LEAF}/{PRACTICE}/notes.txt', '메모\n')
        self.assert_rejected(f'{PRACTICE}/notes.txt')

    def test_실습_폴더_바로_아래의_정해지지_않은_md_파일도_틀림(self):
        self.repository.write(f'{LEAF}/{PRACTICE}/hint.md', '# 힌트\n')
        self.assert_rejected(f'{PRACTICE}/hint.md')

    def test_실습_폴더_바로_아래의_정해지지_않은_폴더는_틀림(self):
        self.repository.write(f'{LEAF}/{PRACTICE}/extra/file.py', 'x = 1\n')
        self.assert_rejected(f'{PRACTICE}/extra')


# ---------------------------------------------------------------- 3. 틀린 꼴 하나씩

class FolderNameTests(PracticeTestCase):

    def test_번호_없는_폴더_이름은_틀림(self):
        self.repository.add_practice(code_practice_files(), practice_name='two-sum')
        self.assert_rejected('practice/two-sum', '이름')

    def test_대문자가_든_폴더_이름은_틀림(self):
        self.repository.add_practice(code_practice_files(), practice_name='01-Two-Sum')
        self.assert_rejected('practice/01-Two-Sum', '이름')

    def test_한_자리_번호의_폴더_이름은_틀림(self):
        self.repository.add_practice(code_practice_files(), practice_name='1-two-sum')
        self.assert_rejected('practice/1-two-sum', '이름')

    def test_밑줄이_든_폴더_이름은_틀림(self):
        self.repository.add_practice(code_practice_files(), practice_name='01-two_sum')
        self.assert_rejected('practice/01-two_sum', '이름')


class RequiredEntryTests(PracticeTestCase):

    def setUp(self):
        super().setUp()
        self.repository.add_practice(code_practice_files())

    def test_problem_md_가_없으면_틀림(self):
        self.practice_path('problem.md').unlink()
        self.assert_rejected(f'{PRACTICE}/problem.md', '없음')

    def test_problem_md_가_비어_있으면_틀림(self):
        self.repository.write(f'{LEAF}/{PRACTICE}/problem.md', '')
        self.assert_rejected(f'{PRACTICE}/problem.md', '비어')

    def test_problem_md_가_공백뿐이면_비어_있는_것으로_틀림(self):
        self.repository.write(f'{LEAF}/{PRACTICE}/problem.md', ' \n\n\t\n')
        self.assert_rejected(f'{PRACTICE}/problem.md', '비어')

    def test_practice_json_이_없으면_틀림(self):
        self.practice_path('practice.json').unlink()
        self.assert_rejected(f'{PRACTICE}/practice.json', '없음')

    def test_starter_가_없으면_틀림(self):
        shutil.rmtree(self.practice_path('starter'))
        shutil.rmtree(self.practice_path('solution'))
        self.assert_rejected(f'{PRACTICE}/starter', '없음')

    def test_starter_가_비어_있으면_틀림(self):
        shutil.rmtree(self.practice_path('starter'))
        shutil.rmtree(self.practice_path('solution'))
        (self.practice_path('starter') / 'empty_directory').mkdir(parents=True)
        self.assert_rejected(f'{PRACTICE}/starter', '비어')

    def test_tests_가_없으면_틀림(self):
        shutil.rmtree(self.practice_path('tests'))
        self.assert_rejected(f'{PRACTICE}/tests', '없음')

    def test_tests_가_비어_있으면_틀림(self):
        shutil.rmtree(self.practice_path('tests'))
        self.practice_path('tests').mkdir()
        self.assert_rejected(f'{PRACTICE}/tests', '비어')

    def test_starter_가_폴더가_아니라_파일이면_틀림(self):
        shutil.rmtree(self.practice_path('starter'))
        shutil.rmtree(self.practice_path('solution'))
        self.repository.write(f'{LEAF}/{PRACTICE}/starter', 'not a directory\n')
        self.assert_rejected(f'{PRACTICE}/starter')


class DesignSolutionTests(PracticeTestCase):

    def test_design_인데_solution_이_없으면_틀림(self):
        files = {path: content for path, content in design_practice_files().items()
                 if not path.startswith('solution/')}
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/solution', '없음')


class PracticeJsonTests(PracticeTestCase):

    def setUp(self):
        super().setUp()
        self.repository.add_practice(code_practice_files())
        self.json_path = f'{PRACTICE}/practice.json'

    def test_JSON_이_아니면_틀림(self):
        self.repository.write(f'{LEAF}/{self.json_path}', '{language: python')
        self.assert_rejected(self.json_path, 'JSON')

    def test_JSON_의_맨_위가_객체가_아니면_틀림(self):
        self.repository.write(f'{LEAF}/{self.json_path}', '["python", "code"]')
        self.assert_rejected(self.json_path)

    def test_모르는_칸이_있으면_그_칸의_이름과_함께_틀림(self):
        self.write_practice_json(self.base_json(entry_command='python main.py'))
        self.assert_rejected(self.json_path, 'entry_command')

    def test_language_가_목록_밖이면_틀림(self):
        self.write_practice_json(self.base_json(language='ruby'))
        self.assert_rejected(self.json_path, 'language')

    def test_language_는_대소문자까지_목록과_같아야_한다(self):
        self.write_practice_json(self.base_json(language='Python'))
        self.assert_rejected(self.json_path, 'language')

    def test_language_가_없으면_틀림(self):
        values = self.base_json()
        del values['language']
        self.write_practice_json(values)
        self.assert_rejected(self.json_path, 'language')

    def test_목록의_언어는_모두_받아들인다(self):
        # javascript · typescript 는 그 언어의 테스트 파일이 있어야 한다(test_check_notes_practice_languages.py)
        # java · kotlin 은 런처가 줍는 이름의 테스트 파일이 있어야 한다(P7-2b — 같은 파일의 JVM 절)
        # go 는 `*_test.go` 와 tests/go.mod 가 있어야 한다(같은 파일의 Go 절)
        # rust 는 src/lib.rs · tests/Cargo.toml · tests/Cargo.lock · tests/tests/<이름>.rs 가 있어야 한다(같은 파일의 Rust 절)
        language_test_files = {'javascript': 'tests/two_sum.test.mjs', 'typescript': 'tests/two_sum.test.ts',
                           'java': 'tests/TwoSumTest.java', 'kotlin': 'tests/TwoSumTest.kt',
                           'go': 'tests/two_sum_test.go', 'rust': 'tests/tests/two_sum.rs'}
        for language in ('python', 'javascript', 'typescript', 'java', 'kotlin', 'go', 'rust'):
            with self.subTest(language=language):
                shutil.rmtree(self.practice_path())
                files = code_practice_files(language)
                if language in language_test_files:
                    files[language_test_files[language]] = files.pop('tests/test_two_sum.py')
                if language == 'go':
                    files['tests/go.mod'] = 'module twosum\n\ngo 1.27\n'
                if language == 'rust':
                    files['starter/src/lib.rs'] = files['solution/src/lib.rs'] = '// 비었다\n'
                    files['tests/Cargo.toml'] = '[package]\nname = "two_sum"\nedition = "2024"\nbuild = false\n'
                    files['tests/Cargo.lock'] = 'version = 4\n\n[[package]]\nname = "two_sum"\nversion = "0.0.0"\n'
                self.repository.add_practice(files)
                self.write_practice_json(self.base_json(language=language))
                self.assert_passes()

    def test_kind_가_목록_밖이면_틀림(self):
        self.write_practice_json(self.base_json(kind='quiz'))
        self.assert_rejected(self.json_path, 'kind')

    def test_kind_가_없으면_틀림(self):
        values = self.base_json()
        del values['kind']
        self.write_practice_json(values)
        self.assert_rejected(self.json_path, 'kind')

    def test_title_이_없으면_틀림(self):
        values = self.base_json()
        del values['title']
        self.write_practice_json(values)
        self.assert_rejected(self.json_path, 'title')

    def test_title_이_비어_있으면_틀림(self):
        self.write_practice_json(self.base_json(title=''))
        self.assert_rejected(self.json_path, 'title')

    def test_title_이_공백뿐이면_틀림(self):
        self.write_practice_json(self.base_json(title='   '))
        self.assert_rejected(self.json_path, 'title')

    def test_title_이_81자면_틀림(self):
        self.write_practice_json(self.base_json(title='가' * 81))
        self.assert_rejected(self.json_path, 'title')

    def test_title_이_80자면_통과한다(self):
        self.write_practice_json(self.base_json(title='가' * 80))
        self.assert_passes()

    def test_title_이_한_자면_통과한다(self):
        self.write_practice_json(self.base_json(title='가'))
        self.assert_passes()

    def test_title_에_줄바꿈이_있으면_틀림(self):
        self.write_practice_json(self.base_json(title='첫 줄\n둘째 줄'))
        self.assert_rejected(self.json_path, 'title')

    def test_title_이_문자열이_아니면_틀림(self):
        self.write_practice_json(self.base_json(title=5))
        self.assert_rejected(self.json_path, 'title')

    def test_time_limit_seconds_가_0이면_틀림(self):
        self.write_practice_json(self.base_json(time_limit_seconds=0))
        self.assert_rejected(self.json_path, 'time_limit_seconds')

    def test_time_limit_seconds_가_46이면_틀림(self):
        self.write_practice_json(self.base_json(time_limit_seconds=46))
        self.assert_rejected(self.json_path, 'time_limit_seconds')

    def test_time_limit_seconds_가_45면_통과한다(self):
        self.write_practice_json(self.base_json(time_limit_seconds=45))
        self.assert_passes()

    def test_time_limit_seconds_가_1이면_통과한다(self):
        self.write_practice_json(self.base_json(time_limit_seconds=1))
        self.assert_passes()

    def test_time_limit_seconds_가_소수면_틀림(self):
        self.write_practice_json(self.base_json(time_limit_seconds=1.5))
        self.assert_rejected(self.json_path, 'time_limit_seconds')

    def test_time_limit_seconds_가_소수점_붙은_정수값이어도_틀림(self):
        self.repository.write(f'{LEAF}/{self.json_path}',
                              '{"language": "python", "kind": "code", "title": "t", "time_limit_seconds": 60.0}')
        self.assert_rejected(self.json_path, 'time_limit_seconds')

    def test_time_limit_seconds_가_문자열이면_틀림(self):
        self.write_practice_json(self.base_json(time_limit_seconds='60'))
        self.assert_rejected(self.json_path, 'time_limit_seconds')

    def test_time_limit_seconds_가_true_여도_정수로_통하지_않는다(self):
        self.write_practice_json(self.base_json(time_limit_seconds=True))
        self.assert_rejected(self.json_path, 'time_limit_seconds')

    def test_time_limit_seconds_가_null_이면_틀림(self):
        self.write_practice_json(self.base_json(time_limit_seconds=None))
        self.assert_rejected(self.json_path, 'time_limit_seconds')


class OverlayTests(PracticeTestCase):
    """실행 폴더 = 제출물(starter · solution) 위에 tests/ 를 덮는다 — 경로가 겹치면 문제를 만든 사람의 실수."""

    def test_tests_와_starter_의_파일_경로가_겹치면_틀림(self):
        files = code_practice_files()
        files['tests/two_sum.py'] = 'overwritten = True\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests/two_sum.py', '겹', 'starter')

    def test_tests_의_파일과_starter_의_폴더가_같은_경로면_틀림(self):
        files = code_practice_files()
        files['starter/package/module.py'] = 'value = 1\n'
        files['solution/package/module.py'] = 'value = 1\n'
        files['tests/package'] = 'a file where starter has a directory\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests/package', '겹', 'starter')

    def test_tests_와_solution_의_파일_경로가_겹치면_틀림(self):
        files = code_practice_files()
        files['solution/helper.py'] = 'value = 1\n'
        files['tests/helper.py'] = 'value = 2\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests/helper.py', '겹', 'solution')

    def test_solution_이_starter_의_파일을_빠뜨리면_틀림(self):
        files = code_practice_files()
        files['starter/helper.py'] = 'value = 1\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/solution/helper.py', '없음', 'starter')

    def test_solution_이_starter_보다_파일을_더_가지면_통과한다(self):
        files = code_practice_files()
        files['solution/extra/layer.py'] = 'value = 1\n'
        self.repository.add_practice(files)
        self.assert_passes()


class PythonTestFileTests(PracticeTestCase):

    def test_python_인데_tests_에_test_로_시작하는_py_가_없으면_틀림(self):
        files = code_practice_files()
        del files['tests/test_two_sum.py']
        files['tests/conftest.py'] = 'import pytest\n'
        files['tests/two_sum_test.py'] = 'def test_basic():\n    assert True\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests', 'test_')

    def test_python_이_아니면_test_로_시작하는_py_가_없어도_통과한다(self):
        files = code_practice_files('java')
        del files['tests/test_two_sum.py']
        files['tests/TwoSumTest.java'] = 'class TwoSumTest {}\n'
        self.repository.add_practice(files)
        self.assert_passes()


class SymbolicLinkTests(PracticeTestCase):

    def setUp(self):
        super().setUp()
        self.repository.add_practice(code_practice_files())
        self.outside_file = self.repository.outside / 'secret.txt'
        self.outside_file.write_text('outside\n', encoding='utf-8')

    def test_밖을_가리키는_파일_링크는_틀림(self):
        os.symlink(self.outside_file, self.practice_path('starter/link.py'))
        os.symlink(self.outside_file, self.practice_path('solution/link.py'))
        self.assert_rejected(f'{PRACTICE}/starter/link.py', '링크')

    def test_안을_가리키는_파일_링크도_틀림(self):
        os.symlink('two_sum.py', self.practice_path('starter/alias.py'))
        os.symlink('two_sum.py', self.practice_path('solution/alias.py'))
        self.assert_rejected(f'{PRACTICE}/starter/alias.py', '링크')

    def test_밖을_가리키는_폴더_링크는_틀림(self):
        os.symlink(self.repository.outside, self.practice_path('tests/outside_directory'))
        self.assert_rejected(f'{PRACTICE}/tests/outside_directory', '링크')

    def test_안을_가리키는_폴더_링크도_틀림(self):
        os.symlink('../starter', self.practice_path('tests/starter_alias'))
        self.assert_rejected(f'{PRACTICE}/tests/starter_alias', '링크')

    def test_끊어진_링크는_틀림(self):
        os.symlink('does_not_exist.py', self.practice_path('tests/dangling.py'))
        self.assert_rejected(f'{PRACTICE}/tests/dangling.py', '링크')

    def test_problem_md_가_링크면_틀림(self):
        self.practice_path('problem.md').unlink()
        target = self.repository.outside / 'problem.md'
        target.write_text('# 밖의 문제\n', encoding='utf-8')
        os.symlink(target, self.practice_path('problem.md'))
        self.assert_rejected(f'{PRACTICE}/problem.md', '링크')

    def test_실습_폴더_자체가_링크면_틀림(self):
        real_practice = self.repository.outside / 'real-practice'
        for relative_path, content in code_practice_files().items():
            (real_practice / relative_path).parent.mkdir(parents=True, exist_ok=True)
            (real_practice / relative_path).write_text(content, encoding='utf-8')
        os.symlink(real_practice, self.repository.root / LEAF / 'practice' / '02-linked')
        self.assert_rejected('practice/02-linked', '링크')

    def test_practice_폴더_자체가_링크면_틀림(self):
        practice_directory = self.repository.root / LEAF / 'practice'
        moved = self.repository.outside / 'moved-practice'
        shutil.move(str(practice_directory), str(moved))
        os.symlink(moved, practice_directory)
        self.assert_rejected('practice', '링크')


class PathCharacterTests(PracticeTestCase):

    def setUp(self):
        super().setUp()
        self.repository.add_practice(code_practice_files())

    def add_to_starter_and_solution(self, relative_path, content='x = 1\n'):
        self.repository.write(f'{LEAF}/{PRACTICE}/starter/{relative_path}', content)
        self.repository.write(f'{LEAF}/{PRACTICE}/solution/{relative_path}', content)

    def test_점으로_시작하는_파일_env_는_틀림(self):
        self.add_to_starter_and_solution('.env', 'SECRET=1\n')
        self.assert_rejected(f'{PRACTICE}/starter/.env')

    def test_점으로_시작하는_폴더_git_은_틀림(self):
        self.repository.write(f'{LEAF}/{PRACTICE}/tests/.git/config', '[core]\n')
        self.assert_rejected(f'{PRACTICE}/tests/.git')

    def test_점_둘로_시작하는_조각은_틀림(self):
        self.add_to_starter_and_solution('..hidden.py')
        self.assert_rejected(f'{PRACTICE}/starter/..hidden.py')

    def test_공백이_든_파일_이름은_틀림(self):
        self.add_to_starter_and_solution('my file.py')
        self.assert_rejected(f'{PRACTICE}/starter/my file.py')

    def test_공백이_든_폴더_이름은_틀림(self):
        self.add_to_starter_and_solution('my dir/module.py')
        self.assert_rejected(f'{PRACTICE}/starter/my dir')

    def test_한글이_든_파일_이름은_틀림(self):
        self.add_to_starter_and_solution('풀이.py')
        self.assert_rejected(f'{PRACTICE}/starter/풀이.py')

    def test_허용_글자만_쓴_이름은_통과한다(self):
        self.add_to_starter_and_solution('Mixed_Case-1.2.py')
        self.assert_passes()


class SizeTests(PracticeTestCase):
    """문제 하나 = 실습 폴더 안의 모든 파일(problem.md · practice.json 포함)."""

    def setUp(self):
        super().setUp()
        self.repository.add_practice(code_practice_files())

    def current_file_count(self):
        return sum(len(file_names) for _, _, file_names in os.walk(self.practice_path()))

    def current_total_size(self):
        return sum(os.path.getsize(os.path.join(directory_path, name))
                   for directory_path, _, file_names in os.walk(self.practice_path()) for name in file_names)

    def fill_to_file_count(self, target_count):
        missing = target_count - self.current_file_count()
        for number in range(missing):
            self.repository.write(f'{LEAF}/{PRACTICE}/solution/filler/file_{number:03d}.txt', 'x\n')
        self.assertEqual(self.current_file_count(), target_count)

    def fill_to_total_size(self, target_size):
        number = 0
        while self.current_total_size() < target_size:
            chunk = min(FILE_SIZE_LIMIT, target_size - self.current_total_size())
            self.repository.write(f'{LEAF}/{PRACTICE}/solution/filler/chunk_{number:03d}.txt', b'a' * chunk)
            number += 1
        self.assertEqual(self.current_total_size(), target_size)

    def test_파일이_정확히_200개면_통과한다(self):
        self.fill_to_file_count(FILE_COUNT_LIMIT)
        self.assert_passes()

    def test_파일이_201개면_틀림(self):
        self.fill_to_file_count(FILE_COUNT_LIMIT + 1)
        self.assert_rejected(PRACTICE, '200')

    def test_파일_하나가_정확히_256KB_면_통과한다(self):
        self.repository.write(f'{LEAF}/{PRACTICE}/solution/big.txt', b'a' * FILE_SIZE_LIMIT)
        self.assert_passes()

    def test_파일_하나가_256KB_보다_1바이트_크면_틀림(self):
        self.repository.write(f'{LEAF}/{PRACTICE}/solution/big.txt', b'a' * (FILE_SIZE_LIMIT + 1))
        self.assert_rejected(f'{PRACTICE}/solution/big.txt', '256KB')

    def test_합이_정확히_2MB_면_통과한다(self):
        self.fill_to_total_size(TOTAL_SIZE_LIMIT)
        self.assert_passes()

    def test_합이_2MB_보다_1바이트_크면_틀림(self):
        self.fill_to_total_size(TOTAL_SIZE_LIMIT + 1)
        self.assert_rejected(PRACTICE, '2MB')


class EncodingTests(PracticeTestCase):

    def setUp(self):
        super().setUp()
        self.repository.add_practice(code_practice_files())

    def test_UTF_8_이_아닌_starter_파일은_틀림(self):
        self.repository.write(f'{LEAF}/{PRACTICE}/starter/data.txt', b'\xff\xfe\x00latin')
        self.repository.write(f'{LEAF}/{PRACTICE}/solution/data.txt', 'ok\n')
        self.assert_rejected(f'{PRACTICE}/starter/data.txt', 'UTF-8')

    def test_UTF_8_이_아닌_problem_md_는_틀림(self):
        self.repository.write(f'{LEAF}/{PRACTICE}/problem.md', '# 문제\n'.encode('euc-kr'))
        self.assert_rejected(f'{PRACTICE}/problem.md', 'UTF-8')


class DepthTests(PracticeTestCase):
    """폴더 깊이 = starter/ · tests/ · solution/ 아래의 폴더 조각 수 — 32까지."""

    DEPTH_LIMIT = 32

    def setUp(self):
        super().setUp()
        self.repository.add_practice(code_practice_files())

    def nested(self, depth):
        return '/'.join(['d'] * depth)

    def depth_lines(self, output):
        return [line for line in output.splitlines() if '깊이' in line]

    def test_tests_아래_폴더가_정확히_32단이면_통과한다(self):
        self.repository.write(f'{LEAF}/{PRACTICE}/tests/{self.nested(self.DEPTH_LIMIT)}/helper.py', 'value = 1\n')
        self.assert_passes()

    def test_tests_아래_폴더가_33단이면_그_경로로_한_줄_틀림(self):
        self.repository.write(f'{LEAF}/{PRACTICE}/tests/{self.nested(self.DEPTH_LIMIT + 1)}/helper.py', 'value = 1\n')
        output = self.assert_rejected(f'{PRACTICE}/tests/{self.nested(self.DEPTH_LIMIT + 1)}', '깊이', '32')
        self.assertEqual(len(self.depth_lines(output)), 1, output)

    def test_starter_아래_빈_폴더가_33단이어도_틀림(self):
        (self.practice_path('starter') / self.nested(self.DEPTH_LIMIT + 1)).mkdir(parents=True)
        self.assert_rejected(f'{PRACTICE}/starter/{self.nested(self.DEPTH_LIMIT + 1)}', '깊이', '32')

    def test_solution_아래_폴더가_33단이면_틀림(self):
        self.repository.write(f'{LEAF}/{PRACTICE}/solution/{self.nested(self.DEPTH_LIMIT + 1)}/extra.py', 'x = 1\n')
        self.assert_rejected(f'{PRACTICE}/solution/{self.nested(self.DEPTH_LIMIT + 1)}', '깊이', '32')

    def make_deep_chain(self, top, depth):
        """깊은 폴더 사슬을 반복문으로 만들고(pathlib 의 parents 는 재귀라 1,000단에서 죽는다) 지우는 정리를 건다."""
        created = []
        current = str(self.practice_path(top))
        for _ in range(depth):
            current = os.path.join(current, 'd')
            os.mkdir(current)
            created.append(current)

        def remove_chain():
            for path in reversed(created):
                if os.path.isdir(path):
                    os.rmdir(path)
        self.addCleanup(remove_chain)

    def test_폴더가_1100단이어도_예외_없이_오류_줄로_끝난다(self):
        self.make_deep_chain('tests', 1100)
        output = self.assert_rejected(f'{PRACTICE}/tests/{self.nested(self.DEPTH_LIMIT + 1)}', '깊이', '32')
        self.assertNotIn('RecursionError', output)
        self.assertEqual(len(self.depth_lines(output)), 1, output[:3000])


class DuplicateFieldTests(PracticeTestCase):

    def setUp(self):
        super().setUp()
        self.repository.add_practice(code_practice_files())
        self.json_path = f'{PRACTICE}/practice.json'

    def write_raw_json(self, text):
        self.repository.write(f'{LEAF}/{self.json_path}', text)

    def test_같은_칸이_두_번이면_뒤의_값이_맞아도_틀림(self):
        self.write_raw_json('{"language": "cobol", "language": "python", "kind": "code", "title": "t"}')
        self.assert_rejected(self.json_path, 'language', '두 번')

    def test_같은_칸이_같은_값으로_두_번이어도_틀림(self):
        self.write_raw_json('{"language": "python", "kind": "code", "kind": "code", "title": "t"}')
        self.assert_rejected(self.json_path, 'kind', '두 번')

    def test_time_limit_seconds_가_두_번이면_틀림(self):
        self.write_raw_json('{"language": "python", "kind": "code", "title": "t",'
                            ' "time_limit_seconds": 0, "time_limit_seconds": 60}')
        self.assert_rejected(self.json_path, 'time_limit_seconds', '두 번')

    def test_중첩된_객체는_모르는_칸으로_이미_막힌다(self):
        self.write_raw_json('{"language": "python", "kind": "code", "title": "t", "extra": {"a": 1, "a": 2}}')
        self.assert_rejected(self.json_path, 'extra')


class TitleControlCharacterTests(PracticeTestCase):

    def setUp(self):
        super().setUp()
        self.repository.add_practice(code_practice_files())
        self.json_path = f'{PRACTICE}/practice.json'

    def test_title_에_NUL_이_있으면_틀림(self):
        self.write_practice_json(self.base_json(title='두 수의\x00합'))
        self.assert_rejected(self.json_path, 'title', '제어 문자')

    def test_title_에_탭이_있으면_틀림(self):
        self.write_practice_json(self.base_json(title='두 수의\t합'))
        self.assert_rejected(self.json_path, 'title', '제어 문자')

    def test_title_에_DEL_U007F_이_있으면_틀림(self):
        self.write_practice_json(self.base_json(title='두 수의\x7f합'))
        self.assert_rejected(self.json_path, 'title', '제어 문자')

    def test_title_에_C1_제어_문자_U009B_가_있으면_틀림(self):
        self.write_practice_json(self.base_json(title='두 수의\x9b합'))
        self.assert_rejected(self.json_path, 'title', '제어 문자')

    def test_title_에_U0085_가_있으면_틀림(self):
        self.write_practice_json(self.base_json(title='두 수의\x85합'))
        self.assert_rejected(self.json_path, 'title')

    def test_한글_이모지_보통_공백_특수_공백은_통과한다(self):
        self.write_practice_json(self.base_json(title='두 수의 합 🙂 — LRU 캐시　A-1'))
        self.assert_passes()


class CaseInsensitiveCollisionTests(PracticeTestCase):
    """대소문자를 가리지 않는 파일 시스템에서 부딪히는 경로."""

    def test_tests_와_starter_의_파일이_대소문자만_다르면_겹침(self):
        files = code_practice_files()
        files['starter/Counted.py'] = 'value = 1\n'
        files['solution/Counted.py'] = 'value = 1\n'
        files['tests/counted.py'] = 'value = 2\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests/counted.py', '겹', '대소문자', 'starter')

    def test_tests_와_solution_의_폴더_조각만_대소문자가_다르면_겹침(self):
        files = code_practice_files()
        files['solution/lru/x.py'] = 'value = 1\n'
        files['tests/Lru/x.py'] = 'value = 2\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests/Lru', '겹', '대소문자', 'solution')

    def test_같은_폴더_안에서_대소문자만_다른_두_파일은_틀림(self):
        files = code_practice_files()
        for top in ('starter', 'solution'):
            files[f'{top}/a.py'] = 'value = 1\n'
            files[f'{top}/A.py'] = 'value = 2\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/starter/', '대소문자')

    def test_같은_폴더_안에서_대소문자만_다른_두_폴더는_틀림(self):
        files = code_practice_files()
        files['tests/pkg/test_one.py'] = 'def test_one():\n    assert True\n'
        files['tests/Pkg/test_two.py'] = 'def test_two():\n    assert True\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests/', '대소문자')

    def test_정확히_같은_경로의_겹침은_지금_문구_그대로다(self):
        files = code_practice_files()
        files['tests/two_sum.py'] = 'overwritten = True\n'
        self.repository.add_practice(files)
        output = self.assert_rejected(f'{PRACTICE}/tests/two_sum.py', '겹', 'starter')
        exact_lines = [line for line in output.splitlines() if f'{PRACTICE}/tests/two_sum.py' in line and '겹' in line]
        self.assertTrue(all('대소문자' not in line for line in exact_lines), output)

    def test_대소문자가_달라도_경로가_다르면_통과한다(self):
        files = code_practice_files()
        files['starter/Counter.py'] = 'value = 1\n'
        files['solution/Counter.py'] = 'value = 1\n'
        files['tests/test_counter.py'] = 'def test_counter():\n    assert True\n'
        self.repository.add_practice(files)
        self.assert_passes()


# ---------------------------------------------------------------- 4. 조용한 실패 없음

class NoSilentFailureTests(PracticeTestCase):

    def test_한_실습_폴더의_틀린_곳이_여럿이면_전부_나온다(self):
        files = code_practice_files()
        del files['tests/test_two_sum.py']
        self.repository.add_practice(files)
        self.write_practice_json(self.base_json(language='ruby'))
        output = self.assert_rejected(f'{PRACTICE}/practice.json', 'language')
        self.assertIn(f'{PRACTICE}/tests', output)

    def test_한_주제_폴더의_틀린_실습_폴더가_여럿이면_전부_나온다(self):
        first = code_practice_files()
        first['practice.json'] = json.dumps({'language': 'ruby', 'kind': 'code', 'title': 't'})
        second = code_practice_files()
        del second['problem.md']
        self.repository.add_practice(first, practice_name='01-first')
        self.repository.add_practice(second, practice_name='02-second')
        output = self.assert_rejected('practice/01-first/practice.json', 'language')
        self.assertTrue(any(line.strip().startswith('practice/02-second/problem.md') for line in output.splitlines()),
                        output)

    def test_여러_주제_폴더의_틀린_실습_폴더가_전부_나온다(self):
        other_leaf = f'cs/{AREA}/02-other'
        self.repository.add_leaf(other_leaf)
        first = code_practice_files()
        first['practice.json'] = json.dumps({'language': 'ruby', 'kind': 'code', 'title': 't'})
        second = code_practice_files()
        second['practice.json'] = json.dumps({'language': 'python', 'kind': 'quiz', 'title': 't'})
        self.repository.add_practice(first)
        self.repository.add_practice(second, relative_leaf=other_leaf)
        output = self.assert_rejected(f'{PRACTICE}/practice.json', 'language')
        self.assertIn(f'FAIL {other_leaf}\n', output)
        self.assertIn('== 0 PASS / 2 FAIL', output)

    def test_틀린_실습_폴더_다음의_주제_폴더도_검사한다(self):
        other_leaf = f'cs/{AREA}/02-other'
        self.repository.add_leaf(other_leaf)
        files = code_practice_files()
        files['practice.json'] = '{not json'
        self.repository.add_practice(files)
        (self.repository.root / other_leaf / '2-summary.md').unlink()
        output = self.assert_rejected(f'{PRACTICE}/practice.json', 'JSON')
        self.assertIn(f'FAIL {other_leaf}\n', output)
        self.assertIn('2-summary.md 없음', output)

    @unittest.skipIf(os.geteuid() == 0, 'root 는 권한 없는 파일도 읽는다')
    def test_읽을_수_없는_파일이_있으면_통과로_끝나지_않는다(self):
        self.repository.add_practice(code_practice_files())
        unreadable = self.practice_path('starter/two_sum.py')
        os.chmod(unreadable, 0)
        return_code, output = self.repository.run_checker()
        self.assertNotEqual(return_code, 0, output)
        self.assertNotRegex(output, r'== \d+ PASS / 0 FAIL', output)

    @unittest.skipIf(os.geteuid() == 0, 'root 는 권한 없는 폴더도 읽는다')
    def test_읽을_수_없는_폴더가_있으면_통과로_끝나지_않는다(self):
        self.repository.add_practice(code_practice_files())
        self.repository.write(f'{LEAF}/{PRACTICE}/tests/helpers/helper.py', 'value = 1\n')
        os.chmod(self.practice_path('tests/helpers'), 0)
        return_code, output = self.repository.run_checker()
        self.assertNotEqual(return_code, 0, output)
        self.assertNotRegex(output, r'== \d+ PASS / 0 FAIL', output)


# ---------------------------------------------------------------- 5. 기존 동작 그대로

class GeneratedDocumentTests(unittest.TestCase):
    """생성 문서(gen_area_readme.py)가 실습 폴더를 글로 세지 않는다."""

    CURRICULUM = (
        '# 커리큘럼\n\n'
        '## 1. CS 수학 (`math/`)\n\n'
        '| slug | 요지 | 선행 | 깨지면 | 도구 | 책 | 등급 | 기존 |\n'
        '|---|---|---|---|---|---|---|---|\n'
        '| 01-leaf | 요지 하나 | — | 깨짐 | 도구 | 책 | 필수 | 신규 |\n'
        '| 02-collected | 요지 둘 | — | 깨짐 | 도구 | 책 | 필수 | `math/collection` |\n'
    )

    def setUp(self):
        self.repository = FakeRepository(self)
        self.repository.write('docs/plans/2026-09-27/cs-fundamentals-roadmap/curriculum.md', self.CURRICULUM)
        self.repository.add_leaf('cs/math/01-leaf')
        self.repository.add_leaf('cs/math/collection/01-member')

    def run_generator(self, *arguments):
        completed = subprocess.run(
            [sys.executable, str(self.repository.root / 'scripts' / 'notes' / 'gen_area_readme.py'), *arguments],
            cwd=self.repository.root, capture_output=True, text=True, encoding='utf-8', timeout=60,
            env=dict(os.environ, PYTHONIOENCODING='utf-8'))
        return completed.returncode, completed.stdout + completed.stderr

    def test_실습_폴더를_더해도_생성_문서가_바뀌지_않는다(self):
        return_code, output = self.run_generator()
        self.assertEqual(return_code, 0, output)
        generated = (self.repository.root / 'cs' / 'math' / 'README.md').read_text(encoding='utf-8')
        self.assertIn('초안(Claude) 2', generated)

        for relative_leaf in ('cs/math/01-leaf', 'cs/math/collection/01-member'):
            files = code_practice_files()
            files['starter/1-question.md'] = '# 아무 글\n'
            files['starter/metadata.md'] = '| 단계 | 검수 |\n'
            files['solution/1-question.md'] = '# 아무 글\n'
            files['solution/metadata.md'] = '| 단계 | 검수 |\n'
            self.repository.add_practice(files, relative_leaf=relative_leaf)

        return_code, output = self.run_generator('--check')
        self.assertEqual(return_code, 0, output)
        self.assertEqual((self.repository.root / 'cs' / 'math' / 'README.md').read_text(encoding='utf-8'), generated)


class WholeRepositoryTests(unittest.TestCase):
    """지금 저장소 전체 — 실습 규칙을 더해도 위반 0, 검사한 폴더 수 = cs/ 아래 글이 있는 리프 수 + 학습 파일이 있는 변천사 편 수."""

    def test_저장소_전체_검사는_위반_0이다(self):
        completed = subprocess.run(
            [sys.executable, str(CHECKER_SOURCE), '--all'], cwd=REPOSITORY_ROOT, capture_output=True,
            text=True, encoding='utf-8', timeout=600, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
        output = completed.stdout + completed.stderr
        self.assertNotIn('Traceback', output, output[-2000:])
        self.assertEqual(completed.returncode, 0, output[-2000:])
        summary = re.search(r'== (\d+) PASS / (\d+) FAIL', output)
        self.assertIsNotNone(summary, output[-2000:])
        leaf_count = 0
        for directory_path, directory_names, file_names in os.walk(REPOSITORY_ROOT / 'cs'):
            if 'practice' in Path(directory_path).relative_to(REPOSITORY_ROOT / 'cs').parts:
                continue
            if '1-question.md' in file_names:
                leaf_count += 1
        episode_count = 0   # 학습 파일(이름을 소문자로 본다)이 하나라도 있는 변천사 편 — 검사기의 함수를 쓰지 않고 센다
        for directory_path, directory_names, file_names in os.walk(REPOSITORY_ROOT / 'history'):
            if {name.lower() for name in file_names} & {'1-question.md', '3-answer.md', '4-study.md'}:
                episode_count += 1
        self.assertEqual(int(summary.group(2)), 0, output[-2000:])
        self.assertEqual(int(summary.group(1)), leaf_count + episode_count, output[-2000:])

    def test_생성_문서는_생성기_출력과_같다(self):
        completed = subprocess.run(
            [sys.executable, str(GENERATOR_SOURCE), '--check'], cwd=REPOSITORY_ROOT, capture_output=True,
            text=True, encoding='utf-8', timeout=120, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)


if __name__ == '__main__':
    unittest.main()
