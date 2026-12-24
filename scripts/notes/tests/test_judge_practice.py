#!/usr/bin/env python3
"""문제 채점 스크립트(judge_practice.py) — 느린 시작 코드는 떨어지고 모범 답안은 통과하는 문제만 PASS.

실행: python3 -m unittest discover -s scripts/notes/tests -v   (저장소 루트에서)

진짜 러너와 Docker 는 쓰지 않는다. 127.0.0.1 의 임시 포트에 띄운 가짜 러너가 정해 둔 답을 차례대로 돌려주고 받은 요청을 적어 둔다.
스크립트는 따로 띄워 exit code 와 출력으로 본다.
"""
import base64
import http.server
import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'judge_practice.py'
SECRET = 'fake-secret-for-tests'

PERFORMANCE_FILES = {
    'problem.md': '# 성능 — 합치기\n\n합친다.\n',
    'practice.json': json.dumps({'language': 'python', 'kind': 'code', 'title': '성능 — 합치기',
                                 'time_limit_seconds': 30}, ensure_ascii=False),
    'starter/merge.py': 'SLOW = True\n',
    'solution/merge.py': 'SLOW = False\n',
    'tests/test_behavior.py': 'def test_value(): ...\n',
    'tests/test_cost.py': 'def test_held(): ...\n',
    'tests/counted.py': 'LIMIT = 2\n',
}
ORDINARY_FILES = {
    **{path: content for path, content in PERFORMANCE_FILES.items() if path != 'tests/test_behavior.py'},
    'practice.json': json.dumps({'language': 'python', 'kind': 'code', 'title': '경계 찾기',
                                 'time_limit_seconds': 30}, ensure_ascii=False),
}


def run_result(status, outcomes, **fields):
    """러너가 200 으로 주는 채점의 결과 — outcomes 는 테스트 이름 → 결과."""
    tests = [{'name': name, 'outcome': outcome, 'message': '' if outcome == 'passed' else f'{name} 의 까닭\n둘째 줄',
              'duration_seconds': 0.1} for name, outcome in outcomes.items()]
    return 200, {'status': status, 'tests': tests, 'duration_seconds': 1.5, **fields}


ALL_PASSED = run_result('passed', {'test_behavior::test_value': 'passed', 'test_cost::test_held': 'passed'})
SLOW_STARTER = run_result('failed', {'test_behavior::test_value': 'passed', 'test_cost::test_held': 'failed'})


class FakeRunner:
    """정해 둔 답을 차례대로 돌려주는 러너. 답이 떨어지면 500 이다."""

    def __init__(self, test_case, answers):
        self.requests = []
        remaining = list(answers)
        requests = self.requests

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                body = self.rfile.read(int(self.headers['Content-Length']))
                requests.append({'path': self.path, 'secret': self.headers.get('X-Runner-Secret'), 'body': json.loads(body)})
                status, answer = remaining.pop(0) if remaining else (500, {'status': 'no_more_answers'})
                payload = answer if isinstance(answer, bytes) else json.dumps(answer).encode()
                self.send_response(status)
                self.send_header('Content-Length', str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            def log_message(self, *arguments):
                pass

        server = http.server.HTTPServer(('127.0.0.1', 0), Handler)
        self.url = f'http://127.0.0.1:{server.server_port}'
        thread = threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True)
        thread.start()
        test_case.addCleanup(thread.join)
        test_case.addCleanup(server.server_close)
        test_case.addCleanup(server.shutdown)


class JudgePracticeTests(unittest.TestCase):

    def practice(self, files, name='01-merge'):
        temporary_directory = tempfile.TemporaryDirectory(prefix='judge-practice-')
        self.addCleanup(temporary_directory.cleanup)
        folder = Path(temporary_directory.name) / name
        for relative_path, content in files.items():
            target = folder / relative_path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding='utf-8')
        return str(folder)

    def run_script(self, *arguments, url='http://127.0.0.1:1', secret=SECRET):
        environment = {name: value for name, value in os.environ.items() if name not in ('RUNNER_URL', 'RUNNER_SECRET')}
        environment.update({'PYTHONIOENCODING': 'utf-8', 'PYTHONDONTWRITEBYTECODE': '1'})
        environment.update({name: value for name, value in (('RUNNER_URL', url), ('RUNNER_SECRET', secret)) if value})
        completed = subprocess.run([sys.executable, str(SCRIPT), *arguments], capture_output=True, text=True,
                                   encoding='utf-8', timeout=60, env=environment)
        output = completed.stdout + completed.stderr
        self.assertNotIn('Traceback', output, output)
        for hidden in (url, secret):
            if hidden:
                self.assertNotIn(hidden, output, '주소나 비밀값이 출력에 나왔다')
        return completed.returncode, output

    def judge(self, files, *answers):
        """문제 하나를 가짜 러너로 — (exit code, 출력, 러너가 받은 요청들)."""
        runner = FakeRunner(self, answers)
        return_code, output = self.run_script(self.practice(files), url=runner.url)
        return return_code, output, runner.requests

    def assert_rejected(self, files, answers, *keywords):
        return_code, output, _ = self.judge(files, *answers)
        self.assertEqual(return_code, 1, output)
        self.assertIn('FAIL ', output)
        error_lines = [line for line in output.splitlines() if '틀림:' in line]
        self.assertTrue(any(all(keyword in line for keyword in keywords) for line in error_lines),
                        f'{keywords} 를 모두 담은 까닭이 없음:\n{output}')

    # --- 통과하는 문제와 러너에 보내는 것 ---

    def test_slow_starter_and_passing_solution_is_accepted(self):
        return_code, output, _ = self.judge(PERFORMANCE_FILES, ALL_PASSED, SLOW_STARTER)
        self.assertEqual(return_code, 0, output)
        self.assertIn('성능 문제', output)
        self.assertIn('== 1 PASS / 0 FAIL', output)

    def test_solution_is_a_baseline_and_starter_is_judged_against_its_names(self):
        _, _, (first, second) = self.judge(PERFORMANCE_FILES, ALL_PASSED, SLOW_STARTER)
        self.assertEqual([(request['path'], request['secret']) for request in (first, second)], [('/runs', SECRET)] * 2)
        self.assertEqual((first['body']['mode'], second['body']['mode']), ('baseline', 'judge'))
        self.assertNotIn('expected_tests', first['body'])
        self.assertEqual(second['body']['expected_tests'], ['test_behavior::test_value', 'test_cost::test_held'])
        for request, content in ((first, 'SLOW = False\n'), (second, 'SLOW = True\n')):
            self.assertEqual(request['body']['files'],
                             [{'path': 'merge.py', 'content_base64': base64.b64encode(content.encode()).decode()}])
            self.assertEqual([file['path'] for file in request['body']['tests']],
                             ['counted.py', 'test_behavior.py', 'test_cost.py'])
            self.assertEqual((request['body']['language'], request['body']['time_limit_seconds']), ('python', 30))

    def test_ordinary_problem_only_needs_a_failing_starter(self):
        solution = run_result('passed', {'test_cost::test_held': 'passed', 'test_boundary::test_empty': 'passed'})
        starter = run_result('failed', {'test_cost::test_held': 'passed', 'test_boundary::test_empty': 'error'})
        return_code, output, _ = self.judge(ORDINARY_FILES, solution, starter)
        self.assertEqual(return_code, 0, output)
        self.assertIn('보통 문제', output)

    # --- 문제가 제 일을 하지 못하는 경우 ---

    def test_starter_that_passes_is_rejected(self):
        self.assert_rejected(PERFORMANCE_FILES, [ALL_PASSED, ALL_PASSED], '시작 코드가 passed')

    def test_ordinary_starter_that_passes_is_rejected(self):
        passed = run_result('passed', {'test_cost::test_held': 'passed'})
        self.assert_rejected(ORDINARY_FILES, [passed, passed], '시작 코드가 passed')

    def test_starter_that_does_not_end_as_failed_is_rejected(self):
        for status in ('timeout', 'memory_exceeded', 'incomplete'):
            with self.subTest(status=status):
                self.assert_rejected(PERFORMANCE_FILES, [ALL_PASSED, run_result(status, {})], f'시작 코드가 {status}')

    def test_one_cost_test_that_the_starter_passes_is_rejected(self):
        names = {'test_behavior::test_value': 'passed', 'test_cost::test_held': 'passed', 'test_cost::test_loose': 'passed'}
        self.assert_rejected(PERFORMANCE_FILES,
                             [run_result('passed', names), run_result('failed', {**names, 'test_cost::test_held': 'failed'})],
                             'test_cost::test_loose', '시작 코드가 통과한다')

    def test_starter_that_fails_a_behavior_test_is_rejected(self):
        starter = run_result('failed', {'test_behavior::test_value': 'failed', 'test_cost::test_held': 'failed'})
        self.assert_rejected(PERFORMANCE_FILES, [ALL_PASSED, starter], 'test_behavior::test_value', '떨어진다', '의 까닭')

    def test_cost_test_that_ends_with_an_error_is_rejected(self):
        starter = run_result('failed', {'test_behavior::test_value': 'passed', 'test_cost::test_held': 'error'})
        self.assert_rejected(PERFORMANCE_FILES, [ALL_PASSED, starter], 'test_cost::test_held', 'error')

    def test_test_that_is_neither_cost_nor_behavior_is_rejected(self):
        # 테스트 함수의 이름이 아니라 파일(첫 조각)로 가른다.
        starter = run_result('failed', {'test_behavior::test_value': 'passed', 'test_cost::test_held': 'failed',
                                        'test_other::test_cost_of_reading': 'failed'})
        self.assert_rejected(PERFORMANCE_FILES, [ALL_PASSED, starter], 'test_other::test_cost_of_reading', '알 수 없다')

    def test_result_without_behavior_tests_is_rejected(self):
        self.assert_rejected(PERFORMANCE_FILES, [ALL_PASSED, run_result('failed', {'test_cost::test_held': 'failed'})],
                             'behavior 테스트가 없다')

    def test_solution_that_does_not_pass_is_rejected_without_judging_the_starter(self):
        solution = run_result('failed', {'test_behavior::test_value': 'failed', 'test_cost::test_held': 'passed'})
        return_code, output, requests = self.judge(PERFORMANCE_FILES, solution, SLOW_STARTER)
        self.assertEqual(return_code, 1, output)
        self.assertIn('모범 답안이 failed', output)
        self.assertIn('test_behavior::test_value 의 까닭', output)
        self.assertEqual(len(requests), 1)

    def test_title_and_test_files_must_agree(self):
        untitled = {**PERFORMANCE_FILES, 'practice.json': ORDINARY_FILES['practice.json']}
        unsplit = {**ORDINARY_FILES, 'practice.json': PERFORMANCE_FILES['practice.json']}
        for files in (untitled, unsplit):
            with self.subTest(files=sorted(files)):
                self.assert_rejected(files, [ALL_PASSED, SLOW_STARTER], '어긋난다')

    def test_broken_folder_shape_is_rejected_before_calling_the_runner(self):
        without_solution = {path: content for path, content in PERFORMANCE_FILES.items() if not path.startswith('solution/')}
        for files, keyword in ((without_solution, 'solution/'), ({**PERFORMANCE_FILES, 'practice.json': '{'}, 'JSON')):
            with self.subTest(keyword=keyword):
                return_code, output, requests = self.judge(files, ALL_PASSED, SLOW_STARTER)
                self.assertEqual(return_code, 1, output)
                self.assertIn(keyword, output)
                self.assertEqual(requests, [])

    # --- 채점하지 못한 경우 — 통과로 보이지 않는다 ---

    def test_runner_answer_that_is_not_a_verdict_is_rejected(self):
        for answer, keyword in (((401, {'status': 'unauthorized'}), 'unauthorized'), ((429, {'status': 'busy'}), 'busy'),
                                ((422, {'status': 'invalid_input', 'reason': 'bad_language'}), 'bad_language'),
                                ((200, b'not json'), 'JSONDecodeError'), ((200, []), 'JSON 객체')):
            with self.subTest(keyword=keyword):
                self.assert_rejected(PERFORMANCE_FILES, [answer], keyword)

    def test_unreachable_runner_is_rejected(self):
        return_code, output = self.run_script(self.practice(PERFORMANCE_FILES))
        self.assertEqual(return_code, 1, output)
        self.assertIn('러너에 닿지 못했다', output)

    def test_bad_address_or_secret_does_not_reach_the_output(self):
        folder = self.practice(PERFORMANCE_FILES)
        for settings in ({'url': 'no-scheme:17'}, {'url': 'http://host:not-a-port'}, {'secret': 'first-line\nsecond-line'}):
            with self.subTest(settings=settings):
                return_code, output = self.run_script(folder, **settings)
                self.assertEqual(return_code, 1, output)
                self.assertNotIn('second-line', output)

    def test_one_bad_problem_among_good_ones_fails_the_run(self):
        runner = FakeRunner(self, [ALL_PASSED, ALL_PASSED, ALL_PASSED, SLOW_STARTER])
        return_code, output = self.run_script(self.practice(PERFORMANCE_FILES, '01-loose'),
                                              self.practice(PERFORMANCE_FILES, '02-tight'), url=runner.url)
        self.assertEqual(return_code, 1, output)
        self.assertIn('== 1 PASS / 1 FAIL', output)

    def test_missing_arguments_or_environment_is_a_usage_error(self):
        folder = self.practice(PERFORMANCE_FILES)
        for arguments, settings, keyword in (((), {}, '사용법'), ((folder,), {'url': None}, 'RUNNER_URL'),
                                             ((folder,), {'secret': None}, 'RUNNER_SECRET')):
            with self.subTest(keyword=keyword):
                return_code, output = self.run_script(*arguments, **settings)
                self.assertEqual(return_code, 2, output)
                self.assertIn(keyword, output)


if __name__ == '__main__':
    unittest.main()
