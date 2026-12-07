#!/usr/bin/env python3
"""검사기(check_notes.py)의 학습 콘텐츠 파일 규칙 — 주제 폴더의 `4-study.md`.

실행: python3 -m unittest discover -s scripts/notes/tests -v   (저장소 루트에서)

테스트는 임시 폴더에 가짜 저장소를 만들고 검사기를 그 저장소의 `scripts/notes/` 로 복사한다(검사기는 자기 파일
위치에서 저장소 루트를 정한다). 주제는 실제 주제 `cs/os/10-paging-and-tlb` 의 세 파일과 `metadata.md` 를 같은 경로로
복사하고, 정리 글이 가리키는 상대 링크의 대상은 빈 자리 파일로 만든다(깨진 링크 오류가 섞이지 않게).
테스트는 복사한 검사기의 `check(folder)` 의 반환(오류 · 경고 목록)과 CLI 의 종료 코드만 본다 — 내부 함수에 묶이지 않는다.

정한 계약(테스트가 고정하는 것 — 꼴과 규칙 1 ~ 6 은 명세 `section-study-process/requirement-spec.md` 의 "조각 2 의 계약"):
- `4-study.md` 의 오류 줄은 `4-study.md` 로 시작한다(기존 파일별 오류 `<파일>: <까닭>` 과 같은 꼴).
- 오류 줄에 들어가는 낱말(규칙을 가리키는 것):
  규칙 1 절 제목이 정리 글에 없음 → 그 제목과 `2-summary` · 같은 제목이 둘인데 부모 없음 → 그 제목과 `부모`
  규칙 2 읽기 전 질문이 없음 / 둘 → 그 절 제목과 `읽기 전 질문`
  규칙 3 `1-question.md` 에 없는 번호 → 그 번호와 `1-question` · 정의 없는 새 질문 → 그 이름과 `새 질문` ·
         어느 곳에도 속하지 않는 질문(기존 · 새) → 그 번호 · 이름과 `속하지 않` · 두 곳에 속함 → 그 번호와 `여러 곳`
  규칙 4 → 그 질문의 번호 · 이름과 `힌트` | `요소` | `바꾼 질문`
  규칙 5 → `통합` 과 `연결 쓰기` | `퀴즈`
  규칙 6 → `빈 절` · `빈 불릿` · `언어 태그` · H1 → `제목`
- 코드 울타리 안의 줄은 머리(`##` · `###`)로 세지 않는다(기존 `strip_fences` 와 같은 판정).
- `4-study.md` 가 없는 주제의 결과와, 있을 때 `4-study.md` 로 시작하지 않는 오류 · 경고는 지금과 같다.
"""
import importlib.util
import itertools
import os
import re
import shutil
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

LINK_TARGET = re.compile(r'\]\(\s*<?([^)\s>]+)')
LOADED_CHECKERS = itertools.count()


# ---------------------------------------------------------------- 바른 4-study.md 를 만드는 재료

def default_sections():
    """`## 절` 아래 절들 — (제목, [읽기 전 질문들], [퀴즈 번호들]). 제목은 그 주제의 정리 글 `##` · `###` 제목 그대로.
    질문 1 ~ 10 은 9 를 빼고 절마다 하나 이상에 속하고, 9 는 통합에 속한다. `동작·원리` 는 퀴즈가 없는 절(규칙 2)."""
    return [
        ('해결하는 문제', ['프로그램마다 같은 주소를 쓰는데 서로 덮어쓰지 않게 하려면 무엇이 필요할까?'], ['N1']),
        ('동작·원리', ['주소 하나를 실제 메모리 자리로 바꾸는 일을 매번 한다면 무엇을 저장해 두겠나?'], []),
        ('주소 한 개의 분해 — x86-64 4단계', ['48비트 주소를 여러 조각으로 나눠 찾는다면 어떻게 나누겠나?'], ['1']),
        ('왜 여러 단계인가 — 크기 계산', ['주소 공간 전체를 한 표에 담으면 표가 얼마나 커질까?'], ['2', '10']),
        ('페이지 테이블 항목(PTE)에 든 것', ['표의 한 칸에 주소 말고 무엇을 더 적어 두고 싶겠나?'], ['3']),
        ('요구 페이징 — 건드려야 생긴다', ['큰 메모리를 받았지만 일부만 쓴다면 언제 실제 메모리를 주겠나?'], ['4']),
        ('TLB — 번역 결과의 캐시', ['같은 주소를 매번 표 네 개로 찾는다면 어떻게 빠르게 하겠나?'], ['5', '7', '8']),
        ('큰 페이지 — TLB 도달 범위를 512배로', ['기억해 둘 칸 수가 정해져 있다면 한 칸이 맡는 범위를 어떻게 하겠나?'], ['6']),
    ]


def default_new_questions():
    return {'N1': ('(왜) 프로세스마다 따로 주소 공간을 주는 까닭은?', '서로의 메모리를 덮어쓰지 않고, 각자 0번지부터 쓰게 하려고.')}


def default_entries(labels, count, kind):
    """질문마다 줄 count 개 — kind 는 hint | element | variant."""
    texts = {'hint': '방향', 'element': '요소', 'variant': '바꾼 질문'}
    return {label: [f'{label} 의 {texts[kind]} {index}' for index in range(1, count + 1)] for label in labels}


ALL_LABELS = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'N1']


def study_text(title=f'# {TOPIC_TITLE} — 학습', sections=None, new_questions=None, hints=None, elements=None,
               variants=None, integration_link='- 연결 쓰기: 다단계 표와 TLB 가 서로의 약점을 어떻게 메우는지 써 보라.',
               integration_quiz=('9',), extra_tail=''):
    """명세의 꼴대로 `4-study.md` 의 글을 만든다. 기본값은 오류가 없는 글."""
    sections = default_sections() if sections is None else sections
    new_questions = default_new_questions() if new_questions is None else new_questions
    hints = default_entries(ALL_LABELS, 3, 'hint') if hints is None else hints
    elements = default_entries(ALL_LABELS, 2, 'element') if elements is None else elements
    variants = default_entries(ALL_LABELS, 1, 'variant') if variants is None else variants
    lines = [title, '', '## 절', '']
    for section_title, pre_questions, quiz in sections:
        lines.append(f'### {section_title}')
        lines += [f'- 읽기 전 질문: {pre_question}' for pre_question in pre_questions]
        if quiz:
            lines.append('- 퀴즈: ' + ', '.join(quiz))
        lines.append('')
    if new_questions:
        lines += ['## 새 질문', '']
        for label, (question, answer) in new_questions.items():
            lines += [f'### {label}. {question}', answer, '']
    lines += ['## 힌트', '']
    for label, entries in hints.items():
        lines.append(f'### {label}')
        lines += [f'{index}. {entry}' for index, entry in enumerate(entries, 1)]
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
    if integration_link:
        lines.append(integration_link)
    if integration_quiz:
        lines.append('- 퀴즈: ' + ', '.join(integration_quiz))
    return '\n'.join(lines) + '\n' + extra_tail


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

    def study_errors(self):
        errors, _ = self.check()
        return [line for line in errors if line.startswith(STUDY)]

    def assert_accepted(self, text):
        self.write_study(text)
        errors, _ = self.check()
        self.assertEqual(errors, [], '\n'.join(errors))

    def assert_rejected(self, text, *keywords):
        """오류가 하나 이상 나고, `4-study.md` 로 시작해 낱말을 모두 담은 오류 줄이 있다."""
        self.write_study(text)
        errors, _ = self.check()
        self.assertTrue(errors, '어긴 글인데 오류가 없음')
        matching = [line for line in errors if line.startswith(STUDY) and all(keyword in line for keyword in keywords)]
        self.assertTrue(matching, f'`{STUDY}` 로 시작하고 {keywords} 를 담은 오류 줄이 없음:\n' + '\n'.join(errors))
        return errors

    def add_duplicate_summary_title(self):
        """정리 글의 `## 동작·원리` 와 `## 적용 — 풀어나가는 법` 아래에 같은 제목 `### 확인` 을 하나씩 더한다."""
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

    def test_같은_제목이_둘이면_부모를_적은_제목은_받는다(self):
        self.add_duplicate_summary_title()
        sections = default_sections() + [('동작·원리 > 확인', ['무엇을 확인하겠나?'], [])]
        self.assert_accepted(study_text(sections=sections))

    def test_코드_울타리_안의_머리_꼴_줄은_머리로_세지_않는다(self):
        new_questions = {'N1': ('(왜) 프로세스마다 따로 주소 공간을 주는 까닭은?',
                                '서로 덮어쓰지 않게 하려고.\n\n```text\n## 절\n### 없는 제목\n### N9\n- 퀴즈: 99\n```')}
        self.assert_accepted(study_text(new_questions=new_questions))


# ---------------------------------------------------------------- 규칙 1 — 절 제목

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


# ---------------------------------------------------------------- 규칙 2 — 읽기 전 질문

class PreQuestionTests(StudyTestCase):

    def test_읽기_전_질문이_없는_절은_틀림(self):
        sections = default_sections()
        sections[2] = (sections[2][0], [], sections[2][2])
        self.assert_rejected(study_text(sections=sections), '주소 한 개의 분해', '읽기 전 질문')

    def test_읽기_전_질문이_둘인_절은_틀림(self):
        sections = default_sections()
        sections[2] = (sections[2][0], ['첫 물음?', '둘째 물음?'], sections[2][2])
        self.assert_rejected(study_text(sections=sections), '주소 한 개의 분해', '읽기 전 질문')


# ---------------------------------------------------------------- 규칙 3 — 질문 번호와 속함

class QuestionMembershipTests(StudyTestCase):

    def test_1_question_md_에_없는_번호는_틀림(self):
        sections = default_sections()
        sections[2] = (sections[2][0], sections[2][1], ['1', '11'])
        hints = default_entries(ALL_LABELS + ['11'], 3, 'hint')
        elements = default_entries(ALL_LABELS + ['11'], 2, 'element')
        variants = default_entries(ALL_LABELS + ['11'], 1, 'variant')
        self.assert_rejected(study_text(sections=sections, hints=hints, elements=elements, variants=variants),
                             '11', '1-question')

    def test_정의가_없는_새_질문은_틀림(self):
        self.assert_rejected(study_text(new_questions={}), 'N1', '새 질문')

    def test_어디에도_쓰이지_않는_새_질문_정의는_틀림(self):
        new_questions = dict(default_new_questions(), N2=('(경계) 쓰이지 않는 질문?', '쓰이지 않는 답.'))
        hints = default_entries(ALL_LABELS + ['N2'], 3, 'hint')
        elements = default_entries(ALL_LABELS + ['N2'], 2, 'element')
        variants = default_entries(ALL_LABELS + ['N2'], 1, 'variant')
        self.assert_rejected(study_text(new_questions=new_questions, hints=hints, elements=elements, variants=variants),
                             'N2', '속하지 않')

    def test_한_질문이_두_절에_속하면_틀림(self):
        sections = default_sections()
        sections[2] = (sections[2][0], sections[2][1], ['1', '3'])
        self.assert_rejected(study_text(sections=sections), '3', '여러 곳')

    def test_한_질문이_절과_통합_둘_다에_속하면_틀림(self):
        self.assert_rejected(study_text(integration_quiz=('9', '6')), '6', '여러 곳')

    def test_어느_절과_통합에도_속하지_않는_기존_질문은_틀림(self):
        sections = default_sections()
        sections[6] = (sections[6][0], sections[6][1], ['5', '8'])   # 7 이 빠진다
        self.assert_rejected(study_text(sections=sections), '7', '속하지 않')


# ---------------------------------------------------------------- 규칙 4 — 힌트 · 요소 · 바꾼 질문

class QuestionMaterialTests(StudyTestCase):

    def test_힌트가_둘이면_틀림(self):
        hints = default_entries(ALL_LABELS, 3, 'hint')
        hints['9'] = hints['9'][:2]
        self.assert_rejected(study_text(hints=hints), '9', '힌트')

    def test_힌트가_넷이면_틀림(self):
        hints = default_entries(ALL_LABELS, 3, 'hint')
        hints['9'] = hints['9'] + ['9 의 방향 4']
        self.assert_rejected(study_text(hints=hints), '9', '힌트')

    def test_힌트가_없는_질문은_틀림(self):
        hints = without(default_entries(ALL_LABELS, 3, 'hint'), 'N1')
        self.assert_rejected(study_text(hints=hints), 'N1', '힌트')

    def test_정답의_요소가_1줄이면_틀림(self):
        elements = default_entries(ALL_LABELS, 2, 'element')
        elements['8'] = elements['8'][:1]
        self.assert_rejected(study_text(elements=elements), '8', '요소')

    def test_정답의_요소가_7줄이면_틀림(self):
        elements = default_entries(ALL_LABELS, 2, 'element')
        elements['8'] = [f'8 의 요소 {index}' for index in range(1, 8)]
        self.assert_rejected(study_text(elements=elements), '8', '요소')

    def test_정답의_요소가_2줄과_6줄이면_받는다(self):
        elements = default_entries(ALL_LABELS, 2, 'element')
        elements['8'] = [f'8 의 요소 {index}' for index in range(1, 7)]
        self.assert_accepted(study_text(elements=elements))

    def test_바꾼_질문이_0줄이면_틀림(self):
        variants = without(default_entries(ALL_LABELS, 1, 'variant'), '9')
        self.assert_rejected(study_text(variants=variants), '9', '바꾼 질문')

    def test_바꾼_질문이_4줄이면_틀림(self):
        variants = default_entries(ALL_LABELS, 1, 'variant')
        variants['9'] = [f'9 의 바꾼 질문 {index}' for index in range(1, 5)]
        self.assert_rejected(study_text(variants=variants), '9', '바꾼 질문')

    def test_바꾼_질문이_3줄이면_받는다(self):
        variants = default_entries(ALL_LABELS, 1, 'variant')
        variants['9'] = [f'9 의 바꾼 질문 {index}' for index in range(1, 4)]
        self.assert_accepted(study_text(variants=variants))


# ---------------------------------------------------------------- 규칙 5 — 통합

class IntegrationTests(StudyTestCase):

    def test_통합에_연결_쓰기가_없으면_틀림(self):
        self.assert_rejected(study_text(integration_link=''), '통합', '연결 쓰기')

    def test_통합에_퀴즈가_없으면_틀림(self):
        sections = default_sections()
        sections[2] = (sections[2][0], sections[2][1], ['1', '9'])   # 9 를 절로 옮겨 빠진 질문 오류가 섞이지 않게
        self.assert_rejected(study_text(sections=sections, integration_quiz=()), '통합', '퀴즈')


# ---------------------------------------------------------------- 규칙 6 — 꼴

class ShapeTests(StudyTestCase):

    def test_H1_이_경로_학습_꼴이_아니면_틀림(self):
        self.assert_rejected(study_text(title=f'# {TOPIC_TITLE} — 공부'), '제목')

    def test_H1_의_경로가_폴더와_다르면_틀림(self):
        self.assert_rejected(study_text(title='# os/09-address-space — 학습'), '제목')

    def test_빈_절은_틀림(self):
        variants = default_entries(ALL_LABELS, 1, 'variant')
        variants['9'] = []
        self.assert_rejected(study_text(variants=variants), '빈 절')

    def test_빈_불릿은_틀림(self):
        elements = default_entries(ALL_LABELS, 2, 'element')
        elements['8'] = elements['8'] + ['']
        self.assert_rejected(study_text(elements=elements), '빈 불릿')

    def test_언어_태그_없는_코드_울타리는_틀림(self):
        new_questions = {'N1': ('(왜) 프로세스마다 따로 주소 공간을 주는 까닭은?', '서로 덮어쓰지 않게.\n\n```\n도식\n```')}
        self.assert_rejected(study_text(new_questions=new_questions), '언어 태그')


# ---------------------------------------------------------------- CLI

class CommandLineTests(StudyTestCase):

    def test_all_실행은_어긴_4_study_md_가_있는_폴더를_실패로_낸다(self):
        self.write_study(study_text(integration_link=''))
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
