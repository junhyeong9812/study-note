# Spring — 그 뒤 (2026-12-22 기준)

> 이 편은 2026-09-20 에 처음 썼고 2026-12-10 · 2026-12-22 에 이어 썼다.\
> 2026-12-22 에 이은 자리는 **「2026-12-10 뒤」** 라고 표시했다 — 그 표시가 없는 문장은 2026-12-10 판 그대로다.\
> 이어 쓴 자리는 소제목·표의 행·문단 머리에 **「2026-09-20 뒤」** 라고 표시했다. 표시가 없는 문장은 2026-09-20 판 그대로이고, 그 뒤 사실이 바뀐 문장만 고쳤다.\
> 2026-09-20 판의 문장이 틀렸던 자리는 지우지 않고 **「정정(2026-12-10)」** 표시와 함께 고쳤다.\
> 2026-12-10 뒤에 출처를 다시 열어 2026-09-20 판의 문장이 틀렸음을 알게 된 자리도, 지우지 않고 같은 **「정정(2026-12-10)」** 표시로 바로 옆에 고쳤다(2026-12-17 에 다시 열어 확인했다).

## 원본이 멈춘 자리

원본 repo 의 마지막 두 편은 `framework-7.x.md` 와 `boot-4.x.md` 다.\
두 편 모두 **RC·마일스톤이 아니라 GA(정식 출시)까지** 다뤘다 — 원문에 적힌 대로 옮기면 이렇다.

| 원문 | 원문이 적은 마지막 사건 | 원문의 표현 |
|------|------------------------|-------------|
| `framework-7.x.md` | Spring Framework **7.0 GA — 2025년 11월 13일**, 후속 **7.0.1 — 2025년 11월 20일** | "최초 출시: 7.0 GA — 2025년 11월 13일 (후속 7.0.1 — 2025년 11월 20일)" |
| `boot-4.x.md` | Spring Boot **4.0 GA — 2025년 11월 20일**, 후속 **4.0.1 — 2025년 12월 18일** | "**최초 출시**: Spring Boot 4.0 GA — 2025년 11월 20일 (후속 4.0.1 — 2025년 12월 18일)" |

그래서 **원본이 멈춘 자리는 Spring Boot 4.0.1(2025-12-18)** 이다.\
이 문서가 처음 메운 간격은 그 뒤부터 **2026-09-20** 까지 — 약 9개월이었다.\
2026-09-20 뒤 — 2026-12-10 에 이어 쓰면서 간격이 **2026-12-10** 까지, 약 12개월로 늘었다.

원문이 열어 둔 채로 끝낸 자리도 하나 있다.\
`boot-4.x.md` 의 「출시 시점 버전 상황」 절이 **"4.1은 GA 이후 별도 개발 라인(마일스톤)으로 진행된다"** 라고만 적고 끝난다.\
이 문서의 「원문이 「예정」이라 한 것은 어떻게 됐나」 절이 그 자리를 받는다.

> **GA (General Availability)** — 정식 출시. 프리뷰·RC(Release Candidate)·마일스톤(M1, M2…)을 거친 뒤 운영에 써도 된다고 공표하는 단계다.\
> 예: Spring Framework 7.0 은 2025-11-13 에 GA 가 됐고, 그 전의 7.0.0-M1~RC 는 GA 가 아니다.

## 그 뒤 무슨 일이 있었나

### 1. Spring Framework — 7.0.x 패치가 이어졌고, 7.1 은 2026-11-19 에 GA 가 됐다

원문이 7.0.1(2025-11-20)에서 끝낸 뒤 7.0.x 는 패치 라인으로 계속 나왔다.
스프링 블로그 릴리스 공지로 확인한 2026년 발표는 이렇다.

| 버전 | 발표일 | 출처 |
|------|--------|------|
| 7.0.3 | 2026-01-15 | spring.io 블로그 |
| 7.0.4 | 2026-02-12 | spring.io 블로그(6.2.16 과 동시) |
| 7.0.5 | 2026-02-18 | spring.io 블로그 |
| 7.0.6 | 2026-03-13 | spring.io 블로그(6.2.17 과 동시) |
| 7.0.7 | 2026-04-17 | spring.io 블로그(6.2.18 과 동시) |
| 7.0.8 | 2026-06-08 | spring.io 블로그(6.2.19 와 동시) |
| 7.0.9 | 2026-08-20 | GitHub releases(블로그 공지를 찾지 못했다) |
| 2026-09-20 뒤 — 7.0.10 | 2026-10-22 | GitHub releases(블로그 공지를 찾지 못했다) |
| 2026-09-20 뒤 — 7.0.11 | 2026-11-19 | GitHub releases(블로그 공지를 찾지 못했다 · 7.1.0 과 같은 날) |

**7.0.9 에는 스프링 블로그의 개별 공지가 없다.**\
저장소의 releases 페이지가 v7.0.9 를 Latest 로, 같은 날짜의 v7.1.0-M1 을 Pre-release 로 싣는다.\
블로그의 릴리스 카테고리 목록은 전수가 아니다 — 패치 라인의 마감은 저장소의 releases/tags 로 확인해야 한다.

**7.1 은 2026-09-20 에는 GA 가 아니었다.**\
그때 GitHub 위키의 7.1 릴리스 노트가 스스로 이렇게 적었다 — "This is a preview page for Spring Framework 7.1.0, scheduled for November 2026."\
즉 **2026년 11월 예정**이었고, 그때 나와 있던 건 마일스톤(**7.1.0-M1 — 2026-08-20**, 저장소 releases 에 Pre-release 로 표시)이었다.\
(2026-09-20 뒤 — 그 예정대로 11월에 GA 가 됐다. 아래 「2026-09-20 뒤 — 7.1.0 GA」를 본다.)

7.1 프리뷰 페이지가 (2026-09-20 에) 예고한 것 중 눈에 띄는 것:

- **`RestTemplate` 의 공식 deprecated** — "RestTemplate and related types are formally deprecated as of 7.1. Their actual removal is scheduled for Spring Framework 8.0 (not yet scheduled)."\
  deprecated 는 **삭제가 아니다.**\
  실제 제거는 8.0 으로 잡혀 있고, 그 8.0 은 아직 일정조차 안 잡혔다("not yet scheduled").
- RFC 10008 의 **QUERY HTTP 메서드** 지원, `MultipartHttpMessageConverter` 신설(멀티파트를 쓰는 것뿐 아니라 **읽는** 것도 가능).
- 최소 요구 상향 — Jackson 3.1, Hibernate ORM 7.3, MockMvc 연동의 HtmlUnit 5.4.

#### 2026-09-20 뒤 — 7.1.0 GA (2026-11-19)

**Spring Framework 7.1.0 이 2026-11-19 에 나왔다.**\
저장소 releases 페이지가 v7.1.0 을 "19 Nov 22:03" 에 낸 것으로 적고, 같은 시각에 7.0 라인의 v7.0.11 도 함께 나왔다.\
그 사이의 단계는 저장소 releases 에 Pre-release 로 올라 있다 — **M1(2026-08-20) → M2(2026-09-24) → RC1(2026-10-22) → RC2(2026-11-05) → GA(2026-11-19)**.\
(날짜는 GitHub 이 적는 UTC 시각 기준이다. 7.1.0 의 "22:03" 은 한국 시각으로는 11월 20일 아침이다.)

**7.1.0 에도 스프링 블로그의 개별 공지가 없다.**\
블로그 releases 카테고리 목록에서 Spring Framework 의 마지막 공지는 「Spring Framework 7.0.8 and 6.2.19 Available Now」(2026-06-08)다 — 7.0.9 · 7.0.10 · 7.0.11 · 7.1.0 은 저장소 releases 로만 확인된다(어디를 열었는지는 아래 「확인하지 못한 것」).

GA 판 릴리스 노트는 2026-09-20 판이 옮긴 프리뷰와 이렇게 다르다.

| 항목 | 2026-09-20 의 프리뷰 | 2026-12-10 의 GA 판 (위키 "edited this page Nov 24, 2026") |
|------|---------------------|-------------------------------------------------------|
| 머리 문장 | "This is a preview page for Spring Framework 7.1.0, scheduled for November 2026." | **없다** — 위키 이력상 2026-11-23 판에서 빠졌다 |
| Hibernate ORM | "Hibernate ORM 7.3 support" | "Hibernate ORM 7.4 support; runtime compatibility with Hibernate ORM 7.1, 7.2 and 7.3 is retained for the time being." |
| Jackson | Jackson 3.1 | "Jackson 3.1 LTS baseline; runtime compatibility with Jackson 3.2 and 3.3 for opt-in upgrades." |
| `RestTemplate` | "formally deprecated as of 7.1" · 제거는 8.0 "(not yet scheduled)" | **같은 문장 그대로** |
| QUERY 메서드 · `MultipartHttpMessageConverter` | 예고 | GA 판 「New and Noteworthy」에 그대로 있다 |

GA 판이 새로 든 것 가운데 눈에 띄는 것:

- **JPA 4.0 · Hibernate ORM 8.0 의 선택적 지원** — "Spring Framework 7.1 extends its optional support for the upcoming JPA 4.0 and Hibernate ORM 8.0".\
  같은 절이 기존 앱은 **7.0.11 에서도 Hibernate 8.0 위에서 돌 수 있고**, JPA 4.0 의 새 기능에는 7.1 이 필요하다고 적는다.
- **`JdbcClient` 의 배치 업데이트 API** — `JdbcTemplate` 의 `batchUpdate` 를 대신하는 fluent API.
- **Spring MVC 의 Problem Details 렌더링** — 처리되지 않은 예외를 RFC 9457 형식으로 내보내는 opt-in 설정.
- **`HandlerMappingIntrospector` 제거**(「Removed APIs」 절) — 원래 Spring Security 가 내부적으로 쓰던 클래스라, 이것에 기대어 `CorsConfigurationSource` 빈을 얻던 앱은 그 빈이 없어질 수 있다고 적는다.

⚠️ **GA 판 노트가 아직 나오지 않은 7.1.1 을 이미 적는다.**\
「Hibernate Validator 9.2 support」 절이 "Spring Framework 7.1.1 supports the just-released Hibernate Validator 9.2" 라 적지만, 2026-12-10 의 `api.spring.io` 릴리스 목록에서 7.1.x 의 GA 는 **7.1.0 하나**이고 7.1.1 은 `7.1.1-SNAPSHOT` 이다.

### 2. Spring Boot — 4.1 이 GA 로 나왔다 (2026-06-10)

원문이 "마일스톤으로 진행된다"고만 적고 끝낸 4.1 이 **정식 출시됐다.**

- **4.1.0 GA — 2026년 6월 10일.** 그 전의 단계는 M1(2026-01-22) → M2(2026-02-19) → M3(2026-03-20) → M4(2026-03-26) → RC1(2026-04-23) 이었다.
- 릴리스 노트가 적는 4.1.0 의 의존 버전은 **Spring Framework 7.0.8** 이다 — **7.1 이 아니다.**\
  Boot 의 마이너 번호가 오른다고 Framework 의 마이너 번호가 따라 오르지는 않는다.
- 블로그가 적은 4.1 의 highlights: **Spring gRPC 지원**, Jackson 설정 프로퍼티·커스터마이즈 갱신, **`InetAddressFilter` 를 통한 HTTP 클라이언트 SSRF 완화**, OpenTelemetry 를 포함한 관측성 갱신, Log4j 의 파일 로테이션 지원.
- 릴리스 노트가 덧붙이는 것: `spring.config.import` 에 인코딩 지정, 비동기 메서드의 컨텍스트 전파, **MongoDB 를 쓰는 Spring Batch 자동 설정**, Redis 리스너 자동 설정, info 액추에이터의 프로세스 정보. 또 jOOQ 지원 버전이 3.20 으로 올라가면서 **그 의존성만은 Java 21 이상**을 요구한다.
- 이후 **4.1.1 — 2026년 8월 20일**(98건의 버그 수정·문서 개선·의존성 갱신), 4.0.x 라인도 **4.0.8 — 2026년 8월 20일**까지 이어졌다.
- **4.2.0-M1 — 2026년 8월 20일.** 이건 **마일스톤이지 GA 가 아니다.**\
  113건의 개선·수정을 담았고 AMQP 1.0 지원, Buildpacks 의 이미지 기반 빌드 캐시가 거론된다.\
  의존성으로 **Spring Framework 7.1.0-M1** 을 끌어온다.

**마일스톤 단계에서 들어갔다가 빠진 것도 있다.**\
4.1.0-M3(2026-03-20)이 AMQP 1.0 지원과 RabbitMQ Streams SSL 을 담았는데, 엿새 뒤 **M4(2026-03-26)가 그 Rabbit·AMQP 변경을 되돌리고 전달 시점을 Spring Boot 4.2 로 미뤘다.**\
M3 에서 올라오던 사용자는 AMQP 스타터 POM 을 되돌려야 했다.\
AMQP 1.0 은 그래서 4.1 이 아니라 **4.2.0-M1 의 항목으로 다시 나타난다.**\
「마일스톤에 있었다」가 「정식에 들어간다」가 아님을 보여 주는 자리다.\
(2026-09-20 뒤 — AMQP 1.0 은 4.2.0 GA 공지의 highlights 첫 항목으로 정식에 들어갔다. 아래 「2026-09-20 뒤 — 4.2.0 GA」를 본다.)

> **마일스톤(M) · RC · GA** — 한 버전이 정식이 되기까지의 단계다.\
> M1, M2… 는 개발 중 스냅샷, RC(Release Candidate)는 출시 후보, GA 가 정식이다.\
> 예: Boot 4.1 은 M1→M4→RC1 을 거쳐 2026-06-10 에 GA 가 됐고, Boot 4.2 는 2026-09-20 에는 M1 까지만 나와 있었다(그 뒤 M2→RC1→RC2 를 거쳐 2026-11-19 에 GA).

#### 2026-09-20 뒤 — 4.2.0 GA (2026-11-19)

**Spring Boot 4.2.0 이 2026-11-19 에 정식 출시됐다.**\
그 전의 단계는 M1(2026-08-20) → M2(2026-09-25) → RC1(2026-10-23) → RC2(2026-11-06) 이었다(각 블로그 공지의 날짜).

- **이번에는 Framework 의 마이너가 함께 올랐다** — 4.2.0 릴리스 노트의 의존성 갱신 목록이 **Spring Framework 7.1.0** 을 적는다.\
  4.1.0 이 7.0.8 위에 섰던 것(위)과 다르다. 두 경우를 놓고 규칙을 말하지는 않는다 — 출처가 적는 것은 각 판의 의존 버전뿐이다.
- 공지가 적은 highlights: **AMQP 1.0 지원**("both generic and tailored for RabbitMQ"), OpenTelemetry semantic conventions 의 opt-in 지원, LDAP 의 SSL bundle 지원(내장 LDAP 서버 포함), Cloud Native Buildpacks 의 레지스트리 기반 빌드 캐시, Buildpacks 이미지의 기본 바탕을 **Ubuntu 26.04** 로, 실행 jar 의 시작 속도 개선.
- **`RestTemplate` 지원의 deprecated** — 공지가 4.2.0 이 "also deprecates `RestTemplate` and `TestRestTemplate` support, in favor of `RestClient` and `RestTestClient`" 라 적는다.\
  릴리스 노트는 그 까닭을 Framework 쪽에 둔다 — "With Spring Framework 7.1 deprecating `RestTemplate` for removal, Spring Boot's supporting infrastructure has been deprecated as well, in favor of `RestClient`".
- **Apache Pulsar 지원의 deprecated** — 릴리스 노트: "Spring for Apache Pulsar 2.0.8 is its final release under the Spring umbrella." 프로젝트가 Apache Software Foundation 으로 옮겨 갔기 때문이라고 같은 절이 적는다.\
  ASF 로 옮긴다는 소식은 2026-11-10 의 공지 「Announcing a New Home for Spring for Apache Pulsar」가 알렸다 — 프로젝트가 Apache Pulsar 의 하위 프로젝트가 되고 이름이 "Apache Pulsar support for Spring" 이 되며, Boot 스타터는 "Version 2.0.8 will remain available with Spring Boot 4.2.0." 이라고 적는다.
- **`spring-boot-starter-amqp` 가 AMQP 1.0 용이 됐다 — 0.9 는 rabbitmq 스타터로 옮긴다** — 기존 `spring-boot-starter-amqp` 는 이제 범용 AMQP 1.0 지원을 주고, RabbitMQ 의 AMQP 0.9 를 계속 쓰려면 `spring-boot-starter-rabbitmq` 로 옮기라고 릴리스 노트가 적는다.
- **알려진 비호환** — 릴리스 노트의 「Incompatibility with Spring Cloud Bindings」 절: Paketo 의 Spring Boot buildpack 이 자동으로 거는 Spring Cloud Bindings 가 4.2 와 맞지 않아 시작이 실패하고, 고쳐질 때까지 `BP_SPRING_CLOUD_BINDINGS_DISABLED` 를 `true` 로 두라고 한다.
- **Kotlin** — 의존성 갱신 목록이 4.1 은 **Kotlin 2.3.21**, 4.2 는 **Kotlin 2.4.21** 을 적는다(각 판 릴리스 노트의 「Dependency Upgrades」).

그 사이 패치 라인도 두 번 나왔다(블로그 공지 날짜 · 괄호 안은 공지가 적은 건수).

| 날짜 | 4.1.x | 4.0.x |
|------|-------|-------|
| 2026-10-23 | **4.1.2** (126건) | **4.0.9** (99건) |
| 2026-11-20 | **4.1.3** (112건) | **4.0.10** (97건) |

※ **블로그와 GitHub 의 날짜가 하루 어긋난다.** 4.1.2 · 4.0.9 의 GitHub 릴리스는 2026-10-22, 4.1.3 · 4.0.10 은 2026-11-19 (둘 다 UTC)다 — 위 표는 공지 페이지가 보여 주는 날짜를 따랐다.

### 3. 지원 종료 — OSS 지원과 상용 지원은 다르다

이 갈래는 **두 종류의 「지원」을 섞으면 안 된다.**

> **OSS 지원 / 상용 지원** — OSS(오픈소스) 지원은 누구나 받을 수 있는 무상 패치다.\
> 상용 지원은 유료 구독자에게만 나가는 연장 패치다.\
> 예: Spring Boot 3.5 는 OSS 지원이 끝난 뒤에도 상용 지원 경로는 남아 있다.

2026-09-20 까지 스프링 블로그가 **1차 출처로 적은** 것은 다음 두 건이다.

| 라인 | 마지막 OSS 릴리스 | 블로그가 쓴 표현 |
|------|------------------|------------------|
| Spring Framework 6.2.x | **6.2.19 — 2026-06-08** | "6.2.19 is **most probably** the last OSS release of the 6.2.x generation, so please consider upgrading to 7.0.x at your earliest convenience" |
| Spring Boot 3.5.x | **3.5.16 — 2026-06-25** | "This is the last OSS release of the 3.5.x generation" — 4.0.x 나 4.1.x 로 올리라 권하고, **"commercial support is also available"** 이라 덧붙인다 |

표현 차이를 그대로 옮겼다 — Framework 쪽은 **"most probably"**(아마도)라고 여지를 남겼고, Boot 쪽은 단정했다.

**고정 날짜는 지원 정책 페이지가 아니라 프로젝트 페이지의 Support 탭에 있다.**\
spring.io 의 지원 정책 페이지(`spring.io/support-policy/`)는 **고정 날짜 표가 아니라 기간 규칙**만 적는다 — Spring Boot 의 마이너 릴리스는 최소 13개월(구독 시 25개월), 메이저는 최대 3년, 그리고 **한 메이저의 마지막 마이너에는 5년의 엔터프라이즈 지원이 추가**된다는 식이다.\
날짜 자체는 **프로젝트 페이지의 Support 탭**(`spring.io/projects/spring-boot#support` — 데이터는 `api.spring.io/projects/spring-boot/generations`)이 싣는다.\
위 표의 3.5.16 공지가 "last OSS release" 에 건 링크가 바로 그 Support 탭이다.

| 세대 | OSS 지원 종료 | 상용 지원 종료 |
|------|--------------|----------------|
| Spring Boot 3.5.x | 2026-06-30 | **2032-06-30** |
| Spring Boot 4.0.x | 2026-12-31 | 2027-12-31 |
| Spring Boot 4.1.x | 2027-07-31 | 2028-07-31 |
| 2026-09-20 뒤 — Spring Boot 4.2.x | 2027-12-31 | 2028-12-31 |

3.5.x 의 상용 지원만 2032년으로 멀다는 점이 눈에 띈다 — 출처가 적는 것은 날짜뿐이고, 이 문서는 그 날짜가 어느 규칙에서 나왔는지를 계산해 덧붙이지 않는다.

#### 2026-09-20 뒤 — 지원 일정에서 바뀐 것과 다가오는 것

**Spring Boot 4.0.x 의 OSS 지원이 2026-12-31 에 끝난다.**\
2026-12-10 에 다시 연 generations 데이터에서도 4.0.x 의 OSS 지원 종료일은 2026-12-31 그대로다 — 2026-12-10 현재 4.0.x 의 최신 판은 4.0.10(2026-11-20)이고, `api.spring.io` 릴리스 목록에는 `4.0.11-SNAPSHOT` 이 올라 있다 — 4.0.11 이 OSS 로 나올지는 이 문서가 확인하지 못했다.\
(같은 보안 권고들이 3.5.x 의 수정판 3.5.18 을 "Enterprise Support Only" 로 적는다 — 2026-06-30 에 OSS 지원이 끝난 3.5.x 가 상용 쪽에서 이어지는 모습이다.)

**Spring Framework 쪽의 날짜**는 2026-09-20 판이 표로 적지 않았다. 같은 꼴의 데이터(`api.spring.io/projects/spring-framework/generations`)를 2026-12-10 에 열어 본 값이다.

| 세대 | OSS 지원 종료 | 상용 지원 종료 |
|------|--------------|----------------|
| Spring Framework 6.2.x | 2026-06-30 | 2032-06-30 |
| Spring Framework 7.0.x | 2027-07-31 | 2028-07-31 |
| Spring Framework 7.1.x | 2027-12-31 | 2028-12-31 |

**6.2.x 의 「most probably」는 그대로 마지막이 됐다.**\
저장소 태그 목록에 6.2.19 다음의 6.2.x 태그가 없다(2026-12-10).\
6.2 라인 자체는 상용 쪽으로 이어진다 — 2026-11-19 의 보안 권고 CVE-2026-59374 가 영향 범위를 "6.2.0 - 6.2.20" 으로 적고 수정판 **6.2.21** 을 "Enterprise Support Only" 로 표시한다(OSS 수정판은 7.0.11 하나뿐이다).\
그보다 앞서 2026-08-20 의 보안 권고들(예: CVE-2026-47883 「Spring Framework Open Redirect in UrlHandlerFilter」)이 영향 범위를 "6.2.0 - 6.2.19" 로 적고 수정판 **6.2.20** 을 "Enterprise Support Only" 로 표시한다 — 6.2.19 다음 판부터 상용으로 넘어갔다는 뜻이다. 같은 꼴의 2026-08-20 Framework 권고가 17건이다(권고 목록에서 이 문서가 센 값).

### 4. Spring AI — 2.0 이 GA 가 됐다 (2026-06-12)

원본 repo 의 어느 편도 Spring AI 를 다루지 않는다.\
기존 편의 몫이 아니므로 여기 적는다.

- **Spring AI 2.0.0 GA — 2026년 6월 12일.** RC1(2026-06-06)·RC2(2026-06-09)를 거쳤다.
- 블로그가 명시하는 대응 관계: **"Spring AI 2.0 has been designed to be used with Spring Boot 4.0 / 4.1 and Spring Framework 7.0"**.
- 2.0 에서 바뀐 것으로 블로그가 드는 것: 코드베이스 전반의 **JSpecify** 널 안정성 애노테이션, Options 를 생성자 대신 **빌더로 만들고 불변으로** 두는 것, 툴 호출 루프를 개별 chat model 구현에서 꺼내 **advisor 체인의 1급 구성요소**로 옮긴 것, **Jackson 3** 전환과 `JsonHelper`, 공급자별 구현 변종 축소(예: OpenAI 가 3종 → SDK 기반 1종), 프로퍼티 키에서 인위적인 `.options` 마디 제거.
- GA 글은 `breaking`·`migration` 이라는 말을 쓰지 않는다.\
  대신 **1.x → 2.0.0 항목으로 가는 「Upgrade notes」 링크를 따로 둔다.**
- 이후 **2.0.1 — 2026년 8월 21일**.

Spring AI 는 `spring.io/projects/spring-ai` 에 등재된 **포트폴리오 안의 프로젝트**다 — 보안 블로그도 CVE 를 "across the portfolio" 로 셀 때 같은 틀에서 센다.\
2.0 이 든 변경 목록의 앞 두 항목(JSpecify 널 안정성·Jackson 3)은 Framework 7.0 이 든 두 축과 같은 항목이다.

### 5. 2026년 4~6월 — CVE 가 한꺼번에 쏟아졌다

2026-09-20 까지의 기간에서 릴리스 번호만큼이나 눈에 띄는 사건이다.

spring.io 블로그 "Spring and Security In The Times Of AI"(2026-06-01)가 숫자를 직접 적는다.

- "April saw a spike in announced CVEs from Spring when compared to the historic averages. In total we announced **26 new CVEs** across the portfolio"
- "March 2026 saw **55** new security reports submitted by the community"
- "April, utilizing new scanning capabilities, we received an unprecedented **482 new security reports across 65 scanned projects**"
- 그 482건 중 **370건은 내부 스캔, 112건은 커뮤니티**에서 왔고, **내부 스캔 결과의 37%는 중복이거나 무효**로 판정됐다.
- 5월의 커뮤니티 신고는 **72건**.

글이 드는 원인은 AI 다 — "AI models have drastically reduced the level of skill and knowledge required to identify potential code patterns that could be vulnerabilities."\
그 여파로 **5월 릴리스 트레인이 6월 8~14일로 밀렸다.**

실제로 그 창에 나온 보안 릴리스가 앞서 적은 6월 8~9일 묶음이다.

- Spring Framework **7.0.8 · 6.2.19** — 2026-06-08
- Spring Security **6.5.11 · 7.0.6 · 7.1.0** — 2026-06-09, **7건의 취약점**을 고쳤다(SAML 처리·XSS·오픈 리다이렉트·권한 없는 사용자 가장 등)\
  ※ 여기 나오는 **Spring Security 7.1.0 은 Spring Framework 7.1 과 별개의 번호**다.\
  두 프로젝트는 버전 번호를 따로 매긴다 — Security 7.1.0 은 2026-06-09 에 나왔고, Framework 7.1 은 2026-09-20 현재 GA 가 아니었다(2026-11-19 에 GA).
- Spring Authorization Server **1.5.8** — 2026-06-09\
  ※ 공지 제목은 「Spring Authorization Server 2026.06 Releases」인데, **2026.06 은 묶음 표기이고 실제 버전 번호는 1.5.8** 이다.\
  같은 공지가 상용 고객용으로 1.3.12·1.4.11 도 함께 든다.

> **오해하기 쉬운 자리** — 「CVE 26건」과 「37% 는 중복·무효」는 **분모가 다른 두 수치**다.\
> **26건은 확정·공지된 CVE 수**다 — 출처가 "we announced **26 new CVEs** across the portfolio" 라 적는다.\
> **37% 는 신고 단계의 비율**이다 — 4월에 내부 스캔으로 들어온 신고 **370건** 가운데 중복이거나 무효로 판정된 몫이다.\
> 그러니 37% 는 26건을 깎는 수치가 아니다.\
> 앞의 수는 공지까지 간 확정치이고, 뒤의 수는 그보다 앞 단계에서 걸러진 비율이다.\
> 출처는 이 폭증을 스캔 역량이 늘어난 결과로 설명한다.\
> 그 이상을 이 문서가 덧붙이지 않는다.

**2026-09-20 판이 빠뜨린 것 — 8월에도 보안 권고가 한꺼번에 나왔다.**\
spring.io/security 의 권고 목록(458건, 2026-12-10)에서 게시일이 **2026-08-20** 인 권고가 **91건**이다.\
2026-09-20 판은 위 6월의 묶음까지만 적고 8월 20일의 릴리스를 「주변 프로젝트」 표에 버전으로만 실었다.\
스프링 팀은 9월 21일 글에서 이 일을 이렇게 적는다 — "When you go from having to publish one or two security advisories to 91 in a single month, how you do so needs to change."(아래 7절)

### 6. 주변 프로젝트도 Boot 4 세대에 맞춰 붙었다

| 프로젝트 | 사건 | 날짜 |
|----------|------|------|
| Spring Cloud | **2025.1.1**(Oakwood) | 2026-01-29 |
| Spring Cloud | **2025.1.2** — "compatible with Spring Boot `4.0.7` and **introduces compatibility for Spring Boot `4.1.0`**" | 2026-06-11 |
| Spring Cloud | **2025.1.3**(Oakwood) — 공지가 적는 기반은 **Spring Boot 4.0.8** 이다. 「정정(2026-12-10)」 공지는 패치 번호를 적지 않는다 — "This release is based on Spring Boot 4.0.x and is compatible with the Spring Boot 4.1.x line as well." 이다(2026-12-17 에 공지를 다시 열어 확인했다). (출처: [Spring Cloud 2025.1.3 (aka Oakwood) Has Been Released](https://spring.io/blog/2026/08/20/spring-cloud-2025-1-3-has-been-released/), 1차) | 2026-08-20 |
| Spring Modulith | **2.1 GA**(2.0.7 · 1.4.12 동시) | 2026-06-11 |
| Spring Modulith | **2.2 M1**(2.1.1 · 2.0.8 · 1.4.13 동시) — M1 은 마일스톤이고, Boot **4.2 M1** · Framework **7.1 M1** 로 지원을 올렸다 | 2026-08-26 |
| Spring AI | **2.0.1** | 2026-08-21 |
| Spring Batch | **6.0.5** 및 **6.1.0-M1** | 2026-08-20 |
| Spring Data | **2026.1.0-M1 · 2026.0.1 · 2025.1.7** | 2026-08-20 |
| Spring Tools | **5.4.0** | 2026-09-09 |
| 2026-09-20 뒤 — Spring Cloud | **2025.1.4** — "based on Spring Boot 4.0.9 and supports Spring Boot 4.1.2 as well" | 2026-10-23 |
| 2026-09-20 뒤 — Spring Cloud | **2026.0.0**(Paddington) GA — "This release is based on Spring Boot 4.2.0." Spring Cloud Bus 가 별도 프로젝트가 아니라 Spring Cloud Stream 안으로 들어갔다 | 2026-11-20 |
| 2026-09-20 뒤 — Spring Cloud | **2025.1.5**(Oakwood) — "compatible with Spring Boot 4.0.x and 4.1.x" | 2026-11-20 |
| 2026-09-20 뒤 — Spring Modulith | **2.2 GA**(2.1.3 · 2.0.10 동시) — Boot 4.2 · Framework 7.1 로 빌드 | 2026-11-19 |
| 2026-09-20 뒤 — Spring Batch | **6.1 GA** — 의존성 Spring Framework 7.1.0 · Spring Data 2026.1.0 | 2026-11-19 |
| 2026-09-20 뒤 — Spring Data | **2026.1.0 GA**("4.2") — Redis JSON 지원, JPA 4.0 을 통한 Hibernate 8 지원 | 2026-11-19 |
| 2026-09-20 뒤 — Spring Security | **7.2.0** · 7.1.3 · 7.0.9 (블로그 GA 공지를 찾지 못했다 · GitHub releases, UTC) | 2026-11-20 |
| 2026-09-20 뒤 — Spring AI | **2.0.2**(2.1.0-RC1 과 동시) | 2026-10-23 |
| 2026-09-20 뒤 — Spring AI | **2.1.0 GA** · 2.0.3 — "It is built on Spring Boot 4.2", 2.1.0 과 2.0.3 이 CVE 13건을 고쳤다 | 2026-11-20 |
| 2026-09-20 뒤 — Spring Tools | **5.5.0** — CVE-2026-123885 수정 | 2026-12-09 |

Boot 4.1.0 호환은 **새 릴리스 트레인이 아니라 2025.1.x 의 패치 릴리스 2025.1.2** 에서 들어왔다.\
Boot 4.1.0 이 6월 10일, 2025.1.2 가 그 다음 날인 6월 11일이다.\
한 사례이므로 여기서 경향을 말하지 않는다.\
2026-09-20 뒤 — Boot 4.2.0 에는 **새 릴리스 트레인 2026.0.0** 이 하루 뒤(11월 20일) 맞춰 나왔다. 이것도 이 문서는 경향으로 묶지 않는다.

※ 2025.1.4 의 공지 제목은 「Spring Cloud 2025.1.4 (aka Northfields) Has Been Released」로, 같은 2025.1.x 의 다른 공지들(Oakwood)과 코드명이 다르다. 이 문서는 어느 쪽이 맞는지 판정하지 않고 제목을 그대로 옮긴다.

### 7. 2026-09-20 뒤 — 릴리스 방식이 바뀌었다: 한 달에 하루

**스프링 팀이 2026-09-21 에 릴리스 트레인을 2주에서 하루로 줄였다.**\
글 「Releasing Spring for Modern Challenges」의 요약 문장이 이렇다 — "The Spring release train has been updated from a two week long train to a single day, the Thursday after the third Monday of the month."

> **패치 목요일 ("Patch Thursday")** — 포트폴리오 전체의 패치와 CVE 수정을 한 날에 한꺼번에 내는 방식을 스프링 팀이 부른 이름이다.\
> 예: 같은 글이 "creating a \"Patch Thursday\" if you will for Spring" 이라 적고, 날짜는 원래 Boot 를 내던 "the Thursday after the third Monday of the month" 를 그대로 쓴다.

글이 드는 까닭은 6월 글(5절)의 연장이다 — "We have averaged nearly 80 new community provided security reports a month since March".\
예전에는 포트폴리오의 의존 단계마다 다른 날 릴리스를 냈는데, 그 방식이면 지난 두 트레인에서 매일 새 CVE 수정이 나왔을 것이라고 적는다.

| 글이 예고한 것 | 실제로 |
|----------------|--------|
| "A milestone only train will occur on September 24th." | 9월 23~25일 공지가 모두 마일스톤이다 — Boot 4.2.0-M2(9-25), Spring Data 2026.1.0-M2(9-23), Security 7.2.0-M2(9-24) 등. 같은 창에 패치 공지는 releases 목록에 없다 |
| "The next regular patch train will be on October 22nd." | Framework 7.0.10 · Boot 4.1.2/4.0.9 의 GitHub 릴리스가 10-22 이다(Boot 공지 페이지는 10-23) |
| 11월은 "our November feature releases" | 11-19 에 Framework 7.1.0 · Boot 4.2.0 · Batch 6.1 · Data 2026.1.0 · Modulith 2.2 가 함께 나왔다 |

같은 글은 **보안 권고 게시 방식**도 바꿨다고 적는다 — 블로그 글 대신 spring.io/security 를 CVE 번호·심각도·프로젝트로 찾을 수 있게 다시 만들었다("we have redesigned it to be able to quickly navigate CVEs by id, severity, and project").

### 8. 2026-09-20 뒤 — 11월 19일, 보안 권고 90건

새 방식의 첫 기능 릴리스 날에 보안 권고도 한꺼번에 나왔다.\
spring.io/security 의 권고 목록에서 2026-09-20 ~ 12-10 사이 게시일을 가진 권고는 **90건이고, 전부 2026-11-19** 다(2026-10 게시분은 목록에 없다).

| 심각도 | 건수 |
|--------|------|
| CRITICAL | 4 |
| HIGH | 23 |
| MEDIUM | 51 |
| LOW | 12 |

프로젝트별로는 Spring AI · Spring Framework 13건씩, Spring Integration 12건, Spring Boot 11건 순이다(목록의 `project` 칸을 이 문서가 센 값).\
CRITICAL 4건은 이렇다(권고 제목 그대로).

| CVE | 프로젝트 | 제목 |
|-----|----------|------|
| CVE-2026-59411 | Spring Boot | "Spring Boot Cloud Foundry auto-config disables default servlet security" |
| CVE-2026-59414 | Spring Boot | "Possible authorization bypass due to mismatched path normalization" |
| CVE-2026-59417 | Spring AI | "Cross-User Information Disclosure and Cache Poisoning in Spring AI Redis Semantic Cache" |
| CVE-2026-59367 | Spring LDAP | "Embedded Test LDAP Server Binds to All Network Interfaces with a Hardcoded Administrative Credential in Spring LDAP" |

**권고가 OSS 수정판과 상용 수정판을 나눠 적는다.**\
예를 들어 Boot 의 두 CRITICAL 은 OSS 수정판을 4.1.3 · 4.0.10 으로, 4.1.2.1 · 4.0.9.1 · 3.5.18 을 "Enterprise Support Only" 로 적는다.\
11월 20일 공지의 Boot 4.1.3 · 4.0.10 이 그 OSS 수정판이다.

> **보안 권고 (security advisory)** — 취약점 하나를 CVE 번호, 심각도, 영향 받는 버전, 고친 버전과 함께 알리는 공지다.\
> 예: CVE-2026-59374 권고는 영향 범위 "7.0.0 - 7.0.10" 과 OSS 수정판 7.0.11 을 적는다.

> **Enterprise Support Only** — 고친 판이 상용 구독자에게만 나간다는 표시다(3절의 「상용 지원」).\
> 예: CVE-2026-59374 의 6.2.21 · 6.1.30 · 5.3.51 이 이 표시를 달고 있다.

2026-10 의 인증 기관(eMudhra) 중간 인증서 사고에 스프링 쪽이 낸 것은 **찾지 못했다**(어디를 열었는지는 아래 「확인하지 못한 것」).

### 9. 2026-12-10 뒤 — 12월의 패치 날: 2026-12-17

7절의 새 방식으로 두 번째 패치 날이 왔다.\
GitHub releases 가 적는 시각(UTC)으로 Framework **v7.1.1 · v7.0.12** 는 2026-12-17, Boot **v4.2.1 · v4.1.4 · v4.0.11** 은 2026-12-18 이고, 블로그 공지 「Spring Boot 4.2.1 available now」 · 「Spring Boot 4.1.4 available now」 · 「Spring Boot 4.0.11 available now」의 날짜는 모두 2026-12-17 이다.\
같은 공지는 4.2.1 이 "78 bug fixes, documentation improvements, and dependency upgrades" 를 담았고 CVE 네 건(CVE-2026-59463 \~ 59466)을 고쳤다고 적는다.

⚠️ **날짜가 7절의 규칙과 맞지 않는다.**\
7절의 글은 날짜를 "the Thursday after the third Monday of the month" 로 정했는데, 2026년 12월의 셋째 월요일은 21일이라 그 규칙대로면 24일이다 — 실제 릴리스는 한 주 앞인 17일(목)에 나왔다(이 판단은 달력과 날짜를 맞춰 본 것이다).\
까닭을 적은 1차 출처는 찾지 못했다(아래 「확인하지 못한 것」).

**이 날 나온 판이 2026-12-10 판이 열어 둔 두 줄을 닫았다.**

- **Spring Framework 7.1.1** — 1절이 「7.1 릴리스 노트가 미리 적은 판」으로 둔 그 판이다. `api.spring.io` 릴리스 목록에서 7.1.1 이 `GENERAL_AVAILABILITY` 가 됐고, GitHub 릴리스 노트에 "Support for Hibernate Validator 9.2 BeanProvider SPI" 항목이 있다.
- **Spring Boot 4.0.11** — 3절이 「OSS 로 나올지 확인하지 못했다」고 적은 그 판이다. GitHub releases 에 v4.0.11 이 올라왔고, `api.spring.io` 릴리스 목록도 4.0.11 을 `GENERAL_AVAILABILITY` 로 적는다. 4.0.x 의 OSS 지원 종료일은 generations 데이터에서 여전히 **2026-12-31** 이다.

**보안 권고도 같은 날 한꺼번에 나왔다.**\
spring.io/security 의 권고 목록에서 2026-12-10 뒤 게시일을 가진 권고는 **58건이고, 전부 2026-12-17** 이다(목록의 페이지 데이터를 이 문서가 센 값).

| 심각도 | 건수 |
|--------|------|
| CRITICAL | 2 |
| HIGH | 9 |
| MEDIUM | 42 |
| LOW | 5 |

프로젝트별로는 Spring AI · Spring Security 8건씩, Spring Authorization Server 7건, Spring Framework 6건 순이다(같은 방법으로 센 값).\
CRITICAL 두 건은 모두 Spring LDAP 이다(권고 제목 그대로).

| CVE | 프로젝트 | 제목 |
|-----|----------|------|
| CVE-2026-59455 | Spring LDAP | "Embedded ApacheDS Test LDAP Server Binds to All Network Interfaces in Spring LDAP" |
| CVE-2026-59484 | Spring LDAP | "Spring LDAP Authentication Skips Password Verification with ExternalTlsDirContextAuthenticationStrategy" |

8절의 「OSS 수정판과 상용 수정판을 나눠 적는다」는 그대로다 — 예를 들어 CVE-2026-59455 는 4.2.1 · 4.1.4 · 4.0.8 을 OSS 로, 4.2.0.1 · 4.1.3.1 · 4.0.7.1 · 3.3.11 · 3.2.21 · 2.4.8 을 "Enterprise Support Only" 로 적는다.

## 원문이 「예정」이라 한 것은 어떻게 됐나

원본 두 편(`framework-7.x.md`·`boot-4.x.md`)에서 앞을 내다본 문장은 **한 줄뿐**이다.

| 원문의 문장 | 어떻게 됐나 | 근거 |
|-------------|-------------|------|
| `boot-4.x.md` — "**4.1**은 GA 이후 별도 개발 라인(마일스톤)으로 진행된다." | 그 마일스톤 라인이 **M1(2026-01-22) → M2 → M3 → M4(2026-03-26) → RC1(2026-04-23) → GA(2026-06-10)** 로 끝까지 갔다. 4.1 은 **정식 출시됐다.** | spring.io 릴리스 공지 |

원문이 "예정"이라 적은 것이 실제로 정식이 된, 드문 깔끔한 사례다.\
다만 **원문이 예상하지 않은 방향도 하나 있다** — 4.1 이 Framework **7.1 이 아니라 7.0.8** 위에 섰다는 것이다.

### 2026-09-20 뒤 — 이 문서가 「예정」이라 적은 것은 어떻게 됐나

2026-09-20 판이 출처의 「예정」을 옮긴 문장들이다. 하나씩의 자세한 결과는 「아직 안 끝난 것」 절의 「2026-09-20 에 적은 것 — 그 뒤」에 있다.

| 2026-09-20 판의 문장 | 어떻게 됐나 (2026-12-10) | 근거 |
|----------------------|--------------------------|------|
| Framework 7.1 — "scheduled for November 2026" | **나왔다** — 7.1.0 GA 2026-11-19 | GitHub releases v7.1.0 |
| Boot 4.2 — 4.2.0-M1 까지 | **나왔다** — 4.2.0 GA 2026-11-19 | spring.io 블로그 |
| AMQP 1.0 — 4.2 로 미뤄짐 | **들어갔다** — 4.2.0 GA highlights 첫 항목 | spring.io 블로그 |
| `RestTemplate` — 7.1 에서 deprecated, 제거는 8.0 "(not yet scheduled)" | deprecated 는 **실제가 됐다**(Framework 7.1 · Boot 4.2), 제거는 **아직이다** | 7.1 · 4.2 릴리스 노트 |
| 6.2.x — 6.2.19 가 "most probably" 마지막 OSS | **그대로 마지막이다**(2026-12-10 까지) | 저장소 태그 · CVE-2026-59374 권고 |
| Modulith 2.2 · Batch 6.1 · Data 2026.1.0 — M1 까지 | **모두 나왔다** — 2026-11-19 GA | spring.io 블로그 |
| Boot 4.0.x — OSS 지원 종료 2026-12-31 | **아직이다** — 날짜 그대로 | generations 데이터 |

2026-12-10 뒤 — 2026-12-10 판이 열어 둔 두 줄의 결과다(9절).\
**Framework 7.1.1** 은 2026-12-17 에 나왔고 Hibernate Validator 9.2 쪽 항목을 담았다.\
**Boot 4.0.11** 은 OSS 판으로 나왔다(GitHub releases 2026-12-18 UTC). 4.0.x 의 OSS 지원 종료일 2026-12-31 은 2026-12-22 에도 **아직 오지 않았다**.

## 아직 안 끝난 것

### 2026-12-10 현재

2026-12-10 현재 **정식이 아니거나, 끝나지 않은** 것들이다.\
정식으로 읽지 말 것.

- **`RestTemplate` 의 제거** — 7.1 GA 판 릴리스 노트도 "Their actual removal is scheduled for Spring Framework 8.0 (not yet scheduled)" 를 그대로 적는다.\
  7.1 과 Boot 4.2 에서 일어난 것은 **deprecated** 이고, 제거가 아니다. 8.0 은 여전히 일정이 없다.
- **Spring Boot 4.0.x 의 OSS 지원** — 2026-12-31 에 끝난다(3절). 아직 끝나지 않았다.
- **Spring Framework 7.1.1** — 7.1 릴리스 노트가 Hibernate Validator 9.2 지원을 7.1.1 의 일로 적지만, 2026-12-10 의 릴리스 목록에서는 `7.1.1-SNAPSHOT` 이다(1절).
- **Spring Boot 4.2 와 Spring Cloud Bindings 의 비호환** — 4.2 릴리스 노트가 "Until this is addressed" 라 적은 채로 열려 있다(2절).
- **Spring AI Agent** — Spring AI 2.1.0 GA 공지가 "starts incubating in early December" 라 적은 새 프로젝트다. 인큐베이팅은 정식이 아니다.\
  예고대로 2026-12-03 의 글 「Introducing Spring AI Agent: Type-Safe Agentic Foundations for Java and Kotlin」이 공개를 알렸다 — "Spring AI Agent is incubating in spring-projects-experimental/spring-ai-agent for the next few months" 이고, 그 뒤 "We then plan to merge it into Spring AI as part of Spring AI 3.0 to be released in May 2027." 라 적는다. 같은 글은 JetBrains 와 협업해("Built in strategic collaboration with JetBrains") 만들었고 Java 와 Kotlin 개발자 둘 다를 겨냥한다고 적는다("the goal to give both Java and Kotlin developers a robust and powerful agentic framework on the JVM"). Spring AI 3.0 은 **계획**이지 나온 것이 아니다.

2026-12-10 뒤 — 위 다섯 줄을 2026-12-22 에 다시 본 결과다.\
`RestTemplate` 의 제거와 Spring AI Agent 는 바뀐 것이 없다.\
4.0.x 의 OSS 지원은 2026-12-31 종료를 앞두고 4.0.11 이 OSS 로 나왔다.\
**Framework 7.1.1 은 나왔다**(2026-12-17 — 9절).\
Spring Cloud Bindings 의 비호환은 4.2 릴리스 노트에 같은 문장 그대로다(위키 표기 "edited this page Nov 20, 2026").

### 2026-09-20 에 적은 것 — 그 뒤

2026-09-20 판이 「정식이 아닌 것」으로 적은 여섯 항목이다. 문장은 그대로 두고 결과를 덧붙였다.

- **Spring Framework 7.1** — GA 가 아니다.\
  릴리스 노트 페이지가 스스로 "This is a preview page for Spring Framework 7.1.0, **scheduled for November 2026**" 이라 적는다.\
  나와 있는 것은 7.1.0-M1 등 마일스톤이다.\
  → 2026-09-20 뒤 — **2026-11-19 에 7.1.0 GA.** 프리뷰 문장은 위키에서 빠졌다(1절).
- **Spring Boot 4.2** — GA 가 아니다.\
  **4.2.0-M1(2026-08-20)** 까지다.\
  AMQP 1.0 지원·Buildpacks 이미지 기반 빌드 캐시가 거론되지만 마일스톤 단계의 내용이다.\
  → 2026-09-20 뒤 — **2026-11-19 에 4.2.0 GA.** AMQP 1.0 과 레지스트리 기반 빌드 캐시 둘 다 GA 공지의 highlights 에 있다(2절).
- **`RestTemplate` 의 제거** — 7.1 릴리스 노트 프리뷰가 "formally deprecated as of 7.1" 이라 적지만, 그 **7.1 자체가 아직 GA 가 아니다.**\
  그리고 deprecated 는 제거가 아니다 — "Their actual removal is scheduled for Spring Framework 8.0 (**not yet scheduled**)" 로, 8.0 자체의 일정이 없다.\
  → 2026-09-20 뒤 — deprecated 는 7.1 GA 와 함께 **실제가 됐고**, Boot 4.2 도 `RestTemplate` · `TestRestTemplate` 지원을 deprecated 로 돌렸다. 제거는 여전히 8.0 이고 8.0 일정은 여전히 없다(위 「2026-12-10 현재」).
- **Spring Framework 6.2.x 의 OSS 지원** — 블로그가 6.2.19(2026-06-08)를 **"most probably"** 마지막 OSS 릴리스라 적었다.\
  단정이 아니다.\
  → 2026-09-20 뒤 — 2026-12-10 까지 6.2.19 다음의 OSS 판은 나오지 않았고, 6.2.20(2026-08-20 권고들) · 6.2.21(2026-11-19 권고)은 보안 권고에 상용 판으로만 나온다(3절).
- **Spring Modulith 2.2** — M1(2026-08-26)까지.\
  GA 가 아니다.\
  → 2026-09-20 뒤 — **2026-11-19 에 2.2 GA**(6절).
- **Spring Batch 6.1 · Spring Data 2026.1.0** — M1 까지.\
  GA 가 아니다.\
  → 2026-09-20 뒤 — **둘 다 2026-11-19 에 GA**(6절).

### 확인하지 못한 것

- **상용 지원 종료일이 어느 정책 조항에서 나오는지.**\
  날짜 자체는 프로젝트 페이지 Support 탭(`api.spring.io` 의 generations 데이터)에서 1차로 확인해 위 3절에 적었다.\
  열어 본 것은 `spring.io/support-policy/` 와 그 Support 탭 둘인데, 정책 페이지 쪽은 기간 규칙만 싣기 때문에 그 날짜가 어떤 조항에서 계산돼 나오는지는 확인하지 못했다.
- **가상 스레드·GraalVM 쪽의 4.1 변경.**\
  검색 결과에는 관련 문장이 떠다녔으나, Spring Boot 4.1 릴리스 노트 위키 본문에서 해당 문장을 1차로 확인하지 못했다.\
  Boot 4.0 의 "GraalVM native-image v25 이상" 요구는 **원문이 이미 적은 것**이라 여기 다시 적지 않는다.
- ~~**Spring Boot 4.0.2·4.0.5·4.0.7 의 개별 공지 날짜.**~~ → 2026-09-20 뒤 — **확인했다.**\
  4.0.3(2026-02-19)·4.0.4(2026-03-19)·4.0.8(2026-08-20)은 공지로 확인했다.\
  4.0.2 와 4.0.6 은 Framework 쪽 공지가 존재를 알려 준 것뿐이다 — 7.0.3 공지(2026-01-15)가 "This version will be shipped next week with Spring Boot `4.0.2`." 라 적고, 7.0.7 공지(2026-04-17)가 같은 형식으로 "This version will be shipped next week with Spring Boot `4.0.6`." 라 적는다.\
  나머지는 개별 공지를 열지 못했다.\
  **정정(2026-12-10)** — 이 항목의 제목은 「4.0.2·4.0.5·4.0.7」이라 했는데 본문은 「4.0.2 와 4.0.6」을 다뤄 서로 어긋났다.\
  2026-12-10 에 블로그 releases 목록에서 4.0.x 공지를 모두 찾아 날짜를 확인했다 — **4.0.2 2026-01-22 · 4.0.5 2026-03-26 · 4.0.6 2026-04-23 · 4.0.7 2026-06-10** (각 「Spring Boot 4.0.x available now」 공지의 날짜).
- **2026-09-20 뒤 — 인증 기관 eMudhra 의 중간 인증서 사고(2026-10)에 스프링이 낸 것.**\
  찾지 못했다. 연 곳과 질의: spring.io/security 의 권고 목록 전체(458건)에 2026-10 게시 항목이 없다 · 블로그 releases · engineering · news 목록(제목과 요약)과 이 문서가 본문을 연 2026-09-20 뒤 블로그 글 21편, Boot 4.2 · Framework 7.1 릴리스 노트를 `eMudhra`·`emSign` 으로 찾아 나온 것이 없다 · GitHub 의 spring-framework 저장소 이슈를 `emudhra` 로 찾아 나온 것이 없다.
- **2026-09-20 뒤 — Spring Framework 7.0.10 · 7.0.11 · 7.1.0 의 블로그 공지.**\
  찾지 못했다. 블로그 releases 목록(spring.io 의 페이지 데이터, 2026-12-10)에서 제목에 「Spring Framework」가 든 마지막 글이 2026-06-08 의 7.0.8 · 6.2.19 공지다. engineering · news 목록의 2026-09-15 뒤 글 제목에도 없었다. 그래서 1절의 날짜는 GitHub releases 의 것이다.
- **2026-09-20 뒤 — Spring Security 7.2.0 GA 의 블로그 공지.**\
  찾지 못했다. 같은 releases 목록에서 Spring Security 의 마지막 글은 2026-10-23 의 「Spring Security 7.2.0-RC1 Available Now」 와 「Spring Security 7.0.8 and 7.1.2 Available Now」다. 6절의 날짜는 GitHub releases 의 것이다.
- **2026-12-10 뒤 — 12월의 패치 날이 7절의 규칙보다 한 주 앞(12-17)인 까닭.**\
  찾지 못했다. 연 곳: 블로그 releases 목록과 블로그 첫 화면의 2026-12-01 \~ 12-22 글 주소(제목) — 날짜를 옮긴다고 알리는 글이 없다. 「Spring Boot 4.2.1 available now」 본문에도 그런 문장이 없다. 12월의 패치 날이 17일이었다는 것만 위 릴리스 날짜로 확인했다.
- **2026-12-10 뒤 — Spring Framework 7.1.1 · 7.0.12 의 블로그 공지.**\
  찾지 못했다. 같은 목록의 2026-12-17 · 18 글은 Boot 4.2.1 · 4.1.4 · 4.0.11 · Batch · Data · Spring-WS · AI · AMQP · Cloud · Integration 이고, Framework 의 두 판의 공지는 없다. 9절의 Framework 날짜는 GitHub releases 의 것이다.

## 용어 풀이

새로 나온 것만 적는다.\
GA·마일스톤·OSS/상용 지원은 본문 첫 등장 자리에 이미 풀어 두었다.

> **SSRF (Server-Side Request Forgery)** — 서버가 대신 요청을 보내 준다는 점을 악용해, 공격자가 서버만 닿을 수 있는 내부 주소로 요청을 보내게 만드는 공격이다.\
> 예: Spring Boot 4.1 이 HTTP 클라이언트에 `InetAddressFilter` 를 걸 수 있게 한 것이 이 완화책으로 소개됐다.

> **릴리스 트레인 (release train)** — 여러 프로젝트를 한 묶음의 버전으로 함께 내보내는 방식이다.\
> 개별 버전 대신 `2025.1.2` 같은 묶음 이름을 쓴다.\
> 예: Spring Cloud 2025.1.x(코드명 Oakwood)가 그 묶음이고, 2025.1.2 가 Spring Boot 4.1.0 호환을 들여왔다.

> **advisor 체인** — Spring AI 에서 모델 호출 앞뒤에 끼워 넣는 처리 단계를 이어 붙인 것이다.\
> 예: Spring AI 2.0 은 툴 호출 루프를 개별 chat model 구현에서 꺼내 이 체인의 1급 구성요소로 옮겼다.

> **QUERY HTTP 메서드** — RFC 10008 이 정의하는 HTTP 메서드로, Spring Framework 7.1 프리뷰가 지원 예정으로 적은 항목이다.\
> 예: 7.1 릴리스 노트 프리뷰 페이지가 "RFC 10008's QUERY HTTP method" 지원을 든다.\
> (2026-09-20 뒤 — 7.1 GA 판 노트의 「HTTP QUERY support」 절이 "QUERY is an idempotent method with a request body" 라 풀고, 지금은 "minimal support" 만 넣었다고 적는다.)

2026-09-20 뒤에 새로 나온 낱말이다. 패치 목요일 · 보안 권고 · Enterprise Support Only 는 7~8절의 첫 등장 자리에 풀어 두었다.

> **deprecated (지원 중단 예고)** — 아직 쓸 수 있지만 앞으로 없앨 것이니 다른 것으로 옮기라는 표시다. 제거와 다르다.\
> 예: `RestTemplate` 은 Framework 7.1 에서 deprecated 가 됐지만 제거는 일정이 없는 8.0 의 일로 남아 있다.

> **AMQP 1.0 / AMQP 0.9** — 메시지 브로커와 메시지를 주고받는 프로토콜 AMQP 의 두 판이다. Boot 4.2 는 둘에 스타터를 따로 둔다.\
> 예: Boot 4.2 에서 `spring-boot-starter-amqp` 는 AMQP 1.0 용이 됐고, RabbitMQ 의 AMQP 0.9 는 `spring-boot-starter-rabbitmq` 로 옮겼다.

## 출처

이 문서는 재서술이 아니라 **새로 쓴 것**이다.\
`history/spring/` 의 다른 편은 모두 원본 repo(`~/project/java-history/spring/`)를 정본으로 두고 옮긴 것이지만, 이 편만 원본이 없다.\
그래서 원문 대조 자리를 **출처 접지**가 대신한다 — 본문의 사실 주장은 전부 아래 「출처」 절의 항목으로 되돌아간다.\
처음 기준일은 **2026-09-20** 이었고, **2026-12-10** · **2026-12-22** 에 이어 썼다.\
이 문서는 여기서 멈춘다 — 2026-12-22 뒤의 일은 담기지 않았다.

**1차 출처** — spring.io 공식 블로그의 릴리스 공지, spring-projects GitHub 위키의 릴리스 노트, spring.io 의 지원 정책 페이지.\
2026-09-20 뒤의 출처는 맨 아래 「2026-09-20 뒤에 더한 출처」에 따로 모았고, 열람일은 모두 2026-12-10 이다(GitHub releases · spring.io/security · api.spring.io 포함).

### Spring Framework

| 제목 | 발행일 | URL |
|------|--------|-----|
| Spring Framework 7.0.3 Available Now | 2026-01-15 | https://spring.io/blog/2026/01/15/spring-framework-7-0-3-available-now/ |
| Spring Framework 6.2.16 and 7.0.4 Available Now | 2026-02-12 | https://spring.io/blog/2026/02/12/spring-framework-6-2-16-and-7-0-4-available-now/ |
| Spring Framework 7.0.5 Available Now | 2026-02-18 | https://spring.io/blog/2026/02/18/spring-framework-7-0-5-available-now/ |
| Spring Framework 6.2.17 and 7.0.6 Available Now | 2026-03-13 | https://spring.io/blog/2026/03/13/spring-framework-6-2-17-and-7-0-6-available-now/ |
| Spring Framework 6.2.18 and 7.0.7 Available Now | 2026-04-17 | https://spring.io/blog/2026/04/17/spring-framework-6-2-18-and-7-0-7-available-now/ |
| Spring Framework 7.0.8 and 6.2.19 Available Now | 2026-06-08 | https://spring.io/blog/2026/06/08/spring-framework-7-0-8-and-6-2-19-available-now/ |
| Releases · spring-projects/spring-framework (GitHub) — v7.0.9(Latest) · v7.1.0-M1(Pre-release) | 둘 다 2026-08-20 | https://github.com/spring-projects/spring-framework/releases |
| Spring Framework 7.1 Release Notes (2026-09-20 에는 preview · 2026-12-10 에는 GA 판) | (수시 갱신 — 2026-12-10 의 페이지 표시 "edited this page Nov 24, 2026") | https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.1-Release-Notes |
| Spring Framework Versions (wiki) | (수시 갱신) | https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-Versions |

### Spring Boot

| 제목 | 발행일 | URL |
|------|--------|-----|
| Spring Boot 4.1.0-M1 available now | 2026-01-22 | https://spring.io/blog/2026/01/22/spring-boot-4-1-0-M1-available-now/ |
| Spring Boot 4.0.3 available now | 2026-02-19 | https://spring.io/blog/2026/02/19/spring-boot-4-0-3-available-now/ |
| Spring Boot 4.1.0-M2 available now | 2026-02-19 | https://spring.io/blog/2026/02/19/spring-boot-4-1-0-M2-available-now/ |
| Spring Boot 4.0.4 available now | 2026-03-19 | https://spring.io/blog/2026/03/19/spring-boot-4-0-4-available-now/ |
| Spring Boot 4.1.0-M3 available now | 2026-03-20 | https://spring.io/blog/2026/03/20/spring-boot-4-1-0-M3-available-now/ |
| Spring Boot 4.1.0-M4 available now | 2026-03-26 | https://spring.io/blog/2026/03/26/spring-boot-4-1-0-M4-available-now/ |
| Spring Boot 4.1.0-RC1 available now | 2026-04-23 | https://spring.io/blog/2026/04/23/spring-boot-4-1-0-RC1-available-now/ |
| Spring Boot 4.1.0 available now | 2026-06-10 | https://spring.io/blog/2026/06/10/spring-boot-4/ |
| Spring Boot 3.5.16 available now (3.5.x 의 마지막 OSS 릴리스) | 2026-06-25 | https://spring.io/blog/2026/06/25/spring-boot-3-5-16-available-now/ |
| Spring Boot 4.0.8 available now | 2026-08-20 | https://spring.io/blog/2026/08/20/spring-boot-4-0-8-available-now/ |
| Spring Boot 4.1.1 available now | 2026-08-20 | https://spring.io/blog/2026/08/20/spring-boot-4-1-1-available-now/ |
| Spring Boot 4.2.0-M1 available now | 2026-08-20 | https://spring.io/blog/2026/08/20/spring-boot-4-2-0-M1-available-now/ |
| Spring Boot 4.1 Release Notes (wiki) | (수시 갱신) | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes |
| Spring Boot 4.2.0-M1 Release Notes (wiki) | (수시 갱신) | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2.0-M1-Release-Notes |
| Spring Boot 4.0 Migration Guide (wiki) | (수시 갱신) | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide |

### 지원 정책 · 보안

| 제목 | 발행일 | URL |
|------|--------|-----|
| Spring Support Policy | (수시 갱신) | https://spring.io/support-policy/ |
| Spring Boot 프로젝트 페이지 Support 탭(세대별 OSS·상용 지원 종료일) | (수시 갱신) | https://spring.io/projects/spring-boot#support |
| Spring Boot generations API(위 Support 탭의 데이터 원본) | (수시 갱신) | https://api.spring.io/projects/spring-boot/generations |
| Spring and Security In The Times Of AI | 2026-06-01 | https://spring.io/blog/2026/06/01/spring_and_security_in_the_times_of_ai/ |
| Spring Security 2026.06 Releases - Contains CVE Fixes | 2026-06-09 | https://spring.io/blog/2026/06/09/spring-security-releases-2026-06/ |
| Spring Authorization Server 2026.06 Releases - Contains CVE Fixes (실제 버전 1.5.8) | 2026-06-09 | https://spring.io/blog/2026/06/09/spring-authorization-server-releases-2026-06/ |

### 그 밖의 포트폴리오

| 제목 | 발행일 | URL |
|------|--------|-----|
| Spring AI 프로젝트 페이지(포트폴리오 등재 확인) | (수시 갱신) | https://spring.io/projects/spring-ai |
| Spring AI 2.0.0-RC1 Available Now | 2026-06-06 | https://spring.io/blog/2026/06/06/spring-ai-2-0-0-RC1-available-now/ |
| Spring AI 2.0.0-RC2 Available Now | 2026-06-09 | https://spring.io/blog/2026/06/09/spring-ai-2-0-0-RC2-available-now/ |
| Spring AI 2.0.0 GA Available Now | 2026-06-12 | https://spring.io/blog/2026/06/12/spring-ai-2-0-0-GA-available-now/ |
| Spring AI 2.0.1 Available Now | 2026-08-21 | https://spring.io/blog/2026/08/21/spring-ai-2-0-1-available-now/ |
| Spring AI Upgrade Notes (2.0.0) | (수시 갱신) | https://docs.spring.io/spring-ai/reference/upgrade-notes.html |
| Spring Cloud 2025.1.1 (aka Oakwood) Has Been Released | 2026-01-29 | https://spring.io/blog/2026/01/29/spring-cloud-2025-1-1-aka-oakwood-has-been-released/ |
| Spring Cloud 2025.1.2 (aka Oakwood) Has Been Released | 2026-06-11 | https://spring.io/blog/2026/06/11/spring-cloud-2025-1-2-aka-oakwood-has-been-released/ |
| Spring Cloud 2025.1.3 (aka Oakwood) Has Been Released | 2026-08-20 | https://spring.io/blog/2026/08/20/spring-cloud-2025-1-3-has-been-released/ |
| Spring Modulith 2.1 GA, 2.0.7, and 1.4.12 released | 2026-06-11 | https://spring.io/blog/2026/06/11/spring-modulith-2-1-ga-2-0-7-and-1-4-12-released/ |
| Spring Modulith 2.2 M1, 2.1.1, 2.0.8, and 1.4.13 released | 2026-08-26 | https://spring.io/blog/2026/08/26/spring-modulith-2-2-m1-2-1-1-2-0-8-and-1-4-13-released/ |
| Spring Batch 6.0.5 and 6.1.0-M1 available now | 2026-08-20 | https://spring.io/blog/2026/08/20/spring-batch-6-0-5-and-6-1-0-M1-available-now/ |
| Spring Data 2026.1.0-M1, 2026.0.1 and 2025.1.7 released | 2026-08-20 | https://spring.io/blog/2026/08/20/spring-data-2026/ |
| Spring Tools 5.4.0 released | 2026-09-09 | https://spring.io/blog/2026/09/09/spring-tools-5-4-0-released/ |
| Spring 블로그 releases 카테고리(8~9월 목록 확인용) | (수시 갱신) | https://spring.io/blog/category/releases/ |

### 2026-09-20 뒤에 더한 출처 (열람일 2026-12-10)

| 제목 | 발행일 (페이지가 보여 주는 날짜) | URL |
|------|-------------------------------|-----|
| Releasing Spring for Modern Challenges | 2026-09-21 | https://spring.io/blog/2026/09/21/releasing-spring-for-modern-challenges |
| Releases · spring-projects/spring-framework (GitHub) — v7.1.0-M2 · v7.0.10 · v7.1.0-RC1 · v7.1.0-RC2 · v7.0.11 · v7.1.0 | 2026-09-24 · 10-22 · 10-22 · 11-05 · 11-19 · 11-19 (UTC) | https://github.com/spring-projects/spring-framework/releases |
| v7.1.0 릴리스 페이지("19 Nov 22:03") | 2026-11-19 | https://github.com/spring-projects/spring-framework/releases/tag/v7.1.0 |
| spring-framework 저장소 태그(6.2.19 뒤 6.2.x 태그 없음 확인) | (수시 갱신) | https://github.com/spring-projects/spring-framework/tags |
| Spring Framework generations API | (수시 갱신) | https://api.spring.io/projects/spring-framework/generations |
| Spring Framework releases API(7.1.0 GA · 7.1.1-SNAPSHOT) | (수시 갱신) | https://api.spring.io/projects/spring-framework/releases |
| Spring Boot releases API(4.0.10 GA · 4.0.11-SNAPSHOT) | (수시 갱신) | https://api.spring.io/projects/spring-boot/releases |
| Spring Boot 4.2.0-M2 available now | 2026-09-25 | https://spring.io/blog/2026/09/25/spring-boot-4-2-0-M2-available-now |
| Spring Boot 4.2.0-RC1 available now | 2026-10-23 | https://spring.io/blog/2026/10/23/spring-boot-4-2-0-RC1-available-now |
| Spring Boot 4.1.2 available now | 2026-10-23 | https://spring.io/blog/2026/10/23/spring-boot-4-1-2-available-now |
| Spring Boot 4.0.9 available now | 2026-10-23 | https://spring.io/blog/2026/10/23/spring-boot-4-0-9-available-now |
| Spring Boot 4.2.0-RC2 available now | 2026-11-06 | https://spring.io/blog/2026/11/06/spring-boot-4-2-0-RC2-available-now |
| Spring Boot 4.2.0 available now | 2026-11-19 | https://spring.io/blog/2026/11/19/spring-boot-4-2-0-available-now |
| Spring Boot 4.1.3 available now | 2026-11-20 | https://spring.io/blog/2026/11/20/spring-boot-4-1-3-available-now |
| Spring Boot 4.0.10 available now | 2026-11-20 | https://spring.io/blog/2026/11/20/spring-boot-4-0-10-available-now |
| Spring Boot 4.0.2 / 4.0.5 / 4.0.6 / 4.0.7 available now | 2026-01-22 · 03-26 · 04-23 · 06-10 | https://spring.io/blog/2026/01/22/spring-boot-4-0-2-available-now · https://spring.io/blog/2026/03/26/spring-boot-4-0-5-available-now · https://spring.io/blog/2026/04/23/spring-boot-4-0-6-available-now · https://spring.io/blog/2026/06/10/spring-boot-4-0-7-available-now |
| Releases · spring-projects/spring-boot (GitHub) — v4.1.2 · v4.0.9(10-22) · v4.1.3 · v4.0.10(11-19) | UTC | https://github.com/spring-projects/spring-boot/releases |
| Spring Boot 4.2 Release Notes (wiki) | (수시 갱신) | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes |
| Spring Boot 4.1 Release Notes (wiki) — Kotlin 2.3.21 | (수시 갱신) | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes |
| Spring Security Advisories(권고 목록 — 데이터는 페이지 데이터 `spring.io/page-data/security/page-data.json`) | (수시 갱신) | https://spring.io/security |
| CVE-2026-47883 — Spring Framework Open Redirect in UrlHandlerFilter (6.2.20 Enterprise Support Only) | 2026-08-20 | https://spring.io/security/cve-2026-47883 |
| CVE-2026-59374 — Spring Framework Data Binding vulnerability on indexed data types | 2026-11-19 | https://spring.io/security/cve-2026-59374 |
| CVE-2026-59411 — Spring Boot Cloud Foundry auto-config disables default servlet security | 2026-11-19 | https://spring.io/security/cve-2026-59411 |
| CVE-2026-59414 — Possible authorization bypass due to mismatched path normalization | 2026-11-19 | https://spring.io/security/cve-2026-59414 |
| CVE-2026-59417 — Cross-User Information Disclosure and Cache Poisoning in Spring AI Redis Semantic Cache | 2026-11-19 | https://spring.io/security/cve-2026-59417 |
| CVE-2026-59367 — Embedded Test LDAP Server … in Spring LDAP | 2026-11-19 | https://spring.io/security/cve-2026-59367 |
| Spring Security 7.2.0-M2 available now | 2026-09-24 | https://spring.io/blog/2026/09/24/spring-security-7-2-0-M2-available-now |
| Spring Security 7.2.0-RC1 Available Now | 2026-10-23 | https://spring.io/blog/2026/10/23/spring-security-7 |
| Spring Security 7.0.8 and 7.1.2 Available Now | 2026-10-23 | https://spring.io/blog/2026/10/23/spring-security-maintenance-releases |
| Releases · spring-projects/spring-security (GitHub) — 7.2.0 · 7.1.3 · 7.0.9 | 2026-11-20 (UTC) | https://github.com/spring-projects/spring-security/releases |
| Spring Data 2026.1.0-M2 released | 2026-09-23 | https://spring.io/blog/2026/09/23/spring-data-2026-1-0-M2-released |
| Spring Cloud 2025.1.4 (aka Northfields) Has Been Released | 2026-10-23 | https://spring.io/blog/2026/10/23/spring-cloud-2025-1-4-has-been-released |
| Spring Cloud 2026.0.0 (aka Paddington) Has Been Released | 2026-11-20 | https://spring.io/blog/2026/11/20/spring-cloud-2026-0-0-has-been-released |
| Spring Cloud 2025.1.5 (aka Oakwood) Has Been Released | 2026-11-20 | https://spring.io/blog/2026/11/20/spring-cloud-2025-1-5-has-been-released |
| Spring Modulith 2.2 GA, 2.1.3, and 2.0.10 released | 2026-11-19 | https://spring.io/blog/2026/11/19/spring-modulith-2-2-ga-2-1-3-and-2-0-10-released |
| Spring Batch 6.1 is now GA! | 2026-11-19 | https://spring.io/blog/2026/11/19/spring-batch-6-1-0-available-now |
| Spring Data 2026.1.0 generally available | 2026-11-19 | https://spring.io/blog/2026/11/19/spring-data-2026-1-0-generally-available |
| Spring AI 2.1.0-RC1 and 2.0.2 Available Now | 2026-10-23 | https://spring.io/blog/2026/10/23/spring-ai-2-1-0-RC1-available-now |
| Spring AI 2.1.0 GA and 2.0.3 GA Available Now | 2026-11-20 | https://spring.io/blog/2026/11/20/spring-ai-2-1-0-GA-available-now |
| Announcing a New Home for Spring for Apache Pulsar | 2026-11-10 | https://spring.io/blog/2026/11/10/spring-pulsar-new-home-asf |
| Introducing Spring AI Agent: Type-Safe Agentic Foundations for Java and Kotlin | 2026-12-03 | https://spring.io/blog/2026/12/03/spring-ai-agent-announcement |
| Spring Tools 5.5.0 released | 2026-12-09 | https://spring.io/blog/2026/12/09/spring-tools-5-5-0-released |
| Spring 블로그 releases 카테고리(전체 목록 — 페이지 데이터 `spring.io/page-data/blog/category/releases/page-data.json`) | (수시 갱신) | https://spring.io/blog/category/releases/ |

### 2026-12-10 뒤에 더한 출처 (열람일 2026-12-22)

| 제목 | 발행일 (페이지가 보여 주는 날짜) | URL |
|------|-------------------------------|-----|
| Releases · spring-projects/spring-framework (GitHub) — v7.1.1 · v7.0.12 | 2026-12-17 (UTC) | https://github.com/spring-projects/spring-framework/releases |
| v7.1.1 릴리스 페이지(Hibernate Validator 9.2 BeanProvider SPI 항목) | 2026-12-17 | https://github.com/spring-projects/spring-framework/releases/tag/v7.1.1 |
| Releases · spring-projects/spring-boot (GitHub) — v4.2.1 · v4.1.4 · v4.0.11 | 2026-12-18 (UTC) | https://github.com/spring-projects/spring-boot/releases |
| Spring Boot 4.2.1 available now | 2026-12-17 | https://spring.io/blog/2026/12/17/spring-boot-4-2-1-available-now |
| Spring Boot 4.1.4 available now | 2026-12-17 | https://spring.io/blog/2026/12/17/spring-boot-4-1-4-available-now |
| Spring Boot 4.0.11 available now | 2026-12-17 | https://spring.io/blog/2026/12/17/spring-boot-4-0-11-available-now |
| Spring Framework releases API(7.1.1 · 7.0.12 GA) | (수시 갱신) | https://api.spring.io/projects/spring-framework/releases |
| Spring Boot releases API(4.2.1 · 4.1.4 · 4.0.11 GA) | (수시 갱신) | https://api.spring.io/projects/spring-boot/releases |
| Spring Boot generations API(4.0.x OSS 지원 종료 2026-12-31 그대로) | (수시 갱신) | https://api.spring.io/projects/spring-boot/generations |
| Spring Security Advisories(권고 목록 — 페이지 데이터 `spring.io/page-data/security/page-data.json`) | (수시 갱신) | https://spring.io/security |
| CVE-2026-59455 — Embedded ApacheDS Test LDAP Server Binds to All Network Interfaces in Spring LDAP | 2026-12-17 | https://spring.io/security/cve-2026-59455 |
| CVE-2026-59484 — Spring LDAP Authentication Skips Password Verification with ExternalTlsDirContextAuthenticationStrategy | 2026-12-17 | https://spring.io/security/cve-2026-59484 |
| Spring Boot 4.2 Release Notes (wiki, 다시 열람 — "edited this page Nov 20, 2026") | (수시 갱신) | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes |
| Spring 블로그 releases 카테고리 · 블로그 첫 화면(2026-12-10 \~ 12-22 글 목록 확인용) | (수시 갱신) | https://spring.io/blog/category/releases/ · https://spring.io/blog/ |

**2차 출처** — 이 문서는 본문 사실에 2차 출처를 쓰지 않았다.\
검색 결과에 섞여 있던 2차 출처(엔드오브라이프 집계 사이트·개인 블로그의 EOL 정리 등)는 1차로 가는 길잡이로만 썼고, 1차로 확인되지 않은 항목은 「확인하지 못한 것」으로 남겼다.

**원본 repo 인용** — 「원본이 멈춘 자리」와 「원문이 「예정」이라 한 것」 절이 인용한 문장의 출처는 `~/project/java-history/spring/` 의 `framework-7.x.md` · `boot-4.x.md` 다.\
읽기만 했고 고치지 않았다.
