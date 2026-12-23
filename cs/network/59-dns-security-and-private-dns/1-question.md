# network/59-dns-security-and-private-dns — 질문

## 질문

1. (왜) 카페의 무선망에서 노트북으로 은행 사이트에 접속한다. 노트북의 DNS 설정은 아래 세 가지 가운데 하나다. ① 구성마다, 무선망 운영자가 내가 묻는 이름을 볼 수 있는가? ② 구성마다, 무선망 운영자가 은행 이름에 가짜 주소를 답으로 끼워 넣으면 노트북이 그것을 알아채는가? ③ (다)에서 공용 리졸버의 운영자가 일부러 틀린 주소를 답하면 노트북은 알아채는가, 알아채려면 무엇이 더 있어야 하는가? ④ (나)의 노트북이 AD 비트를 믿을 수 있으려면 믿어야 하는 것 두 가지는 무엇이고, 그 가운데 (나)에서 성립하지 않는 것은 무엇인가?

   ```text
   (가) 무선망이 알려 준 리졸버에 평문(UDP 53)으로 묻는다. 그 리졸버는 DNSSEC 검증을 하지 않는다.
   (나) 무선망이 알려 준 리졸버에 평문(UDP 53)으로 묻는다. 그 리졸버는 DNSSEC 검증을 하고 AD 비트를 돌려준다.
        노트북은 스스로 검증하지 않고 AD 비트만 본다.
   (다) 노트북이 고른 공용 리졸버에 DoH(엄격 방식 — 서버 인증이 안 되면 실패)로 묻는다.
        그 리졸버는 DNSSEC 검증을 하지 않는다.
   은행의 영역은 DNSSEC으로 서명돼 있고 부모 영역에 DS 가 있다.
   ```

2. (예측) `shop.example`의 부모 영역이 가진 DS와, `shop.example` 영역이 내는 DNSKEY와 RRSIG를 아래에 간추렸다. ① DS의 다이제스트는 아래 네 키 가운데 어느 키에서 계산한 것과 같겠는가, 무엇을 보고 골랐는가? ② `www.shop.example`의 A 레코드를 검증하는 리졸버가 루트의 신뢰 앵커에서 이 A 레코드까지 따라가는 차례를 `DS` · `DNSKEY` · `RRSIG`를 써서 적어라. ③ 영역 관리자가 키 태그 40112인 키를 새 키(키 태그 7001)로 갈았다. 영역의 DNSKEY RRset과 모든 서명은 새로 만들었지만 부모에는 아무것도 하지 않았다. 검증하는 리졸버와 검증하지 않는 리졸버는 각각 무엇을 돌려주는가? ④ 관리자가 키 태그 21877인 키만 새것으로 갈고 서명을 다시 만들었다면 부모에 할 일이 있는가?

   ```text
   [부모 영역 example 이 가진 것]
   shop.example.      3600 IN DS      40112 13 2 9f3c…(SHA-256 다이제스트)

   [shop.example 영역이 내는 것]
   shop.example.      3600 IN DNSKEY  256 3 13 …   ; key id = 21877
   shop.example.      3600 IN DNSKEY  256 3 13 …   ; key id = 30990
   shop.example.      3600 IN DNSKEY  257 3 13 …   ; key id = 40112
   shop.example.      3600 IN RRSIG   DNSKEY 13 2 3600 … 40112 shop.example. …
   www.shop.example.   300 IN A       203.0.113.80
   www.shop.example.   300 IN RRSIG   A 13 3 300 … 21877 shop.example. …
   ```

3. (경계) 어떤 영역의 A 레코드와 그 서명이 아래와 같다. RRSIG의 숫자 둘은 차례로 만료 시각과 시작 시각(UTC, `연월일시분초`)이다. 영역의 서명 작업은 이틀마다 도는 예약 작업인데 12월 22일 뒤로 멎어 있고, 아무도 모른다. 레코드의 내용과 권한 서버는 그대로다. ① 검증하는 리졸버가 이 A 레코드를 12월 24일 12:00에 캐시에 넣었다(이 질문의 시각은 모두 UTC다). TTL만 보면 언제까지 쓸 수 있고, 실제로는 언제부터 이 캐시 항목으로 검증된 답을 줄 수 없는가? 그 까닭은? ② 12월 25일에 이 이름을 처음 묻는 사용자는 검증하는 리졸버와 검증하지 않는 리졸버에서 각각 무엇을 받는가? ③ 운영자가 "서버는 다 살아 있다"는 감시 화면만 보고 있다면 이 장애를 왜 놓치는가, 무엇을 감시했어야 하는가? ④ 이 영역이 처음부터 서명을 하지 않았고 부모에 DS도 없었다면 ②의 답은 어떻게 달라지는가?

   ```text
   api.example.net.  86400 IN A      198.51.100.7
   api.example.net.  86400 IN RRSIG  A 13 3 86400 20261224173045 20261222153045 34505 example.net. …
   ```

4. (예측) 서명된 영역 `zone.example`에 없는 이름 `mail.zone.example`의 A 레코드를 `+dnssec`으로 물었더니 아래 답이 왔다(RRSIG 줄은 뺐다). ① 이 답의 어느 줄이 "`mail.zone.example`은 없다"의 증거이고, 어떻게 읽어야 증거가 되는가? ② 없는 이름인데도 서명된 답을 줄 수 있는 까닭은 무엇인가 — 영역은 없는 이름마다 서명을 미리 만들어 두었는가? ③ 이 답 하나에서 질의자가 덤으로 알게 된 것은 무엇이고, 같은 질의를 되풀이하면 무엇을 할 수 있는가? ④ 그것을 어렵게 하는 방식은 이름 대신 무엇을 늘어놓는가? 그 방식의 반복 횟수와 솔트에 대해 지금의 권고는 무엇이고 까닭은?

   ```text
   status: NXDOMAIN
   zone.example.        3600 IN SOA   ns1.zone.example. admin.zone.example. 2026122301 7200 900 1209600 3600
   ldap.zone.example.   3600 IN NSEC  ns1.zone.example.  A RRSIG NSEC
   zone.example.        3600 IN NSEC  api.zone.example.  NS SOA RRSIG NSEC DNSKEY
   ```

5. (장애 진단) 오전 9시부터 "우리 쇼핑몰이 안 열린다"는 문의가 들어온다. 문의는 특정 통신사 둘의 사용자에게서만 오고, 사무실에서는 잘 열린다. 웹 서버와 권한 서버의 감시는 모두 정상이다. 문제의 통신사 리졸버와 사무실 리졸버에 물은 결과가 아래와 같다. ① 원인이 어느 층에 있는지 한 문장으로 적고, 아래 출력의 어느 줄들이 근거인지 밝혀라. ② 사무실 리졸버에서는 왜 풀리는가? ③ 원인의 후보 둘을 들고, 어떤 명령으로 둘을 가르는지 적어라. ④ 지금 당장 할 수 있는 조치와 그 조치가 퍼지는 데 걸리는 시간을 정하는 것은 무엇인가?

   ```text
   $ dig @통신사-리졸버 www.shop.example A
   ;; ->>HEADER<<- opcode: QUERY, status: SERVFAIL
   ;; flags: qr rd ra; QUERY: 1, ANSWER: 0

   $ dig @통신사-리졸버 +cd www.shop.example A
   ;; ->>HEADER<<- opcode: QUERY, status: NOERROR
   ;; flags: qr rd ra cd; QUERY: 1, ANSWER: 1
   www.shop.example.   300 IN A 203.0.113.80

   $ dig @사무실-리졸버 www.shop.example A
   ;; ->>HEADER<<- opcode: QUERY, status: NOERROR
   ;; flags: qr rd ra; QUERY: 1, ANSWER: 1
   www.shop.example.   300 IN A 203.0.113.80
   ```

6. (예측) DNS 서버 넷을 아래처럼 띄웠다. `--local=/도메인/`은 "그 도메인은 내가 가진 레코드로만 답하고 밖에 묻지 않는다", `--host-record=이름,주소`는 A 레코드 하나, `--server=/도메인/서버`는 "그 도메인의 질의는 그 서버로 보낸다", 도메인 없는 `--server=서버`는 "그 밖의 질의는 그 서버로 보낸다"는 뜻이다. ① 아래 표의 빈칸 일곱 개(RCODE와, 답이 있으면 주소)를 채워라. ② 사내 리졸버 P를 쓰는 직원이 겪을 문제를 한 문장으로 적고, 공개 쪽 담당자가 `blog.example.com`을 A에 새로 올리면 P의 사용자에게 무슨 일이 생기는지 적어라. ③ P와 Q의 설계를 견줘, 각각이 얻는 것과 치르는 것을 하나씩 적어라.

   ```text
   A (공개 쪽)     --local=/example.com/ --host-record=www.example.com,203.0.113.10 --host-record=app.example.com,203.0.113.20
   B (안쪽 영역)   --local=/example.com/ --host-record=app.example.com,192.0.2.20 --host-record=db.example.com,192.0.2.30
   P (사내 리졸버) --server=/example.com/B --server=A
   Q (사내 리졸버) --local=/corp.example.com/ --host-record=db.corp.example.com,192.0.2.30 --server=A

   묻는 곳   이름                    답
   A         db.example.com          (1)
   P         www.example.com         (2)
   P         app.example.com         (3)
   P         db.example.com          (4)
   Q         www.example.com         (5)
   Q         app.example.com         (6)
   Q         db.corp.example.com     (7)
   ```

7. (설계) 직원 200명인 회사가 사내 서비스(위키 · DB · 빌드 서버)에 붙일 내부 전용 도메인을 정하려 한다. 회사는 `example.com`을 등록해 갖고 있고 공개 영역은 DNSSEC으로 서명돼 있다. 사내에는 리눅스 서버와 맥 · 윈도우 노트북이 섞여 있고, 일부 호스트의 스텁은 DNSSEC 검증을 한다. 후보는 아래 넷이다. ① 후보마다 가장 큰 문제 또는 장점을 하나씩 적어라. ② (나)를 고르면 리눅스 장비에서 어떤 증상이 생기는가, 까닭은? ③ (다)와 (라)는 각각 검증하는 스텁과 어떻게 부딪치고, 무엇을 넣어 주어야 하는가? ④ 하나를 고르고 까닭을 적어라.

   ```text
   (가) corp            — 등록하지 않은 최상위 이름.          예: wiki.corp
   (나) corp.local      — 최상위가 local.                    예: wiki.corp.local
   (다) corp.internal   — 최상위가 internal.                 예: wiki.corp.internal
   (라) corp.example.com — 가진 도메인의 하위, 안쪽 서버에만 둔다. 예: wiki.corp.example.com
   ```

8. (장애 진단) 사내 위키 `wiki.corp.example.com`은 사내 리졸버만 아는 이름이다. 어느 날부터 직원 몇 명이 "위키만 브라우저에서 안 열린다"고 한다. 그 직원의 노트북에서 확인한 것이 아래와 같다. ① 원인을 한 문장으로 적고, 아래 관찰 가운데 무엇이 그 근거인가? ② 터미널의 명령과 브라우저는 이름을 푸는 길이 어떻게 다른가? ③ 같은 구성에서 사내 리졸버가 걸어 둔 악성 도메인 차단 목록은 이 직원의 브라우저에 적용되는가? ④ 사용자 한 명의 조치와, 망 운영자가 모든 직원에게 통하게 하는 조치를 하나씩 적어라. ⑤ 이 직원의 설정이 지켜 주던 것은 무엇인가 — 끄면 무엇을 잃는가?

   ```text
   $ getent hosts wiki.corp.example.com
   192.0.2.44      wiki.corp.example.com
   $ curl -sI https://wiki.corp.example.com/ | head -1
   HTTP/2 200
   브라우저: "wiki.corp.example.com 서버를 찾을 수 없습니다"
   브라우저 설정: 보안 DNS(DNS over HTTPS) 사용 — 공급자: 공용 리졸버, 항상 이 공급자만 사용 (며칠 전 본인이 켬)
   같은 브라우저로 공개 사이트는 모두 잘 열린다.
   ```

9. (예측) 같은 링크의 호스트 둘이 주고받은 패킷 둘을 `tcpdump -v`로 읽은 것이다. `0`은 DNS 메시지의 ID, `(QU)`는 질문의 클래스 칸 맨 윗비트가 켜졌다는 표시, `(Cache flush)`는 레코드의 클래스 칸 맨 윗비트가 켜졌다는 표시다. ① 첫 패킷은 누구에게 가는가? 이 링크에는 DNS 서버가 없다 — 누가 답하는가? ② 두 패킷의 ID가 모두 0인데 질의자는 답을 어떻게 알아보는가? ③ `(QU)`와 `(Cache flush)`는 각각 무엇을 부탁하는 것인가? ④ 둘째 패킷의 목적지가 질의자가 아닌 까닭은 무엇인가? ⑤ 다른 링크(라우터 너머)의 호스트도 `printer.local`을 이 방식으로 풀 수 있는가? ⑥ 이 링크에 악의를 가진 호스트가 있으면 `printer.local`에 대해 무엇을 할 수 있고, 그것을 이 프로토콜이 막는가?

   ```text
   IP (tos 0x0, ttl 255, id 0, offset 0, flags [none], proto UDP (17), length 59)
       192.0.2.5.5353 > 224.0.0.251.5353: 0 A (QU)? printer.local. (31)
   IP (tos 0x0, ttl 255, id 0, offset 0, flags [none], proto UDP (17), length 69)
       192.0.2.9.5353 > 224.0.0.251.5353: 0*- [0q] 1/0/0 printer.local. (Cache flush) A 192.0.2.9 (41)
   ```

10. (장애 진단) 회사의 디렉터리 서비스 도메인은 `corp.local`이고 사내 DNS 서버가 그 영역을 갖고 있다. 새로 들인 리눅스 서버에서 사내 이름이 풀리지 않는다. 그 서버에서 확인한 것이 아래와 같다. `resolv.conf`는 호스트 안의 스텁 리졸버(`systemd-resolved`)를 가리키고, 그 스텁의 윗단 서버가 사내 DNS다. ① `dig @사내-DNS`는 되는데 `getent`는 안 되는 까닭을 이름 풀이의 길로 설명하라. ② `db1.corp.local`은 곧바로 실패하고 `printer9.local`은 5초 뒤에 실패한다. 두 이름이 각각 어느 단에서 어떻게 끝났는지 적어라. ③ `hosts:` 줄의 `[NOTFOUND=return]`은 무슨 일을 하고, 왜 그렇게 두는가? ④ 이 서버만 고치는 방법 하나와 근본적인 방법 하나를 적어라. ⑤ 애플리케이션 개발자가 "DNS는 정상입니다, `dig`로 확인했습니다"라고 보고했다. 무엇이 잘못된 확인인가?

    ```text
    $ grep hosts /etc/nsswitch.conf
    hosts:          files mdns4_minimal [NOTFOUND=return] dns
    $ dig +short db1.corp.local @사내-DNS
    192.0.2.61
    $ time getent hosts db1.corp.local
    real    0m0.00s        (출력 없음, 종료 코드 2)
    $ resolvectl query db1.corp.local
    db1.corp.local: resolve call failed: No appropriate name servers or networks for name found
    $ time getent hosts printer9.local
    real    0m5.00s        (출력 없음, 종료 코드 2)
    $ time getent hosts www.example.com
    203.0.113.10    www.example.com
    real    0m0.02s
    ```
