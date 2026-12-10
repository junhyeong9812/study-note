#!/usr/bin/env python3
"""검사기(check_notes.py)의 변천사 편 학습 콘텐츠 — `history/<갈래>/<편>/` 의 `1-question.md` · `3-answer.md` · `4-study.md`.

실행: python3 -m unittest discover -s scripts/notes/tests -v   (저장소 루트에서)

테스트는 임시 폴더에 가짜 저장소를 만들고 검사기를 그 저장소의 `scripts/notes/` 로 복사해(test_check_notes_practice 의
FakeRepository) CLI 로 부른다 — `--all` 과 폴더 인자. 내부 함수에 묶이지 않는다(출력 · 종료 코드만 본다).

계약(명세 `docs/cross-cutting/plans/2026-12-10/history-update/requirement-spec.md` 「task 02 의 계약」의 "파일의 꼴" ·
"검사기" · backend 1):
- `--all` 은 `history/` 아래에서 세 파일 가운데 하나라도 있는 폴더를 훑는다(훑은 폴더는 `PASS|FAIL <저장소 뿌리 기준 경로>`
  한 줄과 끝 요약 `== <PASS 수> PASS / <FAIL 수> FAIL` 에 든다). 세 파일이 하나도 없는 편은 출력에 나오지 않는다.
- 셋이 다 있다 · 편 폴더에 `post.md` 가 있다 · 보이는 `.md` 는 `post.md` 와 세 파일뿐 · 심볼릭 링크 없음(파일이든 폴더든) ·
  폴더 이름은 NFC 이고 경로가 `history/S/S`, `S = [A-Za-z0-9][A-Za-z0-9가-힣._-]{0,99}` 에 맞는다.
- `post.md` 에는 파일 규칙(H1 · 언어 태그 · 빈 절 · 빈 불릿 · 링크 · 7절 골격)을 걸지 않는다 — `4-study.md` 의 절 이름의 재료.
  `2-summary.md` · `metadata.md` 를 요구하지 않는다.
- 세 파일의 H1 = `# <저장소 뿌리 기준 폴더 경로> — 질문|정답|학습`(예: `# history/rust/01-탄생-1.0 — 질문`).
- 질문 5 ~ 10 · 질문과 정답의 번호 일치 · `4-study.md` 는 `cs` 와 같은 규칙.
- 글 나무 어디에도 `history/` 안을 가리키는 심볼릭 링크를 두지 않는다(`cs/alias -> ../history/rust/01-…` 같은 숨김 우회).
- `cs` 는 그대로(`2-summary.md` · `metadata.md` · 질문 6 ~ 10 · 7절 골격).

오류 줄에서 테스트가 찾는 낱말(구현이 맞춘다):
  빠진 파일 → 그 파일 이름과 `없` · 다른 `.md` → 그 파일 이름 · 링크 → 그 이름과 `링크` ·
  경로의 식 → `주제 경로` · 조합형 이름 → `NFC` · 질문 수 → `질문 수` 와 그 수 · 번호 어긋남 → `번호` ·
  H1 → 그 파일 이름으로 시작하고 `제목` · 절 이름이 `post.md` 에 없음 → `4-study.md` 로 시작하고 그 제목과 `post.md`
  (변천사 편의 `4-study.md` 오류는 `2-summary` 를 말하지 않는다) · 부모 없는 같은 제목 → 그 제목과 `부모`.
"""
import itertools
import os
import re
import shutil
import subprocess
import tempfile
import unicodedata
import unittest
from pathlib import Path

from test_check_notes_practice import FakeRepository, note_files

REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
CS_LEAF = 'cs/data-structure/01-leaf'
EPISODE = 'history/rust/01-탄생-1.0'
OTHER_EPISODE = 'history/rust/02-에디션'
STUDY_FILES = ('1-question.md', '3-answer.md', '4-study.md')
RUST_EPISODES = ('01-탄생-1.0', '02-에디션', '03-소유권-시스템', '04-비동기-동시성', '05-생태계-도구',
                 '06-핵심-개념-진화', '99-그-뒤')
RUST_CONTENT_BRANCH = 'origin/content/history-rust-study'   # rust 일곱 편의 학습 파일이 main 에 들기 전의 자리
NETWORK_SECURITY = 'history/network/04-네트워크-보안'          # 본문에 언어 태그 없는 울타리가 있는 실제 편

# 변천사 편 본문의 꼴(시대 · 주제 단위) — `## 변화` 는 바로 `###` 가 와 본문이 없다.
POST = '''# 어떤 언어의 탄생 (2006 ~ 2015)

## 배경

배경의 본문.

## 변화

### 1) 첫 변화

첫 변화의 본문.

### 2) 둘째 변화

둘째 변화의 본문.

## 영향과 의의

영향의 본문.
'''
SECTIONS = ('배경', '1) 첫 변화', '2) 둘째 변화')


def labels_of(question_count):
    return [f'Q{number}' for number in range(1, question_count + 1)]


def default_sections(question_count):
    """(절 제목, [퀴즈]) — Q1 은 첫 절, Q2 는 둘째 절, 나머지는 마지막 질문을 빼고 셋째 절, 마지막 질문은 통합."""
    labels = labels_of(question_count)
    return [(SECTIONS[0], labels[:1]), (SECTIONS[1], labels[1:2]), (SECTIONS[2], labels[2:-1])]


def study_text(path, question_count=5, sections=None, integration=None, title=None):
    """오류 없는 `4-study.md`(cs/README.md §9 의 꼴)."""
    sections = default_sections(question_count) if sections is None else sections
    integration = labels_of(question_count)[-1:] if integration is None else integration
    labels = [label for _, quiz in sections for label in quiz] + list(integration)
    lines = [title or f'# {path} — 학습', '', '## 절', '']
    for section_title, quiz in sections:
        lines += [f'### {section_title}', f'- 읽기 전 질문: {section_title} 의 문제 상황에서 무엇을 하겠는가?']
        if quiz:
            lines.append('- 퀴즈: ' + ', '.join(quiz))
        lines.append('')
    lines += ['## 힌트', '']
    for label in labels:
        lines += [f'### {label}', f'1. {label} 의 방향.', f'2. {label} 의 뼈대.', f'3. {label} 의 거의 답.', '']
    lines += ['## 정답의 요소', '']
    for label in labels:
        lines += [f'### {label}', f'- {label} 의 요소 하나.', f'- {label} 의 요소 둘.', '']
    lines += ['## 바꾼 질문', '']
    for label in labels:
        lines += [f'### {label}', f'- {label} 을 바꾼 질문.', '']
    lines += ['## 통합', '- 연결 쓰기: 두 변화가 서로 어떻게 이어지는지 써 보라.']
    if integration:
        lines.append('- 퀴즈: ' + ', '.join(integration))
    return '\n'.join(lines) + '\n'


def question_text(path, numbers, title=None):
    questions = '\n'.join(f'{number}. (왜) 질문 {number} 의 까닭은 무엇인가?' for number in numbers)
    return f'{title or f"# {path} — 질문"}\n\n## 질문\n\n{questions}\n'


def answer_text(path, numbers, title=None):
    answers = '\n\n'.join(f'### {number}. 답 {number}\n\n- 답의 본문 {number}.' for number in numbers)
    return f'{title or f"# {path} — 정답"}\n\n## 정답\n\n{answers}\n'


def episode_files(path, question_count=5, post=POST):
    """오류 없는 변천사 편 — `post.md` + 세 파일(`2-summary.md` · `metadata.md` 없음)."""
    numbers = range(1, question_count + 1)
    return {'post.md': post, '1-question.md': question_text(path, numbers), '3-answer.md': answer_text(path, numbers),
            '4-study.md': study_text(path, question_count)}


def replaced_once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


def parse_output(output):
    """출력 → ({머리 경로(NFC): (상태, [오류 줄], [경고 줄])}, (PASS 수, FAIL 수) 또는 None)."""
    parsed, current = {}, None
    summary = None
    for line in output.splitlines():
        header = re.match(r'^(PASS|FAIL) (.+)$', line)
        if header:
            current = unicodedata.normalize('NFC', header.group(2))
            status, errors, warnings = parsed.setdefault(current, (header.group(1), [], []))
            if header.group(1) == 'FAIL' and status == 'PASS':
                parsed[current] = ('FAIL', errors, warnings)
            continue
        counted = re.match(r'^== (\d+) PASS / (\d+) FAIL', line)
        if counted:
            summary = (int(counted.group(1)), int(counted.group(2)))
            continue
        if current and line.startswith('     WARN'):
            parsed[current][2].append(line.strip()[len('WARN'):].strip())
        elif current and line.startswith('     '):
            parsed[current][1].append(line.strip())
    return parsed, summary


class HistoryTestCase(unittest.TestCase):
    """cs 주제 하나(지금의 규칙을 통과)가 있는 가짜 저장소에서 시작한다."""

    def setUp(self):
        self.repository = FakeRepository(self)
        self.repository.add_leaf(CS_LEAF)

    def write_episode(self, path, files):
        for name, content in files.items():
            self.repository.write(f'{path}/{name}', content)
        return self.repository.root / path

    def remove(self, path):
        (self.repository.root / path).unlink()

    def run_checker(self, *arguments):
        return_code, output = self.repository.run_checker(*arguments)
        self.assertNotIn('Traceback', output, output)
        parsed, summary = parse_output(output)
        self.assertIsNotNone(summary, f'끝 요약 줄이 없음:\n{output}')
        return return_code, output, parsed, summary

    def assert_passes(self, *paths, arguments=()):
        """오류 0 · 종료 코드 0 · 편마다 `PASS <편>` · 요약에 FAIL 0."""
        return_code, output, parsed, summary = self.run_checker(*arguments)
        self.assertEqual(return_code, 0, output)
        self.assertEqual(summary[1], 0, output)
        for path in paths:
            key = unicodedata.normalize('NFC', path)
            self.assertIn(key, parsed, f'`{path}` 를 훑지 않음:\n{output}')
            self.assertEqual(parsed[key][0], 'PASS', output)
            self.assertEqual(parsed[key][1], [], output)
        return output, parsed, summary

    def assert_rejected(self, path, *keywords, starts=None, arguments=(), forbidden=None):
        """종료 코드 0 아님 · 요약에 FAIL 하나 이상 · `FAIL <path>` 아래에 낱말을 모두 담은 오류 줄(starts 로 시작).
        forbidden: 그 편의 오류 줄 어디에도 이 낱말이 없다."""
        return_code, output, parsed, summary = self.run_checker(*arguments)
        self.assertNotEqual(return_code, 0, output)
        self.assertGreaterEqual(summary[1], 1, output)
        key = unicodedata.normalize('NFC', path)
        self.assertIn(key, parsed, f'`{path}` 를 훑지 않음(조용히 건너뜀):\n{output}')
        status, errors, _ = parsed[key]
        self.assertEqual(status, 'FAIL', output)
        matching = [line for line in errors if all(keyword in line for keyword in keywords)
                    and (starts is None or line.startswith(starts))]
        self.assertTrue(matching, f'`FAIL {path}` 아래에 {keywords} 를 담은 오류 줄'
                                  + (f'(`{starts}` 로 시작)' if starts else '') + f'이 없음:\n{output}')
        if forbidden:
            self.assertFalse([line for line in errors if forbidden in line], output)
        return output, parsed

    def assert_episode_rejected(self, files, *keywords, path=EPISODE, starts=None, forbidden=None):
        self.write_episode(path, files)
        return self.assert_rejected(path, *keywords, starts=starts, forbidden=forbidden)


# ---------------------------------------------------------------- 1. 통과

class AcceptanceTests(HistoryTestCase):

    def test_post_md_와_세_파일을_가진_변천사_편은_2_summary_와_metadata_없이_오류가_없다(self):
        self.write_episode(EPISODE, episode_files(EPISODE))
        output, parsed, _ = self.assert_passes(EPISODE)
        self.assertFalse([line for line in parsed[EPISODE][2] if '장애 항목' in line or '핵심 문장' in line],
                         '정리 글의 경고가 변천사 편에 걸림:\n' + output)

    def test_질문_5개와_10개는_받는다(self):
        for count in (5, 10):
            with self.subTest(questions=count):
                self.setUp()
                self.write_episode(EPISODE, episode_files(EPISODE, question_count=count))
                self.assert_passes(EPISODE)

    def test_all_은_변천사_편을_훑은_수에_넣는다(self):
        self.write_episode(EPISODE, episode_files(EPISODE))
        self.write_episode(OTHER_EPISODE, episode_files(OTHER_EPISODE))
        output, parsed, summary = self.assert_passes(CS_LEAF, EPISODE, OTHER_EPISODE)
        self.assertEqual(summary, (3, 0), output)

    def test_요약은_변천사_편의_통과와_실패를_함께_센다(self):
        self.write_episode(EPISODE, episode_files(EPISODE))
        files = episode_files(OTHER_EPISODE)
        del files['3-answer.md']
        self.write_episode(OTHER_EPISODE, files)
        return_code, output, parsed, summary = self.run_checker()
        self.assertNotEqual(return_code, 0, output)
        self.assertEqual(summary, (2, 1), output)
        self.assertEqual(parsed[EPISODE][0], 'PASS', output)
        self.assertEqual(parsed[OTHER_EPISODE][0], 'FAIL', output)

    def test_폴더를_인자로_주어도_변천사_편을_받는다(self):
        self.write_episode(EPISODE, episode_files(EPISODE))
        self.assert_passes(EPISODE, arguments=(EPISODE,))

    def test_폴더를_인자로_준_변천사_편의_틀린_곳은_종료_코드가_0_이_아니다(self):
        files = episode_files(EPISODE)
        files['1-question.md'] = question_text(EPISODE, range(1, 5))
        files['3-answer.md'] = answer_text(EPISODE, range(1, 5))
        files['4-study.md'] = study_text(EPISODE, 4)
        self.write_episode(EPISODE, files)
        self.assert_rejected(EPISODE, '질문 수', '4', arguments=(EPISODE,))

    def test_주제_경로의_식에_맞는_이름의_경계는_받는다(self):
        for path in ('history/r/0', 'history/rust/' + 'a' * 100, 'history/Rust_2/A._-가힣', 'history/rust/01-탄생-1.0'):
            with self.subTest(path=path):
                self.setUp()
                self.write_episode(path, episode_files(path))
                self.assert_passes(path)

    def test_post_md_에는_파일_규칙을_걸지_않는다(self):
        post = ('어떤 언어의 탄생 — 경로 꼴이 아닌 제목 앞 줄\n\n'
                '# 어떤 언어의 탄생\n\n> 머리말 인용\n\n'
                + POST.split('\n', 1)[1]
                + '\n## 빈 절\n\n## 그림\n\n```\n태그 없는 울타리\n```\n\n- \n\n[깨진 링크](../없는-글.md)\n')
        self.write_episode(EPISODE, episode_files(EPISODE, post=post))
        self.assert_passes(EPISODE)

    def test_언어_태그_없는_울타리가_있는_실제_본문에_세_파일을_붙인_편은_통과한다(self):
        source = REPOSITORY_ROOT / NETWORK_SECURITY / 'post.md'
        post = source.read_text(encoding='utf-8')
        self.assertRegex(post, r'(?m)^```\s*$', '고른 본문에 태그 없는 울타리가 없다 — 다른 편을 고른다')
        sections = [('출발점 — 평문 네트워크는 왜 위험한가', ['Q1']), ('신뢰의 문제 — PKI·인증서·CA', ['Q2', 'Q3', 'Q4'])]
        files = episode_files(NETWORK_SECURITY, post=post)
        files['4-study.md'] = study_text(NETWORK_SECURITY, 5, sections=sections)
        self.write_episode(NETWORK_SECURITY, files)
        self.assert_passes(NETWORK_SECURITY)

    def test_같은_제목이_여러_부모_아래_있으면_부모를_적은_절은_받는다(self):
        post = POST.replace('## 영향과 의의\n', '### 확인\n\n둘째 변화의 확인.\n\n## 영향과 의의\n\n### 확인\n\n영향의 확인.\n\n')
        files = episode_files(EPISODE, post=post)
        sections = default_sections(5) + [('영향과 의의 > 확인', [])]
        files['4-study.md'] = study_text(EPISODE, 5, sections=sections)
        self.write_episode(EPISODE, files)
        self.assert_passes(EPISODE)


def rust_source_kind(rust_folder):
    """rust 일곱 편의 학습 파일을 어디서 가져오나 — 'local'(일곱 편 모두 세 파일이 작업 트리에 있다) ·
    'branch'(어느 편에도 세 파일 가운데 하나도 없다 — 콘텐츠 브랜치에서 꺼내거나 건너뛴다) ·
    'partial'(일부만 있다 — 섞인 상태이므로 브랜치 판으로 가지 않고 실패한다)."""
    present = [(rust_folder / episode / name).exists() for episode in RUST_EPISODES for name in STUDY_FILES]
    if all(present):
        return 'local'
    return 'partial' if any(present) else 'branch'


class RustSourceKindTests(unittest.TestCase):

    def test_일곱_편의_학습_파일이_일부만_있으면_partial_이다(self):
        with tempfile.TemporaryDirectory() as directory:
            rust_folder = Path(directory)
            self.assertEqual(rust_source_kind(rust_folder), 'branch')
            for episode in RUST_EPISODES:
                for name in STUDY_FILES:
                    (rust_folder / episode).mkdir(exist_ok=True)
                    (rust_folder / episode / name).write_text('x', encoding='utf-8')
            self.assertEqual(rust_source_kind(rust_folder), 'local')
            (rust_folder / RUST_EPISODES[3] / '4-study.md').unlink()   # 한 편의 한 파일만 빠짐
            self.assertEqual(rust_source_kind(rust_folder), 'partial')
            for episode in RUST_EPISODES[1:]:
                for name in STUDY_FILES:
                    (rust_folder / episode / name).unlink(missing_ok=True)
            self.assertEqual(rust_source_kind(rust_folder), 'partial')   # 한 편만 있음
            (rust_folder / RUST_EPISODES[0] / '1-question.md').unlink()
            self.assertEqual(rust_source_kind(rust_folder), 'partial')   # 한 편에 두 파일만 있음


class RustContentTests(HistoryTestCase):
    """rust 일곱 편의 실제 파일 — 저장소에 모두 있으면 그것을, 하나도 없으면 콘텐츠 브랜치(`git show`)에서 꺼낸다.
    일부만 있으면 실패한다(rust_source_kind)."""

    def rust_sources(self):
        local = REPOSITORY_ROOT / 'history' / 'rust'
        names = ('post.md',) + STUDY_FILES
        kind = rust_source_kind(local)
        if kind == 'partial':
            self.fail('rust 일곱 편의 학습 파일이 작업 트리에 일부만 있다 — 브랜치 판으로 가지 않는다')
        if kind == 'local':
            return {episode: {name: (local / episode / name).read_text(encoding='utf-8') for name in names}
                    for episode in RUST_EPISODES}
        sources = {}
        for episode in RUST_EPISODES:
            sources[episode] = {}
            for name in names:
                completed = subprocess.run(
                    ['git', '-C', str(REPOSITORY_ROOT), 'show', f'{RUST_CONTENT_BRANCH}:history/rust/{episode}/{name}'],
                    capture_output=True)
                if completed.returncode != 0:
                    self.skipTest(f'rust 학습 파일이 저장소에도 {RUST_CONTENT_BRANCH} 에도 없음 — git fetch origin 뒤에 돈다')
                sources[episode][name] = completed.stdout.decode('utf-8')
        return sources

    def test_rust_일곱_편의_실제_학습_파일은_모두_오류가_없다(self):
        for episode, files in self.rust_sources().items():
            self.write_episode(f'history/rust/{episode}', files)
        paths = [f'history/rust/{episode}' for episode in RUST_EPISODES]
        output, _, summary = self.assert_passes(*paths)
        self.assertEqual(summary, (1 + len(RUST_EPISODES), 0), output)


class UntouchedEpisodeTests(HistoryTestCase):

    def test_학습_파일이_없는_실제_변천사_편은_all_에서_오류도_경고도_내지_않는다(self):
        """저장소의 `history/` 에서 `post.md` · `README.md` 만 옮긴다(학습 파일은 옮기지 않는다)."""
        copied = 0
        for source in (REPOSITORY_ROOT / 'history').rglob('*.md'):
            if source.name in ('post.md', 'README.md'):
                target = self.repository.root / source.relative_to(REPOSITORY_ROOT)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
                copied += 1
        self.assertGreater(copied, 80, '옮긴 본문이 너무 적다')
        return_code, output, parsed, summary = self.run_checker()
        self.assertEqual(return_code, 0, output)
        self.assertEqual(summary, (1, 0), output)
        self.assertNotIn('history', output, output)


# ---------------------------------------------------------------- 2. 세 파일이 함께

class ThreeFilesTogetherTests(HistoryTestCase):

    def test_세_파일_가운데_하나나_둘만_있으면_빠진_파일을_말하며_틀림(self):
        for kept_count in (1, 2):
            for kept in itertools.combinations(STUDY_FILES, kept_count):
                with self.subTest(kept=kept):
                    self.setUp()
                    files = episode_files(EPISODE)
                    for name in STUDY_FILES:
                        if name not in kept:
                            del files[name]
                    missing = [name for name in STUDY_FILES if name not in kept]
                    self.write_episode(EPISODE, files)
                    output, parsed = self.assert_rejected(EPISODE, missing[0], '없')
                    for name in missing[1:]:
                        self.assertTrue([line for line in parsed[EPISODE][1] if name in line and '없' in line], output)

    def test_1_question_md_없이_4_study_md_만_있는_편도_all_이_잡는다(self):
        files = {'post.md': POST, '4-study.md': study_text(EPISODE)}
        self.assert_episode_rejected(files, '1-question.md', '없')


# ---------------------------------------------------------------- 3. 편 폴더에 든 것

class EpisodeFolderTests(HistoryTestCase):

    def test_post_md_가_없으면_틀림(self):
        files = episode_files(EPISODE)
        del files['post.md']
        self.assert_episode_rejected(files, 'post.md', '없')

    def test_보이는_다른_md_가_있으면_그_이름을_말하며_틀림(self):
        for name in ('2-summary.md', 'metadata.md', 'notes.md'):
            with self.subTest(name=name):
                self.setUp()
                files = episode_files(EPISODE)
                files[name] = f'# {EPISODE} — 정리\n\n본문.\n' if name != 'metadata.md' else note_files(CS_LEAF)['metadata.md']
                self.assert_episode_rejected(files, name)

    def test_심볼릭_링크가_있으면_파일이든_폴더든_틀림(self):
        for name, target in (('link-file', 'post.md'), ('link-folder', '../02-에디션')):
            with self.subTest(name=name):
                self.setUp()
                self.write_episode(OTHER_EPISODE, {'post.md': POST})
                folder = self.write_episode(EPISODE, episode_files(EPISODE))
                os.symlink(target, folder / name)
                self.assert_rejected(EPISODE, name, '링크')

    def test_세_파일_가운데_하나가_바깥을_가리키는_심볼릭_링크이면_틀림(self):
        folder = self.write_episode(EPISODE, episode_files(EPISODE))
        outside = self.repository.outside / '1-question.md'
        outside.write_text((folder / '1-question.md').read_text(encoding='utf-8'), encoding='utf-8')
        (folder / '1-question.md').unlink()
        os.symlink(outside, folder / '1-question.md')
        self.assert_rejected(EPISODE, '1-question.md', '링크')


# ---------------------------------------------------------------- 4. 폴더 이름 · 깊이

class TopicPathTests(HistoryTestCase):

    def test_조합형_한글_폴더_이름은_NFC_가_아니라서_틀림(self):
        path = 'history/rust/' + unicodedata.normalize('NFD', '01-탄생-1.0')
        self.assertNotEqual(path, unicodedata.normalize('NFC', path))
        self.write_episode(path, episode_files(path))
        self.assert_rejected(path, 'NFC')

    def test_주제_경로의_식에_맞지_않는_이름은_틀림(self):
        for path in ('history/rust/탄생-01', 'history/rust/01 탄생', 'history/rust/' + 'a' * 101,
                     'history/러스트/01-탄생', 'history/rust/.x'):
            with self.subTest(path=path):
                self.setUp()
                self.write_episode(path, episode_files(path))
                self.assert_rejected(path, '주제 경로')

    def test_깊이가_두_마디가_아니면_틀림(self):
        for path in ('history/a/b/c', 'history/rust'):
            with self.subTest(path=path):
                self.setUp()
                self.write_episode(path, episode_files(path))
                self.assert_rejected(path, '주제 경로')


# ---------------------------------------------------------------- 5. 질문 · 정답 · 제목

class QuestionAndTitleTests(HistoryTestCase):

    def test_질문이_4개나_11개면_틀림(self):
        for count in (4, 11):
            with self.subTest(questions=count):
                self.setUp()
                self.assert_episode_rejected(episode_files(EPISODE, question_count=count), '질문 수', str(count))

    def test_질문과_정답의_번호가_어긋나면_틀림(self):
        files = episode_files(EPISODE)
        files['3-answer.md'] = answer_text(EPISODE, (1, 2, 3, 4, 6))
        self.assert_episode_rejected(files, '번호')

    def test_H1_이_그_폴더의_저장소_뿌리_기준_경로가_아니면_틀림(self):
        cases = {
            'cs 기준의 꼴(cs/ 에서 본 상대 경로)': ('1-question.md', '# ../history/rust/01-탄생-1.0 — 질문'),
            'history 를 뺀 경로': ('3-answer.md', '# rust/01-탄생-1.0 — 정답'),
            '다른 편의 경로': ('1-question.md', f'# {OTHER_EPISODE} — 질문'),
            '다른 편의 경로(학습)': ('4-study.md', f'# {OTHER_EPISODE} — 학습'),
        }
        for case, (name, title) in cases.items():
            with self.subTest(case=case):
                self.setUp()
                files = episode_files(EPISODE)
                files[name] = replaced_once(files[name], files[name].split('\n', 1)[0] + '\n', title + '\n')
                self.assert_episode_rejected(files, '제목', starts=name)

    def test_H1_의_끝_조각이_파일의_종류가_아니면_틀림(self):
        for name, ending in (('4-study.md', '학습노트'), ('4-study.md', '공부'), ('3-answer.md', '답'),
                             ('1-question.md', '정답')):
            with self.subTest(name=name, ending=ending):
                self.setUp()
                files = episode_files(EPISODE)
                files[name] = replaced_once(files[name], files[name].split('\n', 1)[0] + '\n', f'# {EPISODE} — {ending}\n')
                self.assert_episode_rejected(files, '제목', starts=name)


# ---------------------------------------------------------------- 6. 4-study.md — cs 와 같은 규칙, 절 이름은 post.md 에서

class StudyTests(HistoryTestCase):

    def test_절_이름이_post_md_의_제목에_없으면_틀림(self):
        files = episode_files(EPISODE)
        files['4-study.md'] = study_text(EPISODE, 5, sections=default_sections(5) + [('본문에 없는 절', [])])
        self.assert_episode_rejected(files, '본문에 없는 절', 'post.md', starts='4-study.md', forbidden='2-summary')

    def test_같은_제목이_여러_부모_아래_있는데_부모_없이_적으면_틀림(self):
        post = POST.replace('## 영향과 의의\n', '### 확인\n\n둘째 변화의 확인.\n\n## 영향과 의의\n\n### 확인\n\n영향의 확인.\n\n')
        files = episode_files(EPISODE, post=post)
        files['4-study.md'] = study_text(EPISODE, 5, sections=default_sections(5) + [('확인', [])])
        self.assert_episode_rejected(files, '확인', '부모', starts='4-study.md', forbidden='2-summary')

    def test_본문이_없는_post_md_의_절은_적을_수_없다(self):
        files = episode_files(EPISODE)
        files['4-study.md'] = study_text(EPISODE, 5, sections=default_sections(5) + [('변화', [])])
        self.assert_episode_rejected(files, '변화', '본문', starts='4-study.md', forbidden='2-summary')

    def test_읽기_전_질문이_없는_절은_cs_와_같이_틀림(self):
        files = episode_files(EPISODE)
        files['4-study.md'] = replaced_once(files['4-study.md'], '- 읽기 전 질문: 배경 의 문제 상황에서 무엇을 하겠는가?\n', '')
        self.assert_episode_rejected(files, '배경', '읽기 전 질문', starts='4-study.md')

    def test_통합에_연결_쓰기가_없으면_cs_와_같이_틀림(self):
        files = episode_files(EPISODE)
        files['4-study.md'] = replaced_once(files['4-study.md'], '- 연결 쓰기: 두 변화가 서로 어떻게 이어지는지 써 보라.\n', '')
        self.assert_episode_rejected(files, '통합', '연결 쓰기', starts='4-study.md')

    def test_1_question_md_에_없는_번호를_퀴즈에_쓰면_cs_와_같이_틀림(self):
        files = episode_files(EPISODE)
        files['4-study.md'] = study_text(EPISODE, 5, integration=['Q5', 'Q9'])
        self.assert_episode_rejected(files, 'Q9', '1-question', starts='4-study.md')

    def test_학습_글의_코드_울타리는_cs_와_같이_틀림(self):
        files = episode_files(EPISODE)
        files['4-study.md'] += '\n```text\n도식\n```\n'
        self.assert_episode_rejected(files, '울타리', starts='4-study.md')


# ---------------------------------------------------------------- 7. history 를 가리키는 심볼릭 링크

class LinkIntoHistoryTests(HistoryTestCase):

    def make_link(self, link, target):
        """바른 편 하나와 링크 하나를 둔다(target 이 None 이면 그 편의 3-answer.md 의 절대 경로)."""
        self.write_episode(EPISODE, episode_files(EPISODE))
        if target is None:
            target = str(self.repository.root / EPISODE / '3-answer.md')
        (self.repository.root / link).parent.mkdir(parents=True, exist_ok=True)
        os.symlink(target, self.repository.root / link)

    def assert_link_rejected(self, link):
        return_code, output, parsed, summary = self.run_checker()
        self.assertNotEqual(return_code, 0, output)
        self.assertGreaterEqual(summary[1], 1, output)
        failing = [(header, errors) for header, (status, errors, _) in parsed.items() if status == 'FAIL']
        self.assertTrue([1 for header, errors in failing
                         if (link in header and any('링크' in line for line in errors))
                         or any(link in line and '링크' in line for line in errors)],
                        f'`{link}` 를 말하는 링크 오류가 없음:\n{output}')

    def assert_link_ignored(self, link):
        """이 규칙으로 잡지 않는다 — 종료 코드 0 · FAIL 0 · 출력에 그 링크가 없다."""
        return_code, output, parsed, summary = self.run_checker()
        self.assertEqual(return_code, 0, output)
        self.assertEqual(summary[1], 0, output)
        self.assertNotIn(link, output, output)

    def test_history_안을_가리키는_심볼릭_링크는_저장소_어디에_두든_all_이_잡는다(self):
        for link, target in (('leak.md', f'{EPISODE}/3-answer.md'),
                             ('languages/leak.md', f'../{EPISODE}/3-answer.md'),
                             ('playground/x/leak.md', f'../../{EPISODE}/3-answer.md'),
                             ('playground/alias', f'../{EPISODE}'),
                             ('cs/all', '../history'),
                             ('languages/absolute.md', None)):
            with self.subTest(link=link):
                self.setUp()
                self.make_link(link, target)
                self.assert_link_rejected(link)

    def test_git_폴더_안의_링크는_훑지_않는다(self):
        self.make_link('.git/hooks/leak.md', f'../../{EPISODE}/3-answer.md')
        self.assert_link_ignored('.git')

    def test_history_를_가리키지_않는_링크와_깨진_링크는_이_규칙으로_잡지_않는다(self):
        for link, target in (('cs/a', '../languages'), ('languages/broken.md', '../없는-곳/없는.md')):
            with self.subTest(link=link):
                self.setUp()
                (self.repository.root / 'languages').mkdir(exist_ok=True)
                self.make_link(link, target)
                self.assert_link_ignored(link)

    def test_history_밖에서_변천사_편을_가리키는_심볼릭_링크를_all_이_잡는다(self):
        for link, target in (('cs/alias', '../history/rust/01-탄생-1.0'),
                             ('cs/data-structure/alias', '../../history/rust/01-탄생-1.0'),
                             ('history/web/alias', '../rust/01-탄생-1.0')):
            with self.subTest(link=link):
                self.setUp()
                self.write_episode(EPISODE, episode_files(EPISODE))
                (self.repository.root / link).parent.mkdir(parents=True, exist_ok=True)
                os.symlink(target, self.repository.root / link)
                return_code, output, parsed, summary = self.run_checker()
                self.assertNotEqual(return_code, 0, output)
                self.assertGreaterEqual(summary[1], 1, output)
                failing = [(header, errors) for header, (status, errors, _) in parsed.items() if status == 'FAIL']
                self.assertTrue([1 for header, errors in failing
                                 if (link in header and any('링크' in line for line in errors))
                                 or any(link in line and '링크' in line for line in errors)],
                                f'`{link}` 를 말하는 링크 오류가 없음:\n{output}')


class EpisodeSubtreeTests(HistoryTestCase):
    """학습 파일이 있는 편의 폴더 아래 전부 — `.md` 는 `post.md` 와 세 파일뿐(점 파일 · 하위 폴더 포함) · 링크 없음."""

    def test_편_폴더_아래의_점_파일_md_와_하위_폴더의_md_는_그_상대_경로를_말하며_틀림(self):
        for name in ('.answers.md', 'extra/answers.md', 'extra/deep/x.md'):
            with self.subTest(name=name):
                self.setUp()
                files = episode_files(EPISODE)
                files[name] = '# 숨긴 정답\n\n정답의 본문.\n'
                self.assert_episode_rejected(files, name)

    def test_편의_하위_폴더_안의_심볼릭_링크는_틀림(self):
        folder = self.write_episode(EPISODE, episode_files(EPISODE))
        (folder / 'extra').mkdir()
        os.symlink('../post.md', folder / 'extra' / 'link')
        self.assert_rejected(EPISODE, 'extra/link', '링크')

    def test_편_폴더_아래의_md_가_아닌_파일은_막지_않는다(self):
        files = episode_files(EPISODE)
        files['그림.png'] = b'\x89PNG\r\n\x1a\n'
        files['extra/그림.png'] = b'\x89PNG\r\n\x1a\n'
        self.write_episode(EPISODE, files)
        self.assert_passes(EPISODE)


class PracticeNameTests(HistoryTestCase):

    def test_편의_이름이_practice_이면_주제_경로_오류(self):
        path = 'history/rust/practice'
        self.write_episode(path, episode_files(path))
        self.assert_rejected(path, '주제 경로')


def case_sensitive_filesystem(directory):
    probe = Path(directory) / 'case-probe'
    probe.write_text('x', encoding='utf-8')
    try:
        return not (Path(directory) / 'CASE-PROBE').exists()
    finally:
        probe.unlink()


class CaseVariantNameTests(HistoryTestCase):
    """세 파일의 이름은 대소문자를 가리지 않고 훑는다 — 틀린 이름을 말하며 FAIL, 요약의 수에 든다."""

    def setUp(self):
        super().setUp()
        if not case_sensitive_filesystem(self.repository.root):
            self.skipTest('대소문자를 가리지 않는 파일 시스템 — 대소문자만 다른 이름을 따로 만들 수 없다')

    def assert_case_variant_rejected(self, files, wrong_name):
        self.write_episode(EPISODE, files)
        output, parsed = self.assert_rejected(EPISODE, wrong_name)
        _, _, _, summary = self.run_checker()
        self.assertEqual(sum(summary), 2, output)   # cs 주제 하나 + 이 편

    def test_세_파일의_이름이_대소문자만_다르면_틀린_이름을_말하며_틀림(self):
        files = episode_files(EPISODE)
        renamed = {'post.md': files['post.md'], '1-Question.md': files['1-question.md'],
                   '3-Answer.md': files['3-answer.md'], '4-Study.md': files['4-study.md']}
        for wrong_name in ('1-Question.md', '3-Answer.md', '4-Study.md'):
            with self.subTest(name=wrong_name):
                self.setUp()
                self.assert_case_variant_rejected(renamed, wrong_name)

    def test_대문자_이름의_질문_파일_하나만_있어도_all_이_잡는다(self):
        files = episode_files(EPISODE)
        self.assert_case_variant_rejected({'post.md': files['post.md'], '1-QUESTION.md': files['1-question.md']},
                                          '1-QUESTION.md')

    def test_확장자가_대문자_MD_인_학습_파일은_틀림(self):
        files = episode_files(EPISODE)
        files['4-study.MD'] = files.pop('4-study.md')
        self.assert_case_variant_rejected(files, '4-study.MD')

    def test_확장자가_대문자_MD_인_파일_하나만_있어도_all_이_잡는다(self):
        files = episode_files(EPISODE)
        self.assert_case_variant_rejected({'post.md': files['post.md'], '1-question.MD': files['1-question.md']},
                                          '1-question.MD')


class UnreadableFileTests(HistoryTestCase):
    """읽을 수 없는 파일은 Traceback 이 아니라 그 파일을 말하는 오류 줄 — 같은 실행의 다른 편 · cs 주제는 끝까지 검사된다."""

    def assert_unreadable_rejected(self, name):
        self.write_episode(OTHER_EPISODE, episode_files(OTHER_EPISODE))
        output, parsed = self.assert_rejected(EPISODE, name)
        _, _, _, summary = self.run_checker()
        self.assertEqual(summary, (2, 1), output)
        self.assertEqual(parsed[OTHER_EPISODE][0], 'PASS', output)
        self.assertEqual(parsed[CS_LEAF][0], 'PASS', output)

    def test_UTF_8_이_아닌_파일은_그_이름을_말하며_틀림(self):
        for name in ('3-answer.md', 'post.md'):
            with self.subTest(name=name):
                self.setUp()
                files = episode_files(EPISODE)
                files[name] = files[name].encode('utf-8') + b'\xff\xfe\x80 broken\n'
                self.write_episode(EPISODE, files)
                self.assert_unreadable_rejected(name)

    def test_권한이_없는_학습_파일은_그_이름을_말하며_틀림(self):
        if hasattr(os, 'geteuid') and os.geteuid() == 0:
            self.skipTest('root 는 권한 0 의 파일도 읽는다')
        folder = self.write_episode(EPISODE, episode_files(EPISODE))
        os.chmod(folder / '4-study.md', 0)
        self.assert_unreadable_rejected('4-study.md')


# ---------------------------------------------------------------- 8. cs 는 그대로

class CsUnchangedTests(HistoryTestCase):

    def test_cs_주제에_post_md_와_세_파일만_두면_여전히_2_summary_와_metadata_가_없어_틀림(self):
        leaf = 'cs/data-structure/02-post-only'
        files = episode_files(leaf)
        for name in ('1-question.md', '3-answer.md', '4-study.md'):
            files[name] = files[name].replace(f'# {leaf} — ', '# data-structure/02-post-only — ', 1)
        self.write_episode(leaf, files)
        self.assert_rejected(leaf, '2-summary.md', '없')

    def test_cs_주제에_metadata_md_가_없으면_여전히_틀림(self):
        leaf = 'cs/data-structure/06-no-metadata'
        files = note_files(leaf)
        del files['metadata.md']
        self.write_episode(leaf, files)
        self.assert_rejected(leaf, 'metadata.md', '없')

    def test_cs_주제의_질문_5개는_여전히_틀림(self):
        leaf = 'cs/data-structure/03-five'
        files = note_files(leaf)
        files['1-question.md'] = re.sub(r'\n6\. .*', '', files['1-question.md'])
        files['3-answer.md'] = files['3-answer.md'].split('\n\n### 6. ')[0] + '\n'
        self.write_episode(leaf, files)
        self.assert_rejected(leaf, '질문 수', '5')

    def test_cs_주제의_정리_글은_여전히_7절_골격을_따라야_한다(self):
        leaf = 'cs/data-structure/04-skeleton'
        files = note_files(leaf)
        files['2-summary.md'] = files['2-summary.md'].replace('## 핵심 문장', '## 핵심')
        self.write_episode(leaf, files)
        self.assert_rejected(leaf, '헤딩')

    def test_cs_주제의_H1_은_여전히_cs_기준_경로다(self):
        leaf = 'cs/data-structure/05-title'
        files = note_files(leaf)
        files['1-question.md'] = files['1-question.md'].replace('# data-structure/05-title — ', f'# {leaf} — ', 1)
        self.write_episode(leaf, files)
        self.assert_rejected(leaf, '제목', starts='1-question.md')


if __name__ == '__main__':
    unittest.main()
