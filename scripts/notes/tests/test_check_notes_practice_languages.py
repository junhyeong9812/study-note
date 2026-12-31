#!/usr/bin/env python3
"""검사기(check_notes.py)의 실습 폴더 규칙 가운데 언어마다 다른 것 — javascript · typescript 와 time_limit_seconds.

실행: python3 -m unittest discover -s scripts/notes/tests -v   (저장소 루트에서)

러너(Node 의 거절 규칙)와 backend(문제의 꼴)가 받지 못하는 문제를 문제를 올릴 때 잡는다.
가짜 저장소 · 검사기 복사 · `--all` 실행은 test_check_notes_practice.py 의 도우미를 그대로 쓴다.

정한 계약(테스트가 고정하는 것):
- javascript · typescript 의 테스트 파일 = `tests/` 아래 어느 깊이든 마지막 조각이
  javascript 는 `*.test.{js,mjs,cjs}`, typescript 는 `*.test.{ts,mts,cts}` 인 파일(backend 와 같은 좁힘).
  `node_modules` 조각 아래의 파일은 세지 않는다. 없으면 오류 줄 `practice/<실습>/tests: …없음…` 에
  그 언어의 세 무늬(`.test.js` · `.test.mjs` · `.test.cjs` 또는 `.test.ts` · `.test.mts` · `.test.cts`)를 담는다.
- `starter/` · `solution/` 의 경로가 Node 의 거절 규칙(러너의 node.go 와 같은 경계)에 걸리면 그 경로마다 오류 줄
  `practice/<실습>/<starter|solution>/<경로>: …러너…`.
- `starter/` · `solution/` 의 거절 규칙은 확장자를 가리지 않는다(러너의 node.go 가 확장자를 보지 않는다).
- `tests/` 의 파일 가운데 확장자가 코드(`js` · `mjs` · `cjs` · `ts` · `mts` · `cts`)이고 `*.test.<코드 확장자>` 가 아닌데
  Node 가 테스트로 줍는 무늬(`*-test.*` · `*_test.*` · `test-*.*` · `test.*` · 폴더 조각 `test` 아래)에 걸리면 오류 줄
  `practice/<실습>/tests/<경로>: …Node…`. `*.test.<코드 확장자>` 는 언어와 상관없이 테스트 파일이라 틀림이 아니고
  (계약 1 을 채우는 것은 그 언어의 무늬뿐이다), 코드가 아닌 자료 파일(`test-data.json` 등)도 틀림이 아니다.
  `tests/` 의 `package.json` · `tsconfig.json` 은 틀림이 아니다. typescript 의 `tests/tsconfig.json` 은
  경고 줄(`     WARN practice/<실습>/tests/tsconfig.json: …쓰이지 않…`)을 내고 PASS 그대로다.
- javascript · typescript 의 테스트 파일의 `tests/` 기준 경로가 `-` 로 시작하면(맨 앞 조각만) 오류 줄
  `practice/<실습>/tests/<경로>: …옵션…`. `sub/-sum.test.mjs` 처럼 가운데 조각은 틀림이 아니다.
- `time_limit_seconds` 는 언어 · kind 와 상관없이 반드시 적고, 정수 1~45(backend 의 상한). 틀리면
  `practice/<실습>/practice.json: …time_limit_seconds…` (범위 밖이면 `45` 도 담는다).
- 그대로인 것: python · java · kotlin · go · rust 문제에는 위의 Node 규칙이 걸리지 않는다.

Java · Kotlin(P7-2b — 러너의 README "Java · Kotlin" · TESTING.md "Java · Kotlin (P7-2b)" 와 같은 경계):
- java · kotlin 의 테스트 파일 = `tests/` 아래 어느 깊이든 마지막 조각이 java 는 `.java`, kotlin 은 `.kt` 이고
  확장자를 뗀 이름이 `Test` 로 시작하거나 `Test` · `Tests` 로 끝나는 파일(JUnit 런처가 테스트 클래스로 줍는 이름의 무늬 ·
  대소문자 그대로 — backend 의 ProblemShape 와 같은 눈). 러너는 java 문제에서 `*.java` 만, kotlin 문제에서 `*.kt` 만 컴파일하므로
  다른 쪽 확장자의 것은 세지 않는다. 없으면 오류 줄 `practice/<실습>/tests: …없음…` 에 그 언어의 확장자(`.java` | `.kt`)와 `Test` 를 담는다.
- `starter/` · `solution/` 의 경로가 러너의 JVM 거절 규칙(java · kotlin 같은 규칙 — 러너 jvm_rejection_test.go 의 표와 같은 경계)에
  걸리면 그 경로마다 오류 줄 `practice/<실습>/<starter|solution>/<경로>: …러너…`. 거절: 마지막 조각 `module-info.java` ·
  `junit-platform.properties`(어느 깊이든) · 조각 하나가 `META-INF`(대소문자 그대로) · 위 무늬의 `.java` · `.kt`(java 문제의 `.kt` 도).
- java · kotlin 의 `tests/` 아래 빌드 파일(`build.gradle` · `build.gradle.kts` · `settings.gradle` · `settings.gradle.kts` · `pom.xml`
  — 어느 깊이든)은 경고 줄(`     WARN practice/<실습>/tests/<경로>: …쓰이지 않…`)을 내고 PASS 그대로다(러너는 이미지의 고정 명령으로
  컴파일 · 실행한다 — typescript 의 `tests/tsconfig.json` 과 같은 자리). 다른 언어의 문제에는 이 경고가 없다.
- 그대로인 것: python · javascript · typescript 문제에는 JVM 의 규칙이 걸리지 않고, java · kotlin 문제에는 Node 의 규칙이 걸리지 않는다.

Go(러너의 README "거절하는 제출 파일 — Go" · internal/submission/go_rejection_test.go 의 표와 같은 경계):
- `tests/go.mod` 가 있어야 한다. 없으면 오류 줄 `practice/<실습>/tests/go.mod: …없음…`. 하위 폴더의 `go.mod` 는 오류 줄
  `practice/<실습>/tests/<경로>: …모듈…`(따로 된 모듈이 되어 그 아래의 테스트가 조용히 빠진다).
- `tests/` 의 `go.work` · `go.work.sum`(어느 깊이든) · 폴더 `vendor` 아래의 파일은 오류 줄 `practice/<실습>/tests/<경로>: …두지 않…`.
- go 의 테스트 파일 = `tests/` 아래 어느 깊이든 마지막 조각이 `_test.go` 로 끝나는 것. 조각 하나라도 `_` · `.` 으로 시작하거나 폴더 조각이
  `testdata` · `vendor` 면 세지 않는다(Go 가 건너뛴다). 없으면 오류 줄 `practice/<실습>/tests: …없음…` 에 `_test.go` 를 담는다.
- `starter/` · `solution/` 의 경로가 러너의 Go 거절 규칙에 걸리면 그 경로마다 오류 줄 `practice/<실습>/<starter|solution>/<경로>: …러너…`.
  거절: 마지막 조각이 `_test.go` 로 끝남 · `go.work` · `go.work.sum` · 폴더 조각 하나가 `vendor`(파일 이름은 아니다) ·
  `tests/` 에 같은 경로가 없는 `go.mod`(같은 경로가 있으면 러너는 덮고, 검사기는 경로 겹침으로 틀림을 낸다).
- 그대로인 것: 다른 언어의 문제에는 Go 의 규칙이 걸리지 않고, go 문제에는 Node · JVM 의 규칙이 걸리지 않는다.

Rust(러너의 internal/submission/rust_rejection_test.go · rust_boundary_test.go 의 표와 같은 경계):
- `starter/` · `solution/`(있을 때)에 `src/lib.rs` 가 있어야 한다. 없으면 오류 줄 `practice/<실습>/<starter|solution>/src/lib.rs: …없음…`.
- `tests/Cargo.toml` · `tests/Cargo.lock` 이 있어야 한다. 없으면 오류 줄 `practice/<실습>/tests/<이름>: …없음…`. 하위 폴더의 `Cargo.toml` 은
  오류 줄 `practice/<실습>/tests/<경로>: …패키지…`(따로 된 패키지가 되어 그 아래의 테스트가 조용히 빠진다).
- `tests/Cargo.toml` 은 TOML 로 읽히고(`…TOML…`), `[package]` 에 `build = false` 가 있고(`…build = false…`), 의존성의 표가 없다
  (`…의존성…` — `[dependencies]` · `[dev-dependencies]` · `[build-dependencies]` 와 `[target.….dependencies]` · 빈 표도).
  `autotests` 와 `[[test]]` 도 없다(`…autotests…` — 줍는 테스트가 달라져 일부가 기대 목록에도 없는 채로 빠진다).
- `tests/Cargo.lock` 은 TOML 로 읽히고(`…TOML…`), `Cargo.toml` 의 패키지가 같은 name · version(적지 않으면 0.0.0)으로 들어 있다
  (`…--locked…`).
- cargo 가 줍는 테스트 파일의 이름(`main.rs` 면 폴더의 이름)은 글자 · 숫자 · `_` · `-` 만이다. 아니면 오류 줄
  `practice/<실습>/tests/<경로>: …crate 이름…`. 줍지 않는 자리의 `.rs` 에 `#[test]` 가 있으면(주석 안은 빼고) 오류 줄
  `practice/<실습>/tests/<경로>: …직접 줍지 않는 자리…`.
- `tests/` 의 루트의 `build.rs` · 어느 깊이든 `rust-toolchain` · `rust-toolchain.toml` 은 오류 줄 `practice/<실습>/tests/<경로>: …두지 않…`.
- rust 의 테스트 파일 = `tests/tests/<이름>.rs` 와 `tests/tests/<이름>/main.rs`(cargo 가 줍는 자리 — 점으로 시작하는 이름과 더 깊은
  파일은 줍지 않는다). 없으면 오류 줄 `practice/<실습>/tests: …없음…` 에 `tests/tests/` 를 담는다.
- `starter/` · `solution/` 의 경로가 러너의 Rust 거절 규칙에 걸리면 그 경로마다 오류 줄 `practice/<실습>/<starter|solution>/<경로>: …러너…`.
  거절: 첫 조각이 `tests` · 루트의 `build.rs` · 마지막 조각이 `rust-toolchain` · `rust-toolchain.toml`(어느 깊이든) ·
  `tests/` 에 같은 경로가 없는 `Cargo.toml` · `Cargo.lock`(같은 경로가 있으면 러너는 덮고, 검사기는 경로 겹침으로 틀림을 낸다).
- 그대로인 것: 다른 언어의 문제에는 Rust 의 규칙이 걸리지 않고, rust 문제에는 Node · JVM · Go 의 규칙이 걸리지 않는다.
"""
import json
import unittest

from test_check_notes_practice import (
    LEAF, PRACTICE, FakeRepository, PracticeTestCase, code_practice_files, design_practice_files,
)

NODE_LANGUAGES = ('javascript', 'typescript')
TEST_FILE_PATTERNS = {
    'javascript': ('.test.js', '.test.mjs', '.test.cjs'),
    'typescript': ('.test.ts', '.test.mts', '.test.cts'),
}
SOURCE_EXTENSION = {'javascript': 'mjs', 'typescript': 'ts'}
TIME_LIMIT_MAXIMUM = 45


def node_practice_files(language):
    """꼴이 맞는 javascript · typescript code 실습 폴더(실습 폴더 기준 경로 → 내용) — 리뷰 실측의 J01 · T01 과 같은 꼴."""
    extension = SOURCE_EXTENSION[language]
    typed = ': number' if language == 'typescript' else ''
    source = f'export function sum(a{typed}, b{typed}) {{ return a + b }}\n'
    return {
        'problem.md': '# 두 수의 합\n\n두 수를 더한다.\n',
        'practice.json': json.dumps({'language': language, 'kind': 'code', 'title': '두 수의 합',
                                     'time_limit_seconds': 20}, ensure_ascii=False),
        f'starter/sum.{extension}': 'export function sum(a, b) { throw new Error("todo") }\n',
        f'solution/sum.{extension}': source,
        f'tests/sum.test.{extension}': ("import { test } from 'node:test'\nimport assert from 'node:assert/strict'\n"
                                        f"import {{ sum }} from './sum.{extension}'\n"
                                        "test('adds', () => { assert.equal(sum(1, 2), 3) })\n"),
    }


class LanguageTestCase(PracticeTestCase):

    def fresh_repository(self, files):
        """subTest 마다 새 가짜 저장소 — 한 경우의 파일이 다음 경우에 남지 않게."""
        self.repository = FakeRepository(self)
        self.repository.add_leaf()
        self.repository.add_practice(files)

    def error_lines(self, output):
        return [line.strip() for line in output.splitlines()
                if line.startswith('     ') and not line.startswith('     WARN')]

    def warning_lines(self, output):
        return [line.strip()[len('WARN '):] for line in output.splitlines() if line.startswith('     WARN ')]

    def assert_error_line(self, output, expected_path, *keywords):
        matching = [line for line in self.error_lines(output)
                    if line.startswith(expected_path) and all(keyword in line for keyword in keywords)]
        self.assertTrue(matching, f'`{expected_path}` 로 시작하고 {keywords} 를 담은 오류 줄이 없음:\n{output}')

    def assert_no_error_line_for(self, output, path):
        self.assertFalse([line for line in self.error_lines(output) if path in line],
                         f'`{path}` 의 오류 줄이 나오면 안 됨:\n{output}')


# ---------------------------------------------------------------- 1. 테스트 파일

class NodeTestFileTests(LanguageTestCase):

    def test_꼴이_맞는_javascript_와_typescript_문제는_통과한다(self):
        for language in NODE_LANGUAGES:
            with self.subTest(language=language):
                self.fresh_repository(node_practice_files(language))
                self.assert_passes()

    def test_언어마다_세_확장자의_테스트_파일을_어느_깊이든_받는다(self):
        for language in NODE_LANGUAGES:
            for pattern in TEST_FILE_PATTERNS[language]:
                for folder in ('', 'sub/', 'a/b/c/'):
                    with self.subTest(language=language, pattern=pattern, folder=folder):
                        files = node_practice_files(language)
                        test_content = files.pop(f'tests/sum.test.{SOURCE_EXTENSION[language]}')
                        files[f'tests/{folder}sum{pattern}'] = test_content
                        self.fresh_repository(files)
                        self.assert_passes()

    def test_javascript_인데_tests_에_테스트_파일이_없으면_틀림(self):
        files = node_practice_files('javascript')
        del files['tests/sum.test.mjs']
        files['tests/helpers.mjs'] = 'export const value = 1\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests:', '없음', *TEST_FILE_PATTERNS['javascript'])

    def test_typescript_인데_tests_에_테스트_파일이_없으면_틀림(self):
        files = node_practice_files('typescript')
        del files['tests/sum.test.ts']
        files['tests/helpers.ts'] = 'export const value = 1\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests:', '없음', *TEST_FILE_PATTERNS['typescript'])

    def test_javascript_의_테스트가_밑줄_test_꼴뿐이면_틀림(self):
        """실측 N01 — `_test` 는 Node 가 줍지만 backend 의 좁힘(`*.test.*`)에 들지 않는다."""
        files = node_practice_files('javascript')
        files['tests/sum_test.mjs'] = files.pop('tests/sum.test.mjs')
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests:', '없음', *TEST_FILE_PATTERNS['javascript'])

    def test_typescript_문제에_test_mjs_만_있으면_틀림(self):
        """실측 N04 — typescript 의 테스트 파일은 `.test.ts` · `.test.mts` · `.test.cts` 뿐이다."""
        files = node_practice_files('typescript')
        files['tests/sum.test.mjs'] = files.pop('tests/sum.test.ts')
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests:', '없음', *TEST_FILE_PATTERNS['typescript'])

    def test_javascript_문제에_test_ts_만_있으면_틀림(self):
        files = node_practice_files('javascript')
        files['tests/sum.test.ts'] = files.pop('tests/sum.test.mjs')
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests:', '없음', *TEST_FILE_PATTERNS['javascript'])

    def test_node_modules_아래의_테스트_파일은_세지_않는다(self):
        """실측 J19 — Node 가 node_modules 를 건너뛰어 테스트가 0개(`no_tests`)가 된다."""
        for language in NODE_LANGUAGES:
            with self.subTest(language=language):
                files = node_practice_files(language)
                extension = SOURCE_EXTENSION[language]
                files[f'tests/node_modules/sum.test.{extension}'] = files.pop(f'tests/sum.test.{extension}')
                self.fresh_repository(files)
                self.assert_rejected(f'{PRACTICE}/tests:', '없음', *TEST_FILE_PATTERNS[language])


# ---------------------------------------------------------------- 2. starter · solution 의 경로

# 러너의 node.go(isRejectedByNode)와 internal/submission/language_rejection_test.go 의 표와 같은 경계.
NODE_REJECTED_PATHS = (
    'test-data.mjs',          # 실측 J12 · T09(test-*.*)
    'test/fixtures.mjs',      # 실측 J13(폴더 조각 test)
    'package.json',           # 실측 J14
    'data_test.mjs',          # 실측 J16(*_test.*)
    'extra.test.mjs',         # *.test.*
    'types.test.ts',          # 확장자와 상관없이
    'deep/inner/more.test.js',
    'b-test.mjs',             # *-test.*
    'test.mjs',               # test.*
    'lib/test.js',
    'sub/test/f.mjs',
    'sub/package.json',
    'tsconfig.json',
    'sub/tsconfig.json',
    'node_modules/assert/index.js',
    'lib/node_modules/x/index.js',
    'test-data.json',         # 확장자와 상관없이(node.go 가 확장자를 보지 않는다)
    'test/fixtures.txt',
)
NODE_NEIGHBOR_PATHS = (
    'helper.test-utils.mjs',  # 실측 J11
    'tester.js',
    'attest/x.js',
    'testing/x.js',
    'latest.mjs',
    'contest.js',
    'tests/x.js',
    'my.tests.mjs',
    'Test-y.mjs',
    'other/TEST/g.mjs',
    'protest-x.js',
    'testing.mjs',
)


class NodeSubmissionPathTests(LanguageTestCase):
    """모범 답안 · 시작 코드가 러너에 거절되면 그 문제는 baseline 부터 깨진다."""

    def test_starter_와_solution_의_경로가_러너의_거절_규칙에_걸리면_둘_다_틀림(self):
        for language in NODE_LANGUAGES:
            for path in NODE_REJECTED_PATHS:
                with self.subTest(language=language, path=path):
                    files = node_practice_files(language)
                    files[f'starter/{path}'] = 'export const value = 1\n'
                    files[f'solution/{path}'] = 'export const value = 1\n'
                    self.fresh_repository(files)
                    output = self.assert_rejected(f'{PRACTICE}/starter/{path}', '러너')
                    self.assert_error_line(output, f'{PRACTICE}/solution/{path}', '러너')

    def test_solution_에만_있는_경로도_러너의_거절_규칙에_걸리면_틀림(self):
        for language in NODE_LANGUAGES:
            with self.subTest(language=language):
                files = node_practice_files(language)
                files['solution/test/fixtures.mjs'] = 'export const value = 1\n'
                self.fresh_repository(files)
                self.assert_rejected(f'{PRACTICE}/solution/test/fixtures.mjs', '러너')

    def test_러너가_거절하지_않는_이웃_이름은_통과한다(self):
        for language in NODE_LANGUAGES:
            for path in NODE_NEIGHBOR_PATHS:
                with self.subTest(language=language, path=path):
                    files = node_practice_files(language)
                    files[f'starter/{path}'] = 'export const value = 1\n'
                    files[f'solution/{path}'] = 'export const value = 1\n'
                    self.fresh_repository(files)
                    self.assert_passes()


# ---------------------------------------------------------------- 3. tests 의 보조 파일

class NodeTestsHelperTests(LanguageTestCase):
    """tests/ 의 보조 파일을 Node 가 테스트로 주우면 늘 통과하는 가짜 테스트 하나가 결과에 더해진다."""

    def test_Node_가_테스트로_줍는_보조_파일은_틀림(self):
        cases = {
            'javascript': ('test-utils.mjs',      # 실측 J06
                           'test/fixtures.mjs',   # 실측 J07
                           'test/sum.mjs',        # 실측 J18
                           'helper_test.mjs', 'helper-test.mjs', 'test.mjs', 'sub/test-data.js'),
            'typescript': ('test-utils.ts',       # 실측 T08
                           'test/fixtures.ts',    # 실측 T11
                           'helper_test.ts', 'test.ts'),
        }
        for language, paths in cases.items():
            for path in paths:
                with self.subTest(language=language, path=path):
                    files = node_practice_files(language)
                    files[f'tests/{path}'] = 'export const value = 1\n'
                    self.fresh_repository(files)
                    self.assert_rejected(f'{PRACTICE}/tests/{path}', 'Node')

    def test_테스트로_줍지_않는_보조_파일과_package_json_은_통과한다(self):
        cases = {
            'javascript': ('helpers.mjs',            # 실측 J05
                           'package.json',           # 실측 J08 · J09
                           'helper.test-utils.mjs', 'tester.mjs', 'latest.mjs', 'testing/x.mjs', 'my.tests.mjs',
                           # 코드가 아닌 자료 파일 — Node 가 테스트로 줍지 않는다
                           'test-data.json', 'test/fixtures.txt', 'cases_test.txt', 'test.md'),
            'typescript': ('helpers.ts',             # 실측 T07
                           'helpers.mjs',            # 실측 T12
                           'package.json',           # 실측 T06
                           'test-data.json', 'test/fixtures.txt'),
        }
        for language, paths in cases.items():
            for path in paths:
                with self.subTest(language=language, path=path):
                    files = node_practice_files(language)
                    files[f'tests/{path}'] = '{}\n' if path.endswith('.json') else 'export const value = 1\n'
                    self.fresh_repository(files)
                    self.assert_passes()

    def test_다른_언어의_test_코드_확장자_파일도_테스트_파일이라_틀림이_아니다(self):
        """Node 는 둘 다 돌린다 — 그 언어의 테스트 파일이 따로 있어 계약 1 을 채우면 통과."""
        cases = {'typescript': 'tests/extra.test.mjs', 'javascript': 'tests/extra.test.ts'}
        for language, path in cases.items():
            with self.subTest(language=language, path=path):
                files = node_practice_files(language)
                files[path] = 'export const value = 1\n'
                self.fresh_repository(files)
                self.assert_passes()

    def test_test_폴더_아래라도_테스트_파일이면_보조_파일로_보지_않는다(self):
        for language in NODE_LANGUAGES:
            with self.subTest(language=language):
                files = node_practice_files(language)
                extension = SOURCE_EXTENSION[language]
                files[f'tests/test/sum.test.{extension}'] = files.pop(f'tests/sum.test.{extension}')
                self.fresh_repository(files)
                self.assert_passes()

    def test_typescript_의_tests_tsconfig_json_은_통과하되_쓰이지_않는다는_경고를_낸다(self):
        """실측 T05 — 러너는 이미지의 고정 tsconfig 로 타입 검사를 하고 문제의 것은 읽지 않는다."""
        files = node_practice_files('typescript')
        files['tests/tsconfig.json'] = '{"compilerOptions": {"strict": true}}\n'
        self.repository.add_practice(files)
        output = self.assert_passes()
        matching = [line for line in self.warning_lines(output)
                    if line.startswith(f'{PRACTICE}/tests/tsconfig.json') and '쓰이지 않' in line]
        self.assertTrue(matching, f'tests/tsconfig.json 의 경고 줄이 없음:\n{output}')

    def tsconfig_warning_lines(self, output):
        return [line for line in self.warning_lines(output)
                if line.startswith(f'{PRACTICE}/tests/tsconfig.json') and '쓰이지 않' in line]

    def add_typescript_practice_with_tsconfig(self):
        files = node_practice_files('typescript')
        files['tests/tsconfig.json'] = '{"compilerOptions": {"strict": true}}\n'
        self.repository.add_practice(files)

    def test_legacy_주제에서도_tests_tsconfig_json_의_경고가_나온다(self):
        """metadata `형식 | 과제 이식` 노트는 글의 경고를 내지 않는다 — 실습의 경고는 그와 따로 낸다."""
        metadata_path = self.repository.root / LEAF / 'metadata.md'
        metadata_path.write_text(metadata_path.read_text(encoding='utf-8') + '| 형식 | 과제 이식 |\n', encoding='utf-8')
        self.add_typescript_practice_with_tsconfig()
        output = self.assert_passes()
        self.assertTrue(self.tsconfig_warning_lines(output), f'legacy 주제에서 tests/tsconfig.json 의 경고 줄이 없음:\n{output}')

    def test_글_파일이_모자란_주제에서도_오류와_함께_tests_tsconfig_json_의_경고가_나온다(self):
        (self.repository.root / LEAF / '2-summary.md').unlink()
        self.add_typescript_practice_with_tsconfig()
        output = self.assert_rejected('2-summary.md 없음')
        self.assertTrue(self.tsconfig_warning_lines(output), f'글 파일이 모자란 주제에서 경고 줄이 없음:\n{output}')

    def test_javascript_의_tests_tsconfig_json_에는_경고가_없다(self):
        files = node_practice_files('javascript')
        files['tests/tsconfig.json'] = '{"compilerOptions": {"strict": true}}\n'
        self.repository.add_practice(files)
        output = self.assert_passes()
        self.assertFalse([line for line in self.warning_lines(output) if 'tsconfig' in line],
                         f'javascript 문제에 tsconfig 경고가 나오면 안 됨:\n{output}')


# ---------------------------------------------------------------- 4. `-` 로 시작하는 테스트 파일 경로

class NodeLeadingDashTests(LanguageTestCase):
    """실측 J17 — Node 가 그 이름을 옵션으로 읽어 정직한 풀이도 실패한다."""

    def test_테스트_파일의_이름이_대시로_시작하면_틀림(self):
        for language in NODE_LANGUAGES:
            for path_template in ('-sum.test.{extension}', '-sub/sum.test.{extension}'):
                with self.subTest(language=language, path=path_template):
                    files = node_practice_files(language)
                    extension = SOURCE_EXTENSION[language]
                    path = path_template.format(extension=extension)
                    files[f'tests/{path}'] = files.pop(f'tests/sum.test.{extension}')
                    self.fresh_repository(files)
                    self.assert_rejected(f'{PRACTICE}/tests/{path}', '옵션')

    def test_경로의_맨_앞이_아닌_대시는_통과한다(self):
        """Node 가 받는 인자는 `tests/` 기준 경로 — 맨 앞이 `-` 가 아니면 옵션으로 읽히지 않는다."""
        for language in NODE_LANGUAGES:
            for path_template in ('sum-cases.test.{extension}', 'sub/-sum.test.{extension}'):
                with self.subTest(language=language, path=path_template):
                    files = node_practice_files(language)
                    extension = SOURCE_EXTENSION[language]
                    path = path_template.format(extension=extension)
                    files[f'tests/{path}'] = files.pop(f'tests/sum.test.{extension}')
                    self.fresh_repository(files)
                    self.assert_passes()


# ---------------------------------------------------------------- 5. time_limit_seconds

class TimeLimitTests(LanguageTestCase):
    """backend 의 상한(ProblemShape.MAX_TIME_LIMIT_SECONDS = 45) — 생략하면 backend 가 60으로 읽어 틀린 꼴이 된다."""

    def setUp(self):
        super().setUp()
        self.repository.add_practice(code_practice_files())
        self.json_path = f'{PRACTICE}/practice.json'

    def test_time_limit_seconds_가_45면_통과한다(self):
        self.write_practice_json(self.base_json(time_limit_seconds=TIME_LIMIT_MAXIMUM))
        self.assert_passes()

    def test_time_limit_seconds_가_46이면_틀림(self):
        self.write_practice_json(self.base_json(time_limit_seconds=TIME_LIMIT_MAXIMUM + 1))
        self.assert_rejected(self.json_path, 'time_limit_seconds', str(TIME_LIMIT_MAXIMUM))

    def test_time_limit_seconds_가_60이면_틀림(self):
        self.write_practice_json(self.base_json(time_limit_seconds=60))
        self.assert_rejected(self.json_path, 'time_limit_seconds', str(TIME_LIMIT_MAXIMUM))

    def test_time_limit_seconds_가_없으면_틀림(self):
        values = self.base_json()
        del values['time_limit_seconds']
        self.write_practice_json(values)
        self.assert_rejected(self.json_path, 'time_limit_seconds')

    def test_언어와_kind_와_상관없이_time_limit_seconds_가_없으면_틀림(self):
        cases = [('python', code_practice_files('python')), ('java', design_practice_files())]
        cases += [(language, node_practice_files(language)) for language in NODE_LANGUAGES]
        for language, files in cases:
            with self.subTest(language=language):
                values = json.loads(files['practice.json'])
                values.pop('time_limit_seconds', None)
                files['practice.json'] = json.dumps(values, ensure_ascii=False)
                self.fresh_repository(files)
                self.assert_rejected(self.json_path, 'time_limit_seconds')


# ---------------------------------------------------------------- 6. 그대로인 것

class OtherLanguagesUnchangedTests(LanguageTestCase):
    """Node 의 규칙은 javascript · typescript 에만 건다 — 다른 언어의 문제에서 같은 이름은 지금처럼 통과한다."""

    NODE_LOOKING_FILES = {
        'starter/package.json': '{}\n', 'solution/package.json': '{}\n',
        'starter/test-data.txt': 'x\n', 'solution/test-data.txt': 'x\n',
        'starter/test/fixtures.txt': 'x\n', 'solution/test/fixtures.txt': 'x\n',
        'tests/test-utils.txt': 'x\n', 'tests/test/helper.txt': 'x\n', 'tests/-notes.txt': 'x\n',
    }

    def test_python_문제에는_Node_의_규칙이_걸리지_않는다(self):
        files = code_practice_files('python')
        files.update(self.NODE_LOOKING_FILES)
        self.repository.add_practice(files)
        self.assert_passes()

    def test_java_kotlin_go_rust_문제에는_Node_의_규칙이_걸리지_않는다(self):
        # P7-2b: java · kotlin 은 이제 그 언어의 테스트 파일이 있어야 맞는 꼴이다 — 테스트 파일 하나를 더해 Node 의 규칙만 본다
        # go 도 `*_test.go` 와 tests/go.mod 가, rust 도 src/lib.rs · Cargo.toml · Cargo.lock · 테스트 파일이 있어야 맞는 꼴이다
        required_test_files = {'java': {'tests/TwoSumTest.java': 'class TwoSumTest\n'},
                               'kotlin': {'tests/TwoSumTest.kt': 'class TwoSumTest\n'},
                               'go': {'tests/two_sum_test.go': 'package twosum_test\n', 'tests/go.mod': 'module twosum\n\ngo 1.27\n'},
                               'rust': {'starter/src/lib.rs': '// 비었다\n', 'solution/src/lib.rs': '// 비었다\n',
                                        'tests/Cargo.toml': RUST_MANIFEST, 'tests/Cargo.lock': RUST_LOCK,
                                        'tests/tests/two_sum.rs': '// 비었다\n'}}
        for language in ('java', 'kotlin', 'go', 'rust'):
            with self.subTest(language=language):
                files = code_practice_files(language)
                del files['tests/test_two_sum.py']
                files['tests/two_sum_check.txt'] = 'x\n'
                files.update(required_test_files.get(language, {}))
                files.update(self.NODE_LOOKING_FILES)
                self.fresh_repository(files)
                self.assert_passes()


# ---------------------------------------------------------------- 7. Java · Kotlin 의 테스트 파일

JVM_LANGUAGES = ('java', 'kotlin')
JVM_EXTENSION = {'java': 'java', 'kotlin': 'kt'}


def jvm_practice_files(language):
    """꼴이 맞는 java · kotlin code 실습 폴더 — 테스트 파일 `tests/MathUtilTest.<확장자>`(런처가 줍는 무늬 `*Test`)."""
    if language == 'java':
        return {
            'problem.md': '# 수 다루기\n\nclamp 를 만든다.\n',
            'practice.json': json.dumps({'language': 'java', 'kind': 'code', 'title': '수 다루기',
                                         'time_limit_seconds': 20}, ensure_ascii=False),
            'starter/MathUtil.java': ('public class MathUtil {\n'
                                      '    public static int clamp(int value, int low, int high) { throw new UnsupportedOperationException(); }\n}\n'),
            'solution/MathUtil.java': ('public class MathUtil {\n'
                                       '    public static int clamp(int value, int low, int high) { return Math.min(Math.max(value, low), high); }\n}\n'),
            'tests/MathUtilTest.java': ('import org.junit.jupiter.api.Test;\n'
                                        'import static org.junit.jupiter.api.Assertions.assertEquals;\n\n'
                                        'class MathUtilTest {\n    @Test void clampInside() { assertEquals(5, MathUtil.clamp(5, 0, 10)); }\n}\n'),
        }
    return {
        'problem.md': '# 수 다루기\n\nclamp 를 만든다.\n',
        'practice.json': json.dumps({'language': 'kotlin', 'kind': 'code', 'title': '수 다루기',
                                     'time_limit_seconds': 40}, ensure_ascii=False),
        'starter/MathUtil.kt': 'fun clamp(value: Int, low: Int, high: Int): Int = TODO()\n',
        'solution/MathUtil.kt': 'fun clamp(value: Int, low: Int, high: Int): Int = value.coerceIn(low, high)\n',
        'tests/MathUtilTest.kt': ('import org.junit.jupiter.api.Test\nimport kotlin.test.assertEquals\n\n'
                                  'class MathUtilTest {\n    @Test fun clampInside() = assertEquals(5, clamp(5, 0, 10))\n}\n'),
    }


def jvm_files_with_tests(language, *test_paths):
    """그 언어의 맞는 실습 폴더에서 `tests/` 를 [test_paths] 로 바꾼 것(이 규칙은 파일 이름만 본다)."""
    files = {path: content for path, content in jvm_practice_files(language).items() if not path.startswith('tests/')}
    for test_path in test_paths:
        files[f'tests/{test_path}'] = 'class Placeholder {}\n'
    return files


class JvmTestFileTests(LanguageTestCase):

    def test_꼴이_맞는_java_와_kotlin_문제는_통과한다(self):
        for language in JVM_LANGUAGES:
            with self.subTest(language=language):
                self.fresh_repository(jvm_practice_files(language))
                self.assert_passes()

    def test_런처가_줍는_세_무늬의_테스트_파일을_어느_깊이든_받는다(self):
        for language in JVM_LANGUAGES:
            extension = JVM_EXTENSION[language]
            for name in (f'MathUtilTest.{extension}', f'TestMathUtil.{extension}', f'MathUtilTests.{extension}',
                         f'Test.{extension}'):
                for folder in ('', 'mathutil/', 'a/b/c/'):
                    with self.subTest(language=language, name=name, folder=folder):
                        self.fresh_repository(jvm_files_with_tests(language, f'{folder}{name}'))
                        self.assert_passes()

    def test_테스트_파일이_없으면_틀림(self):
        """보조 파일뿐 · 다른 쪽 JVM 확장자(러너가 컴파일하지 않는다) · 다른 언어의 테스트 · 대소문자가 다른 이웃 · 소스가 아닌 것 ·
        무늬의 이름이 폴더일 뿐인 것."""
        cases = {
            'java': (('Fixtures.java',), ('MathUtilTest.kt',), ('test_math_util.py',), ('math_util.test.mjs',),
                     ('Contest.java', 'testUtil.java', 'MyTester.java', 'TESTS.java'),
                     ('MathUtilTest.txt', 'MathUtilTest.java.txt'), ('MathUtilTest/Helper.java',)),
            'kotlin': (('Fixtures.kt',), ('MathUtilTest.java',), ('MathUtilTest.kts',),
                       ('Latest.kt', 'Attest.kt', 'mathutiltest.kt'), ('MathUtilTest/Helper.kt',)),
        }
        for language, test_sets in cases.items():
            for test_paths in test_sets:
                with self.subTest(language=language, tests=test_paths):
                    self.fresh_repository(jvm_files_with_tests(language, *test_paths))
                    self.assert_rejected(f'{PRACTICE}/tests:', '없음', f'.{JVM_EXTENSION[language]}', 'Test')

    def test_java_kotlin_의_테스트_파일은_python_javascript_typescript_의_테스트_파일로_세지_않는다(self):
        """그대로인 것 — 다른 언어의 규칙은 바뀌지 않는다."""
        python_files = code_practice_files('python')
        python_files['tests/TwoSumTest.java'] = python_files.pop('tests/test_two_sum.py')
        cases = {'python': python_files}
        for language in NODE_LANGUAGES:
            files = node_practice_files(language)
            files['tests/SumTest.kt'] = files.pop(f'tests/sum.test.{SOURCE_EXTENSION[language]}')
            cases[language] = files
        for language, files in cases.items():
            with self.subTest(language=language):
                self.fresh_repository(files)
                self.assert_rejected(f'{PRACTICE}/tests:', '없음')


# ---------------------------------------------------------------- 8. Java · Kotlin 의 starter · solution 의 경로

# 러너 internal/submission/jvm_rejection_test.go 의 표와 같은 경계(java · kotlin 같은 규칙).
JVM_REJECTED_PATHS = (
    'module-info.java',                 # javac 가 모듈로 컴파일한다
    'lib/module-info.java',             # 어느 깊이든
    'META-INF/services/org.junit.platform.launcher.LauncherSessionListener',   # 서비스 등록
    'lib/META-INF/MANIFEST.MF',         # 어느 깊이든
    'junit-platform.properties',        # 런처의 설정
    'conf/junit-platform.properties',   # 어느 깊이든
    'ExtraTest.java',                   # *Test — 런처가 테스트 클래스로 줍는 이름
    'deep/pkg/MoreTests.java',          # *Tests · 어느 깊이든
    'TestHelper.java',                  # Test*
    'Testimony.kt',                     # Test* (Kotlin)
    'ExtraTest.kt',                     # *Test (Kotlin)
    'Test.java',                        # Test 그 자체
)
JVM_NEIGHBOR_PATHS = (
    'Contest.java',                     # "test" 가 소문자
    'Latest.kt',
    'Attest.java',
    'testUtil.java',                    # 소문자 test 로 시작
    'MyTester.java',                    # Test 로 끝나지 않는다
    'TESTS.java',                       # 대소문자
    'tests/Helper.java',                # 폴더 이름은 보지 않는다
    'docs/meta-inf/notes.txt',          # 대소문자
    'FooTest.txt',                      # 소스가 아니다
    'FooTest.py',
    'module-info.java.txt',
    'junit-platform.properties.bak',
    'package-info.java',
    'package.json',                     # Node 의 규칙은 JVM 에 걸리지 않는다
    'a.test.js',
    'test/Helper.java',                 # Node 의 폴더 test
    'node_modules/x/index.js',
    'conftest.py',                      # Python 의 규칙은 JVM 에 걸리지 않는다
)


class JvmSubmissionPathTests(LanguageTestCase):
    """모범 답안 · 시작 코드가 러너에 거절되면 그 문제는 baseline 부터 깨진다(Node 의 NodeSubmissionPathTests 와 같은 수준)."""

    def test_starter_와_solution_의_경로가_러너의_JVM_거절_규칙에_걸리면_둘_다_틀림(self):
        for language in JVM_LANGUAGES:
            for path in JVM_REJECTED_PATHS:
                with self.subTest(language=language, path=path):
                    files = jvm_practice_files(language)
                    files[f'starter/{path}'] = 'x\n'
                    files[f'solution/{path}'] = 'x\n'
                    self.fresh_repository(files)
                    output = self.assert_rejected(f'{PRACTICE}/starter/{path}', '러너')
                    self.assert_error_line(output, f'{PRACTICE}/solution/{path}', '러너')

    def test_solution_에만_있는_경로도_러너의_JVM_거절_규칙에_걸리면_틀림(self):
        for language in JVM_LANGUAGES:
            with self.subTest(language=language):
                files = jvm_practice_files(language)
                files[f'solution/MathUtilTest.{JVM_EXTENSION[language]}'] = 'class MathUtilTest\n'
                files['solution/META-INF/MANIFEST.MF'] = 'Manifest-Version: 1.0\n'
                self.fresh_repository(files)
                # tests/MathUtilTest.<확장자> 와 같은 경로라 겹침의 오류도 함께 난다 — 러너의 거절 줄이 따로 있는지만 본다
                output = self.assert_rejected(f'{PRACTICE}/solution/MathUtilTest.{JVM_EXTENSION[language]}', '러너')
                self.assert_error_line(output, f'{PRACTICE}/solution/META-INF/MANIFEST.MF', '러너')

    def test_러너가_거절하지_않는_이웃_이름은_통과한다(self):
        for language in JVM_LANGUAGES:
            for path in JVM_NEIGHBOR_PATHS:
                with self.subTest(language=language, path=path):
                    files = jvm_practice_files(language)
                    files[f'starter/{path}'] = 'x\n'
                    files[f'solution/{path}'] = 'x\n'
                    self.fresh_repository(files)
                    self.assert_passes()

    def test_python_javascript_typescript_문제에는_JVM_의_거절_규칙이_걸리지_않는다(self):
        jvm_looking = ('module-info.java', 'META-INF/services/x', 'junit-platform.properties', 'ExtraTest.java', 'TestHelper.kt')
        cases = {'python': code_practice_files('python')}
        cases.update({language: node_practice_files(language) for language in NODE_LANGUAGES})
        for language, files in cases.items():
            with self.subTest(language=language):
                for path in jvm_looking:
                    files[f'starter/{path}'] = 'x\n'
                    files[f'solution/{path}'] = 'x\n'
                self.fresh_repository(files)
                self.assert_passes()


# ---------------------------------------------------------------- 9. Java · Kotlin 의 tests 아래 빌드 파일(쓰이지 않는다)

JVM_BUILD_FILES = ('build.gradle', 'build.gradle.kts', 'settings.gradle', 'settings.gradle.kts', 'pom.xml')


class JvmUnusedBuildFileTests(LanguageTestCase):
    """러너는 이미지의 고정 명령(javac · kotlinc → JUnit 런처)으로 돈다 — 문제의 빌드 파일은 읽지 않는다."""

    def build_file_warning_lines(self, output, path):
        return [line for line in self.warning_lines(output)
                if line.startswith(f'{PRACTICE}/tests/{path}') and '쓰이지 않' in line]

    def test_java_kotlin_의_tests_빌드_파일은_통과하되_쓰이지_않는다는_경고를_낸다(self):
        for language in JVM_LANGUAGES:
            for path in JVM_BUILD_FILES + ('sub/pom.xml',):
                with self.subTest(language=language, path=path):
                    files = jvm_practice_files(language)
                    files[f'tests/{path}'] = 'x\n'
                    self.fresh_repository(files)
                    output = self.assert_passes()
                    self.assertTrue(self.build_file_warning_lines(output, path),
                                    f'tests/{path} 의 경고 줄이 없음:\n{output}')

    def test_다른_언어의_tests_빌드_파일에는_경고가_없다(self):
        cases = {'python': code_practice_files('python')}
        cases.update({language: node_practice_files(language) for language in NODE_LANGUAGES})
        for language, files in cases.items():
            with self.subTest(language=language):
                files['tests/build.gradle'] = 'x\n'
                files['tests/pom.xml'] = 'x\n'
                self.fresh_repository(files)
                output = self.assert_passes()
                self.assertFalse([line for line in self.warning_lines(output) if 'build.gradle' in line or 'pom.xml' in line],
                                 f'{language} 문제에 빌드 파일의 경고가 나오면 안 됨:\n{output}')

    def test_starter_의_빌드_파일에는_경고가_없다(self):
        """typescript 의 tsconfig 경고와 같은 자리(tests/)만 — starter/ · solution/ 의 빌드 파일은 이 규칙의 밖이다."""
        files = jvm_practice_files('java')
        files['starter/build.gradle'] = 'x\n'
        files['solution/build.gradle'] = 'x\n'
        self.repository.add_practice(files)
        output = self.assert_passes()
        self.assertFalse([line for line in self.warning_lines(output) if 'build.gradle' in line],
                         f'starter/ · solution/ 의 빌드 파일에 경고가 나오면 안 됨:\n{output}')


# ---------------------------------------------------------------- 10. Go 의 tests 아래

GO_MODULE = 'module mathutil\n\ngo 1.27\n'


def go_practice_files():
    """꼴이 맞는 go code 실습 폴더 — `tests/go.mod` 와 테스트 파일 `tests/mathutil_test.go`(바깥 테스트 패키지)."""
    return {
        'problem.md': '# 수 다루기\n\nClamp 를 만든다.\n',
        'practice.json': json.dumps({'language': 'go', 'kind': 'code', 'title': '수 다루기',
                                     'time_limit_seconds': 20}, ensure_ascii=False),
        'starter/mathutil.go': 'package mathutil\n\nfunc Clamp(value, low, high int) int { panic("TODO") }\n',
        'solution/mathutil.go': 'package mathutil\n\nfunc Clamp(value, low, high int) int { return min(max(value, low), high) }\n',
        'tests/go.mod': GO_MODULE,
        'tests/mathutil_test.go': ('package mathutil_test\n\nimport (\n\t"testing"\n\n\t"mathutil"\n)\n\n'
                                   'func TestClampInside(t *testing.T) {\n\tif got := mathutil.Clamp(5, 0, 10); got != 5 {\n'
                                   '\t\tt.Fatalf("Clamp = %d", got)\n\t}\n}\n'),
    }


def go_files_with_tests(*test_paths):
    """맞는 go 실습 폴더에서 테스트 파일만 [test_paths] 로 바꾼 것(`tests/go.mod` 는 둔다 — 이 규칙은 파일 이름만 본다)."""
    files = go_practice_files()
    del files['tests/mathutil_test.go']
    for test_path in test_paths:
        files[f'tests/{test_path}'] = 'package mathutil_test\n'
    return files


class GoTestFolderTests(LanguageTestCase):

    def test_꼴이_맞는_go_문제는_통과한다(self):
        self.repository.add_practice(go_practice_files())
        self.assert_passes()

    def test_Go_가_줍는_테스트_파일을_어느_깊이든_받는다(self):
        for path in ('x_test.go', 'sub/x_test.go', 'a/b/c/x_test.go', 'Upper_test.go', 'vendors/x_test.go'):
            with self.subTest(path=path):
                self.fresh_repository(go_files_with_tests(path))
                self.assert_passes()

    def test_Go_가_줍는_테스트_파일이_없으면_틀림(self):
        """보조 파일뿐 · 다른 언어의 테스트 · 이웃 이름 · Go 가 건너뛰는 자리(`_` 로 시작하는 조각 · testdata)."""
        for test_paths in (('helper.go',), ('test_mathutil.py',), ('MathutilTest.go', 'mathutil_test.go.txt', 'X_TEST.GO'),
                           ('_x_test.go',), ('_skipped/x_test.go',), ('testdata/x_test.go',), ('sub/testdata/deep/x_test.go',)):
            with self.subTest(tests=test_paths):
                self.fresh_repository(go_files_with_tests(*test_paths))
                self.assert_rejected(f'{PRACTICE}/tests:', '없음', '_test.go')

    def test_vendor_아래의_테스트_파일은_세지_않는다(self):
        self.repository.add_practice(go_files_with_tests('vendor/x_test.go'))
        output = self.assert_rejected(f'{PRACTICE}/tests:', '없음', '_test.go')
        self.assert_error_line(output, f'{PRACTICE}/tests/vendor/x_test.go', '두지 않')

    def test_tests_에_go_mod_가_없으면_틀림(self):
        files = go_practice_files()
        del files['tests/go.mod']
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests/go.mod', '없음')

    def test_하위_폴더의_go_mod_는_틀림(self):
        files = go_practice_files()
        files['tests/sub/go.mod'] = GO_MODULE
        self.repository.add_practice(files)
        output = self.assert_rejected(f'{PRACTICE}/tests/sub/go.mod', '모듈')
        self.assert_no_error_line_for(output, f'{PRACTICE}/tests/go.mod')

    def test_하위_폴더에만_go_mod_가_있으면_루트의_것이_없다고도_말한다(self):
        files = go_practice_files()
        files['tests/sub/go.mod'] = files.pop('tests/go.mod')
        self.repository.add_practice(files)
        output = self.assert_rejected(f'{PRACTICE}/tests/go.mod', '없음')
        self.assert_error_line(output, f'{PRACTICE}/tests/sub/go.mod', '모듈')

    def test_tests_의_작업_공간과_vendor_는_틀림(self):
        for path in ('go.work', 'go.work.sum', 'sub/go.work', 'vendor/modules.txt', 'sub/vendor/m/x.go'):
            with self.subTest(path=path):
                files = go_practice_files()
                files[f'tests/{path}'] = 'x\n'
                self.fresh_repository(files)
                self.assert_rejected(f'{PRACTICE}/tests/{path}', '두지 않')

    def test_tests_의_이웃_이름은_통과한다(self):
        for path in ('go.sum', 'go.mod.txt', 'vendors/x.go', 'sub/vendor.go', 'testdata/input.txt', 'helper.go', 'vendor'):
            with self.subTest(path=path):
                files = go_practice_files()
                files[f'tests/{path}'] = 'x\n'
                self.fresh_repository(files)
                self.assert_passes()


# ---------------------------------------------------------------- 11. Go 의 starter · solution 의 경로

# 러너 internal/submission/go_rejection_test.go 의 표와 같은 경로 — tests/ 에는 루트의 go.mod 만 있다.
GO_REJECTED_PATHS = (
    'x_test.go',                        # 테스트 생성기가 줍는다
    'a/b/x_test.go',                    # 어느 깊이든
    'testdata/x_test.go',               # 폴더 이름과 상관없이
    'go.work',                          # 작업 공간
    'a/go.work.sum',                    # 어느 깊이든
    'vendor/m/x.go',                    # 폴더 조각 vendor
    'a/vendor/x.go',                    # 어느 깊이의 폴더 조각이든
    'vendor/modules.txt',               # Go 가 아닌 파일도
    'b/go.mod',                         # tests/ 에 같은 경로가 없는 go.mod
)
GO_NEIGHBOR_PATHS = (
    'helper.go',
    'testdata/x_test.txt',              # .go 가 아니다
    'x_test.go.txt',                    # _test.go 로 끝나지 않는다
    'X_TEST.GO',                        # 대소문자
    'vendors/x.go',                     # 폴더 조각이 vendor 가 아니다
    'a/vendor.go',
    'vendor',                           # vendor 라는 파일
    'go.sum',                           # 의존성이 없어 읽히지 않는다
    'go.mod.txt',
    'x.s', 'x.c', 'x.swig',
    '_helper.go',
    'conftest.py',                      # 다른 언어의 규칙은 Go 에 걸리지 않는다
    'package.json',
    'a.test.js',
    'META-INF/x',
    'ExtraTest.java',
)


class GoSubmissionPathTests(LanguageTestCase):
    """모범 답안 · 시작 코드가 러너에 거절되면 그 문제는 baseline 부터 깨진다(Node · JVM 과 같은 수준)."""

    def test_starter_와_solution_의_경로가_러너의_Go_거절_규칙에_걸리면_둘_다_틀림(self):
        for path in GO_REJECTED_PATHS:
            with self.subTest(path=path):
                files = go_practice_files()
                files[f'starter/{path}'] = 'x\n'
                files[f'solution/{path}'] = 'x\n'
                self.fresh_repository(files)
                output = self.assert_rejected(f'{PRACTICE}/starter/{path}', '러너')
                self.assert_error_line(output, f'{PRACTICE}/solution/{path}', '러너')

    def test_solution_에만_있는_경로도_러너의_Go_거절_규칙에_걸리면_틀림(self):
        files = go_practice_files()
        files['solution/extra_test.go'] = 'package mathutil\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/solution/extra_test.go', '러너')

    def test_테스트_파일과_같은_경로의_test_go_도_러너의_거절_줄이_난다(self):
        """거절이 덮어쓰기보다 먼저다 — 경로 겹침의 오류도 함께 난다."""
        files = go_practice_files()
        files['solution/mathutil_test.go'] = 'package mathutil\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/solution/mathutil_test.go', '러너')

    def test_tests_와_같은_경로의_go_mod_는_거절이_아니라_경로_겹침이다(self):
        files = go_practice_files()
        files['starter/go.mod'] = GO_MODULE
        files['solution/go.mod'] = GO_MODULE
        self.repository.add_practice(files)
        output = self.assert_rejected(f'{PRACTICE}/tests/go.mod', '겹', 'starter')
        self.assertFalse([line for line in self.error_lines(output) if '러너' in line],
                         f'tests/ 에 같은 경로가 있는 go.mod 를 러너의 거절로 말했다:\n{output}')

    def test_tests_에_go_mod_가_없으면_루트의_go_mod_도_거절이다(self):
        files = go_practice_files()
        files['starter/go.mod'] = files['solution/go.mod'] = files.pop('tests/go.mod')
        self.repository.add_practice(files)
        output = self.assert_rejected(f'{PRACTICE}/starter/go.mod', '러너')
        self.assert_error_line(output, f'{PRACTICE}/solution/go.mod', '러너')

    def test_러너가_거절하지_않는_이웃_이름은_통과한다(self):
        for path in GO_NEIGHBOR_PATHS:
            with self.subTest(path=path):
                files = go_practice_files()
                files[f'starter/{path}'] = 'x\n'
                files[f'solution/{path}'] = 'x\n'
                self.fresh_repository(files)
                self.assert_passes()

    def test_다른_언어의_문제에는_Go_의_규칙이_걸리지_않는다(self):
        # `*_test.go` 는 Node 의 거절 무늬(`*_test.*`)와 겹쳐 python · java 에서만 본다
        go_looking = ('go.work', 'a/go.work.sum', 'vendor/m/x.go', 'a/go.mod', 'go.mod')
        cases = {'python': code_practice_files('python'), 'java': jvm_practice_files('java')}
        for files in cases.values():
            files['starter/x_test.go'] = files['solution/x_test.go'] = 'x\n'
        cases.update({language: node_practice_files(language) for language in NODE_LANGUAGES})
        for language, files in cases.items():
            with self.subTest(language=language):
                for path in go_looking:
                    files[f'starter/{path}'] = 'x\n'
                    files[f'solution/{path}'] = 'x\n'
                files['tests/sub/go.work'] = 'x\n'
                self.fresh_repository(files)
                self.assert_passes()


# ---------------------------------------------------------------- 12. Rust 의 tests 아래

RUST_MANIFEST = '[package]\nname = "mathutil"\nversion = "0.0.0"\nedition = "2024"\nbuild = false\n'
RUST_LOCK = 'version = 4\n\n[[package]]\nname = "mathutil"\nversion = "0.0.0"\n'


def rust_practice_files():
    """꼴이 맞는 rust code 실습 폴더 — 빌드 설정 둘은 tests/ 의 루트에, 테스트 파일은 cargo 가 줍는 tests/tests/ 에."""
    return {
        'problem.md': '# 수 다루기\n\nclamp 를 만든다.\n',
        'practice.json': json.dumps({'language': 'rust', 'kind': 'code', 'title': '수 다루기',
                                     'time_limit_seconds': 30}, ensure_ascii=False),
        'starter/src/lib.rs': 'pub fn clamp(value: i32, low: i32, high: i32) -> i32 { todo!() }\n',
        'solution/src/lib.rs': 'pub fn clamp(value: i32, low: i32, high: i32) -> i32 { value.max(low).min(high) }\n',
        'tests/Cargo.toml': RUST_MANIFEST,
        'tests/Cargo.lock': RUST_LOCK,
        'tests/tests/mathutil.rs': 'use mathutil::clamp;\n\n#[test]\nfn inside() { assert_eq!(clamp(5, 0, 10), 5); }\n',
    }


class RustTestFolderTests(LanguageTestCase):

    def test_꼴이_맞는_rust_문제는_통과한다(self):
        self.repository.add_practice(rust_practice_files())
        self.assert_passes()

    def test_cargo_가_줍는_두_자리의_테스트_파일을_받는다(self):
        for path in ('tests/x.rs', 'tests/_x.rs', 'tests/x/main.rs'):
            with self.subTest(path=path):
                files = rust_practice_files()
                files[f'tests/{path}'] = files.pop('tests/tests/mathutil.rs')
                self.fresh_repository(files)
                self.assert_passes()

    def test_cargo_가_줍는_테스트_파일이_없으면_틀림(self):
        """실행 폴더의 루트 · 더 깊은 자리 · 도우미 폴더 · 점으로 시작하는 이름 · 대문자 확장자."""
        for path in ('mathutil.rs', 'src/mathutil.rs', 'tests/a/b/main.rs', 'tests/common/mod.rs', 'tests/a/x.rs',
                     'tests/.x.rs', 'tests/.a/main.rs', 'tests/x.RS', 'tests/x.rs.txt', 'Tests/x.rs'):
            with self.subTest(path=path):
                files = rust_practice_files()
                files[f'tests/{path}'] = files.pop('tests/tests/mathutil.rs')
                self.fresh_repository(files)
                self.assert_rejected(f'{PRACTICE}/tests:', '없음', 'tests/tests/')

    def test_tests_에_빌드_설정_둘이_없으면_틀림(self):
        for name in ('Cargo.toml', 'Cargo.lock'):
            with self.subTest(name=name):
                files = rust_practice_files()
                del files[f'tests/{name}']
                self.fresh_repository(files)
                self.assert_rejected(f'{PRACTICE}/tests/{name}', '없음')

    def test_하위_폴더의_Cargo_toml_은_틀림(self):
        files = rust_practice_files()
        files['tests/sub/Cargo.toml'] = RUST_MANIFEST
        self.repository.add_practice(files)
        output = self.assert_rejected(f'{PRACTICE}/tests/sub/Cargo.toml', '패키지')
        self.assert_no_error_line_for(output, f'{PRACTICE}/tests/Cargo.toml')

    def test_tests_의_빌드_스크립트와_도구의_판은_틀림(self):
        for path in ('build.rs', 'rust-toolchain', 'rust-toolchain.toml', 'sub/rust-toolchain.toml'):
            with self.subTest(path=path):
                files = rust_practice_files()
                files[f'tests/{path}'] = 'x\n'
                self.fresh_repository(files)
                self.assert_rejected(f'{PRACTICE}/tests/{path}', '두지 않')

    def test_tests_의_이웃_이름은_통과한다(self):
        for path in ('tests/build.rs', 'tests/common/mod.rs', 'Cargo.toml.txt', 'rust-toolchain.md', 'tests/data/table.txt'):
            with self.subTest(path=path):
                files = rust_practice_files()
                files[f'tests/{path}'] = 'x\n'
                self.fresh_repository(files)
                self.assert_passes()

    def test_Cargo_toml_에_build_false_가_없으면_틀림(self):
        without = RUST_MANIFEST.replace('build = false\n', '')
        for manifest in (without, without + 'build = true\n', without + 'build = "build.rs"\n', without + 'build = "false"\n',
                         without + '# build = false\n', without + '\n[lib]\nbuild = false\n', 'build = false\n', 'package = 1\n', ''):
            with self.subTest(manifest=manifest):
                files = rust_practice_files()
                files['tests/Cargo.toml'] = manifest
                self.fresh_repository(files)
                self.assert_rejected(f'{PRACTICE}/tests/Cargo.toml', 'build = false')

    def test_Cargo_toml_에_의존성이_있으면_틀림(self):
        for table in ('dependencies', 'dev-dependencies', 'build-dependencies', 'dependencies.serde', "target.'cfg(unix)'.dependencies"):
            with self.subTest(table=table):
                files = rust_practice_files()
                files['tests/Cargo.toml'] = RUST_MANIFEST + f'\n[{table}]\nversion = "1"\n'
                self.fresh_repository(files)
                output = self.assert_rejected(f'{PRACTICE}/tests/Cargo.toml', '의존성')
                self.assertNotIn('가 없음 — 빌드 단계', output)

    def test_빈_의존성의_표도_틀림이고_빌드_실패라고_말하지_않는다(self):
        files = rust_practice_files()
        files['tests/Cargo.toml'] = RUST_MANIFEST + '\n[dependencies]\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests/Cargo.toml', '의존성', '빈 표는 빌드되지만')

    def test_Cargo_toml_이_줍는_테스트를_바꾸면_틀림(self):
        for addition in ('autotests = false\n', 'autotests = true\n', '\n[[test]]\nname = "x"\npath = "tests/mathutil.rs"\n'):
            with self.subTest(addition=addition):
                files = rust_practice_files()
                files['tests/Cargo.toml'] = RUST_MANIFEST + addition
                self.fresh_repository(files)
                self.assert_rejected(f'{PRACTICE}/tests/Cargo.toml', 'autotests')

    def test_Cargo_lock_의_패키지가_Cargo_toml_과_다르면_틀림(self):
        for lock in (RUST_LOCK.replace('mathutil', 'other'), RUST_LOCK.replace('0.0.0', '0.1.0'), 'version = 4\n', '',
                     'package = 1\n', '[package]\nname = "mathutil"\nversion = "0.0.0"\n'):
            with self.subTest(lock=lock):
                files = rust_practice_files()
                files['tests/Cargo.lock'] = lock
                self.fresh_repository(files)
                self.assert_rejected(f'{PRACTICE}/tests/Cargo.lock', '--locked')

    def test_Cargo_lock_이_TOML_이_아니면_틀림(self):
        files = rust_practice_files()
        files['tests/Cargo.lock'] = '[[package\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests/Cargo.lock', 'TOML')

    def test_version_을_적지_않은_Cargo_toml_은_0_0_0_으로_본다(self):
        files = rust_practice_files()
        files['tests/Cargo.toml'] = RUST_MANIFEST.replace('version = "0.0.0"\n', '')
        self.repository.add_practice(files)
        self.assert_passes()

    def test_cargo_가_줍지_않는_자리에_시험이_있으면_틀림(self):
        test = '#[test]\nfn lost() {}\n'
        for path, source in (('tests/more/extra.rs', test), ('extra.rs', test), ('tests/common/mod.rs', test), ('src/extra.rs', test),
                             ('tests/.x.rs', test), ('tests/more/extra.rs', '#[ignore] #[ test ] fn lost() {}\n'),
                             ('tests/more/extra.rs', '// 설명\n/* 묶음 */ mod inner { #[test] fn lost() {} }\n')):
            with self.subTest(path=path, source=source):
                files = rust_practice_files()
                files[f'tests/{path}'] = source
                self.fresh_repository(files)
                self.assert_rejected(f'{PRACTICE}/tests/{path}', '직접 줍지 않는 자리')

    def test_모듈로_부르는_자리의_시험도_틀림이고_까닭을_사실대로_말한다(self):
        """`mod` 로 부르면 실제로는 돈다 — 부르는 줄을 빠뜨리면 조용히 빠지므로 막는다."""
        cases = (({'tests/order/main.rs': 'mod extra;\n', 'tests/order/extra.rs': '#[test]\nfn deep() {}\n'}, 'tests/order/extra.rs'),
                 ({'tests/order.rs': 'mod parts;\n', 'tests/parts/mod.rs': '#[test]\nfn deep() {}\n'}, 'tests/parts/mod.rs'))
        for added, path in cases:
            with self.subTest(path=path):
                files = rust_practice_files()
                files.update({f'tests/{name}': source for name, source in added.items()})
                self.fresh_repository(files)
                self.assert_rejected(f'{PRACTICE}/tests/{path}', '모듈로 부르면 돌지만', '직접 줍는 자리')

    def test_시험이_없는_도우미와_주석_속의_test_는_통과한다(self):
        for path, source in (('tests/common/mod.rs', 'pub fn helper() {}\n'),
                             ('tests/common/mod.rs', '//! `#[test]` 는 여기에 두지 않는다\n/* #[test]\nfn old() {} */\n#[cfg(test)]\nfn helper() {}\n'),
                             ('tests/more/main.rs', '#[test]\nfn found() {}\n'), ('tests/data/note.txt', '#[test]\n')):
            with self.subTest(path=path, source=source):
                files = rust_practice_files()
                files[f'tests/{path}'] = source
                self.fresh_repository(files)
                self.assert_passes()

    def test_테스트_파일의_이름은_crate_이름이_되는_것만(self):
        for path in ('tests/list.v2.rs', 'tests/a b.rs', 'tests/a+b.rs', 'tests/list.v2/main.rs'):
            with self.subTest(path=path):
                files = rust_practice_files()
                files[f'tests/{path}'] = 'x\n'
                self.fresh_repository(files)
                self.assert_rejected(f'{PRACTICE}/tests/{path}', 'crate 이름')
        for path in ('tests/list-v2.rs', 'tests/1list.rs', 'tests/main.rs', 'tests/list_v2/main.rs'):
            with self.subTest(path=path):
                files = rust_practice_files()
                files[f'tests/{path}'] = 'x\n'
                self.fresh_repository(files)
                self.assert_passes()

    def test_Cargo_toml_이_TOML_이_아니면_틀림(self):
        files = rust_practice_files()
        files['tests/Cargo.toml'] = '[package\nbuild = false\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/tests/Cargo.toml', 'TOML')

    def test_Cargo_toml_의_다른_칸은_보지_않는다(self):
        files = rust_practice_files()
        files['tests/Cargo.toml'] = RUST_MANIFEST + 'publish = false\n\n[lib]\ndoctest = false\n\n[lints.rust]\nunsafe_code = "forbid"\n'
        self.repository.add_practice(files)
        self.assert_passes()


# ---------------------------------------------------------------- 13. Rust 의 starter · solution 의 경로

# 러너 internal/submission/rust_rejection_test.go · rust_boundary_test.go 의 표와 같은 경로 — tests/ 에는 Cargo.toml · Cargo.lock 이 루트에만 있다.
RUST_REJECTED_PATHS = (
    'tests/cache.rs',                   # cargo 가 줍는다
    'tests/extra.rs',
    'tests/common/mod.rs',              # 첫 조각이 tests 면 어느 깊이든
    'tests/data/table.txt',             # Rust 가 아닌 파일도
    'tests/Cargo.toml',
    'build.rs',                         # 루트의 빌드 스크립트
    'inner/Cargo.toml',                 # tests/ 에 같은 경로가 없는 설정
    'inner/Cargo.lock',
    'src/Cargo.toml',
    'a/b/Cargo.lock',
    'rust-toolchain.toml',              # 도구의 판
    'src/rust-toolchain',               # 어느 깊이든
    'a/b/rust-toolchain',
    'a/b/rust-toolchain.toml',
)
RUST_NEIGHBOR_PATHS = (
    'src/build.rs',                     # 평범한 모듈
    'inner/build.rs', 'src/bin/build.rs', 'prebuild.rs', 'build.rs.txt',
    'src/tests/helper.rs',              # 첫 조각이 tests 가 아니다
    'src/tests/mod.rs', 'src/tests.rs', 'test/extra.rs', 'tests_support/extra.rs',
    'src/Cargo.toml.txt', 'Cargo.toml.orig', 'MyCargo.toml', 'inner/cargo.toml', 'cargo/config.toml',
    'src/rust-toolchain.rs', 'rust-toolchain.toml.txt', 'rust-toolchain/note.rs',
    'Rust-toolchain',                   # 대소문자
    'src/main.rs', 'src/bin/tool.rs', 'examples/show.rs', 'benches/speed.rs',   # 받는다 — 테스트 단계에서 실행되지 않는다
    'go.work', 'x_test.go', 'conftest.py', 'a.test.js',                         # 다른 언어의 규칙은 Rust 에 걸리지 않는다
    'package.json', 'META-INF/x', 'ExtraTest.java',
)


class RustSubmissionPathTests(LanguageTestCase):
    """모범 답안 · 시작 코드가 러너에 거절되면 그 문제는 baseline 부터 깨진다(다른 언어와 같은 수준)."""

    def test_starter_와_solution_의_경로가_러너의_Rust_거절_규칙에_걸리면_둘_다_틀림(self):
        for path in RUST_REJECTED_PATHS:
            with self.subTest(path=path):
                files = rust_practice_files()
                files[f'starter/{path}'] = 'x\n'
                files[f'solution/{path}'] = 'x\n'
                self.fresh_repository(files)
                output = self.assert_rejected(f'{PRACTICE}/starter/{path}', '러너')
                self.assert_error_line(output, f'{PRACTICE}/solution/{path}', '러너')

    def test_solution_에만_있는_경로도_러너의_Rust_거절_규칙에_걸리면_틀림(self):
        files = rust_practice_files()
        files['solution/build.rs'] = 'fn main() {}\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/solution/build.rs', '러너')

    def test_테스트_파일과_같은_경로도_러너의_거절_줄이_난다(self):
        """거절이 덮어쓰기보다 먼저다 — 경로 겹침의 오류도 함께 난다."""
        files = rust_practice_files()
        files['solution/tests/mathutil.rs'] = 'x\n'
        self.repository.add_practice(files)
        self.assert_rejected(f'{PRACTICE}/solution/tests/mathutil.rs', '러너')

    def test_tests_와_같은_경로의_Cargo_toml_은_거절이_아니라_경로_겹침이다(self):
        for name in ('Cargo.toml', 'Cargo.lock'):
            with self.subTest(name=name):
                files = rust_practice_files()
                files[f'starter/{name}'] = files[f'solution/{name}'] = files[f'tests/{name}']
                self.fresh_repository(files)
                output = self.assert_rejected(f'{PRACTICE}/tests/{name}', '겹', 'starter')
                self.assertFalse([line for line in self.error_lines(output) if '러너' in line],
                                 f'tests/ 에 같은 경로가 있는 {name} 을 러너의 거절로 말했다:\n{output}')

    def test_tests_에_빌드_설정이_없으면_루트의_것도_거절이다(self):
        for name in ('Cargo.toml', 'Cargo.lock'):
            with self.subTest(name=name):
                files = rust_practice_files()
                files[f'starter/{name}'] = files[f'solution/{name}'] = files.pop(f'tests/{name}')
                self.fresh_repository(files)
                output = self.assert_rejected(f'{PRACTICE}/starter/{name}', '러너')
                self.assert_error_line(output, f'{PRACTICE}/solution/{name}', '러너')

    def test_starter_와_solution_에_src_lib_rs_가_없으면_틀림(self):
        files = rust_practice_files()
        for top in ('starter', 'solution'):
            files[f'{top}/src/main.rs'] = files.pop(f'{top}/src/lib.rs')
        self.repository.add_practice(files)
        output = self.assert_rejected(f'{PRACTICE}/starter/src/lib.rs', '없음')
        self.assert_error_line(output, f'{PRACTICE}/solution/src/lib.rs', '없음')

    def test_러너가_거절하지_않는_이웃_이름은_통과한다(self):
        for path in RUST_NEIGHBOR_PATHS:
            with self.subTest(path=path):
                files = rust_practice_files()
                files[f'starter/{path}'] = 'x\n'
                files[f'solution/{path}'] = 'x\n'
                self.fresh_repository(files)
                self.assert_passes()

    def test_다른_언어의_문제에는_Rust_의_규칙이_걸리지_않는다(self):
        cases = {'python': code_practice_files('python'), 'java': jvm_practice_files('java'), 'go': go_practice_files()}
        cases.update({language: node_practice_files(language) for language in NODE_LANGUAGES})
        for language, files in cases.items():
            with self.subTest(language=language):
                for path in ('tests/extra.rs', 'build.rs', 'Cargo.toml', 'a/Cargo.lock', 'rust-toolchain'):
                    files[f'starter/{path}'] = 'x\n'
                    files[f'solution/{path}'] = 'x\n'
                files['tests/sub/Cargo.toml'] = '[dependencies\n'
                files['tests/sub/rust-toolchain'] = 'x\n'
                self.fresh_repository(files)
                self.assert_passes()


if __name__ == '__main__':
    unittest.main()
