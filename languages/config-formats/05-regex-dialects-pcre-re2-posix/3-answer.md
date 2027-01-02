# config-formats/05 — 정규식의 방언 — PCRE · RE2 · POSIX — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 넷과 다르게 읽는 것은 옵션 없는 `grep`(BRE)이다 — 방언은 패턴이 아니라 읽는 프로그램이 정한다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q1 ---
pattern: colou?r   subject: 'color colou?r'
  grep -G (BRE)   : 'colou?r'
  grep -E (ERE)   : 'color'
  pcre2           : 'color'
  python re       : 'color'
  go regexp       : 'color'
pattern: (ab){2}   subject: 'abab (ab){2}'
  grep -G (BRE)   : '(ab){2}'
  grep -E (ERE)   : 'abab'
  pcre2           : 'abab'
  python re       : 'abab'
  go regexp       : 'abab'
pattern: a\|b   subject: 'b a|b'
  grep -G (BRE)   : 'b'
  grep -E (ERE)   : 'a|b'
  pcre2           : 'a|b'
  python re       : 'a|b'
  go regexp       : 'a|b'
```

**왜 그런가**

- (가) 옵션 없는 `grep` 은 글자 `colou?r` 을, 나머지 넷은 `color` 를 찾는다. (나) `grep` 은 글자 `(ab){2}` 를, 나머지는 `abab` 를 찾는다. (다) `grep` 은 `b` 를, 나머지는 글자 `a|b` 를 찾는다.
- 다르게 읽는 하나는 옵션 없는 `grep` 이다. 기본 정규식(BRE)으로 읽는다("This is the default"). BRE 에서 `?` · `( )` · `{ }` · `|` 는 **보통 글자**다.
- (다)가 거꾸로인 까닭: BRE 에서는 백슬래시를 붙여야 기호가 되고(GNU grep 은 `\|` 를 교대로 읽는다), 나머지 넷에서는 백슬래시를 붙이면 기호가 보통 글자가 된다. 같은 `\|` 가 한쪽에서는 "또는"이고 다른 쪽에서는 글자 `|` 다.
- 패턴만 보고는 방언을 알 수 없다. 세 패턴 모두 다섯 방언에서 문법에 맞는 글이고 뜻만 다르다.
- 어느 방언인가는 읽는 프로그램의 문서에 있다. nginx: "The regular expressions used by nginx are compatible with those used by the Perl programming language (PCRE)." Prometheus: "All regular expressions in Prometheus use RE2 syntax."

### 2. `grep -E` 는 `\d` 를 글자 `d` 로 읽어 `ddd` 를 찾는다 — 오류가 없다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q2 ---
pattern: \d{3}   subject: 'id 123 ddd'
  grep -E (ERE)   : 'ddd'
  pcre2           : '123'
  python re       : '123'
  go regexp       : '123'
pattern: [[:digit:]]{3}   subject: 'id 123'
  grep -E (ERE)   : '123'
  pcre2           : '123'
  python re       : no match   (FutureWarning: Possible nested set at position 1)
  go regexp       : '123'
pattern: \<id\>   subject: '<id> id'
  grep -E (ERE)   : 'id'
  pcre2           : '<id>'
  python re       : '<id>'
  go regexp       : '<id>'
```

**왜 그런가**

- (가) `grep -E` 는 `ddd` 를 찾는다. `\d` 를 글자 `d` 로 읽어 "`d` 세 번"이 됐다. 파이썬에서 `123` 을 찾던 패턴이다.
- 이 PC 에서는 오류도 경고도 없다. GNU grep 은 3.8 부터 이런 백슬래시에 경고를 내지만, 데비안 · 우분투의 패키지가 그 경고를 꺼 두었다(패키지의 안내문: "temporarily disables the stray backlash warning"). 환경 변수로 켜면 `warning: stray \ before d` 가 나온다.
- POSIX 는 ERE 에서 보통 글자 앞의 백슬래시를 "undefined"라 적는다(XBD 9.4.2). 정해지지 않았으니 구현이 무엇을 해도 표준에 어긋나지 않는다. 표준의 숫자는 `[0-9]` 나 `[[:digit:]]` 다.
- (나) 파이썬은 아무것도 찾지 못한다. `re` 에는 POSIX 의 글자 묶음이 없어 `[[:digit:]` 을 "`[` `:` `d` `i` `g` `t` 가운데 한 글자"로, 뒤의 `]` 를 글자로 읽는다. `FutureWarning` 만 나온다.
- (다) GNU grep 은 `\<` · `\>` 를 낱말의 처음과 끝(GNU 의 확장)으로 읽어 둘째 `id` 를 찾는다. PCRE2 · 파이썬 · Go 는 글자 `<` 와 `>` 로 읽어 `<id>` 를 찾는다.
- 거절하는 쪽이 낫다. 거절은 옮긴 그 자리에서 드러난다. 다른 뜻으로 읽히면 파일도 읽히고 패턴도 돌고, 찾는 글자만 달라진다 — 맞아야 할 글이 맞지 않거나 막아야 할 글이 통과한 뒤에야 안다.

### 3. `\w` · `\d` 는 파이썬에서 유니코드, RE2 에서 ASCII, PCRE2 에서는 옵션이다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q3 ---
pattern: ^\w+$   subject: 'josé'
  grep -P         : no match
  pcre2           : no match
  python re       : 'josé'
  go regexp       : no match
pattern: ^\d+$   subject: '٤٢'
  grep -P         : no match
  pcre2           : no match
  python re       : '٤٢'
  go regexp       : no match
pattern: \brésumé\b   subject: 'résumés'
  grep -P         : 'résumé'
  pcre2           : 'résumé'
  python re       : no match
  go regexp       : 'résumé'
python: int('٤٢') -> 42
```

**왜 그런가**

- (가) `josé` 는 파이썬에서만 통과한다. (나) `٤٢` 도 파이썬에서만 통과한다.
- 파이썬 `re` 의 `\w` · `\d` 는 유니코드의 글자와 숫자다(`\d`: "Matches any Unicode decimal digit"). RE2 의 것은 ASCII 다("Perl character classes (all ASCII-only)"). PCRE2 는 옵션이 없으면 "characters whose code points are greater than 127 never match \d, \s, or \w" 다.
- 파이썬의 `int('٤٢')` 는 42 다. 검사를 통과한 값이 수로도 바뀐다 — "ASCII 숫자만 들어온다"고 여긴 뒤쪽 코드에 다른 글자가 간다.
- (다) RE2 와 옵션 없는 PCRE2 는 `résumé` 를 찾고 파이썬은 못 찾는다. `\b` 는 `\w` 와 `\W` 의 사이다. ASCII 로 보면 `é` 가 `\W` 라 `é` 와 `s` 사이가 경계다. 파이썬에서는 둘 다 낱말 글자라 경계가 아니다.
- PCRE2 에서 폭은 **부르는 프로그램이 준 옵션**(`PCRE2_UCP`)이 정한다. 그래서 "PCRE 를 쓴다"만으로는 `\w` · `\d` · `\b` 가 ASCII 인지 알 수 없다. `grep -P` 도 묶인 PCRE2 의 판에 따라 주는 옵션이 다르다.
- 세 엔진에서 모두 ASCII 숫자만: `^[0-9]+$`. 묶음을 직접 적으면 `\d` 의 폭과 `PCRE2_UCP` 를 타지 않는다(끝의 `$` 는 5번의 문제가 남는다).

### 4. POSIX 는 가장 긴 것을, Perl 계열은 먼저 적힌 쪽을 고른다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q4 ---
pattern: warn|warning   subject: 'warning: disk'
  grep -E (ERE)   : 'warning'
  pcre2           : 'warn'
  python re       : 'warn'
  go regexp       : 'warn'
  go CompilePOSIX : 'warning'
pattern: v[0-9]+|v[0-9]+\.[0-9]+   subject: 'v2.10'
  grep -E (ERE)   : 'v2.10'
  pcre2           : 'v2'
  python re       : 'v2'
  go regexp       : 'v2'
  go CompilePOSIX : 'v2.10'
pattern: ^(warn|warning)$   subject: 'warning'
  grep -E (ERE)   : 'warning'
  pcre2           : 'warning'
  python re       : 'warning'
  go regexp       : 'warning'
  go CompilePOSIX : 'warning'
pattern: (x|xy)(z|yzz)(z*)   subject: 'xyzz'
  sed -E (ERE)    : groups [x] [yzz] []
  pcre2           : 'xyzz'  groups [x] [yzz] []
  python re       : 'xyzz'  groups [x] [yzz] []
  go regexp       : 'xyzz'  groups [x] [yzz] []
  go CompilePOSIX : 'xyzz'  groups [x] [yzz] []
```

**왜 그런가**

- (가) `grep -E` 와 `CompilePOSIX` 는 `warning` 을, PCRE2 · 파이썬 · Go 의 `Compile` 은 `warn` 을 꺼낸다. (나) 앞의 둘은 `v2.10` 을, 뒤의 셋은 `v2` 를 꺼낸다.
- POSIX: "If the pattern permits a variable number of matching characters and thus there is more than one such sequence starting at that point, the longest such sequence is matched."
- Perl 계열: PCRE2 — "tries each alternative in turn, from left to right, and the first one that succeeds is used." 파이썬 — "once *A* matches, *B* will not be tested further, even if it would produce a longer overall match." RE2 — `x|y` 는 "prefer x".
- (다)는 양쪽에 닻이 있어 갈리지 않는다. `warn` 뒤에서 `$` 가 맞지 않으므로 Perl 계열도 다음 쪽 `warning` 을 해 본다.
- 옮기면 판 번호가 `v2.10` 에서 `v2` 로 바뀐다. 오류는 없다. 패턴도 같고 컴파일도 된다.
- 고쳐 적기: 긴 쪽을 먼저(`warning|warn` · `v[0-9]+\.[0-9]+|v[0-9]+`), 또는 겹치는 머리를 묶는다(`warn(ing)?` · `v[0-9]+(\.[0-9]+)?`).
- (라) 표준의 문장("each subpattern, from left to right, shall match the longest possible string")대로면 첫 묶음이 `xy`, 둘째가 `z`, 셋째가 `z` 다. GNU sed 4.9 는 `[x] [yzz] []` 를 주었다(이 PC의 관찰). Go 의 `CompilePOSIX` 도 같고, 그 문서는 이 자리에서 표준을 따르지 않는다고 적는다("here this package diverges from POSIX"). 전체 길이는 믿어도 묶음의 값은 믿지 않는다.

### 5. `$` 는 PCRE2 와 파이썬에서 끝의 줄바꿈 앞에서도 맞고, `\Z` 는 두 엔진에서 뜻이 다르다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q5 ---
pattern: ^[a-z]+$   subject: 'admin\n'
  pcre2           : 'admin'
  python re       : 'admin'
  go regexp       : no match
pattern: ^[a-z]+\Z   subject: 'admin\n'
  pcre2           : 'admin'
  python re       : no match
  go regexp       : ERR error parsing regexp: invalid escape sequence: `\Z`
pattern: ^[a-z]+\z   subject: 'admin\n'
  pcre2           : no match
  python re       : ERR re.error: bad escape \z at position 7
  go regexp       : no match
pattern: ^root$   subject: 'x\nroot\ny'
  grep -E (ERE)   : 'root'
  python re       : no match
  go regexp       : no match
pattern: ^(?s:api)$   subject: 'api-v2'
  go regexp       : no match
pattern: ^(?s:api.*)$   subject: 'api-v2'
  go regexp       : 'api-v2'
```

**왜 그런가**

- (가) PCRE2 와 파이썬은 통과시키고 Go 는 막는다.
- 문서: PCRE2 — "at the end of the subject string, or immediately before a newline at the end of the string (by default)". 파이썬 — "Matches the end of the string or just before the newline at the end of the string". RE2 — "at end of text (like `\z` not `\Z`)".
- (나) `\Z`: PCRE2 는 **통과시킨다**(`\Z` 는 끝의 줄바꿈 앞도 받는다), 파이썬은 막는다(`\Z` 는 "Matches only at the end of the string"), Go 는 패턴을 거절한다. (다) `\z`: PCRE2 와 Go 는 막고, 파이썬 3.12 는 패턴을 거절한다(`bad escape \z`).
- `\Z` 는 같은 뜻이 아니다. PCRE2 에서는 `$` 와 같은 자리이고 파이썬에서는 진짜 끝이다. 진짜 끝은 PCRE2 · RE2 에서 `\z`, 파이썬 3.12 에서 `\Z` 다.
- (라) `grep` 은 줄 하나씩에 패턴을 대므로 둘째 줄 `root` 가 맞는다. 파이썬과 Go 는 글 전체에 대고, `^` 와 `$` 는 글 전체의 처음과 끝이라 맞지 않는다(`(?m)` 을 주면 맞는다).
- `job=~"api"` 는 `api-v2` 에 맞지 않는다. Prometheus 는 패턴을 양쪽에 닻을 달아 읽는다("Regex matches are always fully anchored") — 소스는 `^(?s:` 와 `)$` 로 감싼다. `api` 로 시작하는 값은 `api.*` 로 적는다.

### 6. RE2 는 역참조와 둘러보기를 거절한다 — 그 대가로 입력 길이에 비례하는 시간을 보장한다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q6 ---
pattern: (\w+)-\1   subject: 'ab-ab'
  grep -E (ERE)   : 'ab-ab'
  pcre2           : 'ab-ab'
  python re       : 'ab-ab'
  go regexp       : ERR error parsing regexp: invalid escape sequence: `\1`
pattern: foo(?!bar)   subject: 'foobaz'
  grep -E (ERE)   : no match   (grep: warning: ? at start of expression)
  pcre2           : 'foo'
  python re       : 'foo'
  go regexp       : ERR error parsing regexp: invalid or unsupported Perl syntax: `(?!`
pattern: (?<user>\w+)@   subject: 'kim@'
  grep -E (ERE)   : no match   (grep: warning: ? at start of expression)
  pcre2           : 'kim@'
  python re       : ERR re.error: unknown extension ?<u at position 1
  go regexp       : 'kim@'
pattern: x{2000}   subject: 'x'
  grep -E (ERE)   : no match
  pcre2           : no match
  python re       : no match
  go regexp       : ERR error parsing regexp: invalid repeat count: `{2000}`
```

**왜 그런가**

- Go 는 (가) · (나) · (라)를 거절하고 (다)만 받는다. (가) `invalid escape sequence: \1`, (나) `invalid or unsupported Perl syntax: (?!`, (라) `invalid repeat count: {2000}`.
- RE2 는 역참조와 둘러보기를 받지 않는다(`re2.h`: "backreferences and generalized assertions are not available"). 오토마타로 빠르게 돌릴 수 없는 꼴을 뺀 것이다("RE2 disallows PCRE features that cannot be implemented efficiently using automata"). 대가로 얻는 것은 시간의 보장이다 — Go: "guaranteed to run in time linear in the size of the input".
- (라)는 횟수의 한도다. RE2 는 1000 을 넘는 횟수를 거절한다.
- (다) 파이썬 3.12 는 `(?<user>…)` 를 거절한다(`unknown extension ?<u`). 세 엔진이 모두 받는 꼴은 `(?P<user>…)` 다.
- `grep -E` 는 (나)와 (다)를 **거절하지 않는다.** 경고(`? at start of expression`)를 내고 다른 뜻으로 읽어 아무것도 찾지 못한다. (가)의 역참조는 받는다(GNU 의 확장 — 표준의 ERE 에는 역참조가 없다).
- 배포 전에 드러나는 것은 Go 의 거절이다. 프로그램이 뜰 때 컴파일에서 멈춘다. `grep -E` 쪽은 종료 상태 1("고른 줄 없음")로 끝나 맞지 않는 입력과 구분되지 않는다.

### 7. 같은 패턴이 방언마다 다르게 끝난다 — PCRE2 는 한도에서 오류, 파이썬은 끝나지 않고, RE2 는 끝난다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q7 ---
pattern: (x+)+$   subject: 'x' * 10 + '!'
  grep -E         : exit 1 
  grep -P         : exit 1 
  pcre2           : no match
  python re       : finished -> None
  go regexp       : finished -> {"m":null}
pattern: (x+)+$   subject: 'x' * 30 + '!'
  grep -E         : exit 1 
  grep -P         : exit 2 grep: (standard input): exceeded PCRE's backtracking limit
  pcre2           : ERR match limit exceeded (code -47)
  python re       : did not finish in 5 s
  go regexp       : finished -> {"m":null}
shell if with grep -qP, n = 30 -> branch: not selected 
```

**왜 그런가**

- 열 글자에서는 다섯이 모두 "맞지 않음"으로 끝난다.
- 서른 글자: `grep -E` 는 맞지 않음(종료 상태 1)으로 끝난다. `grep -P` 는 `exceeded PCRE's backtracking limit` 를 내고 종료 상태 2 로 끝난다. 직접 부른 PCRE2 는 오류(`match limit exceeded`)를 돌려준다. 파이썬은 5초 안에 끝나지 않는다. Go 는 맞지 않음으로 끝난다.
- PCRE2 는 맞춰 보는 고리를 돌 때마다 수를 세고 한도에 닿으면 멈춘다: "If this value reaches the match limit, `pcre2_match()` returns the negative value PCRE2_ERROR_MATCHLIMIT." 기본값은 1천만이다("the default default is 10 million").
- 셸의 `if` 는 서른 글자의 입력을 **거절 쪽**으로 보낸다. 종료 상태는 2 이고 그것은 "맞지 않는다"(1)가 아니라 "모른다"다. 여기서는 우연히 거절 쪽이지만, 같은 꼴을 "맞으면 막는다"로 쓰는 스크립트에서는 한도에 걸린 입력이 통과한다. 1 과 2 를 갈라 다뤄야 한다.
- 대가: RE2 는 역참조와 둘러보기가 없다(6번). GNU `grep -E` 도 역참조가 든 패턴에서는 느려질 수 있다(설명서: "Back-references can greatly slow down matching").

### 8. 큰따옴표 안의 `\w` 는 오류이고 `\b` 는 백스페이스다 — 말없이 바뀌는 쪽이 위험하다

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q8 ---
  YAML  a: \w+@\w+             -> '\\w+@\\w+'
  YAML  b: '\w+@\w+'           -> '\\w+@\\w+'
  YAML  c: "\w+@\w+"           -> ERR while scanning a double-quoted scalar found unknown escape character 'w'
  YAML  d: "\\w+@\\w+"         -> '\\w+@\\w+'
  YAML  e: "\bid\b"            -> '\x08id\x08'
  YAML  f: [a-z]+              -> ERR while parsing a block mapping expected <block end>, but found '<scalar>'
  YAML  g: .*\.log$ # access   -> '.*\\.log$'
  JSON  {"p": "\bid\b"}        -> '\x08id\x08'
  JSON  {"p": "\w+"}           -> ERR Invalid \escape: line 1 column 8 (char 7)
  TOML  p = "\w+"              -> ERR Unescaped '\' in a string (at line 1, column 8)
  TOML  p = '\w+'              -> '\\w+'
```

**왜 그런가**

- `a` · `b` · `d` 는 모두 `\w+@\w+` 가 닿는다(출력은 파이썬의 `repr` 이라 백슬래시가 둘로 보인다). 따옴표 없는 꼴과 작은따옴표는 백슬래시를 풀지 않고, 큰따옴표 안의 `\\` 는 백슬래시 하나다.
- `c` 는 읽기에서 오류다(`unknown escape character 'w'`). 큰따옴표는 백슬래시를 풀고, `\w` 는 YAML 이 정한 글자가 아니다.
- `e` 는 **오류가 아니다.** `\b` 는 YAML 에서 백스페이스(U+0008)라서 백스페이스 · `i` · `d` · 백스페이스 네 글자가 닿는다. 이 패턴은 `the id is 7` 에서 아무것도 찾지 못한다 — 글에 백스페이스가 없다.
- 더 위험한 쪽은 `e` 다. `c` 는 파일을 읽을 때 멈춰 알려 주고, `e` 는 파일도 읽히고 패턴도 컴파일되고 맞지 않는다는 것만 남는다.
- `f` 는 `[` 가 YAML 의 목록을 여는 글자라서 오류다. `g` 의 `# access` 는 빈칸 뒤의 `#` 라 주석이고 패턴에 들지 않는다(`.*\.log$` 만 닿는다). 패턴 안에 ` #` 가 있었다면 거기서 잘린다.
- JSON: `"\bid\b"` 는 백스페이스가 되고 `"\w+"` 는 오류다. TOML: 큰따옴표의 `"\w+"` 는 오류이고 작은따옴표의 `'\w+'` 는 그대로 닿는다.
- 규칙: YAML 은 작은따옴표로 감싼다. TOML 은 작은따옴표(글자 그대로의 문자열)로 적는다. JSON 은 백슬래시를 모두 두 번 적는다(`"\\bid\\b"`).

### 9. 따옴표가 먼저, 그다음이 방언이다 — YAML 오류 → 백스페이스가 된 `\b` → 폭과 끝 → RE2 에 없는 역참조

**출력**

```text
===== 명령: python3 q-checks.py =====
--- Q9 ---
as written: while parsing a block mapping / expected <block end>, but found '<scalar>' / line 9
host quoted with '...': the strings that arrive
  level   '\x08warn|warning\x08'
  id      '^\\d+$'
  repeat  '(\\w+) \\1'
  host    '[a-z]+\\.example'
  pattern '\x08warn|warning\x08' on 'warning: disk'  ->  python re: no match | go regexp: no match
  pattern '\\bwarn|warning\\b' on 'warning: disk'  ->  python re: 'warn' | go regexp: 'warn'
  pattern '\\b(warn|warning)\\b' on 'warning: disk'  ->  python re: 'warning' | go regexp: 'warning'
  pattern '\\bwarn(ing)?\\b' on 'warning: disk'  ->  python re: 'warning' | go regexp: 'warning'
  pattern '^\\d+$' on '٤٢'  ->  python re: '٤٢' | go regexp: no match
  pattern '^\\d+$' on '42\n'  ->  python re: '42' | go regexp: no match
  pattern '^\\d+$' on '42'  ->  python re: '42' | go regexp: '42'
  pattern '^[0-9]+$' on '٤٢'  ->  python re: no match | go regexp: no match
  pattern '^[0-9]+$' on '42\n'  ->  python re: '42' | go regexp: no match
  pattern '\\A[0-9]+\\Z' on '42\n'  ->  python re: no match | go regexp: ERR error parsing regexp: invalid escape sequence: `\Z`
  pattern '^[0-9]+\\z' on '42\n'  ->  python re: ERR re.error: bad escape \z at position 7 | go regexp: no match
  pattern '(\\w+) \\1' on 'the the'  ->  python re: 'the the' | go regexp: ERR error parsing regexp: invalid escape sequence: `\1`
  pattern '[a-z]+\\.example' on 'a.example'  ->  python re: 'a.example' | go regexp: 'a.example'
```

**왜 그런가**

- 그대로는 읽히지 않는다. 9번 줄 `match: [a-z]+\.example` 에서 YAML 오류다. `[` 가 목록을 여는 글자다. 파일 전체가 거절되므로 두 프로그램 모두 규칙을 하나도 받지 못한다.
- `host` 를 작은따옴표로 감싸면 읽힌다. 그 뒤 —
- `level`: 큰따옴표 안의 `\b` 가 백스페이스가 되어 `\x08warn|warning\x08` 이 닿는다. 두 프로그램 모두 `warning: disk` 에서 아무것도 찾지 못한다. 오류는 없다.
- `level` 을 작은따옴표로만 바꾸면 `\bwarn|warning\b` 가 닿고 두 프로그램 모두 `warn` 을 꺼낸다. 교대가 패턴 전체를 둘로 나누어 "`\bwarn`" 또는 "`warning\b`"이고, Perl 계열은 먼저 적힌 쪽에서 멈춘다. 낱말 `warning` 이 아니다.
- `id`: 파이썬은 `٤٢` 와 `42\n` 을 **둘 다 통과시킨다**(`\d` 가 유니코드이고 `$` 가 끝의 줄바꿈 앞에서 맞는다). Go 는 둘 다 막는다. 같은 규칙이 두 프로그램에서 다른 값을 통과시킨다.
- `repeat`: 파이썬은 `the the` 를 찾고, Go 는 컴파일에서 거절한다(`invalid escape sequence: \1`). `MustCompile` 이므로 서비스가 뜨지 못한다.
- 고쳐 쓰기: 패턴을 모두 작은따옴표로 감싼다. `level` 은 `'\b(warn|warning)\b'` 나 `'\bwarn(ing)?\b'`(둘 다 두 프로그램에서 `warning` 을 꺼냈다). `id` 는 `'^[0-9]+$'` 로 폭을 맞춘다. `host` 는 `'[a-z]+\.example'`.
- 패턴만으로 똑같이 적을 수 없는 것이 둘 남는다. 첫째, **진짜 끝** — `^[0-9]+$` 는 파이썬에서 여전히 `42\n` 을 통과시키고, 진짜 끝을 적는 글자가 파이썬은 `\Z`, Go 는 `\z` 라서 한 패턴이 두 쪽에서 다 컴파일되지 않는다. 검사하기 전에 줄바꿈을 떼거나 프로그램이 전체 맞춤으로 부른다. 둘째, **역참조** — RE2 에 없으므로 `repeat` 는 (나)에서 정규식 밖의 코드로 한다.
