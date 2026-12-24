#!/usr/bin/env python3
"""실습 문제를 러너로 채점해 문제가 제 일을 하는지 본다 — 인자: 실습 폴더(여러 개).

  RUNNER_URL=http://… RUNNER_SECRET=… python3 scripts/notes/judge_practice.py <주제 폴더>/practice/<번호-이름>…

폴더마다 두 번 채점한다.
- 모범 답안(`solution/`)은 `passed` 여야 한다.
- 시작 코드(`starter/`)는 `failed` 여야 한다. `timeout` · `memory_exceeded` · `incomplete` 는 문제가 덜 만들어진 것이다.

성능 문제는 하나를 더 본다: 시작 코드가 `behavior` 테스트는 모두 통과하고 `cost` 테스트에서는 모두 떨어진다(outcome 이 `failed` —
단언이 아닌 예외로 끝난 `error` 는 아니다). `cost` 테스트가 하나라도 통과하면 느린 답을 막지 못하는 테스트다.
성능 문제 = `tests/` 에 이름에 `cost` 가 든 테스트 파일과 `behavior` 가 든 테스트 파일이 함께 있는 것. 제목이 `성능 — ` 으로 시작하는지와
어긋나면 틀림이다(파일 이름을 잘못 지어 보통 문제로 조용히 넘어가지 않게).

꼴은 check_notes.py 의 실습 규칙으로 먼저 본다. 러너의 주소와 비밀값은 출력하지 않는다.
exit 0 = 모두 맞음 · 1 = 틀린 문제가 있거나 채점하지 못함 · 2 = 인자나 환경 변수가 없음.
단순화: 테스트가 `cost` 인지 `behavior` 인지는 결과 이름의 첫 조각(`test_cost::…` · `pkg.CostTest::…`)으로 가른다. Go 의 결과 이름에는
파일 이름이 없어 "어느 쪽인지 알 수 없다"로 틀림이 된다 — Go 성능 문제를 만들 때 고친다.
"""
import base64
import http.client
import json
import os
import sys
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_notes import practice_folder_errors

PERFORMANCE_TITLE = '성능 — '
KINDS = ('cost', 'behavior')
ANSWER_MARGIN_SECONDS = 120   # 러너는 시간 제한 + 10초에 실행을 끊고, 뒷정리를 마친 뒤에 답한다


class JudgeError(Exception):
    """채점하지 못했다 — 글은 그대로 출력되므로 주소와 비밀값을 넣지 않는다."""


def folder_files(folder):
    """folder 아래의 파일 전부를 러너가 받는 꼴로."""
    return [{'path': path.relative_to(folder).as_posix(),
             'content_base64': base64.b64encode(path.read_bytes()).decode('ascii')}
            for path in sorted(folder.rglob('*')) if path.is_file()]


def request_run(runner_url, secret, body):
    """POST /runs — 채점의 결과(dict)를 돌려준다. 판정이 아닌 답이면 JudgeError."""
    try:
        address = urlsplit(runner_url)
        port = address.port
    except ValueError:
        address = port = None
    if address is None or address.scheme != 'http' or not address.hostname:
        raise JudgeError('RUNNER_URL 이 http:// 로 시작하는 주소가 아니다')
    connection = http.client.HTTPConnection(address.hostname, port,
                                            timeout=body['time_limit_seconds'] + ANSWER_MARGIN_SECONDS)
    try:
        connection.request('POST', '/runs', json.dumps(body),
                           {'X-Runner-Secret': secret, 'Content-Type': 'application/json'})
        response = connection.getresponse()
        answer = json.loads(response.read())
    except OSError as error:
        raise JudgeError(f'러너에 닿지 못했다 ({type(error).__name__}) — 러너가 떠 있는지 본다') from None
    except (http.client.HTTPException, ValueError) as error:
        raise JudgeError(f'러너와 주고받지 못했다 ({type(error).__name__}) — 주소 · 비밀값의 꼴과 러너의 판을 본다') from None
    finally:
        connection.close()
    if not isinstance(answer, dict):
        raise JudgeError(f'러너의 답이 JSON 객체가 아니다 (HTTP {response.status})')
    if response.status != 200:
        details = [str(answer[field]) for field in ('status', 'reason', 'rejected_paths') if answer.get(field)]
        raise JudgeError(f'러너가 채점하지 않았다 (HTTP {response.status} {" · ".join(details)})')
    return answer


def kinds_in(name):
    return [kind for kind in KINDS if kind in name.lower()]


def is_performance(practice):
    names = [path.name for path in (practice / 'tests').rglob('*') if path.is_file()]
    return all(any(kind in kinds_in(name) for name in names) for kind in KINDS)


def first_line(test):
    return (test.get('message') or '').strip().split('\n', 1)[0]


def summary(label, run):
    tests = run['tests']
    passed = sum(test['outcome'] == 'passed' for test in tests)
    reason = f' ({run["reason"]})' if run.get('reason') else ''
    return f'{label}: {run["status"]}{reason} · 테스트 {len(tests)}개 가운데 {passed}개 통과 · {run["duration_seconds"]:.1f}초'


def starter_split_errors(tests):
    """성능 문제의 시작 코드 — behavior 는 모두 통과, cost 는 모두 failed 인가."""
    errors, seen = [], set()
    for test in tests:
        name, outcome = test['name'], test['outcome']
        kinds = kinds_in(name.split('::', 1)[0])
        if len(kinds) != 1:
            errors.append(f'{name}: cost 테스트인지 behavior 테스트인지 알 수 없다')
            continue
        seen.add(kinds[0])
        if kinds == ['behavior'] and outcome != 'passed':
            errors.append(f'{name}: 시작 코드가 떨어진다 ({outcome}) — 시작 코드는 느려도 결과는 맞아야 한다. {first_line(test)}')
        elif kinds == ['cost'] and outcome == 'passed':
            errors.append(f'{name}: 시작 코드가 통과한다 — 느린 답을 막지 못한다(상한이나 입력의 크기를 본다)')
        elif kinds == ['cost'] and outcome != 'failed':
            errors.append(f'{name}: {outcome} — 계측기가 까닭을 적은 단언 실패로 끝나야 한다. {first_line(test)}')
    errors += [f'결과에 {kind} 테스트가 없다' for kind in KINDS if kind not in seen]
    return errors


def judge(practice, run):
    """실습 폴더 하나 — (알리는 줄, 틀린 곳). run(body) 는 채점의 결과를 돌려준다."""
    if not practice.is_dir():
        return [], ['폴더가 없다']
    shape_errors, _ = practice_folder_errors(str(practice), practice.name)
    if not (practice / 'solution').is_dir():
        shape_errors.append('solution/ 이 없다 — 모범 답안이 있어야 채점해 볼 수 있다')
    if shape_errors:
        return [], shape_errors
    settings = json.loads((practice / 'practice.json').read_text(encoding='utf-8'))
    performance = is_performance(practice)
    if performance != settings['title'].startswith(PERFORMANCE_TITLE):
        return [], [f'제목의 앞말 `{PERFORMANCE_TITLE}` 과 테스트 파일이 어긋난다 — '
                    '성능 문제는 둘 다 갖춘다(이름에 cost 가 든 테스트 파일과 behavior 가 든 테스트 파일)']
    request = {'language': settings['language'], 'time_limit_seconds': settings['time_limit_seconds'],
               'tests': folder_files(practice / 'tests')}
    lines = ['성능 문제' if performance else '보통 문제']

    solution = run(dict(request, mode='baseline', files=folder_files(practice / 'solution')))
    lines.append(summary('모범 답안', solution))
    if solution['status'] != 'passed':
        return lines, [f'모범 답안이 {solution["status"]} — passed 여야 한다'] + [
            f'{test["name"]}: {test["outcome"]}. {first_line(test)}'
            for test in solution['tests'] if test['outcome'] != 'passed']

    starter = run(dict(request, mode='judge', files=folder_files(practice / 'starter'),
                       expected_tests=[test['name'] for test in solution['tests']]))
    lines.append(summary('시작 코드', starter))
    errors = []
    if starter['status'] != 'failed':
        errors.append(f'시작 코드가 {starter["status"]} — failed 여야 한다')
    if performance and starter['status'] in ('failed', 'passed'):
        errors += starter_split_errors(starter['tests'])
        lines += [f'  {test["name"]}: {first_line(test)}' for test in starter['tests'] if test['outcome'] == 'failed']
    return lines, errors


def main(arguments, environment):
    if not arguments:
        print('사용법: judge_practice.py <실습 폴더>…', file=sys.stderr)
        return 2
    missing = [name for name in ('RUNNER_URL', 'RUNNER_SECRET') if not environment.get(name)]
    if missing:
        print(f'환경 변수가 없다: {" · ".join(missing)} (러너를 띄우는 법 = cs/README.md 8절)', file=sys.stderr)
        return 2

    def run(body):
        return request_run(environment['RUNNER_URL'], environment['RUNNER_SECRET'], body)

    failed = 0
    for argument in arguments:
        try:
            lines, errors = judge(Path(argument), run)
        except JudgeError as error:
            lines, errors = [], [str(error)]
        print(('FAIL ' if errors else 'PASS ') + argument)
        for line in lines:
            print('    ', line)
        for error in errors:
            print('     틀림:', error)
        failed += bool(errors)
    print(f'== {len(arguments) - failed} PASS / {failed} FAIL')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:], os.environ))
