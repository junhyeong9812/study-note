# config-formats/05 — 정규식의 방언 — PCRE · RE2 · POSIX — 정리 (힌트)

## 이 갈래가 쓰는 세 층

이 갈래는 설정 파일에 쓰는 글 형식의 **문법과 함정**을 다룬다. 05번인 이 주제는 설정 파일의 값으로 적는 **정규식**(regular expression — 글의 꼴을 기호로 적은 패턴)이다.
앞의 [`01`](../01-json-grammar-numbers-and-duplicates/2-summary.md) ~ [`04`](../04-toml-tables-and-datetimes/2-summary.md) 는 같은 글자를 파서마다 다르게 읽는 자리를 보였다. 정규식은 그 자리가 더 넓다 — 문법이 하나가 아니라 **방언**(dialect) 여럿이고, 어느 방언인지는 패턴에 적혀 있지 않다.
물음은 셋이다 — **이 패턴은 누가 읽는가. 같은 글자가 방언마다 어떤 뜻이 되는가. 패턴이 정규식 엔진에 닿기 전에 설정 파일의 따옴표가 무엇을 바꾸는가.** 뒤로는 같은 갈래의 06번(`.env` 파일과 치환)으로 넘어간다.

엔진이 패턴을 **어떻게 돌리는가**(되돌아가기와 상태 집합 · 끝나지 않는 패턴의 까닭)는 [`cs/language/02`](../../../cs/language/02-lexing-and-regular-languages/2-summary.md) 가 다뤘다. 여기는 **같은 글자의 뜻이 갈리는 자리**만 본다.

| 층 | 뜻 | 근거로 쓰는 것 |
|---|---|---|
| **표준 보장** | POSIX.1-2024 의 정규식 장(XBD 9장)이 정한 것 — 기본 정규식(BRE)과 확장 정규식(ERE). PCRE2 · RE2 · 파이썬 `re` 에는 표준이 없다 | 표준 원문 인용 |
| **구현(엔진)** | PCRE2 · RE2(Go `regexp`) · 파이썬 `re` · GNU grep 이 그렇게 하는 것. 엔진을 부르는 프로그램이 고른 옵션도 여기다 | 그 구현의 문서와 소스 + 실행 출력 |
| **이 PC의 관찰** | 이 판에서 이번에 본 것. 문서에서 근거를 찾지 못한 동작 | 실행 출력 |

## 이 판

```text
===== 명령: bash versions.sh =====
grep (GNU grep) 3.11
/usr/bin/sed (GNU sed) 4.9
libpcre2-8 10.42 2022-12-11
Python 3.12.3 (re, json, tomllib) / PyYAML 6.0.1
go version go1.27.1 linux/amd64
Ubuntu 24.04.5 LTS / LC_ALL=C.UTF-8
```

`grep -P` 는 GNU grep 이 PCRE2 를 자기 옵션으로 부른 것이고, `pcre2` 는 같은 라이브러리(`libpcre2-8`)를 `PCRE2_UTF` 옵션 하나만 주고 직접 부른 것이다(`rx.py`). RE2 는 그 문법을 따르는 Go 의 `regexp` 로 돌렸다.

## 실행마다 달라지는 항목 / 달라지지 않는 항목

| 칸 | 달라지나 | 까닭 |
|---|---|---|
| 같은 엔진 · 같은 옵션에서 패턴이 찾는 글자 | 달라지지 않음 | 같은 판이면 같다 |
| POSIX 의 글자 묶음(`[[:alpha:]]`)과 GNU grep 의 `\w` 가 받는 글자 | **로캘에 따라 다르다** | (3)절 — 이 글은 `C.UTF-8` |
| `\d` · `\w` · `\b` 가 ASCII 만 보는가 | **엔진과, 엔진을 부른 프로그램의 옵션에 따라 다르다** | (3)절 |
| 되돌아가는 엔진이 끝나지 않는 패턴을 끝내는 데 걸리는 시간 | 달라진다 | 시간은 찍지 않고 「5초 안에 끝났나」만 적었다((7)절) |

출력의 줄은 같은 패턴과 같은 대상 글(`subject`)을 여러 독자에게 주고, 저마다 **찾은 글자**를 찍은 것이다. 모든 독자는 "어디든 맞는 곳을 찾기"로 돌렸다(전체가 맞아야 하는 것이 아니다). 못 찾으면 `no match`, 패턴을 거절하면 `ERR` 와 오류의 첫 줄, 경고가 나오면 괄호 안에 적었다. 대상 글의 `\n` 은 줄바꿈이다.

## 한눈에 — 쉽게 말하면

**정규식은 한 언어가 아니라 여러 방언이다. 같은 글자를 어느 방언으로 읽는가는 패턴이 아니라 그 패턴을 읽는 프로그램이 정한다. 방언이 다르면 셋 가운데 하나가 일어난다 — 거절되거나, 다른 글자를 찾거나, 같은 글에서 다른 길이를 찾는다. 오류가 나는 첫째가 가장 낫다. 그리고 설정 파일에서는 정규식 엔진보다 먼저 그 파일의 따옴표 규칙이 백슬래시를 읽는다.**

| 비유 | 실체 |
|---|---|
| 같은 낱말이 지방마다 다른 뜻인 사투리. 쪽지에는 어느 지방 말인지 적혀 있지 않다 | 정규식의 방언 — 읽는 프로그램이 정한다 |
| "먼저 손 든 사람을 뽑는다"와 "가장 키 큰 사람을 뽑는다" | 교대 `a\|b` 에서 먼저 적힌 쪽을 고르는 방언과 가장 긴 쪽을 고르는 방언 |
| 편지를 받는 사람보다 먼저 뜯어 보는 검열관 | 설정 파일의 따옴표 규칙 — 정규식 엔진보다 먼저 백슬래시를 읽는다 |

> **PCRE** — Perl 의 정규식을 따라 만든 C 라이브러리(Perl Compatible Regular Expressions). 지금 판은 PCRE2 다.\
> 예: nginx 와 `grep -P` 가 이 라이브러리로 패턴을 읽는다.

> **RE2** — 입력 길이에 비례하는 시간 안에 끝나도록 만든 정규식 라이브러리. 그 대가로 몇 가지 꼴을 받지 않는다.\
> 예: Go 의 `regexp` 와 Prometheus 가 이 문법을 쓴다.

## 이 주제가 답하려는 질문

1. 어떤 패턴을 어느 방언으로 읽는가는 무엇이 정하고, 방언이 다를 때 일어나는 일 셋(거절 · 다른 글자 · 다른 길이)은 각각 어떤 꼴에서 나오는가.
2. `\d` · `\w` · `\b` · `|` · `$` 는 방언마다 무엇이 다른가 — 없는가, 폭이 다른가, 고르는 규칙이 다른가.
3. 패턴이 엔진에 닿기 전에 YAML · JSON · TOML 의 따옴표는 백슬래시를 어떻게 바꾸는가.

## 동작 방식

### (1) 방언은 패턴에 적혀 있지 않다 — 읽는 프로그램이 정한다

```text
===== 명령: python3 e1-readers.py =====
pattern: ab+   subject: 'abbb ab+'
  grep -G (BRE)   : 'ab+'
  grep -E (ERE)   : 'abbb'
  pcre2           : 'abbb'
  python re       : 'abbb'
  go regexp       : 'abbb'
pattern: (a|b)c   subject: 'bc (a|b)c'
  grep -G (BRE)   : '(a|b)c'
  grep -E (ERE)   : 'bc'
  pcre2           : 'bc'
  python re       : 'bc'
  go regexp       : 'bc'
pattern: \(a\|b\)c   subject: 'bc (a|b)c'
  grep -G (BRE)   : 'bc'
  grep -E (ERE)   : '(a|b)c'
  pcre2           : '(a|b)c'
  python re       : '(a|b)c'
  go regexp       : '(a|b)c'
(exit 0)
```

- 같은 글자 `ab+` 를 옵션 없는 `grep` 은 "`a`, `b`, 글자 `+`"로, 나머지 넷은 "`a` 다음에 `b` 하나 이상"으로 읽었다. 괄호와 `|` 는 거꾸로다 — GNU grep 의 BRE 에서는 백슬래시를 붙여야 기호이고(`\|` 는 표준이 구현에 맡긴 꼴이다), 나머지에서는 백슬래시를 붙이면 보통 글자다. BRE 와 ERE 의 차이는 [`shell/09`](../../shell/syntax/09-text-tools-grep-sed-awk-xargs/2-summary.md) (2)절이 다뤘다.
- ★ **어느 방언인지는 패턴 어디에도 적혀 있지 않다.** 읽는 프로그램의 문서가 정한다.

| 읽는 프로그램 | 방언 | 근거 |
|---|---|---|
| `grep` · `sed`(옵션 없이) / `-E` | POSIX BRE / ERE | GNU grep 설명서 `-G`: "This is the default." |
| `grep -P` · nginx | PCRE | nginx 문서: "The regular expressions used by nginx are compatible with those used by the Perl programming language (PCRE)." |
| Go 의 `regexp` · Prometheus | RE2 | Go: "it is the syntax accepted by RE2 … except for \C" · Prometheus: "All regular expressions in Prometheus use RE2 syntax." |
| 파이썬의 `re` | 파이썬 `re` | 문서: "similar to those found in Perl" — 비슷할 뿐 PCRE 가 아니다 |

- PCRE2 · RE2 · 파이썬 `re` 는 모두 Perl 의 문법에서 나왔지만 **서로 같지 않다.** PCRE2 의 문서도 "PCRE2 tries to match Perl syntax and semantics as closely as it can"까지만 말한다. 아래 절들은 이 셋과 POSIX 가 갈리는 자리다.

### (2) ★ 백슬래시 뒤의 글자 — 없는 방언에서는 거절이 아니라 다른 뜻이 된다

```text
===== 명령: python3 e2-backslash.py =====
pattern: \d+   subject: 'id 42'
  grep -G (BRE)   : no match
  grep -E (ERE)   : 'd'
  pcre2           : '42'
  python re       : '42'
  go regexp       : '42'
pattern: [[:digit:]]+   subject: 'id 42'
  grep -G (BRE)   : no match
  grep -E (ERE)   : '42'
  pcre2           : '42'
  python re       : no match   (FutureWarning: Possible nested set at position 1)
  go regexp       : '42'
pattern: \<cat\>   subject: 'concat cat <cat>'
  grep -G (BRE)   : 'cat'
  grep -E (ERE)   : 'cat'
  pcre2           : '<cat>'
  python re       : '<cat>'
  go regexp       : '<cat>'
--- the same ERE, the package's switch for the upstream warning turned on ---
stdout: d | stderr: grep: warning: stray \ before d
(exit 0)
```

- ★ **`\d` 는 POSIX 에 없다.** 표준은 ERE 에서 보통 글자 앞의 백슬래시를 "undefined"라 적는다(XBD 9.4.2). GNU `grep -E` 는 거절하지 않고 `\d` 를 **글자 `d`** 로 읽어 `id` 의 `d` 를 찾았다. 오류가 없다. 옵션 없는 `grep` 은 `d+` 라는 글자를 찾다가 못 찾았다.
- 그런 패턴에 경고를 내는 것이 GNU grep 3.8 부터의 동작인데(NEWS: "Regular expressions with stray backslashes now cause warnings"), **이 PC 의 패키지는 그 경고를 꺼 두었다.** 데비안 패키지의 안내문이 그렇게 적고 켜는 환경 변수를 알려 준다("this Debian grep release temporarily disables the stray backlash warning"). 켜면 `warning: stray \ before d` 가 나온다. 같은 판의 같은 프로그램도 배포판에 따라 말이 다르다.
- **POSIX 의 글자 묶음 `[[:digit:]]` 은 파이썬 `re` 에 없다.** 파이썬은 이것을 "`[`, `:`, `d`, `i`, `g`, `t` 가운데 한 글자" 다음에 글자 `]` 로 읽는다. `42` 를 찾지 못했고 `FutureWarning` 만 냈다(문서: 글자 `[` 로 시작하는 묶음은 "will be raised in ambiguous cases"에 든다). PCRE2 와 RE2 는 이 꼴을 받는다.
- ★ **`\<` 와 `\>`(낱말의 처음 · 끝)는 GNU 의 확장이다.** GNU grep 은 낱말 `cat` 을 찾았고, 나머지 셋은 `\<` 를 **글자 `<`** 로 읽어 `<cat>` 을 찾았다. 낱말 경계 `\b` 는 다섯이 모두 같은 `cat` 을 찾았다(`v-more.py`) — 다만 그 폭이 다르다((3)절).
- 백슬래시 뒤에 그 방언이 모르는 영문자가 올 때 다루는 법이 갈린다. 파이썬 `re` · Go · PCRE2 는 **거절한다**(`\y` 에 `bad escape` · `invalid escape sequence` · `unrecognized character follows \`). GNU grep 은 그 글자로 읽어 `y` 를 찾았다. 거절하는 쪽이 옮겨 적은 패턴의 잘못을 빨리 드러낸다.

### (3) ★ 글자 묶음의 폭 — ASCII 인가 유니코드인가

```text
===== 명령: python3 e3-width.py =====
pattern: \w+   subject: 'café_1'
  grep -E (ERE)   : 'café_1'
  grep -P         : 'caf'
  pcre2           : 'caf'
  python re       : 'café_1'
  go regexp       : 'caf'
pattern: \d+   subject: '٤٢ 42'
  grep -P         : '42'
  pcre2           : '42'
  python re       : '٤٢'
  go regexp       : '42'
pattern: \bcafé\b   subject: 'cafés'
  grep -P         : 'café'
  pcre2           : 'café'
  python re       : no match
  go regexp       : 'café'
--- options chosen by the caller ---
  pcre2 + PCRE2_UCP  \w+  : 'café_1'
  pcre2 + PCRE2_UCP  \d+  : '٤٢'
  python re.ASCII    \w+  : 'caf'
  python re.ASCII    \d+  : '42'
(exit 0)
```

- ★ **`\w` · `\d` 가 받는 글자의 폭이 방언마다 다르다.** 파이썬 `re` 는 `str` 패턴에서 유니코드다(`\d`: "Matches any Unicode decimal digit"). `café_1` 을 통째로, 아랍 숫자 `٤٢` 를 숫자로 받았다. RE2 는 ASCII 다(Go 문서: "Perl character classes (all ASCII-only)" — `\d` 는 `[0-9]`). PCRE2 는 옵션에 달렸다 — 기본은 "characters whose code points are greater than 127 never match \d, \s, or \w" 이고 `PCRE2_UCP` 를 주면 유니코드 속성으로 본다.
- 그래서 같은 검사 `\d+` 가 파이썬에서는 `٤٢` 를 통과시키고 Go 에서는 막는다. 파이썬의 `int('٤٢')` 는 42 다(`v-more.py`) — 통과한 값이 숫자로도 바뀐다. 파이썬 쪽의 세부는 [`python/46`](../../python/syntax/46-re/2-summary.md) (8)절이 다뤘다.
- ★ **폭은 낱말 경계 `\b` 에도 미친다.** `\b` 는 `\w` 와 `\W` 의 사이다. RE2 와 옵션 없는 PCRE2 에서 `é` 는 `\W` 라서 `cafés` 의 `é` 와 `s` 사이가 경계가 되고 `\bcafé\b` 가 `café` 를 찾았다. 파이썬에서는 `é` 도 `s` 도 낱말 글자라 경계가 없다.
- ★ **PCRE 를 쓰는 프로그램이 옵션을 고른다.** 같은 라이브러리에 `PCRE2_UCP` 를 주니 위의 두 글에서 결과가 파이썬과 같아졌다. `grep -P` 가 어떤 옵션을 주는가는 grep 의 소스가 정한다 — 이 판(PCRE2 10.42 와 묶인 3.11)에서는 `\w` 가 ASCII 였고, 소스의 주석은 더 새 PCRE2 에서는 `PCRE2_UCP` 를 켜되 `\d` 만 ASCII 로 묶는다고 적는다(`pcresearch.c`). "PCRE 다"만으로는 폭을 알 수 없다.
- GNU `grep -E` 의 `\w` 는 `[_[:alnum:]]` 과 같고(설명서) `[[:alpha:]]` · `[[:alnum:]]` 같은 POSIX 의 글자 묶음은 로캘을 따른다. `[[:digit:]]` 는 다르다 — 표준은 어느 로캘에서나 `0` ~ `9` 만 넣는다(XBD 7.3.1 "In all locales, only"). `C.UTF-8` 에서 `café_1` 을 통째로 찾았다. RE2 의 `[[:alpha:]]` 는 "ASCII character class" 라 `caf` 까지였다(`v-more.py`).

### (4) ★ 교대 `|` — 먼저 적힌 쪽인가, 가장 긴 쪽인가

```text
===== 명령: python3 e4-alternation.py =====
pattern: http|https   subject: 'https://a.example'
  grep -E (ERE)   : 'https'
  pcre2           : 'http'
  python re       : 'http'
  go regexp       : 'http'
  go CompilePOSIX : 'https'
pattern: [0-9]+|[0-9]+\.[0-9]+   subject: 'v3.14'
  grep -E (ERE)   : '3.14'
  pcre2           : '3'
  python re       : '3'
  go regexp       : '3'
  go CompilePOSIX : '3.14'
pattern: ^(http|https)$   subject: 'https'
  grep -E (ERE)   : 'https'
  pcre2           : 'https'
  python re       : 'https'
  go regexp       : 'https'
  go CompilePOSIX : 'https'
--- which group took which characters ---
pattern: (a|ab)(c|bcd)(d*)   subject: 'abcd'
  sed -E (ERE)    : groups [a] [bcd] []
  pcre2           : 'abcd'  groups [a] [bcd] []
  python re       : 'abcd'  groups [a] [bcd] []
  go regexp       : 'abcd'  groups [a] [bcd] []
  go CompilePOSIX : 'abcd'  groups [a] [bcd] []
(exit 0)
```

- ★ **POSIX 는 가장 왼쪽에서 시작하는 것 가운데 가장 긴 것을 고른다.** 표준: "If the pattern permits a variable number of matching characters and thus there is more than one such sequence starting at that point, the longest such sequence is matched." `http|https` 는 `https` 를 찾는다.
- ★ **Perl 계열은 먼저 적힌 쪽이 맞으면 거기서 멈춘다.** PCRE2: "The matching process tries each alternative in turn, from left to right, and the first one that succeeds is used." 파이썬: "once *A* matches, *B* will not be tested further, even if it would produce a longer overall match." RE2 도 같다(`x|y` — "prefer x"). 셋이 `http` 와 `3` 에서 멈췄다.
- 이 차이는 **찾은 글자를 꺼내 쓸 때** 드러난다. 로그에서 숫자를 뽑는 패턴 `[0-9]+|[0-9]+\.[0-9]+` 가 `grep -E` 로는 `3.14` 를, 파이썬 · Go 로는 `3` 을 준다. 오류가 없다.
- **양쪽에 닻을 달면 가려진다**(`^(http|https)$` 는 다섯이 같았다). 뒤의 `$` 가 맞지 않으면 Perl 계열도 다음 쪽을 해 본다. "맞는가"만 묻는 검사에서 안 보이던 차이가 꺼내 쓰는 자리에서 나온다.
- **방언을 가리지 않게 적는 법**: 긴 쪽을 먼저 적거나(`https|http`) 겹치는 머리를 묶는다(`https?`). 둘 다 다섯 독자가 `https` 를 찾았다(`v-more.py`).
- Go 는 고를 수 있다. `regexp.CompilePOSIX` 는 문법을 ERE 로 좁히고 가장 긴 것을 고른다("changes the match semantics to leftmost-longest"). RE2 에도 같은 옵션이 있다(`longest_match`).
- ★ **묶음이 가져가는 글자는 표준과 구현이 다르다.** 표준은 전체가 가장 길 때 "each subpattern, from left to right, shall match the longest possible string" 이라 적는다 — `(a|ab)(c|bcd)(d*)` 의 첫 묶음은 `ab` 여야 한다. GNU sed 4.9 는 `a` 를 주었다(이 PC의 관찰). Go 의 `CompilePOSIX` 는 이 자리에서 표준을 따르지 않는다고 문서에 적었다("here this package diverges from POSIX … The POSIX rule is computationally prohibitive and not even well-defined"). POSIX 방언에서 묶음의 값에 기대지 않는다.

### (5) ★ `^` · `$` · `.` 과 줄바꿈 — 그리고 전체가 맞아야 하는가

```text
===== 명령: python3 e5-anchors.py =====
pattern: ^ok$   subject: 'ok\n'
  pcre2           : 'ok'
  python re       : 'ok'
  go regexp       : no match
pattern: ^ok\z   subject: 'ok\n'
  pcre2           : no match
  python re       : ERR re.error: bad escape \z at position 3
  go regexp       : no match
pattern: ^ok\Z   subject: 'ok\n'
  pcre2           : 'ok'
  python re       : no match
  go regexp       : ERR error parsing regexp: invalid escape sequence: `\Z`
pattern: ^b$   subject: 'a\nb\nc'
  pcre2           : no match
  python re       : no match
  go regexp       : no match
pattern: a.b   subject: 'a\nb'
  pcre2           : no match
  python re       : no match
  go regexp       : no match
--- a program that reads line by line ---
pattern: ^b$   subject: 'a\nb\nc'
  grep -E (ERE)   : 'b'
  grep -P         : 'b'
--- a program that wraps the pattern: ^(?s: ... )$ ---
pattern: ^(?s:prod)$   subject: 'production'
  go regexp       : no match
pattern: ^(?s:a.b)$   subject: 'a\nb'
  go regexp       : 'a\nb'
(exit 0)
```

- ★ **`$` 는 방언마다 "끝"이 다르다.** PCRE2: "at the end of the subject string, or immediately before a newline at the end of the string (by default)". 파이썬도 같다("or just before the newline at the end of the string"). RE2 의 `$` 는 진짜 끝만이다("at end of text (like `\z` not `\Z`)"). 끝에 줄바꿈이 붙은 `ok\n` 을 PCRE2 와 파이썬은 통과시키고 Go 는 막았다.
- ★ **"진짜 끝"을 적는 글자도 방언마다 다르다.** PCRE2 에서 `\z` 가 진짜 끝이고 `\Z` 는 끝의 줄바꿈 앞도 받는다. 파이썬 3.12 에는 `\z` 가 없고(`bad escape`) `\Z` 가 진짜 끝이다("Matches only at the end of the string"). RE2 에는 `\z` 만 있다. **`\Z` 는 PCRE2 와 파이썬에서 뜻이 다르다** — 같은 글자가 한쪽에서는 `ok\n` 을 받고 다른 쪽에서는 막는다. 파이썬에서 끝을 보는 네 가지는 [`python/46`](../../python/syntax/46-re/2-summary.md) (1)절이 다뤘다.
- 줄이 여럿인 글에서 `^` · `$` 는 셋 모두 글 전체의 처음과 끝이다. 줄마다 보게 하려면 `(?m)` 을, `.` 이 줄바꿈을 받게 하려면 `(?s)` 를 쓴다 — 이 두 글자는 셋이 같다(`v-more.py`).
- **`grep` 은 줄 하나씩에 패턴을 댄다.** 그래서 같은 `^b$` 가 `grep` 에서는 둘째 줄을 찾았다. 설명서: "By default, grep applies each regexp to a line at a time". `grep` 으로 시험한 패턴을 글 전체에 대는 프로그램으로 옮기면 `^` 와 `$` 의 뜻이 달라진다.
- ★ **프로그램이 패턴을 감싸기도 한다.** Prometheus 는 질의의 `=~` 에서도 relabel 설정의 `regex` 에서도 패턴의 양쪽에 닻을 단다 — "Regex matches are always fully anchored." · "The regex is anchored on both ends." 질의의 레이블을 맞추는 소스는 패턴을 `^(?s:` 와 `)$` 로 감싸 Go 의 `regexp` 에 준다(`model/labels/regexp.go`). 그래서 `prod` 는 `production` 에 맞지 않고, `.` 은 줄바꿈도 받는다. 닻을 풀려면 문서대로 `.*` 를 앞뒤에 적는다. 같은 RE2 방언이라도 **찾기인가 전체 맞춤인가**는 부르는 프로그램이 정한다.

### (6) RE2 에 없는 것 · POSIX 에 없는 것 — 거절인가, 다른 뜻인가

```text
===== 명령: python3 e6-missing.py =====
pattern: (a)\1   subject: 'aa'
  grep -E (ERE)   : 'aa'
  pcre2           : 'aa'
  python re       : 'aa'
  go regexp       : ERR error parsing regexp: invalid escape sequence: `\1`
pattern: a(?=b)   subject: 'ab'
  grep -E (ERE)   : no match   (grep: warning: ? at start of expression)
  pcre2           : 'a'
  python re       : 'a'
  go regexp       : ERR error parsing regexp: invalid or unsupported Perl syntax: `(?=`
pattern: a++b   subject: 'aab'
  grep -E (ERE)   : 'aab'
  pcre2           : 'aab'
  python re       : 'aab'
  go regexp       : ERR error parsing regexp: invalid nested repetition operator: `++`
pattern: (?<x>a)   subject: 'a'
  grep -E (ERE)   : no match   (grep: warning: ? at start of expression)
  pcre2           : 'a'
  python re       : ERR re.error: unknown extension ?<x at position 1
  go regexp       : 'a'
pattern: a{1001}   subject: 'a'
  grep -E (ERE)   : no match
  pcre2           : no match
  python re       : no match
  go regexp       : ERR error parsing regexp: invalid repeat count: `{1001}`
(exit 0)
```

- ★ **RE2 는 역참조(`\1`)와 둘러보기(`(?=…)` · `(?!…)` · `(?<=…)`)를 받지 않는다.** `re2.h` 의 머리말: "backreferences and generalized assertions are not available". 까닭은 시간의 보장이다 — "RE2 disallows PCRE features that cannot be implemented efficiently using automata"(Cox). Go 는 이런 패턴을 컴파일에서 거절했다. 같은 패턴을 세 엔진이 받는가를 견준 표는 [`js/30`](../../js/syntax/30-regexp-advanced/2-summary.md) (9)절에 있다.
- 소유 수량자 `a++` 도 RE2 에 없다("NOT SUPPORTED"). 횟수는 1000 까지다("reject forms that create a minimum or maximum repetition count above 1000").
- ★ **POSIX ERE 에 없는 꼴을 GNU `grep -E` 는 거절하지 않는다.** `(?=b)` 는 경고와 함께 못 찾았고, `a++b` 는 **오류 없이 `aab` 를 찾았다** — 소유의 뜻은 없다(표준은 수량자를 잇대어 적은 것을 "undefined results"라 적는다). 역참조는 표준의 ERE 에는 없고 BRE 에만 있는데(`\(a\)\1`) GNU `grep -E` 는 받았다.
- **이름 붙인 묶음은 적는 꼴이 갈린다.** `(?P<x>…)` 는 PCRE2 · 파이썬 · RE2 가 모두 받았고, `(?<x>…)` 는 파이썬 3.12 가 거절했다(앞의 것은 `v-more.py`). 셋에 다 넣을 패턴이면 `(?P<x>…)` 다.
- 거절은 배포 전에 드러난다. 다른 뜻으로 읽히는 것은 드러나지 않는다 — (2)절과 같은 갈림이다.

### (7) ★ 끝나지 않는 패턴 — 방언마다 다르게 끝난다

```text
===== 명령: python3 e7-limits.py =====
pattern: (a+)+$   subject: 'a' * 20 + '!'
  grep -E         : exit 1 
  grep -P         : exit 1 
  pcre2           : no match
  python re       : finished -> None
  go regexp       : finished -> {"m":null}
pattern: (a+)+$   subject: 'a' * 28 + '!'
  grep -E         : exit 1 
  grep -P         : exit 2 grep: (standard input): exceeded PCRE's backtracking limit
  pcre2           : ERR match limit exceeded (code -47)
  python re       : did not finish in 5 s
  go regexp       : finished -> {"m":null}
(exit 0)
```

- `(a+)+$` 를 끝이 맞지 않는 글에 대면 되돌아가는 엔진은 나누는 법을 모두 해 본다. 까닭과 셈은 [`cs/language/02`](../../../cs/language/02-lexing-and-regular-languages/2-summary.md) 5절, 서비스를 멈추게 하는 공격으로서는 [`cs/security/28`](../../../cs/security/28-dos-and-abuse/2-summary.md) 이 다뤘다. 여기서 볼 것은 **같은 패턴이 방언마다 다르게 끝난다**는 것이다.
- ★ **PCRE2 에는 한도가 있다.** "If this value reaches the match limit, `pcre2_match()` returns the negative value PCRE2_ERROR_MATCHLIMIT." 기본값은 1천만이다("the default default is 10 million"). `a` 스물여덟 글자에서 라이브러리는 오류를 돌려주었고 `grep -P` 는 그것을 `exceeded PCRE's backtracking limit` 로 알리며 **종료 상태 2** 로 끝났다.
- ★ **그 오류는 "못 찾았다"가 아니다.** 종료 상태 1 이 "고른 줄 없음"이고 2 는 오류다. `if grep -qP …` 는 둘을 같은 갈래로 보낸다(`v-more.py`). 한도에 걸린 것을 "맞지 않음"으로 읽으면 막아야 할 입력을 통과시키거나 그 반대가 된다.
- **파이썬 `re` 에는 한도가 없다.** 5초 안에 끝나지 않았다. 부르는 쪽이 시간을 재서 끊어야 한다.
- **RE2 와 GNU `grep -E` 는 끝났다.** Go: "guaranteed to run in time linear in the size of the input". 대가가 (6)절의 없는 꼴들이다.

### (8) ★ 설정 파일의 따옴표가 먼저 읽는다

```text
===== 명령: python3 e8-quoting.py =====
--- YAML (PyYAML safe_load): what string the regex reader receives ---
  re: \d+\.\d+           -> '\\d+\\.\\d+'
  re: '\d+\.\d+'         -> '\\d+\\.\\d+'
  re: "\d+\.\d+"         -> ERR while scanning a double-quoted scalar found unknown escape character 'd'
  re: "\\d+\\.\\d+"      -> '\\d+\\.\\d+'
  re: "\bok\b"           -> '\x08ok\x08'
  re: [0-9]+             -> ERR while parsing a block mapping expected <block end>, but found '<scalar>'
  re: *.log              -> ERR while scanning an alias expected alphabetic or numeric character, but found '.'
  re: ^a #b$             -> '^a'
--- JSON (json.loads) ---
  {"re": "\d+"}          -> ERR Invalid \escape: line 1 column 9 (char 8)
  {"re": "\\d+"}         -> '\\d+'
  {"re": "\bok\b"}       -> '\x08ok\x08'
--- TOML (tomllib) ---
  re = "\d+"             -> ERR Unescaped '\' in a string (at line 1, column 9)
  re = '\d+'             -> '\\d+'
  re = "\bok\b"          -> '\x08ok\x08'
--- the pattern that arrived, searched in 'it is ok now' ---
  YAML "\bok\b"          -> None
  YAML '\bok\b'          -> <re.Match object; span=(6, 8), match='ok'>
(exit 0)
```

- 설정 파일에 적은 패턴은 두 번 읽힌다 — 먼저 그 파일 형식의 파서가 문자열로 읽고, 그 문자열을 정규식 엔진이 읽는다. **백슬래시는 두 쪽 모두의 글자다.**
- ★ **큰따옴표 안의 `\d` 는 YAML · JSON · TOML 셋 다 오류다.** 셋 모두 큰따옴표 안에서 백슬래시를 풀고, 정해 둔 글자가 아니면 받지 않는다(YAML 1.2.2: "escape sequences are only interpreted in double-quoted scalars" · TOML: "All other escape sequences not listed above are reserved"). 백슬래시를 두 번 적거나(`"\\d+"`) 풀지 않는 꼴로 적는다 — YAML 의 작은따옴표 · 따옴표 없는 꼴, TOML 의 작은따옴표. YAML 의 다섯 꼴은 [`02`](../02-yaml-scalars-and-implicit-typing/2-summary.md) 가 다뤘다.
- ★★ **`"\b"` 는 오류가 아니다.** `\b` 는 세 형식 모두에서 **백스페이스**(U+0008)다. `"\bok\b"` 는 `ok` 앞뒤에 백스페이스가 붙은 다섯 글자로 엔진에 닿고, 그 패턴은 `it is ok now` 에서 아무것도 찾지 못했다. 파일도 읽히고 패턴도 컴파일된다 — **맞지 않는다는 것만 남는다.** `\d` 는 오류로 알려 주는데 낱말 경계는 말없이 사라진다.
- **따옴표 없는 YAML 은 패턴의 첫 글자를 자기 기호로 읽는다.** `[0-9]+` 는 목록의 시작으로, `*.log` 는 별칭으로 읽혀 오류가 났다. 빈칸 뒤의 `#` 부터는 주석이라 `^a #b$` 는 `^a` 가 됐다(오류 없음). 패턴은 **작은따옴표**로 감싼다 — 그 안에서는 백슬래시도 `#` 도 글자다.
- 같은 일이 다른 층에서도 난다. nginx 의 문서는 중괄호가 든 정규식을 따옴표로 감싸라고 적는다("A regular expression containing the characters “{” and “}” should be quoted") — 감싸지 않으면 nginx 가 뜨지 못하고 `directive "server_name" is not terminated by ";"` 라는 오류를 낸다고 한다. 프로그램 소스에 적는 패턴의 같은 문제는 [`python/46`](../../python/syntax/46-re/2-summary.md) (5)절에 있다.

## 문법 — 형태와 규칙

| 형태 | POSIX ERE (GNU grep) | PCRE2 | 파이썬 `re` | RE2 (Go) |
|---|---|---|---|---|
| `\d` · `\w` | 표준에 없다. `\d` 는 글자 `d`, `\w` 는 GNU 확장 | 기본 ASCII, `PCRE2_UCP` 면 유니코드 | 유니코드(`re.ASCII` 면 ASCII) | ASCII |
| `[[:digit:]]` | 있다(어느 로캘에서나 `0` ~ `9`) | 있다 | **없다** — 다른 묶음으로 읽는다 | 있다(ASCII) |
| `a\|ab` | 가장 긴 쪽 | 먼저 적힌 쪽 | 먼저 적힌 쪽 | 먼저 적힌 쪽(`CompilePOSIX` 면 가장 긴 쪽) |
| `$` | 줄의 끝(`grep` 은 줄마다 댄다) | 끝, 또는 끝의 줄바꿈 앞 | 끝, 또는 끝의 줄바꿈 앞 | 끝만 |
| 진짜 끝 | — | `\z` (`\Z` 는 줄바꿈 앞도) | `\Z` (`\z` 는 3.12 에 없다) | `\z` (`\Z` 는 없다) |
| `\1` · `(?=…)` | `\1` 은 BRE 에만(GNU 는 ERE 에서도 받는다) · 둘러보기 없음 | 있다 | 있다 | **없다** — 거절한다 |
| `(?P<n>…)` / `(?<n>…)` | 없다 | 둘 다 | 앞의 것만 | 둘 다 |
| 끝나지 않는 패턴 | 끝난다(역참조가 없으면) | 한도에서 오류 | 끝나지 않는다 | 끝난다 |

## 어디서 틀리나

### 1. ★ 한 도구에서 시험한 패턴을 다른 프로그램의 설정에 옮긴다

- `grep -E` 에서 맞던 `http|https` 는 Go 에서 `http` 만 꺼내고((4)절), 파이썬에서 맞던 `\d+` 는 `grep -E` 에서 글자 `d` 를 찾는다((2)절). 어느 쪽도 오류가 없다.
- 옮기기 전에 읽을 프로그램의 문서에서 방언을 찾고, 그 프로그램으로 맞는 글과 맞지 않아야 하는 글을 둘 다 돌려 본다.

### 2. ★ 큰따옴표 안에 패턴을 적는다

- `"\d"` 는 오류라서 바로 안다. `"\bok\b"` 는 백스페이스가 되어 말없이 아무것도 찾지 않는다((8)절). YAML 과 TOML 에서는 작은따옴표로, JSON 에서는 백슬래시를 두 번 적는다.

### 3. `$` 로 끝을 막았다고 여긴다 · "PCRE 다"로 폭을 안다고 여긴다

- PCRE2 와 파이썬의 `$` 는 끝의 줄바꿈 앞에서도 맞는다. 진짜 끝을 적는 글자는 방언마다 다르고 `\Z` 는 뜻까지 다르다((5)절).
- `\w` 와 `\b` 의 폭은 엔진을 부른 프로그램의 옵션이 정한다((3)절). 글자의 범위가 중요한 검사에는 `[0-9]` · `[A-Za-z0-9_]` 처럼 묶음을 직접 적는다. 다만 POSIX 는 `C`(POSIX) 로캘 밖에서 범위의 뜻을 정하지 않는다(XBD 9.3.5 "a range expression has unspecified behavior") — POSIX 도구에서 숫자는 `[[:digit:]]` 가 표준이 정한 꼴이다.

## 구현 세부사항 대 언어 보장

| 사실 | 층 | 근거 |
|---|---|---|
| 가장 왼쪽에서 시작하는 것 가운데 가장 긴 것을 고른다 · 묶음도 왼쪽부터 가장 길게 | **표준 보장(POSIX)** | XBD 9.1 |
| `[[:digit:]]` 는 어느 로캘에서나 `0` ~ `9` 다 · `[0-9]` 같은 범위는 `C`(POSIX) 로캘 밖에서 정해지지 않았다 | **표준 보장(POSIX)** | XBD 7.3.1 · 9.3.5 |
| 보통 글자 앞의 백슬래시(`\d`)는 정해지지 않았다 · 수량자를 잇대면 정해지지 않았다 · 역참조는 BRE 에만 있다 | **표준 보장(POSIX)** | XBD 9.3.2 · 9.4.2 · 9.4.6 · 9.3.6 |
| `\d` 를 글자 `d` 로 읽는다 · `\w` `\<` `\b` 가 있다 · ERE 에서 역참조를 받는다 · 줄마다 댄다 | **구현(GNU grep 3.11)** | 설명서 · (2) · (5) · (6)절 실측 |
| 벗어난 백슬래시의 경고가 꺼져 있다 | **구현(데비안 · 우분투의 패키지)** | 패키지의 `NEWS.Debian` |
| 교대는 먼저 적힌 쪽 · `$` 는 끝의 줄바꿈 앞도 · `\d` `\w` 는 기본 ASCII 이고 `PCRE2_UCP` 로 넓힌다 · 한도(기본 1천만)를 넘으면 오류 | **구현(PCRE2 10.42)** | `pcre2pattern` · `pcre2api` |
| `grep -P` 가 PCRE2 에 주는 옵션 · 한도 오류를 종료 상태 2 로 알린다 | **구현(GNU grep 3.11)** | `pcresearch.c` · NEWS |
| 교대는 먼저 적힌 쪽 · `\d` `\w` 는 유니코드 · `\Z` 가 진짜 끝 · `[[:digit:]]` 과 `(?<n>…)` 이 없다 · 한도가 없다 | **구현(파이썬 `re` 3.12.3)** | `re` 문서 · (7)절 실측 |
| 입력 길이에 비례하는 시간 · 역참조와 둘러보기가 없다 · ASCII · `$` 는 끝만 · 횟수는 1000 까지 | **구현(RE2 · Go 1.27.1 `regexp`)** | Go 문서 · RE2 의 문법 글 |
| 레이블을 맞추는 정규식을 `^(?s:…)$` 로 감싼다 | **구현(Prometheus v3.17.0)** | 문서 · `model/labels/regexp.go` |
| GNU sed 4.9 가 `(a\|ab)(c\|bcd)(d*)` 의 첫 묶음으로 `a` 를 준다 | **이 PC의 관찰** | (4)절 |

## 언제 쓰고 언제 안 쓰나

| 상황 | 고를 것 | 이유 |
|---|---|---|
| 패턴을 다른 프로그램의 설정에 옮긴다 | 그 프로그램의 문서에서 방언과 "찾기인가 전체 맞춤인가"를 먼저 찾는다 | 방언은 패턴에 적혀 있지 않다 |
| 여러 방언에 넣을 패턴(BRE 는 뺀다) | `[0-9]` · `[A-Za-z0-9_]` · `(…)` · `\|` · `*` `+` `?` · `^` `$` 만 쓰고, 교대의 차례와 끝의 줄바꿈은 아래 두 줄대로 따로 챙긴다 | `\d` `\w` `\b` 는 없거나 폭이 다르다 |
| 교대의 한쪽이 다른 쪽의 머리다 | 긴 쪽을 먼저 적거나 `https?` 로 묶는다 | 고르는 규칙이 방언마다 다르다 |
| 입력 전체를 검사한다 | 그 방언의 진짜 끝(`\z` · 파이썬은 `\Z`)을 쓰거나 전체 맞춤 함수를 부른다 | `$` 는 끝의 줄바꿈 앞에서도 맞는 방언이 있다 |
| 바깥에서 온 글에 패턴을 댄다 | RE2 계열, 또는 한도와 그 오류의 처리 | 되돌아가는 엔진은 끝나지 않을 수 있다 |
| YAML · TOML 에 패턴을 적는다 | 작은따옴표 | 큰따옴표는 백슬래시를 먼저 풀고 `\b` 를 백스페이스로 만든다 |
| 역참조 · 둘러보기가 꼭 있어야 한다 | PCRE · 파이썬, 또는 정규식 밖의 코드 | RE2 는 거절한다 |

## 핵심 문장

- 방언은 패턴에 적혀 있지 않다. 읽는 프로그램이 정하고, 그 프로그램이 옵션과 감싸는 글자까지 정한다.
- 없는 꼴을 만나면 거절하는 방언과 다른 뜻으로 읽는 방언이 있다. `grep -E` 의 `\d` 는 글자 `d` 다.
- `\d` · `\w` · `\b` 의 폭은 파이썬이 유니코드, RE2 가 ASCII, PCRE2 는 옵션이다.
- POSIX 는 가장 긴 것을, Perl 계열은 먼저 적힌 쪽을 고른다. 꺼내 쓰는 자리에서 값이 달라진다.
- `$` 가 끝의 줄바꿈 앞에서 맞는가, 진짜 끝을 무엇으로 적는가가 방언마다 다르다. `\Z` 는 뜻이 다르다.
- RE2 는 역참조와 둘러보기를 거절하고 그 대가로 끝난다. PCRE2 는 한도에서 오류를 내고, 파이썬은 끝나지 않는다.
- 설정 파일의 큰따옴표는 엔진보다 먼저 백슬래시를 읽는다. `"\d"` 는 오류이고 `"\b"` 는 백스페이스다.

## 관련 자료

- [`../README.md`](../README.md) — 설정 형식 주제 목록(이 주제는 05번)
- [`02-yaml-scalars-and-implicit-typing`](../02-yaml-scalars-and-implicit-typing/2-summary.md) — YAML 의 다섯 꼴과 이스케이프가 풀리는 꼴
- [`cs/language/02-lexing-and-regular-languages`](../../../cs/language/02-lexing-and-regular-languages/2-summary.md) — 되돌아가기와 상태 집합, 끝나지 않는 패턴의 까닭(여기는 글자의 뜻이 갈리는 자리)
- [`cs/security/28-dos-and-abuse`](../../../cs/security/28-dos-and-abuse/2-summary.md) — 비싼 입력으로 서비스를 멈추는 공격
- [`shell/syntax/09-text-tools-grep-sed-awk-xargs`](../../shell/syntax/09-text-tools-grep-sed-awk-xargs/2-summary.md) — BRE 와 ERE · [`python/syntax/46-re`](../../python/syntax/46-re/2-summary.md) — 파이썬 `re` 의 끝 · 폭 · 문자열 리터럴 · [`js/syntax/30-regexp-advanced`](../../js/syntax/30-regexp-advanced/2-summary.md) — 같은 패턴을 세 엔진이 받는가 · [`java/syntax/37-regex`](../../java/syntax/37-regex/2-summary.md)
- [POSIX.1-2024 XBD 9장](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap09.html) · [7장](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap07.html)(`LC_CTYPE`) · PCRE2 10.42 [`pcre2pattern`](https://github.com/PCRE2Project/pcre2/blob/pcre2-10.42/doc/pcre2pattern.3) · [`pcre2api`](https://github.com/PCRE2Project/pcre2/blob/pcre2-10.42/doc/pcre2api.3) · [`pcre2matching`](https://github.com/PCRE2Project/pcre2/blob/pcre2-10.42/doc/pcre2matching.3)
- RE2 [문법 글](https://github.com/google/re2/wiki/Syntax) · [`re2.h`](https://github.com/google/re2/blob/main/re2/re2.h) · Go [`regexp`](https://pkg.go.dev/regexp) · [`regexp/syntax`](https://pkg.go.dev/regexp/syntax) · Cox [Regular Expression Matching in the Wild](https://swtch.com/~rsc/regexp/regexp3.html) · [Regular Expression Matching: the Virtual Machine Approach](https://swtch.com/~rsc/regexp/regexp2.html)
- 파이썬 [`re` 문서(3.12)](https://docs.python.org/3.12/library/re.html) · GNU grep [설명서](https://www.gnu.org/software/grep/manual/grep.html) · 3.11 의 `NEWS` · `src/pcresearch.c`([배포 묶음](https://ftp.gnu.org/gnu/grep/grep-3.11.tar.xz) 안의 파일)
- Prometheus v3.17.0 [질의 문서](https://github.com/prometheus/prometheus/blob/v3.17.0/docs/querying/basics.md) · [설정 문서](https://github.com/prometheus/prometheus/blob/v3.17.0/docs/configuration/configuration.md) · [`regexp.go`](https://github.com/prometheus/prometheus/blob/v3.17.0/model/labels/regexp.go) · nginx [Server names](https://nginx.org/en/docs/http/server_names.html)
- [YAML 1.2.2](https://yaml.org/spec/1.2.2/)(5.7절) · [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259)(7절) · [TOML 1.0.0](https://toml.io/en/v1.0.0)(String 절)

## 용어 풀이

- **방언(dialect)** — 정규식 문법의 갈래. 여기서는 POSIX BRE · ERE, PCRE, RE2, 파이썬 `re`.
- **교대(alternation)** — `a|b` 처럼 여럿 가운데 하나를 고르는 꼴.
- **닻(anchor)** — 글자가 아니라 자리에 맞는 기호(`^` · `$` · `\b` · `\z`).
- **역참조(backreference)** — 앞의 묶음이 찾은 글자와 같은 글자에 맞는 꼴(`\1`).
- **둘러보기(lookaround)** — 글자를 먹지 않고 앞이나 뒤가 어떤 꼴인지만 보는 꼴(`(?=…)` · `(?<=…)`).

## 더 들어가면

- **POSIX.1-2024 가 ERE 에 게으른 수량자를 넣었다.** `*?` 처럼 수량자 뒤에 `?` 를 붙이면 "the leftmost shortest possible match" 로 바뀐다(XBD 9.4.6). 2023년에 나온 GNU grep 3.11 은 `a.*?c` 로 `abcabc` 에서 여전히 가장 긴 `abcabc` 를 찾았다(`v-more.py`) — 표준의 판과 구현의 판이 다르다.
- **횟수의 상한.** POSIX 의 `{m,n}` 은 `RE_DUP_MAX` 까지다(이 PC 의 `getconf RE_DUP_MAX` 는 32767). `a{40000}` 을 `grep -E` 는 `Regular expression too big` 으로 거절했고 PCRE2 와 파이썬은 받았다(`v-more.py`). RE2 는 1000 이다.
- **유니코드 속성 `\p{Nd}`.** PCRE2 와 RE2 는 받아 `٤٢` 를 찾았고 파이썬 3.12 의 `re` 는 `bad escape \p` 로 거절했다(`v-more.py`).

## 실행 환경

**기준 소스** — POSIX.1-2024 XBD 9장과 7.3.1. PCRE2 10.42 의 `pcre2pattern` · `pcre2api` · `pcre2matching` · `pcre2syntax`. RE2 의 문법 글(`doc/syntax.txt`)과 `re2.h`, Go 1.27.1 의 `regexp` · `regexp/syntax` 소스의 문서 주석, Cox 의 글 둘. 파이썬 3.12.3 의 `re` 문서. GNU grep 3.11 의 설명서 · `NEWS` · `pcresearch.c` 와 우분투 패키지의 `NEWS.Debian`. Prometheus v3.17.0 의 문서 둘과 `model/labels/regexp.go`, nginx 의 Server names 문서. YAML 1.2.2 · RFC 8259 · TOML 1.0.0.\
**실행 검증** — 출력은 전부 「이 판」의 도구로 2027-01-02 에 실제로 돌려 받은 것이고 고친 글자가 없다. 출력을 싣지 않은 확인(`v-more.py` · 모르는 영문자 `\y`)도 같은 날 돌렸다. 환경 변수를 비우고(`env -i`) `PATH` · `HOME` · `LC_ALL=C.UTF-8` · `TZ=UTC` 만 주었다. (7)절은 시간을 찍지 않고 5초의 끊는 시간만 두었다.\
**판** — Perl 자체, RE2 의 C++ 라이브러리, nginx, Prometheus, Rust 의 `regex`, 자바 · 자바스크립트의 엔진, BSD 와 BusyBox 의 `grep`, 더 새 PCRE2(10.43 부터)와 묶인 `grep -P`, 파이썬 3.13 이후의 `re` 는 돌리지 않았다. nginx 와 Prometheus 에 대해 적은 것은 그 문서와 소스의 문장이다. "받는다 · 거절한다 · 찾는다"는 여기 적은 판과 옵션의 것이다.
