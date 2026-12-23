# 유닉스에서 리눅스로 (1969 ~ 1994)

> 이 편은 **원본 저장소 없이 1차 출처에서 새로 쓴 글**이다(다른 갈래의 본문 편처럼 원문을 다시 쓴 것이 아니다).\
> 그래서 「그 뒤」 편처럼 사실 문장마다 출처를 달았다 — 괄호 안의 `[n]` 은 맨 아래 「출처」 표의 번호다.\
> 다루는 때는 1969 \~ 1994-06 이고, 기준일은 **2026-12-22** 다.

## 한눈에 — 쉽게 말하면

집을 짓는 모임이 있었다.\
벽 · 창문 · 가구 · 연장은 거의 다 만들었는데, 집이 올라설 **기초**만 아직 붓지 못했다.\
그때 다른 동네의 대학생이 자기 방에서 쓰려고 기초를 부어 보았고, 그 기초가 마침 모임의 집과 맞았다.\
리눅스가 들어선 자리가 이렇다 — GNU(Gnu's Not Unix) 프로젝트가 운영체제의 나머지를 거의 다 만들어 두었고, 비어 있던 것은 커널이었다 [7].

| 비유 | 실체 |
|------|------|
| 집을 짓는 모임 | GNU 프로젝트 — 1983 년에 Unix 와 호환되는 자유 소프트웨어 체계를 만들겠다고 나섰다 [4] |
| 벽 · 창문 · 연장 | 컴파일러 GCC(GNU 의 C 컴파일러) · 셸 · 편집기 같은 GNU 의 프로그램들 [7] |
| 아직 붓지 못한 기초 | 커널 — GNU 의 커널 Hurd 는 1991 년에도 준비되지 않았다 [6] [13] |
| 대학생이 부은 기초 | 헬싱키 대학의 Linus Torvalds 가 1991 년에 쓴 커널 [11] |
| 기초를 누구나 쓰게 한 약속 | 1992 년 2 월 1 일부터 커널에 걸기로 한 GNU 일반 공중 사용 허가서(GPL) [12] |

```text
1991 년 가을의 빈칸 (출처 [6] · [7] · [11] · [13] 의 서술을 한 장에 놓은 것)

  GNU 가 만든 것 (나머지 거의 전부)
    컴파일러 · 셸 · 편집기 · 라이브러리
        |
        |  같은 시스템 콜 위에서 맞물린다
        v
  아직 없는 것 = 커널
    GNU 의 Hurd 는 아직 쓸 수 없음
        ^
        |  이 자리에 들어간 것
        |
  리눅스 커널 0.01 ~ 0.12 (1991-09 ~ 1992-01)
```

그림은 출처 넷의 문장을 한 장에 모은 것이다 — 맨 위 칸은 Stallman 이 [7] 에서, 가운데 칸은 Hurd 연표 [6] 와 Torvalds 의 답글 [13] 이, 맨 아래 칸은 Torvalds 의 글 모음 [11] 이 적은 것이다.\
위쪽 화살표의 "시스템 콜 위에서 맞물린다"는 이 편의 정리이고, 그 근거는 아래 4)절과 「남긴 것」에 있다.

이 편의 물음은 하나다 — **대학생의 취미 커널이 왜 GNU 의 빈자리를 채우게 됐나.**

## 연표 정보

아래 표의 날짜는 모두 출처의 글자 그대로이거나, 출처가 보여 주는 파일 날짜다.

| 때 | 일 | 출처 |
|----|----|------|
| 1969 | 벨 연구소에서 유닉스가 태어남 — Ritchie 는 "Unix was born in 1969 not 1974" 라고 적는다 | [1] |
| 1973 | 유닉스 커널을 C 로 다시 씀 | [1] |
| 1983-09-27 | Richard Stallman 이 GNU 프로젝트를 알림(실제 시작은 1984-01) | [4] |
| 1987 | Tanenbaum 이 교재의 부록으로 MINIX 의 전체 소스를 냄 | [3] |
| 1989-02 · 1991-06 | GPL 1 판 · 2 판 | [8] [9] |
| 1991-06 | 버클리의 Networking Release 2 — AT&T 코드를 걷어 낸 BSD(Berkeley Software Distribution, 버클리 대학이 유닉스 위에 쌓은 판)의 큰 덩어리 | [2] |
| 1991-08-25 | Torvalds 가 comp.os.minix 에 "just a hobby" 글을 올림 | [11] |
| 1991-09 | 0.01 소스 공개(공식 발표 없이 관심 있는 사람에게만 알림) | [11] [16] |
| 1991-10-05 | 0.02 를 알리는 글 | [11] |
| 1992-01-05 | 0.12 공개 — 저작권 조건을 GPL 로 바꾸겠다고 알림 | [11] [12] |
| 1992-01-29 | Tanenbaum 의 "LINUX is obsolete" 글과 Torvalds 의 답글 | [13] |
| 1992 \~ 1994-01 | USL(Unix System Laboratories, AT&T 의 자회사)이 BSDI 와 캘리포니아 대학을 상대로 낸 소송, 1994-01 에 합의 | [2] |
| 1994-03 | 리눅스 1.0 (kernel.org 의 `v1.0` 폴더에 1994-03-13 날짜로 놓임) | [15] |
| 1994-06 | 소송이 풀린 BSD 판 4.4BSD-Lite 공개 | [2] |

0.01 의 날짜는 Torvalds 자신도 "I'd guess the first version went out in the middle of September -91" 이라고 짐작으로 적었다 [11].\
kernel.org 에 남은 `linux-0.01.tar.gz` 를 풀면 가장 늦은 파일 날짜가 1991-09-18 이다 [16] — 둘이 어긋나지 않아 "1991-09" 로만 적었다.

## 시대 배경 — 그전에는 어땠나

### 1) 유닉스 — 함께 쓰는 시스템 (1969 ~ 1973)

벨 연구소는 1968 \~ 1969 년에 Multics 공동 개발에서 빠져나오고 있었고, 유닉스는 그 어수선한 때인 1969 년에 태어났다 [1].\
Ritchie 는 그때 지키고 싶었던 것을 "not just a good environment in which to do programming, but a system around which a fellowship could form" 이라고 적었다 [1].\
첫 판은 잘 쓰이지 않던 PDP-7 컴퓨터 위에서 만들어졌고, 이름 "Unix" 는 1970 년에 Brian Kernighan 이 Multics 를 비틀어 지었다 [1].

1973 년에는 커널을 C 로 다시 썼다 — Ritchie 는 이것을 "Perhaps the most important watershed" 라고 부른다 [1].\
Ritchie 가 든 까닭은 이때 시스템이 지금의 꼴을 갖췄다는 것이다 — 밖에서 보이는 변화는 적었지만 속 구조가 "much more rational and general" 해졌고, C 가 시스템 프로그래밍에 쓸 만한 도구임을 확인했다 [1].\
커널이 어셈블리가 아니라 C 로 쓰이자, C 컴파일러가 있는 기계라면 유닉스를 옮겨 갈 수 있게 됐다 [14].\
뒤에 Torvalds 도 같은 말을 한다 — "The Unix kernel, like many kernels, counts on the existence of C to give it the majority of the portability it needs. Likewise for Linux." [14]

> **커널(kernel)** — 운영체제의 한가운데에서 기계의 자원(CPU — 중앙 처리 장치 · 메모리 · 장치)을 다른 프로그램에게 나눠 주는 프로그램.\
> 예: Stallman 은 리눅스를 이렇게 정의한다 — "Linux is the kernel: the program in the system that allocates the machine's resources to the other programs that you run." [7]

### 2) 유닉스가 상품이 되다 — 소스를 보려면 허가가 든다 (1974 ~ 1991)

유닉스는 1973 년 11 월 학회 발표로 바깥에 알려졌고, 버클리 대학은 1974 년 1 월에 Version 4 테이프를 받아 설치했다 [2].\
버클리는 그 위에 자기 판(BSD)을 쌓았지만, 4.3BSD-Tahoe 까지는 BSD 를 받는 모든 곳이 **먼저 AT&T 의 소스 허가를 받아야** 했다 [2].\
BSD 가 TCP/IP(인터넷의 기본 통신 규약 묶음)를 품고 퍼진 이야기는 [network 02 편](../network/02-프로토콜-스택.md)이 다룬다 — 여기서는 그 코드가 AT&T 허가에 묶여 있었다는 점만 본다.

허가의 값은 학생이 낼 수 있는 수준이 아니었다.\
Tanenbaum 은 1987 년 무렵의 값을 "a university educational license for UNIX cost $300, a commercial license for a university cost $28,000" 라고 적는다 [3].\
AT&T 가 유닉스 내부를 가르치는 것을 막자, Tanenbaum 은 AT&T 코드가 하나도 없는 유닉스 흉내 MINIX 를 혼자 써서 1987 년 교재의 부록으로 소스 전체를 실었다 [3].\
소스와 실행 파일이 든 플로피 디스크 열 장은 Prentice Hall 에서 $69 에 팔았다 [3].

MINIX 는 금세 comp.os.minix 라는 뉴스그룹을 거느렸지만, Tanenbaum 은 기능을 더해 달라는 요청에 대개 "No." 라고 답했다 [3].\
가르치는 데 쓰려면 단순해야 했기 때문이다 — 그는 "a free production-quality UNIX system" 의 자리는 GNU 나 버클리 유닉스가 곧 채울 것이라 보았다 [3].

```text
1991 년 초, 학생이 집의 386 PC 에서 유닉스를 쓰려면 (출처 [2] [3] 의 서술)

  AT&T 유닉스   - 소스 허가가 비쌈
  버클리 BSD    - 받으려면 AT&T 소스 허가가 먼저 필요
  MINIX         - 소스가 공개된 교재용 체계, 만든 이가 기능 추가를 거절
```

세 줄은 나란히 놓은 선택지이고, 줄 사이에 순서나 인과는 없다.\
세 길 모두 "자유롭게 고치고 나눌 수 있는 실용 유닉스"는 아니었다는 것이 이 그림의 결론이다.

## 무엇이 바뀌었나

### 3) GNU — 커널만 빼고 다 모으다 (1983 ~ 1991)

1983-09-27, Richard Stallman 은 "Unix-compatible software system called GNU (for Gnu's Not Unix)" 를 만들어 모두에게 거저 주겠다고 알렸다 [4].\
처음 계획의 첫 줄은 커널이었다 — "To begin with, GNU will be a kernel plus all the utilities needed to write and run C programs" [4].\
까닭은 원칙이었다 — 그는 비공개 약정에 서명하지 않고 컴퓨터를 쓰려면 "a sufficient body of free software" 를 모아야 한다고 적었다 [4].\
1985 년에는 같은 뜻을 넓혀 GNU 운영체제 개발에 도움을 청하는 「GNU 선언문(The GNU Manifesto)」을 썼다 [5].

실제로는 커널이 맨 뒤로 밀렸다.\
GNU 는 처음에 MIT(Massachusetts Institute of Technology)의 TRIX 를 커널로 삼으려다, 카네기멜런 대학의 Mach 를 쓰는 쪽으로 기울었다 [6].\
1990 년 1 월의 소식지는 "we aren't doing any kernel work" 라고 적었다 [6].\
1991 년 1 월의 소식지는 카네기멜런 대학의 변호사들이 Mach 를 GNU 가 나눌 수 있는 조건으로 내놓을지 정하는 중이라고 적었다 [6].\
1991 년 11 월의 소식지에 와서야 Mach 위에서 도는 Hurd 가 GNU 의 공식 커널로 적혔다 [6].

Stallman 은 그 사이 나머지가 어떻게 됐는지를 이렇게 적는다 — "By the early 90s we had put together the whole system aside from the kernel." [7]\
그리고 Hurd 는 "has been a lot harder than we expected" 였고, 2001 년에야 안정적으로 돌기 시작했다 [7].

> **GPL(GNU General Public License, GNU 일반 공중 사용 허가서)** — 소프트웨어를 고치고 나눌 자유를 보장하되, 고친 것을 나눌 때도 같은 자유를 주게 하는 허가서. 1 판은 1989 년 2 월, 2 판은 1991 년 6 월에 나왔다 [8] [9].\
> 예: 2 판의 머리말은 "the GNU General Public License is intended to guarantee your freedom to share and change free software" 라고 적는다 [9].

### 4) 헬싱키의 취미 커널 (1991)

1991-08-25, 헬싱키 대학의 Linus Torvalds 는 comp.os.minix 에 이렇게 썼다 [11].

> "I'm doing a (free) operating system (just a hobby, won't be big and professional like gnu) for 386(486) AT clones." [11]

그는 4 월부터 만들었고 bash 와 gcc 를 이미 옮겨 돌렸다고 덧붙였다 [11].\
다음 날의 답글에서는 이 커널이 386 의 기능을 다 쓰는 탓에 "porting is impossible" 이라고 했고, 끝에 "It will be free though (probably under gnu-license or similar)." 라고 적었다 [11].

0.01 의 안내문은 이 커널이 어떤 처지인지 솔직하게 적는다 [10].\
"a free minix-like kernel for i386(+) based AT-machines" 이고, MINIX 의 코드는 쓰지 않았지만 아직 시스템을 띄우려면 MINIX 가 있어야 했다 [10].\
그리고 커널만으로는 아무것도 못 한다는 것을 알았다 — "Sadly, a kernel by itself gets you nowhere." [10]

안내문은 빈칸을 무엇으로 채우는지도 적는다 [10].\
셸 · 컴파일러 · 라이브러리가 따로 있어야 하고, "Most of the tools used with linux are GNU software" 라고 적는다 [10].\
커널은 Torvalds 가, 그 위 도구의 대부분은 GNU 가 — 리눅스는 처음부터 이렇게 나뉜 채 태어났다.

```text
0.01 이 돌기 위해 필요했던 것 (RELNOTES-0.01 [10] 의 서술)

  사용자가 치는 명령
        |
        v
  bash · gcc · 라이브러리        <- 커널 밖
                                   "Most of the tools used with linux are GNU software"
        |
        |  시스템 콜 (fork · exit · getpid ...)
        v
  리눅스 커널 0.01               <- Torvalds 가 쓴 것. "a kernel by itself gets you nowhere"
        |
        v
  386 AT 기계
```

화살표는 위에서 아래로 일을 부탁하는 방향이다.\
안내문은 `fork` · `exit` · `getpid` 를 커널의 `kernel` 폴더가 맡는 시스템 콜로 든다 [10].

> **시스템 콜(system call)** — 프로그램이 커널에게 일을 부탁하는 정해진 입구.\
> 예: 0.01 안내문은 MINIX 와 달리 메시지를 주고받지 않는다며 "System calls are just that - calls." 라고 적는다 [10]. 동작 원리는 `cs/os/02-system-calls` 노트가 다룬다.

### 5) "돈을 받지 말라"에서 GPL 로 (1991-09 ~ 1992-02)

0.01 의 조건은 GPL 이 아니었다 [10].\
소스를 함께 내야 한다는 점은 같았지만, "You may not distibute this for a fee, not even "handling" costs." 라는 줄이 있었다(원문 철자 그대로) [10].\
Torvalds 는 뒤에 이 조건을 "much more restrictive than the GNU copyleft" 라고 불렀다 — 리눅스 때문에 돈이 오가는 것을 아예 막았기 때문이다 [11].

1992-01-05 에 나온 0.12 의 안내문이 이것을 바꿨다 [11] [12].\
몇 사람이 GNU 와 맞춰 달라고 했고, Torvalds 는 "you may not distribute it for money" 조건을 걷어 내는 데 동의했다 [12].\
기여자의 반대가 없으면 "The GNU copyleft takes effect as of the first of February." 라고 적었다 [12].\
1994 년의 1.0 에 든 README 는 "It is distributed under the GNU General Public License" 라고 적고, `COPYING` 파일에는 GPL 2 판 전문이 들어 있다 [15].

왜 GPL 이었나에 대한 Torvalds 의 설명은 컴파일러다 [14].\
"The importance of compilers was one reason I chose to license Linux under the GNU Public License (GPL). The GPL was the license for the GCC compiler." [14]\
리눅스는 gcc 의 기능에 기대어 쓰인 커널이었고 — 0.01 안내문은 gcc 1.40 으로 컴파일한다고 적고 [10], Torvalds 는 다른 컴파일러로 옮기는 것조차 "interesting" 할 것이라고 했다 [11] — 그 도구와 같은 허가서를 고른 셈이다.

무엇과 맞바꿨나도 분명하다.\
"돈 받고 팔지 말라"를 버리자 누구나 리눅스를 묶어 팔 수 있게 됐고, 그 대신 GPL 은 고친 커널을 나누는 사람에게 소스를 내놓게 했다 [9] [12].

### 6) "LINUX is obsolete" — 설계 논쟁 (1992-01)

1992-01-29, MINIX 를 만든 Tanenbaum 이 comp.os.minix 에 "LINUX is obsolete" 라는 제목의 글을 올렸다 [13].\
첫째 논점은 커널의 짜임새였다 — 그는 운영체제를 설계하는 사람들 사이에서 "Microkernels have won." 이라고 했고, "writing a monolithic system in 1991 is a truly poor idea" 라고 했다 [13].\
둘째 논점은 이식성이었다 — 리눅스는 80x86 에 묶여 있어 "Not the way to go." 라고 했다 [13].\
그리고 현대적인 자유 운영체제를 원하면 "microkernel-based, portable OS, like maybe GNU or something like that" 를 찾아보라고 했다 [13].

> **모놀리식 커널 / 마이크로커널(monolithic kernel / microkernel)** — 프로세스 · 메모리 · 파일 시스템 관리를 커널 한 덩어리에 넣는 짜임새 / 그것들을 커널 밖의 프로세스로 빼고 메시지로 주고받게 하는 짜임새.\
> 예: Tanenbaum 은 MINIX 를 마이크로커널로, 리눅스를 모놀리식으로 분류했다 [13]. GNU 의 Hurd 는 Tanenbaum 이 마이크로커널의 예로 든 Mach 위에서 도는 쪽이었다 [6] [13].

같은 날 Torvalds 는 설계 논점을 상당 부분 인정했다 [13].\
"True, linux is monolithic, and I agree that microkernels are nicer." — 그러나 이어서 이 편의 물음에 대한 가장 짧은 답을 적었다 [13].

> "If the GNU kernel had been ready last spring, I'd not have bothered to even start my project: the fact is that it wasn't and still isn't. Linux wins heavily on points of being available now." [13]

이식성에는 다른 답을 냈다 — 리눅스는 표준에 맞춰 만들었으니 "Porting things to linux is generally /much/ easier than porting them to minix." 라고 했다 [13].\
커널을 다른 칩으로 옮기는 것보다 **그 위의 프로그램을 옮기기 쉬운 것**이 중요하다는 말이다 — "adhering to a portable API is good enough" [13]. API(Application Programming Interface)는 프로그램이 운영체제의 기능을 불러 쓰는 약속이다.\
1999 년의 글에서 그는 마이크로커널을 실험적이고 더 복잡하며 "executed notably slower than monolithic kernels" 라고 보았다고 돌아본다 [14].

### 7) BSD 의 발이 묶인 2 년 (1992 ~ 1994)

리눅스와 같은 때, 버클리 쪽에서도 자유로운 유닉스가 거의 다 와 있었다 [2].\
1991-06 의 Networking Release 2 는 AT&T 코드를 걷어 내고 커널 파일 여섯 개만 빠진 채 나왔고, 반년 안에 Bill Jolitz 가 그 여섯을 새로 써서 386 PC 용 386/BSD 를 냈다 [2].

그런데 BSDI(Berkeley Software Design, Incorporated)라는 회사가 이 코드로 만든 제품을 1992 년 1 월부터 팔며 1-800-ITS-Unix 라는 전화번호를 광고하자, USL 이 그 광고를 멈추라는 편지를 보냈고, 전화번호를 내린 뒤에도 소송을 걸었다 [2].\
USL 은 McKusick 의 표현으로 "a mostly-owned subsidiary of AT&T" 였고, 소송은 뒤에 캘리포니아 대학까지 상대로 넓어졌다 [2].\
합의는 1994 년 1 월에야 이뤄졌고, 소송 걱정이 없는 판 4.4BSD-Lite 는 1994 년 6 월에 나왔다 [2].\
합의 뒤 그때 BSD 판을 내던 무리들(BSDI · NetBSD · FreeBSD)은 모두 4.4BSD-Lite 로 코드를 다시 시작해야 했다 [2].

Tanenbaum 은 이 소송이 리눅스에 틈을 주었다고 본다 [3].\
"This delay in getting free BSD out there gave Linux the breathing space it needed to catch on." [3]\
그는 소송의 상대를 "AT&T" 로 적지만, McKusick 은 AT&T 가 대부분을 가진 자회사 USL 로 적는다 [2] [3] — 이 편은 소송 당사자를 더 자세히 적은 McKusick 을 따랐다.

### 8) 1.0 (1994-03)

kernel.org 의 `v1.0` 폴더에는 `linux-1.0.tar.gz` 가 1994-03-13 날짜로 놓여 있다 [15].\
그 안의 README 는 리눅스를 이렇게 소개한다 — "Linux is a Unix clone for 386/486-based PCs written from scratch by Linus Torvalds with assistance from a loosely-knit team of hackers across the Net." [15]\
같은 README 는 TCP/IP 네트워킹과 가상 메모리를 갖춘 "modern fully-fledged Unix" 의 기능을 다 갖췄다고 적는다 [15].

`COPYING` 의 맨 위에는 Torvalds 가 GPL 앞에 붙인 짧은 글이 있다 [15].\
이 저작권은 "user programs that use kernel services by normal system calls" 에는 미치지 않으며, 그것은 커널의 "normal use" 일 뿐이라는 내용이다 [15].\
1999 년의 글에서 그는 이것을 아주 일찍 정했고, 그래서 "commercial vendors can write programs for Linux without having to worry about the GPL" 이라고 설명한다 [14].

설치 과정도 지금과 사뭇 달랐다.\
0.12 의 안내문은 하드디스크에 리눅스를 옮기는 길을 이렇게 적는다 [12].

```text
mkfs -c /dev/hdX nnn
mount /dev/hdX /user
```

두 줄은 0.12 안내문의 설치 4) · 5) 단계에 나오는 명령 그대로다 — `X` 는 fdisk 가 알려 주는 장치 번호, `nnn` 은 킬로바이트 단위 크기다 [12].\
돌려 보지 않았다(그 시기의 기계와 디스크 이미지가 필요하다).

## 왜 그렇게 갔나 — 세 사람의 설명

"왜 리눅스가 빈자리를 채웠나"에 대해 당사자 셋은 서로 다른 곳을 짚는다.\
아래 표는 세 사람이 직접 쓴 글에서 그 대목만 옮긴 것이다.

| 누가 | 짚은 까닭 | 출처 |
|------|----------|------|
| Torvalds (1992) | GNU 커널이 준비되지 않았고, 리눅스는 "available now" 였다 | [13] |
| Stallman | GNU 가 커널만 빼고 시스템을 다 모아 두었고, 리눅스가 "the last major gap" 에 맞았다 | [7] |
| Tanenbaum (2004) | BSD 가 소송에 묶인 동안 리눅스가 "breathing space" 를 얻었다. GNU 는 "sort of went nowhere" | [3] |

셋은 서로 부딪치지 않고 겹쳐 읽힌다.\
GNU 는 커널 밖을 채워 두었고 [7], Tanenbaum 이 자유 유닉스의 자리를 채우리라 본 둘(GNU · 버클리) [3] 가운데 Hurd 는 준비되지 않았으며 [6] [13], BSD 는 1992 \~ 1994 년 소송에 걸려 있었다 [2] [3].\
그 자리에 "지금 돌아가는" 커널이 GNU 와 같은 허가서를 달고 나타났다 [12] [14].

무엇을 내려놓았나도 세 출처에 그대로 있다.\
Torvalds 는 이론과 미학의 점수를 내주었고("From a theoretical (and aesthetical) standpoint linux looses.") [13], 처음에는 다른 칩으로 옮길 생각도 하지 않았다("porting is impossible") [11].\
그 대가로 얻은 것은 빨리 돌아가는 단순한 커널이었다 — 0.01 의 안내문은 구현의 기준을 "get it working fast" 라고 적는다 [10].

## 남긴 것 — 오늘 우리가 쓰는 것

**커널과 그 위의 것이 따로 만들어진다.**\
리눅스는 커널이고, 셸 · 컴파일러 · 라이브러리는 GNU 를 비롯한 다른 곳에서 왔다 [7] [10].\
이 나뉨이 이름 다툼도 남겼다 — Stallman 은 전체 시스템을 "GNU/Linux" 라 불러야 한다고 하고, 어떤 배포판에서 GNU 소프트웨어가 소스의 약 28%, 리눅스가 약 3% 였다는 조사를 든다 [7].\
누가 옳은지는 이 편이 판정하지 않는다 — 다만 커널과 사용자 공간이 다른 손에서 왔다는 사실 자체는 양쪽 글이 모두 적는다 [7] [10].

**시스템 콜이 경계선이 됐다.**\
1.0 의 `COPYING` 은 시스템 콜로 커널을 쓰는 프로그램은 GPL 의 "derived work" 가 아니라고 못 박았다 [15].\
커널 쪽에서 보면 시스템 콜은 사용자 프로그램과 맺은 약속이고, 그 약속만 지키면 위의 프로그램은 누가 어떤 허가서로 만들어도 된다 [14].

**이 갈래가 따라갈 줄기가 여기서 시작한다.**\
같은 커널 하나 위에서 사용자 공간만 갈라 주는 것이 뒤 편들이 다룰 격리와 컨테이너다.\
이 저장소의 `cs/os/28-containers-namespaces-cgroups` 노트는 컨테이너를 "커널을 공유하는 보통 프로세스" 로 설명한다 — 커널과 그 위를 나눠 생각하는 습관이 그 설명의 바탕이다.\
격리의 조각이 쌓인 순서는 「04 격리의 역사」 편(준비 중)의 몫이다.

이 편의 물음으로 돌아가면, 세 당사자의 글을 겹쳐 읽은 답은 이렇다.\
리눅스가 빈자리를 채운 것은 설계가 가장 앞서서가 아니라, **Hurd 는 준비되지 않았고 BSD 는 소송에 걸려 있던 때에 지금 돌아가는 커널로 그 자리에 있었기 때문**이다 [2] [3] [13].\
그리고 GPL 로 바꾼 덕에 그 커널은 GNU 의 나머지와 같은 조건으로 묶여 나갈 수 있었다 [7] [12].

## 용어 풀이

본문에서 이미 인용 블록으로 푼 말(커널 · GPL · 시스템 콜 · 모놀리식 커널 / 마이크로커널)은 그 자리에 두고 여기서 되풀이하지 않았다.

- **Multics** — 벨 연구소가 함께 만들다 빠져나온 시분할 운영체제. 유닉스라는 이름은 이것을 비튼 것이다 [1].
- **BSD(Berkeley Software Distribution)** — 버클리 대학이 유닉스 위에 쌓아 내놓은 판 [2].
- **MINIX** — Tanenbaum 이 가르치려고 쓴, AT&T 코드가 없는 작은 유닉스 흉내 [3].
- **카피레프트(copyleft)** — 고친 것을 나눌 때도 같은 자유를 주게 하는 허가 방식. 0.12 안내문은 GPL 을 "the GNU copyleft" 라고 부른다 [12].
- **Hurd** — Mach 위에서 도는 GNU 의 커널. 1991 년 11 월에 GNU 의 공식 커널로 정해졌다 [6].
- **USL(Unix System Laboratories)** — 유닉스를 개발하고 팔려고 AT&T 가 떼어 낸, AT&T 가 대부분을 가진 자회사 [2].

## 출처

이 편은 원본 저장소 없이 아래 출처를 열어 새로 썼다(모두 2026-12-22 에 열었다).\
인용은 출처의 글자 그대로이고, 날짜는 글에 박힌 날짜 또는 저장소 파일의 날짜다.

| # | 제목 | URL | 발행일 | 종류 |
|---|------|-----|--------|------|
| 1 | Dennis M. Ritchie, The Evolution of the Unix Time-sharing System | https://www.nokia.com/bell-labs/about/dennis-m-ritchie/hist.html | 1979 발표 · 1984-10 재수록 | 1차 · 당사자의 글 |
| 2 | Marshall Kirk McKusick, Twenty Years of Berkeley Unix (Open Sources) | https://www.oreilly.com/openbook/opensources/book/kirkmck.html | 1999-01 | 1차 · 당사자의 회고 |
| 3 | Andrew S. Tanenbaum, Some Notes on the "Who Wrote Linux" Kerfuffle, Release 1.5 | https://www.cs.vu.nl/~ast/brown/ | 2004-05-20 | 1차 · 당사자의 글 |
| 4 | GNU 프로젝트 — Initial Announcement | https://www.gnu.org/gnu/initial-announcement.html | 1983-09-27 | 1차 · 공식 문서 |
| 5 | GNU 프로젝트 — The GNU Manifesto | https://www.gnu.org/gnu/manifesto.html | 1985 | 1차 · 공식 문서 |
| 6 | GNU Hurd — An Incomplete GNU Hurd Timeline | https://www.gnu.org/software/hurd/history.html | 상시 갱신 | 1차 · 공식 문서 |
| 7 | Richard Stallman, Linux and the GNU System | https://www.gnu.org/gnu/linux-and-gnu.html | 상시 갱신 | 1차 · 당사자의 글 |
| 8 | GNU General Public License, Version 1 | https://www.gnu.org/licenses/old-licenses/gpl-1.0.html | 1989-02 | 1차 · 허가서 원문 |
| 9 | GNU General Public License, Version 2 | https://www.gnu.org/licenses/old-licenses/gpl-2.0.html | 1991-06 | 1차 · 허가서 원문 |
| 10 | Notes for linux release 0.01 (RELNOTES-0.01) | https://www.kernel.org/pub/linux/kernel/Historic/old-versions/RELNOTES-0.01 | 1991 | 1차 · 릴리스 노트 |
| 11 | Linus Torvalds, LINUX's History (1991 년 글 모음과 그의 주석) | https://www.cs.cmu.edu/~awb/linux.history.html | 1992-07-31 | 1차 · 당사자의 글(CMU 서버의 사본) |
| 12 | RELEASE NOTES FOR LINUX v0.12 (RELNOTES-0.12) | https://www.kernel.org/pub/linux/kernel/Historic/old-versions/RELNOTES-0.12 | 1992-01 | 1차 · 릴리스 노트 |
| 13 | The Tanenbaum-Torvalds Debate (Open Sources 부록 A) | https://www.oreilly.com/openbook/opensources/book/appa.html | 글은 1992-01-29 \~ · 책은 1999-01 | 1차 · 당시 뉴스그룹 글의 전재 |
| 14 | Linus Torvalds, The Linux Edge (Open Sources) | https://www.oreilly.com/openbook/opensources/book/linus.html | 1999-01 | 1차 · 당사자의 글 |
| 15 | kernel.org `v1.0` 폴더 목록과 `linux-1.0.tar.xz` 의 `README` · `COPYING` | https://www.kernel.org/pub/linux/kernel/v1.0/ | 1994-03-13(폴더 목록의 날짜) | 1차 · 배포 기록 |
| 16 | kernel.org `Historic` 폴더의 `linux-0.01.tar.gz` · `old-versions/linux-0.12.tar.gz`(압축 안 파일 날짜) | https://www.kernel.org/pub/linux/kernel/Historic/ | 0.01 의 가장 늦은 파일 1991-09-18 · 0.12 의 폴더 1992-01-16 | 1차 · 배포 기록 |

- [11] 은 Torvalds 가 1992-07-31 에 1991 년의 뉴스그룹 글을 모으고 주석을 단 글을 카네기멜런 대학 서버가 옮겨 둔 사본이다. 원래의 뉴스그룹 글(Google Groups 보관본)은 열어 보지 않았다.
- [13] 은 1992 년 comp.os.minix 의 글들을 1999 년 책 Open Sources 가 부록으로 다시 실은 것이다. 날짜와 글은 그 부록에 실린 머리줄(`Date:`) 그대로다.
- [15] · [16] 의 날짜는 kernel.org 의 폴더 목록과 압축 파일 안의 파일 날짜다. [16] 의 `old-versions` 폴더에서 `linux-0.11.tar.gz` 가 1994-12-04 로 찍혀 있듯이, 폴더 목록의 날짜는 올린 날일 수 있어 릴리스 날과 같다고 보장하지 않는다 — 그래서 1.0 은 "1994-03" 까지만 본문 제목에 썼다.
- 0.12 의 날짜 1992-01-05 는 [11] 의 "Actually, 0.12 was out January 5th" 를 따랐다. [16] 의 `linux-0.12.tar.gz` 안 파일 날짜(가장 늦은 것 1992-01-16)는 그보다 늦다 — 지금 남은 압축 파일이 1 월 5 일에 낸 그대로의 판은 아닐 수 있다.

### 확인하지 못해 뺀 것

아래 표는 쓸까 했지만 출처를 열어 확인하지 못해 넣지 않은 것이다.

| 주장하지 않은 것 | 어디를 열었나 | 무엇을 못 찾았나 |
|------------------|--------------|------------------|
| 1.0 을 어느 날 어떤 글로 발표했나 | [15] 의 폴더 목록 · `README` · `CHANGES` | 발표 글과 발표 날짜(폴더 목록의 파일 날짜만 있다) |
| 0.01 의 정확한 공개 날짜 | [11] · [16] | Torvalds 도 "I'd guess" 로 적는다. 파일 날짜는 마지막 수정 날일 뿐이다 |
| "386BSD 가 있었다면 리눅스를 쓰지 않았을 것" 같은 Torvalds 의 말 | [11] · [13] · [14] | 그런 문장. [13] 에는 GNU 커널에 대한 같은 꼴의 문장만 있다 |
| chroot 가 유닉스에 언제 들어왔나 | [1] · [2] | chroot 에 대한 서술(이 갈래의 04 편에서 따로 찾는다) |
| 리눅스라는 이름을 누가 지었나 | [10] · [11] | 이름의 유래에 대한 서술 |
