#!/usr/bin/env python3
"""검사기(check_notes.py)의 학습 콘텐츠 파일 규칙 — 주제 폴더의 `4-study.md`.

실행: python3 -m unittest discover -s scripts/notes/tests -v   (저장소 루트에서)

테스트는 임시 폴더에 가짜 저장소를 만들고 검사기를 그 저장소의 `scripts/notes/` 로 복사한다(검사기는 자기 파일
위치에서 저장소 루트를 정한다). 주제는 실제 주제 `cs/os/10-paging-and-tlb` 의 세 파일과 `metadata.md` 를 같은 경로로
복사하고, 정리 글이 가리키는 상대 링크의 대상은 빈 자리 파일로 만든다(깨진 링크 오류가 섞이지 않게).
테스트는 복사한 검사기의 `check(folder)` 의 반환(오류 · 경고 목록)과 CLI 의 종료 코드만 본다 — 내부 함수에 묶이지 않는다.

정한 계약(테스트가 고정하는 것 — 꼴과 규칙은 명세 `section-study-process/requirement-spec.md` 의 "조각 2 의 계약"과
"조각 2 의 계약 — 고침 1"):
- 질문의 이름은 `Q<번호>`(기존) · `N<수>`(새). `## 새 질문` 은 `- N1. (유형) <질문>` 목록이고 본문을 두지 않는다.
- `##` 는 `절` · `새 질문`(선택) · `힌트` · `정답의 요소` · `바꾼 질문` · `통합` 만, 이 차례로.
- `4-study.md` 의 오류 줄은 `4-study.md` 로 시작한다(기존 파일별 오류 `<파일>: <까닭>` 과 같은 꼴).
- 오류 줄에 들어가는 낱말(규칙을 가리키는 것):
  절 제목이 정리 글에 없음 → 그 제목과 `2-summary` · 같은 제목이 둘인데 부모 없음 → 그 제목과 `부모` ·
  본문이 없는 정리 글의 절 → 그 제목과 `본문` · 같은 절을 두 번 → 그 제목과 `두 번`
  읽기 전 질문이 없음 / 둘 → 그 절 제목과 `읽기 전 질문`
  `1-question.md` 에 없는 번호 → `Q<번호>` 와 `1-question` · 정의 없는 새 질문 → 그 이름과 `새 질문` ·
  어느 곳에도 속하지 않는 질문(기존 · 새 · 힌트 블록만 있는 것) → 그 이름과 `속하지 않` ·
  두 곳에 속함 → 그 이름과 `여러 곳` · 한 퀴즈 줄에 같은 질문 둘 → 그 이름과 `두 번` ·
  옛 꼴의 이름(`3`) → 그 자리(`퀴즈` | `힌트`)와 `이름`
  힌트 · 요소 · 바꾼 질문의 수, 힌트 번호의 차례 → 그 질문의 이름과 `힌트` | `요소` | `바꾼 질문`
  통합 → `통합` 과 `연결 쓰기` | `퀴즈`
  `##` 의 모르는 이름 → 그 이름 · 어긋난 차례 → `차례` · 빠진 필수 `##` → 그 이름과 `없`
  꼴이 아닌 줄 → `꼴` · 새 질문의 목록 줄 · 본문 → `새 질문`
  빈 절 → `빈 절` · 빈 불릿 → `빈 불릿` · 울타리 → `언어 태그` · H1 → `제목`
- 코드 울타리 안의 줄은 머리(`##` · `###`)로 세지 않는다(기존 `strip_fences` 와 같은 판정) — 울타리 안의 머리 꼴 줄은
  모르는 `##` · 절 · 질문으로 오류 줄에 나오지 않는다.
- `4-study.md` 가 없는 주제의 결과와, 있을 때 `4-study.md` 로 시작하지 않는 오류 · 경고는 지금과 같다.
"""
import importlib.util
import itertools
import os
import re
import unittest
import warnings
from pathlib import Path

from test_check_notes_practice import FakeRepository, note_files

REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
TOPIC = 'cs/os/10-paging-and-tlb'
TOPIC_TITLE = 'os/10-paging-and-tlb'
SOURCE_TOPIC = REPOSITORY_ROOT / TOPIC
EXISTING_FILES = ('1-question.md', '2-summary.md', '3-answer.md', 'metadata.md')
STUDY = '4-study.md'
REQUIRED_HEADINGS = ('절', '힌트', '정답의 요소', '바꾼 질문', '통합')

LINK_TARGET = re.compile(r'\]\(\s*<?([^)\s>]+)')
LOADED_CHECKERS = itertools.count()


# ---------------------------------------------------------------- 바른 4-study.md 를 만드는 재료

def default_sections():
    """`## 절` 아래 절들 — (제목, [읽기 전 질문들], [퀴즈 이름들]). 제목은 그 주제의 정리 글 `##` · `###` 제목 그대로이고
    본문이 있는 절만 고른다(`동작·원리` · `적용 — 풀어나가는 법` 은 바로 `###` 가 와 본문이 없다).
    Q1 ~ Q10 은 Q9 를 빼고 절마다 하나 이상에 속하고, Q9 는 통합에 속한다. `쓰이는 자료구조·알고리즘` 은 퀴즈가 없는 절."""
    return [
        ('해결하는 문제', ['프로그램마다 같은 주소를 쓰는데 서로 덮어쓰지 않게 하려면 무엇이 필요할까?'], ['N1']),
        ('주소 한 개의 분해 — x86-64 4단계', ['48비트 주소를 여러 조각으로 나눠 찾는다면 어떻게 나누겠나?'], ['Q1']),
        ('왜 여러 단계인가 — 크기 계산', ['주소 공간 전체를 한 표에 담으면 표가 얼마나 커질까?'], ['Q2', 'Q10']),
        ('페이지 테이블 항목(PTE)에 든 것', ['표의 한 칸에 주소 말고 무엇을 더 적어 두고 싶겠나?'], ['Q3']),
        ('요구 페이징 — 건드려야 생긴다', ['큰 메모리를 받았지만 일부만 쓴다면 언제 실제 메모리를 주겠나?'], ['Q4']),
        ('TLB — 번역 결과의 캐시', ['같은 주소를 매번 표 네 개로 찾는다면 어떻게 빠르게 하겠나?'], ['Q5', 'Q7', 'Q8']),
        ('큰 페이지 — TLB 도달 범위를 512배로', ['기억해 둘 칸 수가 정해져 있다면 한 칸이 맡는 범위를 어떻게 하겠나?'], ['Q6']),
        ('쓰이는 자료구조·알고리즘', ['여러 단계로 찾는 표와 자주 쓰는 결과를 기억하는 곳을 자료구조로 고른다면?'], []),
    ]


def default_new_questions():
    """`## 새 질문` 의 목록 줄들(이름 → 줄 전체)."""
    return {'N1': '- N1. (왜) 프로세스마다 따로 주소 공간을 주는 까닭은?'}


def default_entries(labels, count, kind):
    """질문마다 줄 count 개 — kind 는 hint | element | variant."""
    texts = {'hint': '방향', 'element': '요소', 'variant': '바꾼 질문'}
    return {label: [f'{label} 의 {texts[kind]} {index}.' for index in range(1, count + 1)] for label in labels}


ALL_LABELS = ['Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'Q6', 'Q7', 'Q8', 'Q9', 'Q10', 'N1']
DEFAULT_LINKS = ('- 연결 쓰기: 다단계 표와 TLB 가 서로의 약점을 어떻게 메우는지 써 보라.',)


def study_text(title=f'# {TOPIC_TITLE} — 학습', sections=None, new_questions=None, hints=None, elements=None,
               variants=None, integration_links=DEFAULT_LINKS, integration_quiz=('Q9',), hint_numbers=None):
    """명세의 꼴대로 `4-study.md` 의 글을 만든다. 기본값은 오류가 없는 글.
    hint_numbers: {이름: [번호들]} — 힌트 줄의 번호를 1 · 2 · 3 대신 이것으로 쓴다."""
    sections = default_sections() if sections is None else sections
    new_questions = default_new_questions() if new_questions is None else new_questions
    hints = default_entries(ALL_LABELS, 3, 'hint') if hints is None else hints
    elements = default_entries(ALL_LABELS, 2, 'element') if elements is None else elements
    variants = default_entries(ALL_LABELS, 1, 'variant') if variants is None else variants
    hint_numbers = hint_numbers or {}
    lines = [title, '', '## 절', '']
    for section_title, pre_questions, quiz in sections:
        lines.append(f'### {section_title}')
        lines += [f'- 읽기 전 질문: {pre_question}' for pre_question in pre_questions]
        if quiz:
            lines.append('- 퀴즈: ' + ', '.join(quiz))
        lines.append('')
    if new_questions:
        lines += ['## 새 질문', '']
        lines += list(new_questions.values())
        lines.append('')
    lines += ['## 힌트', '']
    for label, entries in hints.items():
        lines.append(f'### {label}')
        numbers = hint_numbers.get(label, range(1, len(entries) + 1))
        lines += [f'{number}. {entry}' for number, entry in zip(numbers, entries)]
        lines.append('')
    lines += ['## 정답의 요소', '']
    for label, entries in elements.items():
        lines.append(f'### {label}')
        lines += [f'- {entry}' for entry in entries]
        lines.append('')
    lines += ['## 바꾼 질문', '']
    for label, entries in variants.items():
        lines.append(f'### {label}')
        lines += [f'- {entry}' for entry in entries]
        lines.append('')
    lines.append('## 통합')
    lines += list(integration_links)
    if integration_quiz:
        lines.append('- 퀴즈: ' + ', '.join(integration_quiz))
    return '\n'.join(lines) + '\n'


def blocks(text):
    """글을 `##` 블록으로 나눈다 — (H1 쪽 머리, [(이름, 블록 글)])."""
    pieces = re.split(r'(?m)^(?=## )', text)
    return pieces[0], [(piece.split('\n', 1)[0][3:].strip(), piece) for piece in pieces[1:]]


def without_heading(text, name):
    head, parts = blocks(text)
    return head + ''.join(piece for heading, piece in parts if heading != name)


def swapped_headings(text, first, second):
    head, parts = blocks(text)
    names = [heading for heading, _ in parts]
    i, j = names.index(first), names.index(second)
    parts[i], parts[j] = parts[j], parts[i]
    return head + ''.join(piece if piece.endswith('\n\n') else piece + '\n' for _, piece in parts)


def inserted_before(text, anchor, addition):
    """anchor 줄(정확히 한 번 나오는 줄) 앞에 addition 을 넣는다."""
    assert text.count(f'\n{anchor}\n') == 1, anchor
    return text.replace(f'\n{anchor}\n', f'\n{addition}{anchor}\n')


def renamed_label(text, old, new):
    """글 전체에서 질문 이름 old 를 new 로 바꾼다(`Q1` 을 바꿔도 `Q10` 은 그대로)."""
    return re.sub(r'(?<![A-Za-z0-9])' + re.escape(old) + r'(?![0-9])', new, text)


def replaced_once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


def without(dictionary, label):
    return {key: value for key, value in dictionary.items() if key != label}


# ---------------------------------------------------------------- 가짜 저장소

class StudyTestCase(unittest.TestCase):
    """실제 주제 `cs/os/10-paging-and-tlb` 를 복사한 가짜 저장소에서 시작한다."""

    def setUp(self):
        self.repository = FakeRepository(self)
        for name in EXISTING_FILES:
            self.repository.write(f'{TOPIC}/{name}', (SOURCE_TOPIC / name).read_text(encoding='utf-8'))
        self.make_link_targets()
        self.checker = self.load_checker()
        self.topic = str(self.repository.root / TOPIC)

    def make_link_targets(self):
        """정리 글 · 질문 · 정답이 가리키는 상대 링크의 대상을 빈 자리 파일로 만든다(`1-question.md` 가 없어 글이 아니다)."""
        for name in EXISTING_FILES:
            text = (self.repository.root / TOPIC / name).read_text(encoding='utf-8')
            for target in LINK_TARGET.findall(text):
                if re.match(r'^[a-z]+:', target) or target.startswith(('#', '/')):
                    continue
                path = os.path.normpath(os.path.join(self.repository.root / TOPIC, target.split('#')[0].split('?')[0]))
                if not os.path.exists(path):
                    os.makedirs(os.path.dirname(path), exist_ok=True)
                    Path(path).write_text('# 자리\n\n링크 대상의 자리.\n', encoding='utf-8')

    def load_checker(self):
        path = self.repository.root / 'scripts' / 'notes' / 'check_notes.py'
        specification = importlib.util.spec_from_file_location(f'check_notes_study_{next(LOADED_CHECKERS)}', path)
        module = importlib.util.module_from_spec(specification)
        specification.loader.exec_module(module)
        return module

    def write_study(self, text):
        self.repository.write(f'{TOPIC}/{STUDY}', text)

    def check(self, folder=None):
        with warnings.catch_warnings():   # 검사기는 글 파일을 열고 닫지 않는다(CLI 한 번 실행에서는 무해) — 출력이 묻히지 않게
            warnings.simplefilter('ignore', ResourceWarning)
            return self.checker.check(folder or self.topic)

    def assert_accepted(self, text):
        self.write_study(text)
        errors, _ = self.check()
        self.assertEqual(errors, [], '\n'.join(errors))

    def assert_baseline_accepted(self):
        """바른 글(`study_text()`)이 지금의 주제 파일에서 오류 없이 통과한다."""
        self.write_study(study_text())
        baseline_errors, _ = self.check()
        self.assertEqual(baseline_errors, [], '견줄 바른 글이 이미 걸림:\n' + '\n'.join(baseline_errors))

    def assert_rejected(self, text, *keywords, baseline=True, excluding=None):
        """먼저 바른 글(`study_text()`)이 오류 없이 통과하고(어긴 곳 하나만 다른 글과 견주는 것이 되게 — 바른 글이 이미
        걸리면 그 오류가 낱말을 우연히 채울 수 있다), 어긴 글에서는 오류가 하나 이상 나고 `4-study.md` 로 시작해
        낱말을 모두 담은 오류 줄이 있다. baseline=False 는 주제 파일을 바꾸기 전에 assert_baseline_accepted 를 부른 테스트.
        excluding: 이 낱말을 담은 줄은 세지 않는다(다른 규칙의 오류가 낱말을 우연히 채우지 않게)."""
        if baseline:
            self.assert_baseline_accepted()
        self.write_study(text)
        errors, _ = self.check()
        self.assertTrue(errors, '어긴 글인데 오류가 없음')
        matching = [line for line in errors if line.startswith(STUDY) and all(keyword in line for keyword in keywords)
                    and not (excluding and excluding in line)]
        self.assertTrue(matching, f'`{STUDY}` 로 시작하고 {keywords} 를 담은 오류 줄이 없음:\n' + '\n'.join(errors))
        return errors

    def edit_topic_file(self, name, old, new):
        """주제의 파일에서 정확히 한 번 나오는 old 를 new 로 바꾼다."""
        path = self.repository.root / TOPIC / name
        text = path.read_text(encoding='utf-8')
        self.assertEqual(text.count(old), 1, old)
        path.write_text(text.replace(old, new), encoding='utf-8')

    def assert_topic_files_pass_existing_rules(self):
        """주제 파일을 바꾼 뒤 4-study.md 없이 기존 규칙이 통과한다(바꾼 것이 다른 규칙의 오류를 섞지 않게)."""
        study = self.repository.root / TOPIC / STUDY
        if study.exists():
            study.unlink()
        errors, _ = self.check()
        self.assertEqual(errors, [], '바꾼 주제 파일이 기존 규칙을 어김:\n' + '\n'.join(errors))

    def add_duplicate_summary_title(self):
        """정리 글의 `## 동작·원리` 와 `## 적용 — 풀어나가는 법` 아래에 같은 제목 `### 확인` 을 하나씩 더한다(본문 있음)."""
        path = self.repository.root / TOPIC / '2-summary.md'
        text = path.read_text(encoding='utf-8')
        for following in ('## 쓰이는 자료구조·알고리즘', '## 장애 시나리오와 대처'):
            self.assertEqual(text.count(f'\n{following}\n'), 1)
            text = text.replace(f'\n{following}\n', f'\n### 확인\n\n확인하는 본문.\n\n{following}\n')
        path.write_text(text, encoding='utf-8')
        errors, _ = self.check()
        self.assertEqual(errors, [], '같은 제목을 더한 정리 글이 기존 규칙을 어김:\n' + '\n'.join(errors))


# ---------------------------------------------------------------- 0. 없는 주제 · 기존 결과

class UnchangedTests(StudyTestCase):

    def test_4_study_md_가_없는_주제의_오류와_경고는_지금과_같다(self):
        for name, content in note_files('cs/data-structure/01-leaf').items():
            self.repository.write(f'cs/data-structure/01-leaf/{name}', content)
        result = self.check(str(self.repository.root / 'cs/data-structure/01-leaf'))
        self.assertEqual(result, ([], ['장애 항목 0개 (3~6)', '핵심 문장 0개 (3~6)']))

    def test_4_study_md_가_없는_실제_주제는_오류가_없다(self):
        errors, _ = self.check()
        self.assertEqual(errors, [], '\n'.join(errors))

    def test_기존_세_파일의_검사_결과는_바른_4_study_md_가_있어도_같다(self):
        before = self.check()
        self.write_study(study_text())
        self.assertEqual(self.check(), before)

    def test_기존_세_파일의_오류와_경고는_어긴_4_study_md_가_있어도_같다(self):
        metadata = self.repository.root / TOPIC / 'metadata.md'
        metadata.write_text(metadata.read_text(encoding='utf-8').replace('| 단계 | 초안 |', '| 단계 | 모름 |'),
                            encoding='utf-8')
        before_errors, before_warnings = self.check()
        self.assertTrue(before_errors)
        self.write_study(study_text(integration_quiz=()))
        after_errors, after_warnings = self.check()
        self.assertEqual([line for line in after_errors if not line.startswith(STUDY)], before_errors)
        self.assertEqual(after_warnings, before_warnings)
        self.assertTrue([line for line in after_errors if line.startswith(STUDY)], '\n'.join(after_errors))


# ---------------------------------------------------------------- 받아들임

class AcceptanceTests(StudyTestCase):

    def test_바른_4_study_md_는_오류가_없다(self):
        self.assert_accepted(study_text())

    def test_새_질문이_없으면_새_질문_절을_쓰지_않아도_된다(self):
        sections = default_sections()
        sections[0] = (sections[0][0], sections[0][1], [])
        labels = [label for label in ALL_LABELS if label != 'N1']
        self.assert_accepted(study_text(sections=sections, new_questions={},
                                        hints=default_entries(labels, 3, 'hint'),
                                        elements=default_entries(labels, 2, 'element'),
                                        variants=default_entries(labels, 1, 'variant')))

    def test_같은_제목이_둘이면_부모를_적은_제목은_받는다(self):
        self.add_duplicate_summary_title()
        sections = default_sections() + [('동작·원리 > 확인', ['무엇을 확인하겠나?'], [])]
        self.assert_accepted(study_text(sections=sections))

    def test_바꾼_질문의_줄_끝에_답을_붙일_수_있다(self):
        variants = default_entries(ALL_LABELS, 1, 'variant')
        variants['Q6'] = ['TLB 가 1,024칸이면 4 KB 페이지의 도달 범위는? — 답: 4 MB.']
        self.assert_accepted(study_text(variants=variants))

    def test_연결_쓰기는_둘까지_받는다(self):
        links = DEFAULT_LINKS + ('- 연결 쓰기: 요구 페이징과 큰 페이지가 메모리 사용량에서 부딪히는 곳을 써 보라.',)
        self.assert_accepted(study_text(integration_links=links))

    def test_학습_글_안의_코드_울타리는_어느_자리에_있든_틀림(self):
        """고침 2 의 덧붙임 — `4-study.md` 에는 울타리를 쓰지 않는다(울타리 안의 글은 화면에 나갈 자리가 없다).
        울타리 안의 머리 꼴 줄은 모르는 머리 · 절 · 질문으로 새어 나오지 않는다(울타리 오류 한 줄이면 된다)."""
        inner = '## 모르는 머리\n### 없는 제목\n### Q99\n- 퀴즈: Q99\n'
        fences = {'백틱 · 언어 태그': ('```text\n', '```\n'), '백틱 · 태그 없음': ('```\n', '```\n'),
                  '물결 · 언어 태그': ('~~~text\n', '~~~\n')}
        places = {
            '통합 끝': lambda fence: study_text() + fence,
            '힌트 블록 안': lambda fence: replaced_once(study_text(), '3. Q4 의 방향 3.\n', '3. Q4 의 방향 3.\n' + fence),
            '절의 ### 안': lambda fence: replaced_once(study_text(), '- 퀴즈: Q1\n', '- 퀴즈: Q1\n' + fence),
        }
        for (fence_name, (opening, closing)), (place_name, place) in itertools.product(fences.items(), places.items()):
            with self.subTest(fence=fence_name, place=place_name):
                errors = self.assert_rejected(place(opening + inner + closing), '울타리')
                for word in ('모르는 머리', '없는 제목', 'Q99'):
                    self.assertFalse([line for line in errors if word in line],
                                     f'울타리 안의 `{word}` 를 머리 · 질문으로 읽음:\n' + '\n'.join(errors))


# ---------------------------------------------------------------- 절 제목

class SectionTitleTests(StudyTestCase):

    def test_정리_글에_없는_절_제목은_틀림(self):
        sections = default_sections() + [('정리 글에 없는 절', ['무엇을 하겠나?'], [])]
        self.assert_rejected(study_text(sections=sections), '정리 글에 없는 절', '2-summary')

    def test_같은_제목이_둘인데_부모를_적지_않으면_틀림(self):
        self.add_duplicate_summary_title()
        sections = default_sections() + [('확인', ['무엇을 확인하겠나?'], [])]
        self.assert_rejected(study_text(sections=sections), '확인', '부모')

    def test_같은_제목의_부모를_틀리게_적으면_틀림(self):
        self.add_duplicate_summary_title()
        sections = default_sections() + [('핵심 문장 > 확인', ['무엇을 확인하겠나?'], [])]
        self.assert_rejected(study_text(sections=sections), '핵심 문장 > 확인')

    def test_제목만_있고_본문이_없는_정리_글의_절은_적을_수_없다(self):
        sections = default_sections() + [('동작·원리', ['주소를 바꾸는 일을 매번 한다면?'], [])]
        self.assert_rejected(study_text(sections=sections), '동작·원리', '본문')

    def test_같은_절을_두_번_적으면_틀림(self):
        sections = default_sections() + [('쓰이는 자료구조·알고리즘', ['다시 묻는다면?'], [])]
        self.assert_rejected(study_text(sections=sections), '쓰이는 자료구조·알고리즘', '두 번')


# ---------------------------------------------------------------- 읽기 전 질문

class PreQuestionTests(StudyTestCase):

    def test_읽기_전_질문이_없는_절은_틀림(self):
        sections = default_sections()
        sections[1] = (sections[1][0], [], sections[1][2])
        self.assert_rejected(study_text(sections=sections), '주소 한 개의 분해', '읽기 전 질문')

    def test_읽기_전_질문이_둘인_절은_틀림(self):
        sections = default_sections()
        sections[1] = (sections[1][0], ['첫 물음?', '둘째 물음?'], sections[1][2])
        self.assert_rejected(study_text(sections=sections), '주소 한 개의 분해', '읽기 전 질문')


# ---------------------------------------------------------------- 질문의 이름과 속함

class QuestionMembershipTests(StudyTestCase):

    def test_1_question_md_에_없는_번호는_틀림(self):
        sections = default_sections()
        sections[1] = (sections[1][0], sections[1][1], ['Q1', 'Q11'])
        labels = ALL_LABELS + ['Q11']
        self.assert_rejected(study_text(sections=sections, hints=default_entries(labels, 3, 'hint'),
                                        elements=default_entries(labels, 2, 'element'),
                                        variants=default_entries(labels, 1, 'variant')),
                             'Q11', '1-question')

    def test_정의가_없는_새_질문은_틀림(self):
        self.assert_rejected(study_text(new_questions={}), 'N1', '새 질문')

    def test_어디에도_쓰이지_않는_새_질문_정의는_틀림(self):
        new_questions = dict(default_new_questions(), N2='- N2. (경계) 쓰이지 않는 질문?')
        labels = ALL_LABELS + ['N2']
        self.assert_rejected(study_text(new_questions=new_questions, hints=default_entries(labels, 3, 'hint'),
                                        elements=default_entries(labels, 2, 'element'),
                                        variants=default_entries(labels, 1, 'variant')),
                             'N2', '속하지 않')

    def test_속하지_않는_질문의_힌트_블록만_있어도_틀림(self):
        hints = default_entries(ALL_LABELS + ['N2'], 3, 'hint')
        self.assert_rejected(study_text(hints=hints), 'N2', '속하지 않')

    def test_한_질문이_두_절에_속하면_틀림(self):
        sections = default_sections()
        sections[1] = (sections[1][0], sections[1][1], ['Q1', 'Q3'])
        self.assert_rejected(study_text(sections=sections), 'Q3', '여러 곳')

    def test_한_질문이_절과_통합_둘_다에_속하면_틀림(self):
        self.assert_rejected(study_text(integration_quiz=('Q9', 'Q6')), 'Q6', '여러 곳')

    def test_한_퀴즈_줄에_같은_질문이_둘이면_틀림(self):
        sections = default_sections()
        sections[1] = (sections[1][0], sections[1][1], ['Q1', 'Q1'])
        self.assert_rejected(study_text(sections=sections), 'Q1', '두 번')

    def test_어느_절과_통합에도_속하지_않는_기존_질문은_틀림(self):
        sections = default_sections()
        sections[5] = (sections[5][0], sections[5][1], ['Q5', 'Q8'])   # Q7 이 빠진다
        self.assert_rejected(study_text(sections=sections), 'Q7', '속하지 않')

    def test_퀴즈에_옛_꼴의_번호를_쓰면_틀림(self):
        sections = default_sections()
        sections[3] = (sections[3][0], sections[3][1], ['3'])
        self.assert_rejected(study_text(sections=sections), '퀴즈', '이름')

    def test_힌트의_머리에_옛_꼴의_번호를_쓰면_틀림(self):
        hints = default_entries(ALL_LABELS, 3, 'hint')
        hints = {('3' if label == 'Q3' else label): entries for label, entries in hints.items()}
        self.assert_rejected(study_text(hints=hints), '힌트', '이름')


# ---------------------------------------------------------------- 새 질문의 목록

class NewQuestionListTests(StudyTestCase):

    def test_새_질문의_목록_줄이_N_수_꼴이_아니면_틀림(self):
        self.assert_rejected(study_text(new_questions={'N1': '- N1 (왜) 프로세스마다 따로 주소 공간을 주는 까닭은?'}),
                             '새 질문')

    def test_새_질문에_본문을_쓰면_틀림(self):
        new_questions = {'N1': default_new_questions()['N1'] + '\n\n서로의 메모리를 덮어쓰지 않게 하려고.'}
        self.assert_rejected(study_text(new_questions=new_questions), '새 질문')


# ---------------------------------------------------------------- 힌트 · 요소 · 바꾼 질문

class QuestionMaterialTests(StudyTestCase):

    def test_힌트가_둘이면_틀림(self):
        hints = default_entries(ALL_LABELS, 3, 'hint')
        hints['Q9'] = hints['Q9'][:2]
        self.assert_rejected(study_text(hints=hints), 'Q9', '힌트')

    def test_힌트가_넷이면_틀림(self):
        hints = default_entries(ALL_LABELS, 3, 'hint')
        hints['Q9'] = hints['Q9'] + ['Q9 의 방향 4.']
        self.assert_rejected(study_text(hints=hints), 'Q9', '힌트')

    def test_힌트가_없는_질문은_틀림(self):
        hints = without(default_entries(ALL_LABELS, 3, 'hint'), 'N1')
        self.assert_rejected(study_text(hints=hints), 'N1', '힌트')

    def test_힌트의_번호가_1_2_3_차례가_아니면_틀림(self):
        for numbers in ([1, 3, 2], [2, 3, 4]):
            with self.subTest(numbers=numbers):
                self.assert_rejected(study_text(hint_numbers={'Q9': numbers}), 'Q9', '힌트')

    def test_정답의_요소가_1줄이면_틀림(self):
        elements = default_entries(ALL_LABELS, 2, 'element')
        elements['Q8'] = elements['Q8'][:1]
        self.assert_rejected(study_text(elements=elements), 'Q8', '요소')

    def test_정답의_요소가_7줄이면_틀림(self):
        elements = default_entries(ALL_LABELS, 2, 'element')
        elements['Q8'] = [f'Q8 의 요소 {index}.' for index in range(1, 8)]
        self.assert_rejected(study_text(elements=elements), 'Q8', '요소')

    def test_정답의_요소가_6줄이면_받는다(self):
        elements = default_entries(ALL_LABELS, 2, 'element')
        elements['Q8'] = [f'Q8 의 요소 {index}.' for index in range(1, 7)]
        self.assert_accepted(study_text(elements=elements))

    def test_바꾼_질문이_0줄이면_틀림(self):
        variants = without(default_entries(ALL_LABELS, 1, 'variant'), 'Q9')
        self.assert_rejected(study_text(variants=variants), 'Q9', '바꾼 질문')

    def test_바꾼_질문이_4줄이면_틀림(self):
        variants = default_entries(ALL_LABELS, 1, 'variant')
        variants['Q9'] = [f'Q9 의 바꾼 질문 {index}' for index in range(1, 5)]
        self.assert_rejected(study_text(variants=variants), 'Q9', '바꾼 질문')

    def test_바꾼_질문이_3줄이면_받는다(self):
        variants = default_entries(ALL_LABELS, 1, 'variant')
        variants['Q9'] = [f'Q9 의 바꾼 질문 {index}' for index in range(1, 4)]
        self.assert_accepted(study_text(variants=variants))


# ---------------------------------------------------------------- 통합

class IntegrationTests(StudyTestCase):

    def test_통합에_연결_쓰기가_없으면_틀림(self):
        self.assert_rejected(study_text(integration_links=()), '통합', '연결 쓰기')

    def test_통합에_연결_쓰기가_셋이면_틀림(self):
        links = DEFAULT_LINKS + ('- 연결 쓰기: 둘째 물음.', '- 연결 쓰기: 셋째 물음.')
        self.assert_rejected(study_text(integration_links=links), '통합', '연결 쓰기')

    def test_통합에_퀴즈가_없으면_틀림(self):
        sections = default_sections()
        sections[1] = (sections[1][0], sections[1][1], ['Q1', 'Q9'])   # Q9 를 절로 옮겨 빠진 질문 오류가 섞이지 않게
        self.assert_rejected(study_text(sections=sections, integration_quiz=()), '통합', '퀴즈')


# ---------------------------------------------------------------- `##` 의 이름과 차례

class HeadingTests(StudyTestCase):

    def test_모르는_이름의_머리는_틀림(self):
        text = inserted_before(study_text(), '## 통합', '## 메모\n- 메모 한 줄.\n\n')
        self.assert_rejected(text, '메모')

    def test_머리의_차례가_어긋나면_틀림(self):
        self.assert_rejected(swapped_headings(study_text(), '정답의 요소', '바꾼 질문'), '차례')

    def test_필수_머리가_빠지면_틀림(self):
        for name in REQUIRED_HEADINGS:
            with self.subTest(heading=name):
                self.assert_rejected(without_heading(study_text(), name), name, '없')


# ---------------------------------------------------------------- 꼴이 아닌 줄 · 꼴

class ShapeTests(StudyTestCase):

    def test_절_안의_모르는_불릿은_틀림(self):
        text = inserted_before(study_text(), '### 페이지 테이블 항목(PTE)에 든 것', '- 메모: 절 안의 모르는 칸\n\n')
        self.assert_rejected(text, '꼴')

    def test_힌트에_번호_없는_줄은_틀림(self):
        text = inserted_before(study_text(), '1. Q4 의 방향 1.', '번호 없는 힌트 줄\n')
        self.assert_rejected(text, '꼴')

    def test_정답의_요소에_불릿이_아닌_줄은_틀림(self):
        text = inserted_before(study_text(), '- Q4 의 요소 1.', '불릿이 아닌 요소 줄\n')
        self.assert_rejected(text, '꼴')

    def test_H1_이_경로_학습_꼴이_아니면_틀림(self):
        self.assert_rejected(study_text(title=f'# {TOPIC_TITLE} — 공부'), '제목')

    def test_H1_의_경로가_폴더와_다르면_틀림(self):
        self.assert_rejected(study_text(title='# os/09-address-space — 학습'), '제목')

    def test_빈_절은_틀림(self):
        variants = default_entries(ALL_LABELS, 1, 'variant')
        variants['Q9'] = []
        self.assert_rejected(study_text(variants=variants), '빈 절')

    def test_빈_불릿은_틀림(self):
        elements = default_entries(ALL_LABELS, 2, 'element')
        elements['Q8'] = elements['Q8'] + ['']
        self.assert_rejected(study_text(elements=elements), '빈 불릿')

    def test_언어_태그_없는_코드_울타리도_울타리라서_틀림(self):
        self.assert_rejected(study_text() + '\n```\n도식\n```\n', '울타리')


# ---------------------------------------------------------------- 고침 2 — H1 · 이름 · 새 질문 · 절 · 답 · 공백

NBSP = ' '
IDEOGRAPHIC_SPACE = '　'
FIRST_PRE_QUESTION = '- 읽기 전 질문: 48비트 주소를 여러 조각으로 나눠 찾는다면 어떻게 나누겠나?'
NEW_QUESTION_LINE = default_new_questions()['N1']
Q6_VARIANT = '- Q6 의 바꾼 질문 1.'


class TitleAndPreambleTests(StudyTestCase):

    def test_H1_의_끝_조각은_정확히_학습이다(self):
        for title in (f'# {TOPIC_TITLE} — 학습노트', f'# {TOPIC_TITLE} — 학습 초안'):
            with self.subTest(title=title):
                self.assert_rejected(study_text(title=title), '제목')

    def test_H1_과_첫_머리_사이에는_빈_줄만(self):
        text = replaced_once(study_text(), '\n\n## 절\n', '\n\n이 글은 학습 콘텐츠다.\n\n## 절\n')
        self.assert_rejected(text)


class LabelDigitTests(StudyTestCase):

    def test_질문_이름의_수는_0_으로_시작하지_않는_ASCII_숫자다(self):
        for old, new in (('Q1', 'Q01'), ('N1', 'N01'), ('N1', 'N0'), ('Q1', 'Q１')):
            with self.subTest(name=new):
                self.assert_rejected(renamed_label(study_text(), old, new), '이름')

    def test_퀴즈의_Q0_은_이름_오류(self):
        sections = default_sections()
        sections[1] = (sections[1][0], sections[1][1], ['Q1', 'Q0'])
        self.assert_rejected(study_text(sections=sections), '이름')


class NewQuestionShapeTests(StudyTestCase):

    def test_새_질문의_유형과_글은_비어_있지_않다(self):
        for line in ('- N1. 프로세스마다 따로 주소 공간을 주는 까닭은?', '- N1. (왜)', '- N1. () 프로세스마다 따로?',
                     f'- N1. (왜) {IDEOGRAPHIC_SPACE}'):
            with self.subTest(line=line):
                self.assert_rejected(study_text(new_questions={'N1': line}), '새 질문')

    def test_c05_목록이_없는_새_질문_절은_틀림(self):
        sections = default_sections()
        sections[0] = (sections[0][0], sections[0][1], [])
        labels = [label for label in ALL_LABELS if label != 'N1']
        text = study_text(sections=sections, new_questions={}, hints=default_entries(labels, 3, 'hint'),
                          elements=default_entries(labels, 2, 'element'),
                          variants=default_entries(labels, 1, 'variant'))
        self.assert_rejected(replaced_once(text, '\n## 힌트\n', '\n## 새 질문\n\n## 힌트\n'), '새 질문')

    def test_새_질문_정의를_두_번_쓰면_틀림(self):
        text = replaced_once(study_text(), NEW_QUESTION_LINE + '\n', NEW_QUESTION_LINE + '\n' + NEW_QUESTION_LINE + '\n')
        self.assert_rejected(text, 'N1')


class SectionPartTests(StudyTestCase):

    def test_c21_절에_항목이_하나도_없으면_틀림(self):
        labels = [label for label in ALL_LABELS if label != 'N1']
        text = study_text(sections=[], new_questions={}, hints=default_entries(labels, 3, 'hint'),
                          elements=default_entries(labels, 2, 'element'),
                          variants=default_entries(labels, 1, 'variant'), integration_quiz=labels)
        self.assert_rejected(text, '절', excluding='빈 절')   # 기존의 빈 절 오류와 따로, `###` 가 없다는 오류

    def test_c01_같은_부모_아래_같은_제목이_둘인_절은_적을_수_없다(self):
        self.edit_topic_file('2-summary.md', '\n## 핵심 문장\n',
                             '\n### 중복\n\n중복 첫째 본문.\n\n### 중복\n\n중복 둘째 본문.\n\n## 핵심 문장\n')
        self.assert_topic_files_pass_existing_rules()
        for title in ('장애 시나리오와 대처 > 중복', '중복'):
            with self.subTest(title=title):
                sections = default_sections() + [(title, ['둘 중 무엇을 고르겠나?'], [])]
                self.assert_rejected(study_text(sections=sections), '중복')

    def test_머리_둘과_같은_제목의_소제목은_부모를_붙여_적는다(self):
        self.edit_topic_file('2-summary.md', '\n## 쓰이는 자료구조·알고리즘\n',
                             '\n### 핵심 문장\n\n소제목의 본문.\n\n## 쓰이는 자료구조·알고리즘\n')
        self.assert_topic_files_pass_existing_rules()
        for title in ('핵심 문장', '동작·원리 > 핵심 문장'):
            with self.subTest(title=title):
                self.assert_accepted(study_text(sections=default_sections() + [(title, ['요약한다면?'], [])]))

    def test_정리_글_제목의_앞뒤_공백은_제목에_들지_않는다(self):
        self.edit_topic_file('2-summary.md', '\n### TLB — 번역 결과의 캐시\n', '\n###  TLB — 번역 결과의 캐시  \n')
        self.assert_topic_files_pass_existing_rules()
        self.assert_accepted(study_text())

    def test_같은_머리를_두_번_쓰면_틀림(self):
        text = replaced_once(study_text(), '\n### Q6\n- Q6 의 바꾼 질문', '\n## 바꾼 질문\n\n### Q6\n- Q6 의 바꾼 질문')
        self.assert_rejected(text, '바꾼 질문')

    def test_같은_질문의_블록을_두_번_쓰면_틀림(self):
        block = '### Q3\n1. Q3 의 방향 1.\n2. Q3 의 방향 2.\n3. Q3 의 방향 3.\n'
        self.assert_rejected(replaced_once(study_text(), block, block + '\n' + block), 'Q3')

    def test_절에_퀴즈_줄이_둘이면_틀림(self):
        text = replaced_once(study_text(), '- 퀴즈: Q2, Q10\n', '- 퀴즈: Q2\n- 퀴즈: Q10\n')
        self.assert_rejected(text, '퀴즈')

    def test_통합에_퀴즈_줄이_둘이면_틀림(self):
        sections = default_sections()
        sections[6] = (sections[6][0], sections[6][1], [])
        text = replaced_once(study_text(sections=sections), '- 퀴즈: Q9\n', '- 퀴즈: Q9\n- 퀴즈: Q6\n')
        self.assert_rejected(text, '퀴즈')

    def test_첫_소제목_앞의_글은_틀림(self):
        text = replaced_once(study_text(), '## 힌트\n\n### Q1\n', '## 힌트\n\n힌트 머리말 글.\n\n### Q1\n')
        self.assert_rejected(text, '힌트')

    def test_통합의_꼴이_아닌_줄은_틀림(self):
        self.assert_rejected(study_text(integration_links=DEFAULT_LINKS + ('- 메모: 통합의 모르는 칸',)), '꼴')

    def test_바꾼_질문의_불릿이_아닌_줄은_틀림(self):
        self.assert_rejected(replaced_once(study_text(), Q6_VARIANT + '\n', Q6_VARIANT + '\n불릿이 아닌 바꾼 질문\n'), '꼴')

    def test_힌트의_번호_뒤에_글이_없으면_틀림(self):
        self.assert_rejected(replaced_once(study_text(), '\n1. Q9 의 방향 1.\n', '\n1. \n'), 'Q9', '힌트')


class AnswerSeparatorTests(StudyTestCase):

    def test_바꾼_질문의_답_뒤가_비면_틀림(self):
        for tail in (' — 답: ', f' — 답: {IDEOGRAPHIC_SPACE}'):
            with self.subTest(tail=tail):
                self.assert_rejected(replaced_once(study_text(), Q6_VARIANT + '\n', Q6_VARIANT + tail + '\n'), 'Q6', '답')

    def test_c14_답의_구분자를_바꿔_쓰면_틀림(self):
        for tail in (' —답: 4 MB.', ' - 답: 4 MB.', ' – 답: 4 MB.', ' (답: 4 MB.)', ' — 답:4 MB.', ' — 답:'):
            with self.subTest(tail=tail):
                self.assert_rejected(replaced_once(study_text(), Q6_VARIANT + '\n', Q6_VARIANT + tail + '\n'), 'Q6', '답')


class UnicodeSpaceTests(StudyTestCase):

    def test_유니코드_공백만_있는_읽기_전_질문은_틀림(self):
        for space in (NBSP, IDEOGRAPHIC_SPACE):
            with self.subTest(space=hex(ord(space))):
                text = replaced_once(study_text(), FIRST_PRE_QUESTION, f'- 읽기 전 질문: {space}')
                self.assert_rejected(text, '주소 한 개의 분해', '읽기 전 질문')

    def test_비어_있는_읽기_전_질문은_틀림(self):
        for line in ('- 읽기 전 질문: ', '- 읽기 전 질문:'):
            with self.subTest(line=line):
                text = replaced_once(study_text(), FIRST_PRE_QUESTION, line)
                self.assert_rejected(text, '주소 한 개의 분해', '읽기 전 질문')

    def test_유니코드_공백만_있거나_빈_연결_쓰기는_틀림(self):
        for value in (NBSP, IDEOGRAPHIC_SPACE, ''):
            with self.subTest(value=repr(value)):
                self.assert_rejected(study_text(integration_links=(f'- 연결 쓰기: {value}',)), '통합', '연결 쓰기')

    def test_c03_읽기_전_질문의_콜론_뒤_NBSP_다음에_글이_있으면_받는다(self):
        text = replaced_once(study_text(), FIRST_PRE_QUESTION, FIRST_PRE_QUESTION.replace(': ', f': {NBSP}', 1))
        self.assert_accepted(text)

    def test_c04_연결_쓰기의_콜론_뒤_U3000_다음에_글이_있으면_받는다(self):
        self.assert_accepted(study_text(integration_links=(DEFAULT_LINKS[0].replace(': ', f': {IDEOGRAPHIC_SPACE}', 1),)))


class FenceJudgementTests(StudyTestCase):

    def test_c02_백틱_info_에_백틱이_있는_줄은_4_study_md_에서_울타리가_아니다(self):
        self.assert_rejected(study_text() + '```text `x`\n')
        self.assert_rejected(study_text() + '```x``` y\n```\n')

    def test_백틱_info_에_백틱이_있는_줄은_정리_글의_절_나누기에서_울타리가_아니다(self):
        summary = self.repository.root / TOPIC / '2-summary.md'
        summary.write_text(summary.read_text(encoding='utf-8').rstrip('\n')
                           + '\n\n```text `x`\n\n### 가짜 제목\n\n가짜 제목의 본문.\n\n```\n', encoding='utf-8')
        self.assert_topic_files_pass_existing_rules()   # 기존 strip_fences 로는 울타리 안 — 기존 규칙은 그대로
        sections = default_sections() + [('가짜 제목', ['울타리가 아니라면 이 절은 있다?'], [])]
        self.assert_accepted(study_text(sections=sections))


class QuestionFileTests(StudyTestCase):

    def test_c20_질문_번호는_질문_절_안에서만_뽑는다(self):
        self.assert_baseline_accepted()
        self.edit_topic_file('1-question.md', '\n## 질문\n', '\n## 질문들\n')
        self.assert_topic_files_pass_existing_rules()
        self.assert_rejected(study_text(), 'Q1', '1-question', baseline=False)

    def test_c26_질문_파일의_전각_숫자_줄은_질문이_아니다(self):
        self.assert_baseline_accepted()
        self.edit_topic_file('1-question.md', '\n1. (그림)', '\n１. (그림)')
        self.assert_topic_files_pass_existing_rules()
        self.assert_rejected(study_text(), 'Q1', '1-question', baseline=False)


# ---------------------------------------------------------------- CLI

class CommandLineTests(StudyTestCase):

    def test_all_실행은_어긴_4_study_md_가_있는_폴더를_실패로_낸다(self):
        self.write_study(study_text(integration_links=()))
        return_code, output = self.repository.run_checker('--all')
        self.assertNotIn('Traceback', output, output)
        self.assertEqual(return_code, 1, output)
        self.assertIn(f'FAIL {TOPIC}\n', output)
        self.assertTrue([line for line in output.splitlines() if line.strip().startswith(STUDY)], output)

    def test_all_실행은_바른_4_study_md_가_있는_폴더를_통과시킨다(self):
        self.write_study(study_text())
        return_code, output = self.repository.run_checker('--all')
        self.assertNotIn('Traceback', output, output)
        self.assertEqual(return_code, 0, output)
        self.assertIn(f'PASS {TOPIC}\n', output)

    def test_폴더를_인자로_주면_어긴_4_study_md_로_종료_코드가_1(self):
        self.write_study(study_text(title='# 틀린 제목'))
        return_code, output = self.repository.run_checker(TOPIC)
        self.assertNotIn('Traceback', output, output)
        self.assertEqual(return_code, 1, output)


if __name__ == '__main__':
    unittest.main()
