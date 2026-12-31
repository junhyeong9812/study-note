# security/33-file-path-and-upload-attacks — 파일 경로와 업로드 공격: 경로 조작·zip slip·업로드 검증·내용 추측(sniffing)·오픈 리다이렉트 — 정리 (힌트)

## 해결하는 문제

[18-injection](../18-injection/2-summary.md)은 입력이 SQL · 셸의 **문법**으로 읽히는 공격을, [22-ssrf](../22-ssrf/2-summary.md)는 입력으로 받은 주소로 **서버가** 요청을 보내는 공격을 다뤘다.\
이 글은 그 사이에 남은 자리를 다룬다. 사용자가 준 **이름**(파일 경로 · 압축 파일 안의 항목 이름 · 파일의 형식 · 돌아갈 주소)을 파일 시스템이나 브라우저가 **위치와 동작으로 해석하는** 자리다.\
[network/42-large-file-upload-patterns](../../network/42-large-file-upload-patterns/2-summary.md)가 큰 파일을 끊기지 않게 받는 방법을 다뤘다면, 여기서는 받은 파일을 믿어도 되는지를 본다.\
뒤로는 파서가 입력을 동작으로 바꾸는 [23-deserialization-and-parser-attacks](../23-deserialization-and-parser-attacks/2-summary.md)과 자원을 고갈시키는 [28-dos-and-abuse](../28-dos-and-abuse/2-summary.md)로 이어진다.

이름을 해석하는 자리는 넷이다.

```text
   사용자가 준 이름                      해석하는 쪽             검사를 통과한 뒤 벌어지는 일
   ---------------------------------  ---------------------  ------------------------------------
   (가) 파일 경로   ?name=../../x       서버의 파일 시스템       기준 폴더 밖의 파일을 읽거나 쓴다
   (나) 항목 이름   zip 안의 ../../x     압축을 푸는 코드         푸는 폴더 밖에 파일이 생긴다
   (다) 파일의 형식  .png · image/png     서버 · 받는 브라우저      이미지로 받은 것이 HTML로 실행된다
   (라) 돌아갈 주소  ?next=//evil.example 받는 브라우저            믿던 사이트의 링크가 다른 사이트로 간다
```

- *경로 조작(path traversal · directory traversal)*: 입력으로 만든 경로가 기준 폴더 밖을 가리키게 하는 공격. CWE-22는 입력으로 만든 경로 이름이 제한된 부모 폴더 아래에 있어야 하는데, 제품이 경로 안의 특수 요소를 무력화하지 않아 "resolve to a location that is outside of the restricted directory" 하게 되는 약점으로 정의한다.
- *기준 폴더(base directory)*: 이 기능이 읽고 쓰도록 허락된 폴더 하나. 업로드 폴더 · 내려받기 폴더 · 압축을 푸는 폴더가 예다.
- 넷은 OWASP Top 10:2025에서 서로 다른 항목에 흩어져 있다. A01 Broken Access Control의 CWE 목록에 CWE-22(경로 조작) · CWE-59(링크 따라가기) · CWE-601(오픈 리다이렉트)이 들어 있고, CWE-434(위험한 형식의 업로드)는 A06 Insecure Design에 들어 있다.

쉬운 예: 건물 안내 데스크가 방문객이 적어 낸 쪽지를 본다.\
"3층 회의실에서 왼쪽으로 두 번, 계단으로 내려가 지하 금고"라고 적혀 있다. 직원은 첫 낱말 "3층 회의실"만 보고 출입증을 내준다(가 · 나).\
"꽃 배달"이라고 적힌 상자는 열어 보지 않고 받는다(다). 나가는 길을 묻는 손님에게는 손님이 들고 온 약도를 그대로 읽어 준다(라).\
직원이 본 것은 글자이고, 방문객이 실제로 가는 곳은 그 글자를 끝까지 따라간 자리다.

똑같은 구조다.\
검사는 문자열을 보고, 파일 시스템 · 압축 해제 코드 · 브라우저는 그 문자열을 **끝까지 해석한 결과**로 움직인다. 둘이 다르게 읽는 입력이 하나라도 있으면 검사를 통과한 요청이 다른 곳으로 간다.

실무 예:
- 내려받기 API의 `name` 파라미터에 `../`를 넣자 설정 파일이 응답으로 나갔다(장애 1).
- 사용자가 올린 압축 파일을 풀었더니 풀던 폴더 밖의 실행 스크립트가 바뀌었다(장애 2).
- 프로필 사진으로 올린 파일을 연 사용자의 세션이 탈취됐다(장애 3).

## 동작·원리

### 1. 네 자리와 공통된 뿌리 — 이름은 해석된 뒤에야 위치가 된다

아래 표는 네 자리에서 검사가 보는 것과 해석하는 쪽이 보는 것을 나란히 놓은 것이다.

| 자리 | 검사가 보는 것 | 해석하는 쪽이 하는 일 | 절 |
|---|---|---|---|
| (가) 파일 경로 | 문자열의 앞부분 · 금지 낱말 | `..` · 절대 경로 · 심볼릭 링크를 따라간다 | 2 · 3 |
| (나) 항목 이름 | 압축 파일의 확장자 | 항목 이름을 대상 폴더에 그대로 붙인다 | 4 |
| (다) 파일의 형식 | 확장자 · 요청의 `Content-Type` | 내용을 열어 보거나 응답 헤더를 따른다 | 5 · 6 |
| (라) 돌아갈 주소 | `/`로 시작하는가 · 내 도메인이 들어 있는가 | URL 파서가 호스트를 다시 정한다 | 7 |

방어도 네 자리에서 같은 차례를 따른다.

1. **이름을 받지 않는다.** 파일은 서버가 만든 식별자로 찾고, 돌아갈 곳은 서버가 가진 목록에서 고른다. 해석할 이름이 없으면 해석의 차이도 없다.
2. 받아야 하면 **해석을 끝낸 결과를 검사한다.** 경로는 합치고 정규화한 뒤 기준 폴더 안인지 보고, 주소는 브라우저와 같은 방식으로 읽은 뒤 호스트를 본다.
3. **검사와 사용 사이의 틈을 없앤다.** 여는 순간에 운영체제가 범위를 강제하게 하거나(3절), 검사한 값을 그대로 쓴다.
4. 뚫렸을 때의 피해를 줄인다. 프로세스의 파일 권한을 좁히고, 올라온 파일은 실행되지 않는 곳에 둔다([01-security-principles](../01-security-principles/2-summary.md)의 최소 권한).

### 2. 경로 조작 — `..`과 절대 경로가 기준 폴더를 벗어난다

- CWE-22는 두 갈래를 든다. `../`로 부모 폴더로 올라가는 것이 *상대 경로 조작*(relative path traversal)이고, `/usr/local/bin` 같은 절대 경로를 그대로 넣는 것이 *절대 경로 조작*(absolute path traversal)이다.
- 절대 경로가 통하는 까닭은 경로를 합치는 함수의 규칙에 있다. Java의 `Path.resolve`는 인자가 절대 경로이면 "this method trivially returns `other`"다(JDK 21 문서). 기준 폴더가 통째로 버려진다. OWASP Path Traversal Prevention Cheat Sheet는 Python의 `os.path.join` · .NET의 `Path.Combine` · Node의 `path.resolve`도 같은 식이라고 적는다.
- `../`를 지우는 필터는 답이 아니다. 같은 문서가 드는 까닭은 넷이다. `\`도 구분자인 시스템에서 빠뜨리고, 한 번만 지우면 `../`가 남을 수 있고(CWE-22의 예: `.../...//`에서 `../`를 지우면 `../`가 다시 생긴다), 검사 뒤에 한 번 더 디코드되는 `%2e%2e%2f`를 못 보고, 절대 경로에는 아무 일도 하지 않는다.
- 그래서 검사는 **합치고 정규화한 결과**에 건다. 같은 문서의 차례는 디코드를 끝낸다 → 기준 폴더에 합쳐 절대 · 정규화 경로로 만든다 → 결과가 기준 폴더 안인지 본다 → 검사한 그 경로를 쓴다(입력으로 다시 만들지 않는다)이다.
  - *정규화(normalize)*: `.`과 `..` 같은 군더더기 이름을 없애 경로를 한 가지 표기로 만드는 것. 경로 조각을 스택에 쌓고 `..`에서 하나를 꺼내는 구조는 [data-structure/33-filesystem](../../data-structure/33-filesystem/2-summary.md)이 다뤘다.
- "안인지"는 **경로 조각 단위로** 견준다. 문자열의 앞부분만 견주면 기준 폴더가 `/srv/uploads`일 때 `/srv/uploads-old`가 통과한다(같은 문서의 예). Java의 `Path.startsWith`는 이름 요소 단위로 견준다 — 문서의 예로 `foo/bar`는 `foo`로 시작하지만 `f`나 `fo`로는 시작하지 않는다.
- 웹 서버 자체도 이 실수를 한다. Apache HTTP Server 2.4.49는 경로 정규화를 바꾼 변경에 결함이 있어 URL이 설정한 폴더 밖의 파일로 이어졌다(CVE-2021-41773, 공지에 "known to be exploited in the wild"). 2.4.50의 수정이 충분하지 않아 CVE-2021-42013이 다시 나왔고 2.4.51(2021-10-07)에서 고쳐졌다. 정규화는 한 번에 맞히기 어려운 코드라는 뜻이다 — 직접 짜지 말고 플랫폼의 함수를 쓴다.

### 3. 심볼릭 링크와 검사 뒤의 틈 — 글자로는 안인데 실제로는 밖

- 정규화는 문자열만 본다. JDK 문서는 `normalize`가 "does not access the file system"이라고 적고, `..` 앞의 이름이 심볼릭 링크이면 결과가 원래 경로와 다른 파일을 가리킬 수 있다고 덧붙인다. 심볼릭 링크는 경로 문자열을 내용으로 가진 파일이다([os/21-files-and-descriptors](../../os/21-files-and-descriptors/2-summary.md)).
- 기준 폴더 안에 밖을 가리키는 링크가 있으면 `link/passwd.txt`는 글자로는 안이고 실제로는 밖이다. CWE-59는 이것을 파일 이름이 "a link or shortcut that resolves to an unintended resource"를 가리키는 것을 막지 못한 약점으로 정의한다.
- 링크를 풀어서 견주면 지금 있는 링크는 잡힌다. Java의 `toRealPath`는 기본으로 심볼릭 링크를 최종 대상까지 푼다. 다만 파일이 있어야 하므로 새로 만들 파일에는 부모 폴더에 쓴다.
- 그래도 **검사와 열기 사이**가 남는다. 공격자가 그 폴더에 쓸 수 있으면 검사 뒤에 경로의 한 조각을 링크로 바꿀 수 있다. Go 블로그 "Traversal-resistant file APIs"가 이 경쟁을 TOCTOU(time-of-check/time-of-use)로 설명한다. 검사와 사용이 떨어져 생기는 경쟁 일반은 [os/15-race-conditions](../../os/15-race-conditions/2-summary.md).
- 틈을 없애려면 **여는 순간에 범위를 강제하는** API를 쓴다.
  - 리눅스 `openat2(2)`의 `RESOLVE_BENEATH`(리눅스 5.6부터): 해석 도중 한 조각이라도 `dirfd` 폴더의 후손이 아니면 실패한다. 절대 경로와 절대 심볼릭 링크도 거절하고, 벗어남을 잡으면 `EXDEV`를 돌려준다.
  - Go의 `os.Root`(1.24부터): 폴더 하나를 열어 두고 그 아래만 접근한다. 문서는 이름의 어느 조각이든 루트 밖을 가리키면 오류를 돌려주고, 심볼릭 링크는 따라가되 루트 밖을 가리킬 수 없다고 적는다. bind mount · `/proc`의 특수 파일 · 장치 파일까지 막지는 않는다는 것도 적혀 있다.
  - 이런 API가 없으면 조건을 좁힌다. 믿지 못하는 쪽이 파일이나 링크를 만들 수 있는 폴더를 경로로 열지 않는다(OWASP Path Traversal Prevention Cheat Sheet).

### 실험: 경로 검사 세 가지와 여는 순간에 막는 API

(실험, Ubuntu 24.04.5 · 리눅스 7.0.0 · JDK 21.0.5 temurin · Go 1.27.1, 2026-12-31 — 작업 폴더 `<W>` 아래에 `files/report.txt` · `files-secret/secret.txt` · `outside/passwd.txt`와 링크 `files/link -> ../outside`를 만들었다. 기준 폴더는 `<W>/files`다. 표의 세 칸은 `resolve` · `normalize`한 경로를 문자열 `startsWith` · `Path.startsWith` · `toRealPath` 뒤의 `Path.startsWith`로 견준 결과다)

```text
--- 검사 없이 base.resolve(name) 을 읽음
download?name=report.txt -> ok
download?name=../outside/passwd.txt -> root
download?name=link/passwd.txt -> root
--- 검사 세 가지
입력                           resolve+normalize              문자열    Path   real
report.txt                   <W>/files/report.txt           true   true   true
a/../report.txt              <W>/files/report.txt           true   true   true
../outside/passwd.txt        <W>/outside/passwd.txt         false  false  false
<W>/outside/passwd.txt       <W>/outside/passwd.txt         false  false  false
../files-secret/secret.txt   <W>/files-secret/secret.txt    true   false  false
link/passwd.txt              <W>/files/link/passwd.txt      true   true   false
--- Go os.OpenRoot("<W>/files") 로 같은 이름을 엶
report.txt               IsLocal=true  열림
a/../report.txt          IsLocal=true  열림
../outside/passwd.txt    IsLocal=false 오류: openat ../outside/passwd.txt: path escapes from parent
/etc/hostname            IsLocal=false 오류: openat /etc/hostname: path escapes from parent
link/passwd.txt          IsLocal=true  오류: openat link/passwd.txt: path escapes from parent
```

- 관찰 1: 검사가 없으면 `../`와 링크 둘 다로 기준 폴더 밖의 파일이 읽혔다. 넷째 줄은 절대 경로를 넣은 것이고 `resolve`의 결과에서 기준 폴더가 사라졌다.
- 관찰 2: 문자열 비교는 이름이 같은 글자로 시작하는 이웃 폴더 `files-secret`을 통과시켰다. `Path.startsWith`는 막았다.
- 관찰 3: 링크를 거친 경로는 정규화한 글자로는 안이어서 `Path.startsWith`도 통과했다. `toRealPath`로 푼 뒤에야 밖으로 판정됐다. `os.Root`는 세 경우를 여는 순간에 거절했다. 글자만 보는 `filepath.IsLocal`은 링크를 `true`로 봤다 — 문서가 말하는 "purely lexical"의 한계다.

### 4. zip slip — 압축 파일 안의 이름도 입력이다

- *zip slip*: 압축 파일의 항목 이름에 `../../evil.sh` 같은 경로를 넣어, 푸는 코드가 대상 폴더 밖에 파일을 쓰게 하는 공격. Snyk 보안 팀이 찾아 2018-06-05에 공개했다. 공개 글은 영향을 받는 형식으로 `tar` · `jar` · `war` · `cpio` · `apk` · `rar` · `7z`를 든다.
- 구조는 2절과 같고 입력이 들어오는 길만 다르다. 요청 파라미터는 의심하면서, 올라온 압축 파일 **안에 적힌 이름**은 파일의 일부라고 여겨 그대로 `new File(destinationDir, e.getName())`에 넣는다. 같은 글은 이 꼴이 Java에서 특히 흔했던 까닭을 압축 파일을 높은 수준에서 다루는 중앙 라이브러리가 없어 손으로 짠 코드 조각이 돌아다녔기 때문이라고 적는다.
- 쓰기라서 피해가 크다. 덮어쓴 것이 설정 파일이나 실행되는 스크립트이면 원격 명령 실행으로 이어진다(같은 글: "typically resulting in remote command execution").
- 항목은 파일만이 아니다. 압축 파일은 심볼릭 링크와 하드 링크 항목도 담을 수 있고, 밖을 가리키는 링크를 먼저 풀면 뒤의 항목이 그 링크를 거쳐 밖에 써진다(Cheat Sheet "Archive Extraction").
- 라이브러리마다 기본값이 다르다. 쓰는 것의 기본값을 확인한다.
  - Python `zipfile`: 문서에 따르면 `extract`는 절대 경로의 앞머리를 떼고 항목 이름의 `..` 조각을 전부 없앤다("will be removed").
  - Python `tarfile`: 3.12에 추출 필터가 들어왔다. 3.12에서 필터를 주지 않으면 `DeprecationWarning`을 내고 옛 동작(`fully_trusted`)으로 풀고, 3.14부터 기본값이 `data` 필터다. `data` 필터는 대상 폴더 밖으로 나가는 이름과 링크를 거절한다.
  - Go `archive/zip`: 항목 이름을 그대로 돌려준다. `GODEBUG=zipinsecurepath=0`을 주면 로컬이 아닌 이름이 있을 때 `ErrInsecurePath`를 돌려주고, 문서는 "A future version of Go may introduce this behavior by default"라고 적는다.
- 푼 뒤의 **크기**도 입력이다. CWE-409는 압축률이 매우 높은 입력을 다루지 못하는 약점이다(압축 폭탄 — [28-dos-and-abuse](../28-dos-and-abuse/2-summary.md)가 한 줄로 든 것). OWASP File Upload Cheat Sheet는 크기 상한을 "after file decompression" 기준으로 보라고 적는다. 항목이 적어 둔 크기를 믿지 말고 푸는 동안 센다. 압축률이 왜 그렇게 높아질 수 있는지는 [algorithm/33-lossless-compression-lz77-huffman](../../algorithm/33-lossless-compression-lz77-huffman/2-summary.md).

### 실험: 같은 압축 파일을 다섯 방법으로 푼다

(실험, 같은 환경 · Python 3.12.3 · UnZip 6.00, 2026-12-31 — 항목이 `readme.txt`와 `../../evil.txt` 둘인 `slip.zip` · `slip.tar`를 만들어 `app/uploads/job1`에 풀었다. 방법마다 오류 줄과 푼 뒤에 `app` 아래에 생긴 파일을 줄여 옮겼다)

```text
--- Java: dest.resolve(entry.getName()) 에 그대로 씀
app/evil.txt   app/uploads/job1/readme.txt
--- Java: resolve · normalize 뒤 target.startsWith(dest) 를 검사
java.io.IOException: 항목이 대상 폴더를 벗어남: ../../evil.txt
app/uploads/job1/readme.txt
--- Python zipfile.extractall
app/uploads/job1/evil.txt   app/uploads/job1/readme.txt
--- Python tarfile.extractall (필터 없음)
DeprecationWarning: Python 3.14 will, by default, filter extracted tar archives and reject files or modify their metadata. Use the filter argument to control this behavior.
app/evil.txt   app/uploads/job1/readme.txt
--- Python tarfile.extractall(filter='data')
tarfile.OutsideDestinationError: '../../evil.txt' would be extracted to '<W>/w/app/evil.txt', which is outside the destination
app/uploads/job1/readme.txt
--- Go zip.OpenReader (go1.27.1 기본값)                오류: <nil>
--- Go zip.OpenReader (GODEBUG=zipinsecurepath=0)     오류: zip: insecure file path
```

- 관찰 1: 검사 없는 Java 코드와 필터 없는 `tarfile`(3.12.3)은 `uploads` 폴더 두 단 위에 파일을 썼다. 같은 이름을 `zipfile`은 `..`을 떼어 대상 폴더 안에 썼다. 명령줄 `unzip`도 `skipped "../" path component(s)` 경고와 함께 안에 썼다.
- 관찰 2: 검사를 넣은 Java 코드는 둘째 항목에서 멈췄지만 **첫 항목은 이미 써진 뒤**였다. 절반만 풀린 폴더가 남는다. 임시 폴더에 풀고 끝까지 성공한 뒤에 옮기거나, 쓰기 전에 항목 이름을 먼저 전부 검사한다.
- 압축 폭탄도 돌려 봤다. 0으로 채운 1GiB짜리 항목 하나를 가진 zip은 1,043,774바이트였다(약 1,029배). 푸는 동안 바이트를 세어 10MiB를 넘는 순간 멈추는 코드는 나머지를 풀지 않고 끝났다.

### 5. 업로드 검증 — 이름 · 형식 · 크기 · 저장 위치

- CWE-434의 정의는 "The product allows the upload or transfer of dangerous file types that are automatically processed within its environment"다. 위험은 올라온 것 자체보다 **그 뒤에 누가 그것을 자동으로 처리하는가**에 있다.
- OWASP File Upload Cheat Sheet가 드는 위협 가운데 이 글이 다루는 것을 처리하는 쪽으로 나누면 셋이다(문서는 피싱에 쓰는 파일과 불법 콘텐츠도 든다). 서버가 실행하거나 파서에 넣는다(웹 서버가 스크립트로 실행 · 이미지 처리기의 취약점 · [23](../23-deserialization-and-parser-attacks/2-summary.md)의 XXE). 서버의 저장 공간을 망가뜨린다(압축 폭탄과 큰 파일로 채우기 · 기존 파일 덮어쓰기). 다른 사용자의 브라우저가 실행한다(6절).
- 검증할 것은 요청에 실려 온 네 가지이고, **넷 다 보내는 쪽이 정한 값**이다.

| 요청에 실려 온 것 | 믿을 수 없는 까닭 | 서버가 하는 일 |
|---|---|---|
| 파일 이름(`filename`) | 경로와 특수 문자를 담을 수 있다 | 저장 이름은 서버가 만든다. 원래 이름은 표시용으로만 따로 적는다 |
| 확장자 | 이름의 일부다 | 디코드한 뒤 허용 목록과 견준다 |
| 부분의 `Content-Type` | 클라이언트가 적은 헤더다 | 참고만 하고, 내려줄 형식은 서버가 정한다 |
| 내용과 크기 | 첫 바이트만 맞춘 파일 · 압축 폭탄 | 그 형식으로 실제로 읽어 보고, 읽으면서 크기를 센다 |

- 파일 이름: `multipart/form-data`를 정한 RFC 7578 4.2절은 받는 쪽에게 "do not use the file name blindly"라고 하고 이름에 든 폴더 경로 정보를 쓰지 말라고 적는다. Spring의 `MultipartFile.getOriginalFilename` 문서도 이 이름이 클라이언트가 준 것이고 `..` 같은 문자를 담을 수 있다며 "Preferably generate a unique one and save this one somewhere for reference"라고 권한다. 브라우저 쪽의 `accept` 속성이 서버 검증을 대신하지 못한다는 것은 [html/syntax/31-file-upload](../../../languages/html/syntax/31-file-upload/2-summary.md)가 다뤘다.
- 확장자: Cheat Sheet는 업무에 필요한 확장자만 **허용 목록**으로 두라고 하고, 금지 목록은 그것만으로는 약하다고 적는다. 알려진 우회로 이중 확장자(`.jpg.php`) · 널 바이트(`.php%00.jpg`) · 대소문자(`.pHp`) · 같은 해석기에 이어지는 다른 확장자(`.phtml` · `.jspx`)를 든다. CWE-434는 일부 웹 서버가 안쪽 확장자로 처리해 `filename.php.gif`가 PHP 해석기로 가는 예를 든다.
- 부분의 `Content-Type`과 내용: 같은 문서는 이 헤더가 "provided by the user, and as such cannot be trusted, as it is trivial to spoof"라고 적는다. 실수로 잘못 올린 것을 일찍 거르는 데에만 쓴다. 파일 시그니처(첫 바이트) 검사는 "should not be used on its own"이다. 이미지는 디코드한 뒤 허용한 형식으로 **다시 인코드**하라고 권한다. 다만 같은 문단은 다시 쓴다고 악성 내용이 전부 없어진다는 보장은 없고 이미지 처리기 자체가 믿지 못할 입력을 받는다고 덧붙인다 — 라이브러리를 최신으로 두고 자원 한도를 건다.
- 크기: 요청이 다 올라오기 전에 끊어야 한다. Spring Boot 4.2.1의 `MultipartProperties`는 `spring.servlet.multipart.max-file-size`의 기본값이 1MB, `max-request-size`가 10MB다. 프록시의 본문 한도와 413 응답은 [network/42](../../network/42-large-file-upload-patterns/2-summary.md)가 다뤘다.
- 저장 위치: Cheat Sheet의 우선순위는 **다른 호스트** → 웹 루트 밖 → 웹 루트 안(쓰기 권한만)이다. 웹 루트 안에 두면 올린 파일의 URL을 요청하는 것만으로 서버가 그것을 스크립트로 실행할 수 있고, `.htaccess` · `web.config` 같은 설정 파일이 올라와 그 폴더의 처리 방식을 바꿀 수 있다. 공개해야 하면 식별자를 파일로 이어 주는 핸들러를 거친다. 오브젝트 스토리지에 직접 올리게 하는 presigned URL도 "다른 호스트"의 한 꼴이다(network/42).

### 실험: 확장자 · 첫 바이트 · 디코드가 거르는 것

(실험, 같은 환경, 2026-12-31 — 이름이 모두 `.gif`로 끝나는 파일 넷을 만들었다. `real.gif`는 1×1 GIF, `page.gif`는 HTML 문서, `header-only.gif`는 `GIF89a` 여섯 글자 뒤에 `<script>`, `polyglot.gif`는 멀쩡한 GIF 뒤에 `<script>`를 붙인 것이다. 칸은 `Files.probeContentType` · `URLConnection.guessContentTypeFromStream` · `ImageIO.read` · PNG로 다시 쓴 결과다)

```text
파일               크기     확장자로         첫 바이트로       디코드        다시 쓴 뒤 <script
real.gif         37     image/gif    image/gif    1x1        없음(85바이트)
page.gif         52     image/gif    text/html    실패(null)   -
header-only.gif  43     image/gif    image/gif    실패(IIOException) -
polyglot.gif     74     image/gif    image/gif    1x1        없음(85바이트)
```

- 관찰 1: 확장자 검사는 넷을 구분하지 못했다. 첫 바이트 검사는 HTML 문서 하나만 걸렀고, 여섯 글자만 맞춘 파일을 통과시켰다.
- 관찰 2: 디코드는 이미지가 아닌 둘을 걸렀다. 그래도 GIF 뒤에 스크립트를 붙인 파일은 "멀쩡한 이미지"로 읽혔다 — 한 파일이 두 형식으로 읽히는 꼴이다. 다시 인코드한 결과에는 뒤에 붙은 바이트가 없었다. 원본을 그대로 저장하지 않고 다시 쓴 것을 저장하면 붙어 온 내용이 떨어진다.

### 6. 내용 추측(sniffing) — 내려줄 때의 형식을 누가 정하나

- *내용 추측(MIME sniffing)*: 브라우저가 `Content-Type` 헤더 대신(또는 함께) 응답의 내용을 보고 형식을 정하는 동작. RFC 9110 8.3절은 이것이 "might expose the user to additional security risks"라고 적는다.
- WHATWG MIME Sniffing 표준의 들머리가 이 절의 문제를 그대로 적는다. 문제가 가장 심한 때는 정직한 서버가 "allows potentially malicious users to upload their own files and then serves the contents of those files with a low-privilege MIME type"일 때다. 서버는 이미지라고 믿고 내려주는데 브라우저가 HTML로 읽으면, 그 안의 스크립트가 **서버의 출처**에서 실행된다. 결과는 저장형 XSS다([19-xss-and-csp](../19-xss-and-csp/2-summary.md)).
- 표준의 알고리즘(7절)은 추측의 범위를 좁혀 뒀다. 차례는 이렇다.
  - 준 형식이 HTML · XML이면 그대로 따른다.
  - 준 형식이 **없거나** `unknown/unknown` · `application/unknown` · `*/*`이면 내용을 본다. 이때 `<!DOCTYPE HTML` · `<HTML` · `<SCRIPT` 같은 패턴이면 `text/html`이 될 수 있다. no-sniff 플래그가 서 있으면 이 "스크립트가 되는 형식"으로는 추측하지 않는다.
  - 그 밖에는 no-sniff 플래그가 서 있으면 준 형식을 따른다. 아니면 `text/plain`의 일부 값은 글인지 바이너리인지만 다시 보고, 이미지 · 오디오 · 비디오는 그 안에서만 종류를 다시 맞춘다.
- 여기서 위험한 응답 둘이 나온다. **`Content-Type`이 없는 응답**과, 서버가 올린 쪽이 적어 준 형식을 저장해 뒀다가 **그대로 내려주는 `text/html`** 이다.
- 서버가 할 일은 내려줄 때의 형식을 **스스로 정하는** 것이다.
  - `Content-Type`은 서버의 허용 목록에서 고른 값으로 늘 붙인다.
  - `X-Content-Type-Options: nosniff`를 붙인다. Fetch 표준 3.6절에서 이 헤더는 스크립트 · 스타일로 쓰려는 응답의 형식이 맞지 않으면 막는다([31-security-misconfiguration-and-hardening](../31-security-misconfiguration-and-hardening/2-summary.md)의 6절).
  - 화면에 보여 줄 까닭이 없는 파일은 `Content-Disposition: attachment`로 내려준다. RFC 6266 4.2절에서 이 값은 응답을 형식대로 처리하지 말고 저장하게 하라는 뜻이다.
  - 사용자 파일은 **다른 출처**에서 내려준다. 추측이 틀리거나 형식 판정에 실수가 있어도 스크립트가 앱의 출처에서 돌지 않는다. 출처가 무엇을 나누는지는 [21-same-origin-and-cors](../21-same-origin-and-cors/2-summary.md).

### 실험: 같은 바이트를 헤더만 바꿔 내려준다

(실험, 같은 환경 · Google Chrome 159.0.8154.58 headless · Python 3.12.3의 `http.server`, 2026-12-31 — 5절의 `page.gif`(HTML 문서)와 `polyglot.gif`를 응답 헤더만 바꿔 내려주고, Chrome으로 그 주소를 열어 `--dump-dom`의 결과에서 스크립트가 제목을 바꿨는지 봤다. 아래는 그 결과를 표로 옮긴 것이다)

```text
응답 헤더                                         page.gif              polyglot.gif
Content-Type 없음                                 스크립트 실행됨          실행 안 됨(이미지로 열림)
Content-Type 없음 + X-Content-Type-Options: nosniff 실행 안 됨(글로 보임)    -
Content-Type: text/plain                         실행 안 됨(글로 보임)    -
Content-Type: image/gif                          실행 안 됨              실행 안 됨(이미지로 열림)
Content-Type: application/octet-stream           문서 없음(빈 출력)       -
Content-Type: text/html                          스크립트 실행됨          스크립트 실행됨
Content-Type: text/html + Content-Disposition: attachment  문서 없음(빈 출력)  -
```

- 관찰 1: 같은 HTML 바이트가 `Content-Type`이 없을 때에는 실행됐고, `text/plain`이나 `image/gif`를 붙였을 때에는 실행되지 않았다. 표준의 차례와 같다.
- 관찰 2: `Content-Type`이 없어도 `nosniff`가 있으면 실행되지 않았다. 표준은 no-sniff 플래그를 언제 세울지를 브라우저에 맡기고, 이 Chrome은 이 헤더에서 HTML로 추측하지 않았다.
- 관찰 3: 5절의 검사를 전부 통과한 `polyglot.gif`도 `text/html`로 내려주자 실행됐다. 올릴 때의 검사가 맞았어도 **내려줄 때의 헤더**가 틀리면 뚫린다. `attachment`를 붙이자 `text/html`이어도 문서가 만들어지지 않았다.

### 7. 오픈 리다이렉트 — 돌아갈 주소를 입력으로 받는다

- *오픈 리다이렉트(open redirect)*: CWE-601의 정의로 "The web application accepts a user-controlled input that specifies a link to an external site, and uses that link in a redirect". 로그인 뒤에 원래 보던 화면으로 돌려보내는 `?next=` · `?returnUrl=` 파라미터가 대표적인 자리다.
- 서버의 파일이나 데이터는 건드리지 않는다. 피해는 **사이트의 이름에 대한 믿음**이 쓰이는 것이다. CWE-601은 링크의 서버 이름이 원래 사이트와 같아서 "phishing attempts can appear more trustworthy"라고 적는다. 사용자는 주소 앞부분의 도메인을 보고 누르고, 로그인 뒤에 똑같이 생긴 가짜 로그인 화면으로 넘어간다(ASP.NET Core 문서의 시나리오).
- 다른 공격의 발판도 된다. 인가 서버가 `redirect_uri`를 느슨하게 견주면 열린 리다이렉터를 거쳐 인가 코드가 새고([14-oauth2-and-oidc](../14-oauth2-and-oidc/2-summary.md)의 장애 1), 서버가 리다이렉트를 따라가면 허용 목록을 통과한 주소가 내부로 이어진다([22-ssrf](../22-ssrf/2-summary.md)의 4절).
- "내 사이트 안으로만"을 문자열로 검사하면 2절과 같은 일이 생긴다. 검사는 글자를 보고 브라우저는 URL로 **해석**한다.
  - `Location`의 값은 URI 참조이고 상대 참조이면 요청한 주소를 기준으로 풀린다(RFC 9110 10.2.2절). 슬래시 둘로 시작하는 상대 참조는 호스트부터 다시 적는 꼴이다(RFC 3986 4.2절의 network-path reference). `//evil.example/x`는 `/`로 시작하지만 다른 호스트다.
  - 브라우저가 따르는 WHATWG URL 표준은 `http` · `https` 같은 스킴에서 `\`를 `/`처럼 다루고, 파싱 전에 입력에서 탭과 줄바꿈을 지운다("Remove all ASCII tab or newline from input"). `/\evil.example`과 `/<탭>/evil.example`도 다른 호스트가 된다.
  - 앞부분 비교는 `https://shop.example.evil.example`(더 긴 호스트)과 `https://shop.example@evil.example`(`@` 앞은 사용자 정보)을 통과시킨다.
- OWASP Cheat Sheet의 방어 차례는 1절과 같다. 리다이렉트를 쓰지 않는다 → 목적지를 입력으로 받지 않는다 → 짧은 이름이나 ID를 받아 서버가 가진 주소로 바꾼다 → 받아야 하면 파싱한 스킴 · 호스트 · 포트를 허용 목록과 견준다("Do not use raw prefix or suffix matching"). 사이트 안의 경로만 받는 경우에는 프레임워크의 도우미를 쓴다 — ASP.NET Core의 `LocalRedirect`는 로컬이 아닌 URL에 예외를 던진다.

### 실험: 검사 문자열과 브라우저가 가는 곳

(실험, 같은 환경 · Node.js 18.19.1의 WHATWG `URL` · Chrome 159 headless, 2026-12-31 — 위 표는 입력을 `new URL(입력, 'https://shop.example/login')`으로 풀어 본 것이다. 아래는 `next`가 `/`로 시작하면 그대로 `Location`에 싣는 로컬 서버(18341)를 Chrome으로 열어, 다른 포트의 서버(18342)에 도착했는지를 본 것이다. 도착한 페이지의 제목만 옮겼고 줄은 골라 실었다)

```text
입력                                     /로 시작    접두 비교    브라우저가 가는 곳(WHATWG URL)
"/orders/42"                             true       false      https://shop.example/orders/42
"//evil.example/x"                       true       false      https://evil.example/x
"/\\evil.example/x"                      true       false      https://evil.example/x
"/\t/evil.example/x"                     true       false      https://evil.example/x
"https://shop.example.evil.example/x"    false      true       https://shop.example.evil.example/x
"https://shop.example@evil.example/x"    false      true       https://evil.example/x
"/%2f%2fevil.example/x"                  true       false      https://shop.example/%2f%2fevil.example/x

18341 next=/orders/42                   -> HOME-OF-SHOP
18341 next=//localhost:18342/x          -> LANDED-ON-OTHER-HOST
18341 next=/%5Clocalhost:18342/x        -> LANDED-ON-OTHER-HOST
18341 next=/%09/localhost:18342/x       -> LANDED-ON-OTHER-HOST
```

- 관찰 1: "`/`로 시작"을 통과한 입력 셋이 다른 호스트로 갔고, 접두 비교를 통과한 둘도 다른 호스트였다. Chrome은 서버가 보낸 `Location: /\localhost:18342/x`를 따라 다른 서버에 도착했다.
- 관찰 2: 퍼센트 인코딩된 `%2f%2f`는 경로로 남았다. 서버가 파라미터를 한 번 디코드한 값(`//…` · `/\…`)이 `Location`에 실릴 때가 문제다.
- 관찰 3: Java의 `java.net.URI`는 `//evil.example/x`의 호스트를 `evil.example`로 읽었지만 `/\evil.example/x`와 탭이 든 입력에는 `URISyntaxException`을 던졌다. 검사하는 파서가 브라우저와 다르게 읽는다는 뜻이다. 예외를 "호스트 없음"으로 처리해 통과시키면 뚫린다 — 못 읽는 입력은 거절한다.
- 같은 서버에 "`/`로 시작하고, `//`로 시작하지 않고, `\`와 제어 문자가 없다"는 검사를 넣자 넷 가운데 뒤의 셋이 `/`로 돌아갔다(적용 5의 코드와 같은 규칙).

## 쓰이는 자료구조·알고리즘

- **스택으로 하는 경로 정규화** — 경로를 조각으로 나눠 쌓고 `..`에서 하나를 꺼낸다. RFC 3986 5.2.4절의 `remove_dot_segments`도 입력 버퍼와 출력 버퍼 둘로 같은 일을 한다. [data-structure/03-stack](../../data-structure/03-stack/2-summary.md) · [data-structure/33-filesystem](../../data-structure/33-filesystem/2-summary.md).
- **조각 단위의 접두 판정** — "기준 폴더 안인가"는 문자열의 접두가 아니라 조각 배열의 접두다. 폴더 구조가 트리이므로 "기준 노드의 후손인가"를 묻는 것과 같다([data-structure/09-trie](../../data-structure/09-trie/2-summary.md)의 접두 탐색과 같은 꼴).
- **허용 목록(집합)과 맵** — 확장자 → 내려줄 `Content-Type`의 맵, 돌아갈 곳의 이름 → 주소의 맵. 입력은 키로만 쓰이고 값은 서버가 가진 것이다. [data-structure/05-hashmap](../../data-structure/05-hashmap/2-summary.md).
- **패턴과 마스크로 하는 시그니처 판정** — MIME Sniffing 표준은 응답의 앞 바이트를 (패턴 · 마스크 · 건너뛸 앞 바이트) 표와 견준다. 앞부분만 보므로 뒤에 붙은 내용은 판정에 들지 않는다.

## 적용 — 풀어나가는 법

### 1. 순서 — 이름을 없애고, 남은 이름은 해석한 뒤에 검사한다

1. **입력이 이름으로 쓰이는 곳을 찾는다.** 요청 값이 `Path` · `File` · 압축 해제 · 응답의 `Content-Type` · `Location`으로 들어가는 줄을 검색한다.
2. **이름을 식별자로 바꿀 수 있는지 본다.** 파일은 서버가 만든 ID로, 돌아갈 곳은 고정된 목록의 키로 바꾼다.
3. 남은 곳에는 **해석한 결과의 검사**를 넣는다(2 ~ 5절의 코드).
4. **피해 범위를 줄인다.** 업로드 폴더는 웹 루트 밖에 두고, 프로세스의 계정이 쓸 수 있는 폴더를 좁힌다([os/40-users-permissions-and-capabilities](../../os/40-users-permissions-and-capabilities/2-summary.md)).
5. **공격 입력을 테스트에 고정한다.** `../` · 절대 경로 · 이웃 폴더 이름 · 링크 · `//host` · `/\host`를 넣는다.

### 2. 내려받기 — 경로를 검사하는 코드

```java
// 실험에서 돌린 코드: 안의 두 이름만 통과하고 ../ · 이웃 폴더 · 링크 · 절대 경로는 예외가 났다
static Path resolveInside(Path base, String name) throws IOException {
    Path realBase = base.toRealPath();
    Path target = realBase.resolve(name).normalize();
    if (!target.startsWith(realBase)) {                 // 조각 단위 비교
        throw new SecurityException("기준 폴더 밖");
    }
    Path real = target.toRealPath();                    // 있는 파일이면 링크까지 푼다
    if (!real.startsWith(realBase)) {
        throw new SecurityException("링크가 기준 폴더 밖을 가리킴");
    }
    return real;                                        // 검사한 경로를 그대로 쓴다
}
```

- 더 나은 꼴은 `name`을 받지 않는 것이다. 요청은 ID를 주고, 서버는 ID로 저장 이름과 `Content-Type`을 찾는다. 이때 "이 사용자가 이 ID를 봐도 되는가"는 따로 검사한다([16-identifiers-and-enumeration](../16-identifiers-and-enumeration/2-summary.md)). 이 코드는 검사와 열기 사이의 틈을 닫지 못한다. 남이 쓸 수 있는 폴더라면 3절의 `openat2` · `os.Root` 계열을 쓴다.

### 3. 압축 풀기 — 항목마다 검사하고 양을 센다

```java
// 실험에서 돌린 코드: 벗어나는 항목 · 10MiB를 넘는 항목 · 100개를 넘는 항목 수에서 예외가 났다
static void unzip(InputStream zip, Path dest, long maxTotalBytes, int maxEntries) throws IOException {
    Path base = dest.toAbsolutePath().normalize();
    long total = 0; int count = 0;
    byte[] buf = new byte[64 * 1024];
    try (ZipInputStream in = new ZipInputStream(zip)) {
        for (ZipEntry e; (e = in.getNextEntry()) != null; ) {
            if (++count > maxEntries) throw new IOException("항목 수 상한 초과");
            Path target = base.resolve(e.getName()).normalize();
            if (!target.startsWith(base)) throw new IOException("항목이 대상 폴더를 벗어남: " + e.getName());
            if (e.isDirectory()) { Files.createDirectories(target); continue; }
            Files.createDirectories(target.getParent());
            try (OutputStream out = Files.newOutputStream(target)) {
                for (int n; (n = in.read(buf)) > 0; ) {
                    if ((total += n) > maxTotalBytes) throw new IOException("푼 크기 상한 초과");
                    out.write(buf, 0, n);
                }
            }
        }
    }
}
```

- `dest`는 요청마다 새로 만든 빈 임시 폴더로 둔다. 도중에 실패하면 폴더째 지우고, 끝까지 성공한 뒤에만 쓸 자리로 옮긴다. 이 함수도 예외가 나기 전까지 쓴 것은 남긴다 — 상한을 넘은 실행 뒤 폴더에 약 10MiB가 남아 있었다.
- 링크 항목을 만들어 주는 라이브러리나 형식(tar)을 쓰면 링크 항목을 거절한다. Python이면 `extractall(dest, filter='data')`를 명시하고, 2025년 6월의 `tarfile` 보안 수정이 든 판을 쓴다 — 그 전의 판은 꾸민 압축 파일이 필터를 지나칠 수 있다(OWASP Path Traversal Prevention Cheat Sheet).

### 4. 업로드 받기 — 저장 이름과 형식을 서버가 정한다

```java
// 실험에서 돌린 코드: ../../real.gif 도 UUID 이름으로 저장됐고, page.gif · .gif.html · 3MiB 파일은 거절됐다
static final long MAX_BYTES = 2 * 1024 * 1024;
static final Map<String, String> ALLOWED = Map.of("png", "image/png", "gif", "image/gif", "jpg", "image/jpeg");

static Stored store(Path uploadDir, InputStream body, String clientName) throws IOException {
    String ext = clientName.substring(clientName.lastIndexOf('.') + 1).toLowerCase(Locale.ROOT);
    if (!ALLOWED.containsKey(ext)) throw new IOException("허용하지 않는 확장자");
    byte[] bytes = body.readNBytes((int) MAX_BYTES + 1);          // 상한보다 1바이트 더 읽어 초과를 안다
    if (bytes.length > MAX_BYTES) throw new IOException("크기 상한 초과");
    BufferedImage image = ImageIO.read(new ByteArrayInputStream(bytes));
    if (image == null) throw new IOException("이미지로 읽히지 않음");
    String id = UUID.randomUUID().toString();                     // 저장 이름은 입력과 무관하다
    try (OutputStream out = Files.newOutputStream(uploadDir.resolve(id), StandardOpenOption.CREATE_NEW)) {
        ImageIO.write(image, "png", out);                         // 원본이 아니라 다시 쓴 것을 저장한다
    }
    return new Stored(id, "image/png", clientName);               // 원래 이름은 표시용으로만 DB에
}
```

- 이 코드는 바이트만 세고 **픽셀 수는 세지 않는다.** 30000×30000 한 색 PNG는 874,852바이트라 2MB 상한을 통과했지만, 디코드하자 힙 512MB의 JVM에서 `OutOfMemoryError`가 났다(실험). 디코드하기 전에 헤더의 가로 · 세로를 읽어 상한과 견준다(`ImageReader.getWidth` · `getHeight`).
- `uploadDir`는 웹 서버가 정적 파일로 내주지 않는 곳이다. 내려줄 때에는 ID로 찾은 `Stored`의 형식으로 아래 헤더를 붙인다.

```text
Content-Type: image/png                      (저장할 때 서버가 정한 값)
X-Content-Type-Options: nosniff
Content-Disposition: attachment; filename="…"  (화면에 보여 줄 필요가 없는 형식이면)
```

- 프레임워크의 한도도 함께 둔다. Spring Boot라면 `spring.servlet.multipart.max-file-size` · `max-request-size`를 업무에 맞게 정한다. 코드의 상한은 한도 설정이 빠졌을 때의 둘째 층이다.

### 5. 돌아갈 주소 — 사이트 안의 경로만 받는다

```java
// 실험에서 돌린 코드: 7절 실험의 입력 가운데 다른 호스트로 가는 다섯은 "/" 가 됐고, 사이트 안에 남는 둘은 그대로 나왔다
static String safeNext(String next) {
    if (next == null || !next.startsWith("/") || next.startsWith("//")) return "/";
    for (int i = 0; i < next.length(); i++) {
        char c = next.charAt(i);
        if (c == '\\' || c < 0x20 || c == 0x7f) return "/";       // 브라우저가 / 로 읽거나 지우는 글자
    }
    return next;
}
```

- 이 함수는 **디코드가 끝난 값**에 한 번만 쓴다. 검사한 뒤에 다시 디코드하거나 다른 문자열과 이어 붙이지 않는다. 밖의 주소로 보내야 하는 기능(제휴 사이트 이동 등)은 주소가 아니라 키를 받는다. `?to=partner-a`를 받아 서버의 맵에서 주소를 찾고, 없는 키는 거절한다.

## 장애 시나리오와 대처

### 1. 내려받기 API로 서버의 설정 파일이 나간다

- **현상**: 밖의 누군가가 DB 접속 정보를 알고 있다.
- **보이는 형태**: 접근 로그에 `GET /download?name=..%2f..%2fconfig%2fapplication.yml`의 200 응답. 응답 크기가 평소의 첨부 파일과 다르다.
- **원인**: `base.resolve(name)`의 결과를 검사 없이 읽었다. `../`가 기준 폴더를 벗어났다. 프로세스의 계정이 설정 파일을 읽을 수 있었다.
- **대처**: 이름 대신 ID로 찾게 바꾼다. 당장은 합치고 정규화한 경로를 조각 단위로 검사한다(적용 2). 나간 값은 새 값으로 바꾼다. 같은 파라미터의 과거 요청을 로그에서 찾아 무엇이 더 나갔는지 센다.

### 2. 올라온 압축 파일을 푼 뒤 배포 스크립트가 바뀌었다

- **현상**: 다음 배포에서 낯선 명령이 실행됐다.
- **보이는 형태**: 업로드 작업 폴더 밖의 파일 수정 시각이 업로드 시각과 같다. 압축 파일의 항목 목록에 `../`로 시작하는 이름이 있다.
- **원인**: 항목 이름을 대상 폴더에 그대로 붙여 썼다(zip slip). 푸는 프로세스가 그 스크립트에 쓸 권한을 갖고 있었다.
- **대처**: 항목마다 대상 폴더 안인지 검사하고 링크 항목을 거절한다(적용 3). 라이브러리의 안전한 추출 방식을 명시한다. 푸는 일은 쓸 수 있는 폴더가 임시 폴더뿐인 계정으로 돌린다.

### 3. 프로필 사진을 연 사용자의 세션이 탈취된다

- **현상**: 특정 사용자의 프로필을 본 사람들의 계정에서 본인이 하지 않은 요청이 나간다.
- **보이는 형태**: 그 "사진"의 URL을 열면 이미지가 아니라 페이지가 뜬다. 응답 헤더에 `Content-Type: text/html`이 있거나 `Content-Type`이 아예 없다.
- **원인**: 서버가 올릴 때 받은 형식을 저장해 그대로 내려줬거나 형식을 붙이지 않았다. 파일이 앱과 같은 출처에서 내려가 스크립트가 앱의 쿠키와 API에 접근했다.
- **대처**: 내려줄 형식을 서버의 허용 목록에서 정하고 `nosniff`를 붙인다. 이미지는 다시 인코드한 것을 저장한다. 사용자 파일을 다른 출처로 옮긴다. 이미 올라온 파일을 같은 검사로 다시 확인한다.

### 4. 확장자를 금지 목록으로 막았는데 서버에서 코드가 실행된다

- **현상**: 업로드 폴더에 올라온 파일의 URL을 요청하자 서버에서 명령이 실행됐다.
- **보이는 형태**: 업로드 폴더에 `shell.pHp` · `a.jpg.php` · `.htaccess` 같은 이름이 있다. 그 URL의 응답이 파일의 내용이 아니라 실행 결과다.
- **원인**: 금지 목록이 대소문자 · 이중 확장자 · 설정 파일을 빠뜨렸다. 파일이 웹 루트 안에 원래 이름으로 저장됐고, 웹 서버가 그 폴더의 파일을 스크립트로 실행하게 설정돼 있었다.
- **대처**: 허용 목록으로 바꾸고 저장 이름을 서버가 만든다. 저장 위치를 웹 루트 밖이나 다른 호스트로 옮긴다. 옮기기 전까지는 그 폴더에서 스크립트 실행과 폴더별 설정 덮어쓰기를 끈다(Apache의 `AllowOverride None` — Cheat Sheet).

### 5. 로그인 링크가 피싱에 쓰인다

- **현상**: 고객이 "회사 주소로 시작하는 링크를 눌렀는데 비밀번호를 두 번 물었다"고 신고한다.
- **보이는 형태**: 접근 로그의 `/login?next=` 값에 `//` · `/\` · `%5C` · `https://`로 시작하는 값이 있다. 그 요청의 응답은 302이고 `Location`이 다른 호스트로 풀린다.
- **원인**: `next`를 "`/`로 시작하는가"나 "내 도메인이 들어 있는가"로만 검사했다. 브라우저의 URL 해석과 검사가 달랐다.
- **대처**: 사이트 안의 경로만 받는 검사로 바꾼다(적용 5). 밖으로 보내는 기능은 키로 바꾼다. 로그에서 같은 꼴의 값을 찾아 쓰인 기간과 대상 주소를 확인하고, 그 주소로 넘어간 사용자의 비밀번호를 바꾸게 한다.

### 6. 작은 압축 파일 하나에 디스크가 찬다

- **현상**: 업로드 처리 서버의 디스크가 가득 차 다른 요청까지 실패한다.
- **보이는 형태**: 올라온 파일은 1MB 남짓인데 작업 폴더에 수 GB짜리 파일이 있다. 애플리케이션 로그에 `No space left on device`.
- **원인**: 크기 상한을 올라온 파일에만 걸었고 푼 뒤의 크기에는 걸지 않았다.
- **대처**: 푸는 동안 바이트와 항목 수를 세어 상한에서 멈춘다(적용 3). 작업 폴더를 용량이 정해진 별도 파일 시스템에 둔다. 압축 파일을 받을 업무상 까닭이 없으면 받지 않는다(Cheat Sheet는 ZIP을 권하지 않는다).

## 핵심 문장

- 네 공격의 뿌리는 하나다. 검사는 사용자가 준 이름의 글자를 보고, 파일 시스템과 브라우저는 그 이름을 끝까지 해석한 결과로 움직인다.
- 첫째 방어는 이름을 받지 않는 것이다. 파일은 서버가 만든 ID로 찾고, 돌아갈 곳은 서버의 목록에서 고른다.
- 경로는 합치고 정규화한 뒤 조각 단위로 기준 폴더와 견준다. 링크와 검사 뒤의 틈까지 막으려면 여는 순간에 범위를 강제하는 API를 쓴다.
- 압축 파일 안의 항목 이름과 푼 뒤의 크기도 입력이다. 항목마다 검사하고 푸는 동안 센다.
- 올라온 파일의 이름 · 확장자 · `Content-Type` · 첫 바이트는 전부 보내는 쪽이 정한다. 저장 이름과 내려줄 형식은 서버가 정하고, 파일은 실행되지 않는 곳에 둔다.
- 돌아갈 주소는 브라우저가 읽는 방식으로 읽어야 한다. `/`로 시작한다는 것만으로는 사이트 안이 아니다.

## 관련 주제·근거

- 선행
  - [18-injection](../18-injection/2-summary.md) — 입력이 문법으로 읽히는 공격과 허용 목록
  - [01-security-principles](../01-security-principles/2-summary.md) — 최소 권한 · 심층 방어
- 후속 · 연결
  - [22-ssrf](../22-ssrf/2-summary.md) — 서버가 따라가는 리다이렉트 · [14-oauth2-and-oidc](../14-oauth2-and-oidc/2-summary.md) — `redirect_uri`의 정확 일치
  - [19-xss-and-csp](../19-xss-and-csp/2-summary.md) — 올라온 파일이 스크립트로 실행됐을 때의 피해 · [21-same-origin-and-cors](../21-same-origin-and-cors/2-summary.md) — 사용자 파일을 다른 출처에 두는 까닭
  - [31-security-misconfiguration-and-hardening](../31-security-misconfiguration-and-hardening/2-summary.md) — `nosniff`를 비롯한 보안 헤더 · [23-deserialization-and-parser-attacks](../23-deserialization-and-parser-attacks/2-summary.md) — 올라온 파일을 파서에 넣을 때 · [28-dos-and-abuse](../28-dos-and-abuse/2-summary.md) — 비싼 입력과 상한
  - [16-identifiers-and-enumeration](../16-identifiers-and-enumeration/2-summary.md) — 이름을 ID로 바꾼 뒤의 권한 검사
  - [network/42-large-file-upload-patterns](../../network/42-large-file-upload-patterns/2-summary.md) — multipart · 크기 한도 · presigned URL · [html/syntax/31-file-upload](../../../languages/html/syntax/31-file-upload/2-summary.md) — 브라우저 쪽의 `accept`와 부분의 `Content-Type`
  - [os/21-files-and-descriptors](../../os/21-files-and-descriptors/2-summary.md) — 심볼릭 링크 · [os/15-race-conditions](../../os/15-race-conditions/2-summary.md) — 검사와 사용 사이의 경쟁 · [os/40-users-permissions-and-capabilities](../../os/40-users-permissions-and-capabilities/2-summary.md) — 프로세스의 파일 권한
  - [rust-testing-security/14-input-sanitization](../../../playground/rust/rust-testing-security/14-input-sanitization/2-summary.md) — 금지 패턴과 문자열 접두 비교로 하는 경로 검사의 Rust 예제(정규화하지 않는다 — 2절의 검사와 견줘 본다)
  - [data-structure/33-filesystem](../../data-structure/33-filesystem/2-summary.md) — 경로 정규화의 구현 · [algorithm/33-lossless-compression-lz77-huffman](../../algorithm/33-lossless-compression-lz77-huffman/2-summary.md) — 압축률
- CWE · OWASP(2026-12-31에 받음)
  - CWE-22 Path Traversal <https://cwe.mitre.org/data/definitions/22.html> · CWE-59 Link Following <https://cwe.mitre.org/data/definitions/59.html> · CWE-434 <https://cwe.mitre.org/data/definitions/434.html> · CWE-601 Open Redirect <https://cwe.mitre.org/data/definitions/601.html> · CWE-409 <https://cwe.mitre.org/data/definitions/409.html> · OWASP Top 10:2025 A01의 CWE 목록 <https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/> · A06의 CWE 목록 <https://owasp.org/Top10/2025/A06_2025-Insecure_Design/>
  - OWASP Cheat Sheet Series — Path Traversal Prevention <https://cheatsheetseries.owasp.org/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.html> · File Upload <https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html> · Unvalidated Redirects and Forwards <https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html>
- 표준
  - RFC 3986 4.2 · 5.2.4절 <https://www.rfc-editor.org/rfc/rfc3986> · RFC 9110 8.3절(Content-Type과 추측) · 10.2.2절(Location) <https://www.rfc-editor.org/rfc/rfc9110> · RFC 7578 4.2절(filename) <https://www.rfc-editor.org/rfc/rfc7578> · RFC 6266 4.2절(attachment) <https://www.rfc-editor.org/rfc/rfc6266> · WHATWG MIME Sniffing(Last Updated 2026-12-21) 1 · 5 · 7절 <https://mimesniff.spec.whatwg.org/> · Fetch 3.6절 <https://fetch.spec.whatwg.org/#x-content-type-options-header> · URL(Last Updated 2026-12-08) 4.4절 "URL parsing"의 relative slash state · 탭과 줄바꿈 제거 <https://url.spec.whatwg.org/#concept-basic-url-parser>
- 원저자의 글 · 공지
  - Snyk "Zip Slip" 저장소의 README(공개일 · 영향받는 형식 · 취약한 코드의 꼴) <https://github.com/snyk/zip-slip-vulnerability>
  - Apache HTTP Server 2.4 취약점 목록 — CVE-2021-41773 · CVE-2021-42013 <https://httpd.apache.org/security/vulnerabilities_24.html>
  - Go 블로그 "Traversal-resistant file APIs"(TOCTOU · `os.Root`) <https://go.dev/blog/osroot>
- 플랫폼 문서
  - JDK 21 `java.nio.file.Path` — `resolve` · `normalize` · `startsWith` · `toRealPath` <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Path.html>
  - openat2(2) — `RESOLVE_BENEATH` · `EXDEV` · 리눅스 5.6 <https://man7.org/linux/man-pages/man2/openat2.2.html> · Go `os.Root`(1.24) <https://pkg.go.dev/os#Root> · `filepath.IsLocal`(1.20) <https://pkg.go.dev/path/filepath#IsLocal> · `archive/zip`의 `ErrInsecurePath` <https://pkg.go.dev/archive/zip>
  - Python 3.12 `zipfile.extract`의 주의 <https://docs.python.org/3.12/library/zipfile.html> · `tarfile` 추출 필터(3.12) <https://docs.python.org/3.12/library/tarfile.html> · 3.14의 기본값 <https://docs.python.org/3.14/library/tarfile.html>
  - Spring Framework `MultipartFile.getOriginalFilename` <https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/web/multipart/MultipartFile.html> · Spring Boot `v4.2.1`의 `MultipartProperties`(1MB · 10MB) <https://github.com/spring-projects/spring-boot/tree/v4.2.1>
  - ASP.NET Core "Prevent open redirect attacks"(`LocalRedirect` · 로그인 시나리오) <https://learn.microsoft.com/en-us/aspnet/core/security/preventing-open-redirects>
- 실험(로컬, Ubuntu 24.04.5 · 리눅스 7.0.0 · x86_64 · JDK 21.0.5 temurin · Go 1.27.1 · Python 3.12.3 · Node.js 18.19.1 · Google Chrome 159.0.8154.58 headless, 2026-12-31)
  - 경로: 검사 없는 읽기, 문자열 · `Path.startsWith` · `toRealPath` 세 검사, Go `os.Root` · `filepath.IsLocal`, 적용 2의 `resolveInside`(같은 입력 여섯에 안의 둘만 통과)
  - 압축: `../../evil.txt` 항목을 Java(검사 없음 · 있음) · Python `zipfile` · `tarfile`(필터 없음 · `data`) · `unzip` · Go `archive/zip`으로 처리, 1GiB를 담은 zip의 크기와 상한을 둔 읽기, 적용 3의 `unzip`(정상 · 벗어나는 항목 · 64MiB 항목 · 항목 150개)
  - 업로드: `.gif` 파일 넷의 확장자 · 첫 바이트 · 디코드 · 다시 인코드 결과, 적용 4의 `store`에 같은 파일과 `../../` 이름 · `.gif.html` · 3MiB 입력 · 30000×30000 PNG를 넣은 결과 · 내용 추측: 같은 바이트를 응답 헤더 일곱 가지로 내려주고 headless Chrome으로 연 결과
  - 리다이렉트: WHATWG `URL`과 `java.net.URI`의 해석, 로컬 서버의 302를 Chrome이 따라간 곳, 적용 5의 `safeNext`
  - 돌리지 않은 것: `openat2`를 직접 부르는 코드 · Apache httpd의 CVE 재현 · PHP 같은 웹 서버의 스크립트 실행과 `.htaccess` · Windows의 경로 · Spring의 multipart 한도 · ASP.NET
