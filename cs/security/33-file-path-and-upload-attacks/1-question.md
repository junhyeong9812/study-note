# security/33-file-path-and-upload-attacks — 질문

## 질문

1. (왜) 내려받기 API의 파일 이름, 압축 파일 안의 항목 이름, 올라온 파일의 형식, 로그인 뒤에 돌아갈 주소는 겉으로는 서로 다른 기능이다. 이 네 자리에서 생기는 공격에 공통된 뿌리가 무엇인지 "검사가 보는 것"과 "해석하는 쪽이 하는 일"로 설명하라. 네 자리에 똑같이 적용되는 방어의 차례도 적어라.
2. (예측) 서버에 아래와 같은 폴더가 있고, 내려받기 코드가 아래 검사를 쓴다. `name`에 네 값 `a/../report.txt` · `../files-secret/secret.txt` · `/srv/app/outside/passwd.txt` · `link/passwd.txt`를 차례로 넣으면 각각 검사를 통과하는가? 통과하면 안 되는데 통과하는 값이 있다면 값마다 까닭과 고치는 법을 적어라.

```text
/srv/app/files/report.txt
/srv/app/files/a/
/srv/app/files/link  ->  ../outside      (심볼릭 링크)
/srv/app/files-secret/secret.txt
/srv/app/outside/passwd.txt
```

```java
Path base = Path.of("/srv/app/files");
Path target = base.resolve(name).normalize();
if (!target.toString().startsWith(base.toString())) {
    throw new SecurityException("기준 폴더 밖");
}
return Files.readAllBytes(target);
```

3. (경계) 여러 사용자가 파일과 링크를 만들 수 있는 공유 폴더 `/srv/share`에서 파일을 읽어 주는 서비스가 아래처럼 검사한 뒤에 연다. 지금 있는 심볼릭 링크는 이 검사가 잡는다. 그런데도 남는 틈은 무엇인가? 그 틈을 없애는 방법을 운영체제나 언어가 주는 기능으로 둘 들고, 그 가운데 Go의 것이 막지 않는다고 문서에 적힌 것을 적어라.

```java
Path base = Path.of("/srv/share").toRealPath();
Path real = base.resolve(name).toRealPath();
if (!real.startsWith(base)) {
    throw new SecurityException("기준 폴더 밖");
}
try (InputStream in = Files.newInputStream(base.resolve(name))) {
    return in.readAllBytes();
}
```

4. (예측) 사용자가 올린 압축 파일에 아래 두 항목이 들어 있다. 이것을 `app/uploads/job1` 폴더에 푼다. 아래 Java 코드로 풀면 두 파일은 각각 어디에 생기는가? 같은 항목을 Python 3.12.3의 `zipfile.extractall`, 필터를 주지 않은 `tarfile.extractall`, `tarfile.extractall(filter='data')`로 풀면 둘째 항목은 각각 어떻게 되는가? 이 공격의 이름은 무엇이고, 요청 파라미터의 경로 조작과 무엇이 같고 무엇이 다른가?

```text
readme.txt
../../evil.txt
```

```java
Path dest = Path.of("app/uploads/job1").toAbsolutePath();
try (ZipInputStream in = new ZipInputStream(upload)) {
    for (ZipEntry e; (e = in.getNextEntry()) != null; ) {
        Path target = dest.resolve(e.getName());
        Files.createDirectories(target.getParent());
        Files.copy(in, target, StandardCopyOption.REPLACE_EXISTING);
    }
}
```

5. (경계) 압축을 푸는 코드에 아래 검사를 넣었다. 항목이 `readme.txt` · `../../evil.txt` 차례로 든 압축 파일을 넣으면 예외가 난 뒤 대상 폴더는 어떤 상태인가? 그 상태를 남기지 않으려면 어떻게 푸는가? 또 이 검사를 전부 통과하는데도 서버를 멈추게 할 수 있는 압축 파일은 어떤 것이고, 무엇을 어디에서 세어야 막을 수 있는가?

```java
Path target = dest.resolve(e.getName()).normalize();
if (!target.startsWith(dest)) {
    throw new IOException("항목이 대상 폴더를 벗어남: " + e.getName());
}
Files.createDirectories(target.getParent());
Files.copy(in, target, StandardCopyOption.REPLACE_EXISTING);
```

6. (왜) 프로필 사진을 올리는 요청이 아래와 같이 왔다. 이 요청에 실려 온 것 가운데 서버가 검증에 쓰고 싶어지는 값 넷을 들고, 값마다 왜 그대로 믿을 수 없는지와 서버가 대신 무엇을 해야 하는지 적어라.

```text
POST /profile/photo HTTP/1.1
Content-Type: multipart/form-data; boundary=x
Content-Length: 412

--x
Content-Disposition: form-data; name="photo"; filename="../../avatar.gif.php"
Content-Type: image/gif

GIF89a<?php /* 서버에서 실행되기를 노린 코드 */ ?>
--x--
```

7. (장애 진단) 이미지 게시판의 업로드 코드가 아래와 같다. 어느 날 업로드 폴더의 파일 주소 하나를 요청하자 서버에서 명령이 실행됐다. 업로드 폴더에는 `shell.pHp` · `.htaccess` 같은 이름이 있었다. 이 코드와 배치의 무엇이 겹쳐 이 일이 생겼는가? 검사 방식 · 저장 이름 · 저장 위치를 각각 어떻게 바꾸는가? 저장 위치를 고를 때의 우선순위도 적어라.

```java
static final List<String> BLOCKED = List.of(".php", ".jsp", ".exe", ".sh");

void save(MultipartFile file) throws IOException {
    String name = file.getOriginalFilename();
    for (String ext : BLOCKED) {
        if (name.endsWith(ext)) throw new IOException("금지된 확장자");
    }
    file.transferTo(Path.of("/var/www/html/uploads").resolve(name));
}
```

8. (예측) 이름이 모두 `.gif`로 끝나는 파일 넷이 올라왔다. 내용은 아래와 같다. 서버가 검사 셋 — 확장자가 `.gif`인가 · 첫 바이트가 GIF 시그니처인가 · 이미지 라이브러리로 디코드되는가 — 을 따로 돌리면 파일마다 어느 검사를 통과하는가? 세 검사를 모두 통과하는데도 남는 문제는 무엇이고, 저장하기 전에 무엇을 하면 줄어드는가? 그 방법의 한계도 적어라.

```text
real.gif          1×1 크기의 멀쩡한 GIF
page.gif          <!DOCTYPE html><script>…</script> 로 시작하는 HTML 문서
header-only.gif   글자 GIF89a 바로 뒤에 <script>…</script>
polyglot.gif      멀쩡한 1×1 GIF 뒤에 <script>…</script> 를 이어 붙임
```

9. (연결) 서버가 올라온 파일을 아래 차례로 다룬다. `<script>`가 든 HTML 문서를 `photo.gif`라는 이름과 `Content-Type: text/html`로 올리면, 그 파일의 주소를 연 다른 사용자의 브라우저에서 무슨 일이 생기는가? 2단계의 검사를 "디코드되는가"까지 더 엄격하게 바꾸면 이 문제가 없어지는가? 까닭을 적고, 내려줄 때 서버가 해야 할 일 넷을 적어라. 또 4단계에서 `Content-Type`을 아예 붙이지 않으면 어떻게 되는가?

```text
1단계  요청에서 파일 부분의 filename 과 Content-Type 을 읽는다
2단계  filename 의 확장자가 .gif · .png · .jpg 가운데 하나인지 본다
3단계  파일을 저장하고, 요청에 적혀 있던 Content-Type 을 DB에 함께 적는다
4단계  GET /files/{id} 가 오면 DB에 적힌 Content-Type 을 헤더에 붙여 파일을 그대로 내려준다
       (앱과 같은 도메인 · 다른 헤더는 붙이지 않는다)
```

10. (예측) `https://shop.example`의 로그인 처리가 아래와 같다. `next`에 다섯 값 `/orders/42` · `//evil.example/x` · `/\evil.example/x` · `https://evil.example/x` · `/%2f%2fevil.example/x`(서버가 디코드하지 않고 그대로 실은 경우)가 들어오면 브라우저는 각각 어느 호스트로 가는가? 다른 호스트로 가는 값은 왜 검사를 통과했는가? 이 결함으로 공격자가 얻는 것은 무엇이고, 어떻게 고치는가?

```java
String next = request.getParameter("next");
if (next == null || !next.startsWith("/")) {
    next = "/";
}
response.setStatus(302);
response.setHeader("Location", next);
```

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
