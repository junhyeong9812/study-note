#!/usr/bin/env python3
"""질문 글의 꼴 검사 — 사이트의 퀴즈가 `1-question.md` 와 `3-answer.md` 를 질문 단위로 쪼갤 수 있는가.
인자: 주제 폴더(여러 개) 또는 --all(QUIZ_ROOTS 아래에서 두 파일 가운데 하나라도 있는 폴더 전부 — `practice/` 안은 보지 않는다).

규칙은 backend `QuizSplitter` 와 같다(그쪽을 고치면 여기도 고친다):
  질문 = `## 질문` 절 안의 0열 `N. ` 줄. `#` · `##` 제목이 절을 끝내고, `###` 이하는 묶음 이름이라 질문이 아니다.
  정답 = 파일 어디서든 0열 `### N.` 제목. 코드 울타리 안의 줄은 어느 쪽도 보지 않는다.
error(exit 1): 파일 없음 · `## 질문` 절 없음 · 번호 질문 없음 · 질문이나 정답의 겹친 번호 · 정답 없는 질문 · 질문 없는 정답 ·
  --all 에서 주제가 하나도 없는 뿌리(폴더 이름이 바뀌어 아무것도 안 본 채 통과하지 않게).
글의 다른 규칙(제목 · 절 · 링크 · metadata)은 check_notes.py 가 본다."""
import collections, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
QUIZ_ROOTS = ('cs', 'playground', 'languages', 'history')
QUESTION_FILE, ANSWER_FILE = '1-question.md', '3-answer.md'

FENCE = re.compile(r'\s*(`{3,}|~{3,})(.*)')
HEADING = re.compile(r'(#{1,6})(?:[ \t]|$)')
QUESTION_NUMBER = re.compile(r'([0-9]{1,9})\. ')
ANSWER_HEADING = re.compile(r'###[ \t]+([0-9]{1,9})\.(?:[ \t]+.*)?')

def lines_outside_fence(text):
    """코드 울타리(여는 줄 · 닫는 줄 포함) 밖의 줄. 들여쓴 울타리도 울타리다(칸 수를 보지 않는다)."""
    lines, fence = [], None
    for line in text.split('\n'):
        match = FENCE.fullmatch(line)
        marker, rest = match.groups() if match else ('', '')
        if fence:
            if marker[:1] == fence[0] and len(marker) >= len(fence) and not rest.strip():
                fence = None
        elif marker and not (marker[0] == '`' and '`' in rest):   # 뒤 글에 백틱이 있으면 인라인 코드다
            fence = marker
        else:
            lines.append(line)
    return lines

def question_numbers(text):
    """`## 질문` 절의 질문 번호들(나온 차례) — 절이 없으면 None."""
    numbers, inside, found_section = [], False, False
    for line in lines_outside_fence(text):
        heading = HEADING.match(line)
        if heading:
            if len(heading.group(1)) <= 2:
                inside = len(heading.group(1)) == 2 and line[2:].strip() == '질문'
                found_section = found_section or inside
            continue
        number = QUESTION_NUMBER.match(line)
        if inside and number:
            numbers.append(int(number.group(1)))
    return numbers if found_section else None

def answer_numbers(text):
    matches = (ANSWER_HEADING.fullmatch(line) for line in lines_outside_fence(text))
    return [int(match.group(1)) for match in matches if match]

def form_errors(question_text, answer_text):
    """쪼갤 수 없는 까닭 전부."""
    questions, answers = question_numbers(question_text), answer_numbers(answer_text)
    if questions is None:
        return [f'{QUESTION_FILE}: `## 질문` 절이 없음']
    if not questions:
        return [f'{QUESTION_FILE}: `## 질문` 절에 번호 질문(`N. …`)이 없음']
    errors = []
    for file_name, numbers in ((QUESTION_FILE, questions), (ANSWER_FILE, answers)):
        repeated = sorted(number for number, count in collections.Counter(numbers).items() if count > 1)
        if repeated:
            errors.append(f'{file_name}: 겹친 번호 {repeated}')
    missing, extra = sorted(set(questions) - set(answers)), sorted(set(answers) - set(questions))
    if missing:
        errors.append(f'{ANSWER_FILE}: 정답(`### N.`)이 없는 질문 {missing}')
    if extra:
        errors.append(f'{QUESTION_FILE}: 질문(`N. …`)이 없는 정답 {extra}')
    return errors

def check(folder):
    texts, errors = [], []
    for file_name in (QUESTION_FILE, ANSWER_FILE):
        path = os.path.join(folder, file_name)
        if os.path.isfile(path):
            with open(path, encoding='utf-8') as file:
                texts.append(file.read())
        else:
            errors.append(f'{file_name} 없음')
    return errors or form_errors(*texts)

def topics_under(root):
    topics = []
    for directory, directory_names, file_names in os.walk(os.path.join(ROOT, root)):
        if 'practice' in directory_names:   # 실습 폴더 안의 md 는 글이 아니다
            directory_names.remove('practice')
        if QUESTION_FILE in file_names or ANSWER_FILE in file_names:
            topics.append(os.path.relpath(directory, ROOT))
    return sorted(topics)

def report(folders):
    """틀린 폴더를 찍고 그 수를 돌려준다."""
    failed = 0
    for folder in folders:
        errors = check(folder)
        if errors:
            failed += 1
            print(f'FAIL {folder}')
            for error in errors:
                print('     ', error)
    return failed

if __name__ == '__main__':
    arguments = sys.argv[1:]
    if not arguments or ('--all' in arguments and arguments != ['--all']):
        sys.exit('사용법: check_question_form.py <주제 폴더>... | --all')
    if arguments == ['--all']:
        os.chdir(ROOT)
        groups = [(root, topics_under(root)) for root in QUIZ_ROOTS]
    else:
        groups = [('인자', arguments)]
    summary, broken = [], False
    for name, folders in groups:
        failed = report(folders)
        if not folders:
            print(f'FAIL {name}\n      주제가 하나도 없음')
        broken = broken or bool(failed) or not folders
        summary.append(f'{name} {len(folders) - failed} PASS / {failed} FAIL')
    print('== ' + ' · '.join(summary))
    sys.exit(1 if broken else 0)
