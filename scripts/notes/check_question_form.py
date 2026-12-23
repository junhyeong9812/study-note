#!/usr/bin/env python3
"""질문 글의 꼴 검사 — 사이트의 퀴즈가 `1-question.md` 와 `3-answer.md` 를 질문 단위로 쪼갤 수 있고, 쪼갤 때 버려지는 글이 없는가.
인자: 주제 폴더(여러 개) 또는 --all(QUIZ_ROOTS 아래에서 두 파일 가운데 하나라도 있는 폴더 전부 — `practice/` 안은 보지 않는다).

쪼개는 규칙은 backend `QuizSplitter` 와 같다(그쪽을 고치면 여기도 고친다):
  질문 = `## 질문` 절 안의 0열 `N. ` 줄부터 다음 번호 줄이나 다음 제목 앞까지. `#` · `##` 제목이 절을 끝내고, `###` 이하는 묶음 이름이다.
  정답 = 파일 어디서든 0열 `### N.` 제목부터 다음 1~3단계 제목 앞까지. 코드 울타리 안의 줄은 어느 쪽도 보지 않는다.
error(exit 1):
  짝 — 파일 없음 · `## 질문` 절 없음 · 번호 질문 없음 · 질문이나 정답의 겹친 번호 · 정답 없는 질문 · 질문 없는 정답
  울타리 — 닫히지 않은 코드 울타리(그 뒤의 질문과 정답이 모두 코드로 읽힌다)
  빈 정답 — 몸이 비었는데 제목도 비었거나 질문의 제목과 같음. 화면은 정답의 제목도 그리므로 제목에 답을 적은 것은 맞다
  버려지는 글 — 첫 번호 줄 앞의 코드나 표 · 질문들 사이의 제목 아래에서 다음 번호 줄까지의 글 · 정답을 끊은 번호 없는 제목 아래의 글.
    HTML 주석은 글로 세지 않는다. KNOWN_DROPPED 의 폴더는 WARN 으로 찍기만 한다.
  --all 에서 주제가 하나도 없는 뿌리(폴더 이름이 바뀌어 아무것도 안 본 채 통과하지 않게).
보지 못하는 것: 마지막 정답 뒤의 `##` 절은 `## 실행 검증` 같은 맺음 절로 본다 — 그 정답의 이어지는 글이어도 가르지 못한다.
글의 다른 규칙(제목 · 절 · 링크 · metadata)은 check_notes.py 가 본다."""
import collections, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
QUIZ_ROOTS = ('cs', 'playground', 'languages', 'history')
QUESTION_FILE, ANSWER_FILE = '1-question.md', '3-answer.md'
# 버려지는 글이 이미 있는 폴더 — 글을 고치면 여기서 뺀다. 새 폴더는 더하지 않는다.
KNOWN_DROPPED = {
    # 첫 질문 앞의 지문
    'cs/api-design/22-case-order-point', 'cs/api-design/23-case-coupon-issue', 'cs/api-design/24-case-stock-deduct',
    'cs/api-design/25-case-settlement-report', 'cs/api-design/26-case-delivery-webhook', 'cs/api-design/27-case-refund',
    # `### B. 개념` 아래의 번호 없는 질문들
    'cs/algorithm/21-dp-basics', 'cs/algorithm/22-dp-advanced', 'cs/algorithm/23-greedy',
    'cs/algorithm/24-divide-conquer', 'cs/algorithm/25-string-matching', 'cs/algorithm/30-sweeping',
    # 정답들 사이의 `## 부록` · `## 정리`
    'cs/algorithm/19-network-flow', 'cs/data-structure/20-radix-trie',
}

FENCE = re.compile(r'\s*(`{3,}|~{3,})(.*)')
HEADING = re.compile(r'(#{1,6})(?:[ \t]|$)')
QUESTION_NUMBER = re.compile(r'([0-9]{1,9})\. ')
ANSWER_HEADING = re.compile(r'###[ \t]+([0-9]{1,9})\.(?:[ \t]+(.*))?')
COMMENT = re.compile(r'<!--.*?-->', re.DOTALL)
TABLE_ROW = re.compile(r'\s*\|')
QUESTION_KIND = re.compile(r'\s*\([^()]*\)\s*$')   # 제목 끝의 (왜) · (예측)

def read_lines(text):
    """([(줄, 울타리 안인가)], 닫히지 않은 울타리의 줄 번호 또는 None). 울타리 안 = 여는 줄 · 닫는 줄 포함.
    들여쓴 울타리도 울타리다(칸 수를 보지 않는다)."""
    lines, fence, opened_at = [], None, None
    for line_number, line in enumerate(text.split('\n'), 1):
        match = FENCE.fullmatch(line)
        marker, rest = match.groups() if match else ('', '')
        inside_fence = fence is not None
        if inside_fence:
            if marker[:1] == fence[0] and len(marker) >= len(fence) and not rest.strip():
                fence, opened_at = None, None
        elif marker and not (marker[0] == '`' and '`' in rest):   # 뒤 글에 백틱이 있으면 인라인 코드다
            fence, opened_at, inside_fence = marker, line_number, True
        lines.append((line, inside_fence))
    return lines, opened_at

def visible(lines):
    """HTML 주석과 빈 줄만 있으면 빈 문자열."""
    return COMMENT.sub('', '\n'.join(lines)).strip()

def read_questions(text):
    """([(번호, 제목)], 버려지는 글의 까닭들) — `## 질문` 절이 없으면 (None, [])."""
    questions, dropped, found_section = [], [], False
    inside = in_question = section_has_question = False
    heading_line, skipped, skipped_material = '', [], False

    def finish_skipped():
        """어느 질문에도 들지 않은 글을 판정한다."""
        nonlocal skipped, skipped_material
        if visible(skipped):
            if section_has_question:
                dropped.append(f'{QUESTION_FILE}: 제목 `{heading_line}` 이 앞 질문을 끝내 그 아래의 글이 버려짐')
            elif skipped_material:
                dropped.append(f'{QUESTION_FILE}: 첫 번호 줄 앞의 코드나 표가 버려짐 — 쓰는 질문 안에 둔다')
        skipped, skipped_material = [], False

    for line, fenced in read_lines(text)[0]:
        heading = None if fenced else HEADING.match(line)
        if heading:
            finish_skipped()
            if len(heading.group(1)) <= 2:
                inside = len(heading.group(1)) == 2 and line[2:].strip() == '질문'
                found_section = found_section or inside
                section_has_question = False
            heading_line, in_question = line.strip(), False
            continue
        if not inside:
            continue
        number = None if fenced else QUESTION_NUMBER.match(line)
        if number:
            finish_skipped()
            questions.append((int(number.group(1)), line[number.end():].strip()))
            in_question = section_has_question = True
        elif not in_question:
            skipped.append(line)
            skipped_material = skipped_material or fenced or bool(TABLE_ROW.match(line))
    finish_skipped()
    return (questions, dropped) if found_section else (None, [])

def read_answers(text):
    """([(번호, 제목, 몸)], 버려지는 글의 까닭들)."""
    answers, dropped = [], []
    body, cut_line, cut_level, skipped = None, None, 0, []

    def finish_cut(answer_follows):
        """정답을 끊은 제목 아래의 글을 판정한다 — `##` 은 뒤에 정답이 더 있을 때만(없으면 맺음 절이다)."""
        nonlocal cut_line, skipped
        if cut_line and visible(skipped) and (cut_level == 3 or answer_follows):
            dropped.append(f'{ANSWER_FILE}: 번호 없는 제목 `{cut_line}` 이 {answers[-1][0]}번 정답을 끝내 그 아래의 글이 버려짐')
        cut_line, skipped = None, []

    for line, fenced in read_lines(text)[0]:
        heading = None if fenced else HEADING.match(line)
        level = len(heading.group(1)) if heading else 0
        if 1 <= level <= 3:
            numbered = ANSWER_HEADING.fullmatch(line)
            if numbered:
                finish_cut(answer_follows=True)
                body = []
                answers.append((int(numbered.group(1)), (numbered.group(2) or '').strip(), body))
                continue
            if body is not None or (cut_line and cut_level == 3 and level < 3):
                finish_cut(answer_follows=False)
                cut_line, cut_level = line.strip(), level
            body = None
        elif body is not None:
            body.append(line)
        elif cut_line:
            skipped.append(line)
    finish_cut(answer_follows=False)
    return [(number, title, visible(lines)) for number, title, lines in answers], dropped

def form_errors(question_text, answer_text):
    """쪼갤 수 없는 까닭과 빈 정답 전부."""
    errors = []
    for file_name, text in ((QUESTION_FILE, question_text), (ANSWER_FILE, answer_text)):
        opened_at = read_lines(text)[1]
        if opened_at:
            errors.append(f'{file_name}: {opened_at}행의 코드 울타리가 닫히지 않음')
    questions, answers = read_questions(question_text)[0], read_answers(answer_text)[0]
    if questions is None:
        return errors + [f'{QUESTION_FILE}: `## 질문` 절이 없음']
    if not questions:
        return errors + [f'{QUESTION_FILE}: `## 질문` 절에 번호 질문(`N. …`)이 없음']
    question_numbers, answer_numbers = [question[0] for question in questions], [answer[0] for answer in answers]
    for file_name, numbers in ((QUESTION_FILE, question_numbers), (ANSWER_FILE, answer_numbers)):
        repeated = sorted(number for number, count in collections.Counter(numbers).items() if count > 1)
        if repeated:
            errors.append(f'{file_name}: 겹친 번호 {repeated}')
    missing = sorted(set(question_numbers) - set(answer_numbers))
    extra = sorted(set(answer_numbers) - set(question_numbers))
    if missing:
        errors.append(f'{ANSWER_FILE}: 정답(`### N.`)이 없는 질문 {missing}')
    if extra:
        errors.append(f'{QUESTION_FILE}: 질문(`N. …`)이 없는 정답 {extra}')
    question_titles = {number: QUESTION_KIND.sub('', title) for number, title in questions}
    empty = [number for number, title, body in answers
             if not body and QUESTION_KIND.sub('', title) in ('', question_titles.get(number))]
    if empty:
        errors.append(f'{ANSWER_FILE}: 몸이 비었고 제목에도 답이 없는 정답 {empty}')
    return errors

def dropped_text(question_text, answer_text):
    """쪼갤 때 어느 질문 · 정답에도 들지 않고 버려지는 글."""
    return read_questions(question_text)[1] + read_answers(answer_text)[1]

def check(folder):
    """(errors, warnings)."""
    texts, errors = [], []
    for file_name in (QUESTION_FILE, ANSWER_FILE):
        path = os.path.join(folder, file_name)
        if os.path.isfile(path):
            with open(path, encoding='utf-8') as file:
                texts.append(file.read())
        else:
            errors.append(f'{file_name} 없음')
    if errors:
        return errors, []
    errors, dropped = form_errors(*texts), dropped_text(*texts)
    if os.path.relpath(os.path.abspath(folder), ROOT) in KNOWN_DROPPED:
        return errors, dropped
    return errors + dropped, []

def topics_under(root):
    topics = []
    for directory, directory_names, file_names in os.walk(os.path.join(ROOT, root)):
        if 'practice' in directory_names:   # 실습 폴더 안의 md 는 글이 아니다
            directory_names.remove('practice')
        if QUESTION_FILE in file_names or ANSWER_FILE in file_names:
            topics.append(os.path.relpath(directory, ROOT))
    return sorted(topics)

def report(folders):
    """틀린 폴더와 WARN 을 찍고 틀린 폴더의 수를 돌려준다."""
    failed = 0
    for folder in folders:
        errors, warnings = check(folder)
        for warning in warnings:
            print(f'WARN {folder}\n      {warning}')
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
