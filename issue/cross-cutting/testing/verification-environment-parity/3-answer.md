# issue/testing/verification-environment-parity — 정답

태그: `test-reliability`

## 정답
<!-- 질문 1:1 대응 -->

1. **동작을 구현하지 않는 더블.** jsdom은 Tab 키의 **기본 포커스 이동을 구현하지 않는다**. 그래서 Tab/Shift+Tab 이벤트를 쏴도 포커스는 원래 자리에 그대로 있고, (시작 포커스가 모달 안에 있었다면) "포커스가 모달 안에 남았나"를 단언하면 트랩 코드가 맞든 틀리든 **항상 참**이 된다 — 결과가 결함 유무와 무관하다.\
   고친 방법은 단언을 더블이 재현하는 것으로 바꾸는 것이다: 핸들러가 `preventDefault` 후 **지정한 위치(first/last)로 포커스를 옮겼는가**를 본다.\
   검출력은 뮤테이션으로 실증한다 — 판정 코드를 취약 버전으로 되돌리면 해당 테스트 1건만 실패해야 한다.
   > **테스트 더블** — 테스트에서 실제 구성요소 대신 쓰는 대역(mock·fake·에뮬레이터·인메모리 DB 등).
   > **뮤테이션 검증** — 일부러 결함을 넣어 테스트가 실패하는지 보고 테스트의 검출력을 확인하는 것.

2. **create-drop이 못 보는 것.** 테스트는 통과하고 운영은 `missing table` 으로 기동·조회가 실패한다.\
   `ddl-auto=create-drop`은 **엔티티 정의에서 스키마를 만들어 낸다** — 엔티티가 단수형 이름을 가리키면 단수형 테이블이 생기므로 엔티티와 스키마는 항상 일치한다.\
   운영 스키마는 마이그레이션 DDL(복수형)이 만든다. 불일치는 "엔티티 ↔ DDL" 사이에 있는데, create-drop은 DDL을 아예 쓰지 않으니 **원리적으로 볼 수 없다**. 같은 이유로 DDL에 없는 감사 컬럼, `columnDefinition`과 필드 타입 불일치도 숨는다.\
   여기에 인메모리 DB의 **방언 차이**(예약어 `USER` 등, 날짜 집계 함수)가 겹친다. 이런 것은 실 DB 컨테이너 통합 테스트로만 실증된다.
   > **ddl-auto** — ORM이 기동 시 엔티티를 기준으로 스키마를 생성·검증하는 모드(create-drop·update·validate·none).

3. **빌드 스테이지 ≠ 런타임 스테이지.** 빌드 스테이지에는 소스 전체가 있으므로 설정 파일의 `import`가 풀리고 빌드는 통과한다.\
   런타임 스테이지는 빌드 산출물·의존성·설정 파일**만** 복사하므로, 설정이 import하던 앱 소스 폴더가 없다 → 서버 시작 시 설정 로드가 `MODULE_NOT_FOUND`로 실패 → 설정(여기선 base path)이 적용되지 않은 채 떠서 그 경로가 404, 컨테이너는 크래시 루프.\
   빌드 green이 "런타임에서 로드된다"를 증명한다고 믿게 만들기 때문에 **그린 위장**이다.\
   진단 요령: 404 응답에 앱 프레임워크 헤더가 있으면 요청이 앱까지 도달했다는 뜻이므로, 프록시 라우팅보다 앱 쪽(설정 로드·빌드 산출물)을 먼저 의심한다(헤더를 덧붙이는 프록시 구성이면 예외). 교정은 설정 파일을 **자체완결**(앱 소스 import 없이 리터럴·환경변수)로 만들고 이미지를 재빌드하는 것.

4. **실행 모드 일반화 금지.** 안 된다. 실행 모드가 바뀌면 **출력 포맷·능력 보고·타이밍**이 달라질 수 있다.\
   한 CLI 도구는 헤드리스 모드에서 사용자 입력을 문자열로 기록했지만 대화형 모드에서는 `[{type:"text"}]` 배열로 기록해, 헤드리스에서만 실측한 파서 규칙이 대화형 입력을 전부 놓쳤다.\
   이 사례의 헤드리스 브라우저는 포인터 hover 능력을 false로 보고했으므로(브라우저·버전·에뮬레이션 설정에 따라 다름) `@media (hover:hover)`로 감싸 생성된 hover 스타일이 적용되지 않는다 — hover UI를 헤드리스로 검증할 수 없다(같은 규칙쌍의 `focus-within`으로 대체 검증하고, 실브라우저 확인은 사람에게). 또 `visibility:hidden` 요소는 포커스를 받을 수 없다.

5. **도구 차이.** 서버 버그가 아니다. 브라우저(`encodeURIComponent`·`EventSource`)는 비ASCII를 퍼센트 인코딩해 보내지만, curl은 넣은 바이트를 그대로 보내고, 요청 대상에 허용되지 않은 문자를 엄격히 거부하는 서버(이 사례의 서버 포함)는 그런 URL을 400으로 거부한다(관대하게 받는 서버도 있다).\
   판단 근거는 "같은 요청을 실제 클라이언트와 같은 형태로 만들어 보내면 통과하는가"다 — `curl -G --data-urlencode`로 인코딩하면 정상이고, 코드 변경은 필요 없다.

6. **운영 컨텍스트의 일부만 올리는 도구들.**
   - standalone MockMvc: 컨트롤러 인스턴스와 주어진 mock만으로 디스패치를 흉내 낸다 → `@ControllerAdvice`·AOP(권한 어노테이션)·필터 체인이 빠진다. 권한은 전체 컨텍스트/필터 체인 통합 테스트로.
   - `new ObjectMapper()`: 프레임워크가 자동 구성하며 등록하는 모듈(JSR310 등)이 없다 → (Jackson 2.x 기준) `Instant` 직렬화 실패. 테스트는 `findAndRegisterModules()` 또는 컨텍스트의 매퍼를 쓴다. 이 사례의 mock 응답 객체는 원시 `Set-Cookie` 헤더를 쿠키 모델로 해석하지 않았으므로(mock 구현·버전에 따라 해석하는 것도 있다) 헤더 문자열로 검증한다.
   - `@DataJpaTest` 슬라이스: `@Configuration`을 읽지 않아 필요한 설정을 `@Import`해야 하고, 전역 감사 설정이 없으면 `@CreatedDate`가 null, self-proxy 캐시는 mock으로 검증 불가, 이 사례처럼 테스트에서 마이그레이션을 끄면 시드는 실행되지 않는다(슬라이스 자체는 마이그레이션 자동구성을 포함할 수 있다).\
   공통점: **횡단 동작(프록시·감사·마이그레이션·advice)은 통합 테스트에서만 검증된다.**

7. **컴파일 OK ≠ 기동 OK.** Spring Data JPA는 **리포지토리 빈을 만들 때 `@Query` JPQL을 파싱·검증**한다. 호출 여부와 무관하게 빈 생성 단계에서 실패하므로(기본 bootstrap 모드 기준 — 지연 초기화 모드면 첫 사용 시점으로 밀린다) 오타 하나가 애플리케이션 기동 자체를 막는다. 컴파일러는 문자열 안의 JPQL을 보지 않는다.\
   실 DB 이관은 스키마·방언 결함을 잡지만 기동 경로 전체를 보지는 않는다. 기동 스모크는 빈 생성 시 검증되는 것(JPQL·와이어링)을 잡지만, 생성자 투영 인자 수 불일치처럼 **쿼리가 실행될 때만** 드러나는 결함은 못 잡는다 — 둘은 대체재가 아니라 층이 다르다(아래 방안 비교).

## 문제 구조 (추상화 코드)

### 변형 A — 테스트 더블이 검증 대상 동작을 구현하지 않음
① 문제 코드
```ts
// jsdom: Tab 기본 포커스 이동 미구현
const withinTrap = dialog.contains(active);          // DOM 포함 ≠ 탭 순서 포함
if (e.shiftKey && (!withinTrap || active === first)) { e.preventDefault(); last.focus(); }
// test
fireEvent.keyDown(document, { key: "Tab", shiftKey: true });
expect(dialog.contains(document.activeElement)).toBe(true);   // 포커스가 안 움직이니 항상 참
```
② 고친 코드
```ts
const withinTrap = active !== null && focusable.includes(active);   // disabled 된 요소 제외
// test: 핸들러가 "지정 위치로 옮겼나"를 단언 → 판정을 되돌리면 이 테스트만 실패(뮤테이션 확인)
expect(document.activeElement).toBe(lastFocusable);
```
무엇이 깨졌나: 에뮬레이터가 Tab 이동을 안 하니 "안에 남았다"는 단언이 결함과 무관하게 참이었다.\
같은 구조: 문서 레이아웃 검사가 `pdftotext -bbox`(단어만 출력, `<line>` 없음)를 파싱해 겹침 0건으로 거짓 통과 → 줄 구조를 출력하는 `-bbox-layout`으로 교체.

### 변형 B — 대체 DB가 스키마·방언을 재현하지 않음
① 문제 코드
```java
@Entity                                   // @Table 없음 → 단수형 기본 매핑
public class Grant extends BaseEntity {    // BaseEntity 감사 컬럼 4개는 마이그레이션 DDL에 없음
    @Column(columnDefinition = "tinyint default '0'") Integer flag;   // 타입 검증 불일치
}
# test: spring.jpa.hibernate.ddl-auto=create-drop (H2, 마이그레이션 off)  → green
# prod: MySQL + 마이그레이션(복수형 테이블)                              → missing table
```
② 고친 코드
```java
@Entity @Table(name = "grants")           // 마이그레이션과 같은 이름을 명시
public class Grant extends BaseEntity {
    Integer flag;                          // 기본값은 DDL, 타입은 ORM 추론 (columnDefinition 제거)
}
// 누락 컬럼은 새 마이그레이션 ALTER로 추가
// H2: NON_KEYWORDS=USER,...   /  날짜 집계·시드는 실 DB 컨테이너 IT로만 검증
```
무엇이 깨졌나: create-drop은 엔티티에서 스키마를 만들어 엔티티↔DDL 불일치를 볼 수 없었다(`update`/`none`으로 바꿔도 검증 에러는 남았다).\
같은 구조: 테스트 슬라이스가 설정을 안 읽어 `@Import` 필요, 전역 감사 설정 부재로 `@CreatedDate` null, 시드는 실행 안 됨 → 감사 설정 활성화 + 시드·캐시 검증은 실 DB IT.\
같은 구조: 운영 DB에만 정제 테이블이 있고 테스트 DB엔 원천 테이블만 있어, 코드 변경 없이 테스트 DB에서 "테이블 없음" 500 → 환경 모드로 SQL을 명시 분기(원천 모드는 삭제행 제외·그룹핑·누락 컬럼 `NULL as alias`로 결과 시그니처 통일).

### 변형 C — 빌드 스테이지에만 있는 파일
① 문제 코드
```dockerfile
FROM node AS build
COPY . .                                   # src/shared 포함 → build OK
RUN npm run build
FROM node AS runtime
COPY --from=build /app/.next /app/public /app/node_modules /app/app.config.ts ./
# app.config.ts: import { BASE } from "./shared/config/base"   → 런타임엔 shared 없음
```
② 고친 코드
```ts
// app.config.ts — 자체완결 (앱 소스 import 없음)
const BASE_PATH = process.env.PUBLIC_BASE_PATH || "/app";
```
무엇이 깨졌나: 설정 로드가 런타임에서만 실패해 설정 없이 떴고, 빌드 green이 그것을 가렸다.\
같은 구조: 런타임 JDK 버전에 따라 구현을 고르는 멀티릴리스 소스셋은 로컬의 낮은 JDK로는 재현조차 안 됨 → 빌드가 `--release N` 플래그만 쓰므로 더 높은 JDK toolchain으로 해당 소스셋 테스트 태스크를 실행.

### 변형 D — 컨텍스트 일부만 올리는 웹 테스트
① 문제 코드
```java
mvc = MockMvcBuilders.standaloneSetup(new Controller(useCase)).build();   // advice·AOP·필터 없음
ObjectMapper om = new ObjectMapper();            // JSR310 미등록 → Instant 직렬화 예외 (Jackson 2.x)
response.getCookie("token");                     // 이 사례의 mock은 Set-Cookie 헤더를 파싱 안 함 → null
```
② 고친 코드
```java
mvc = MockMvcBuilders.standaloneSetup(new Controller(useCase))
        .setControllerAdvice(new ExceptionAdvice()).build();   // advice 경유 정책이면
ObjectMapper om = new ObjectMapper().findAndRegisterModules();
assertThat(response.getHeader("Set-Cookie")).contains("token=");
// 권한(AOP)은 전체 컨텍스트 / 필터 체인 통합 테스트에서 검증
```
무엇이 깨졌나: 테스트가 통과해도 권한 검증·에러 직렬화가 실제로 동작하는지는 알 수 없었다.

### 변형 E — 실행 모드·클라이언트가 다름
① 문제 코드
```python
# 헤드리스 모드에서만 실측한 규칙
is_prompt = entry.role == "user" and isinstance(entry.content, str)   # 대화형은 [{type:"text"}] 배열
```
```sh
curl "http://host/ask?q=한글"              # 비ASCII 원바이트 그대로 → (엄격한 서버에서) 400
```
② 고친 코드
```python
def is_prompt(entry):                      # 문자열·text 배열 모두 인정, tool_result 배열은 제외
    return entry.role == "user" and extract_text(entry.content) is not None
# 실제 대화형 세션 로그로 재확인
```
```sh
curl -G "http://host/ask" --data-urlencode "q=한글"   # 브라우저와 같은 인코딩
```
무엇이 깨졌나: 한 모드·한 도구에서 본 결과를 다른 모드·실제 클라이언트로 일반화했다.\
같은 구조: 헤드리스 브라우저는 `(hover:hover)`가 false라 hover 변형이 적용 안 됨 → 빌드 CSS에 규칙 존재 확인 + `focus-within` 쌍으로 대체 검증, 실브라우저 확인은 사람에게.

## 검증 기록
- 2026-09-24: 사건 기록 대조·추상화(Claude 초안)

## 방안 비교

기본 방안(위 변형 A~E)은 "검증 환경을 실행 환경에 맞추거나(실 DB·실 세션·런타임 이미지), 더블이 재현하는 것만 단언한다"이다. 같은 원리에 다른 방안이 쓰인 사례:

### 방안 1 — 컴파일 OK ≠ 기동 OK: 기동까지 스모크
```java
public interface ItemRepository extends JpaRepository<Item, Long> {
    @Query("select i from Item i where i.createdAt > :t")   // 필드는 createdDate — 호출처 없음
    List<Item> recent(Instant t);                          // 그래도 빈 생성 시 검증 → 기동 실패
}
// 교정: 필드명 수정 + 커밋 전 "컴파일"이 아니라 "애플리케이션 기동"까지 스모크
@DataJpaTest @AutoConfigureTestDatabase(replace = NONE) @ActiveProfiles("test")
@Import(QueryConfig.class)              // 슬라이스는 @Configuration을 읽지 않음
class RepositorySmokeTest { /* 컨텍스트가 뜨는지 + 쿼리 1회 실행 */ }
// 생성자 투영(Projections.constructor) 인자 수 불일치는 쿼리 실행 때만 드러남 → 실행까지 해야 잡힘
// 컴파일러는 첫 에러에서 멈출 수 있음 → 정적 스캔으로 선발굴 후 반복 컴파일
```

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| 기본: 실행 환경을 재현한 검증(실 DB IT·런타임 이미지·실 세션) | 차이 나는 동작이 검증 대상이다 | 컨테이너·실행 시간 | 재현 범위 밖의 차이는 여전히 숨음 | 스키마·방언·런타임 로드·모드별 포맷 |
| 1. 기동까지 스모크 | 결함이 기동 시 검증 단계에 걸린다 | 기동 1회 | 실행 시에만 평가되는 결함(투영 불일치)은 통과 | 대규모 리팩터링 후·"빌드만 되는" 코드 |

**결론**: 두 방안은 층이 다르다.\
기동 스모크는 싸고 빈 생성 시점의 결함(JPQL·와이어링)을 넓게 잡으므로 **먼저** 돌린다.\
스키마·방언·런타임 환경 차이가 검증 대상이면 기동만으로는 부족하고, **그 차이를 재현한 환경**(실 DB 컨테이너·런타임 이미지)에서 실행해야 한다.

## 방안 비교 — 실행 도구가 감싸 주던 트랜잭션을 테스트가 빼먹는다 (PostgreSQL)

마이그레이션 파일 맨 앞에 테이블 잠금 문장(`LOCK TABLE … IN SHARE ROW EXCLUSIVE MODE`)을 두었다 — 백필 중에 다른 쓰기가 끼어들지 못하게 하려는 것이다.\
마이그레이션 도구는 파일 하나를 트랜잭션 하나로 실행하므로 실제 적용은 성공했다.\
그런데 같은 SQL 파일을 테스트가 직접 읽어 자동 커밋(auto-commit) 커넥션으로 다시 실행하자 `LOCK TABLE can only be used in transaction blocks` 로 거부됐다 — 그 SQL을 재실행하는 테스트 6개가 첫 실행에서 모두 실패했다.\
SQL에는 결함이 없었다 — **검증 환경이 실행 도구의 실행 방식(파일 = 트랜잭션 하나)을 재현하지 않아** 생긴 거짓 실패다(변형 A~E의 거짓 통과와 대칭).
> **자동 커밋** — 명시적 트랜잭션 없이 문장마다 바로 커밋되는 커넥션 모드. 트랜잭션 블록이 없으므로, 트랜잭션 안에서만 의미가 있는 문장(PostgreSQL의 `LOCK TABLE` — 잠금이 트랜잭션 끝까지 유지된다)은 오류가 된다.

### 방안 1 — 테스트가 도구의 실행 방식을 재현한다 (이 사례의 선택)
```kotlin
// ① 문제: 도구는 파일을 트랜잭션 하나로 돌리는데, 테스트는 자동 커밋으로 돌린다
fun runMigrationSql() {
    val sql = readResource(MIGRATION_FILE)
    jdbc.execute(sql)                          // LOCK TABLE → "can only be used in transaction blocks"
}

// ② 고친 코드: 도구와 같은 경계(파일 = 트랜잭션 하나)로 감싼다
fun runMigrationSql() {
    val sql = readResource(MIGRATION_FILE)
    tx.executeWithoutResult { jdbc.execute(sql) }   // 근거를 주석으로 남긴다 — "도구처럼 트랜잭션 하나로"
}
```
같은 SQL을 원하는 픽스처(빈 DB·섞인 데이터·어긋난 기존 행·상한 초과) 위에서 **몇 번이고** 다시 돌릴 수 있다 — 멱등(두 번째 실행은 아무 행도 쓰지 않음)도 이렇게 확인했다.

### 방안 2 — 실제 도구 경로로 업그레이드를 재현한다 (리뷰에서 추가)
```kotlin
// 도구 API로 직전 버전까지만 적용 → 그 스키마에 데이터 투입 → 최신까지 적용
migrator(target = PREVIOUS_VERSION).migrate()
seedMixedData()                                // 불일치가 있는 실제 같은 상태
migrator(target = LATEST).migrate()
assertEquals(SUCCESS, history(LATEST_VERSION).state)   // 도구의 이력에 성공으로 남았나
assertEquals(0, mismatchCount())                       // 결과 대조 (불일치 → 0)
assertEquals(before, untouchedTables())                // 쓰면 안 되는 테이블은 그대로
```
도구가 이 파일을 **실제로 받아들이는지**(실행 방식·버전 순서·이력 기록)를 그대로 본다.\
대신 버전 이력 때문에 한 번 적용된 파일은 다시 돌지 않는다 — 두 번째 `migrate` 가 아무것도 안 하는 것은 이력이 동작한다는 뜻일 뿐, SQL 자체의 멱등 증명이 아니다([sql-dialect-and-driver-traps](../../database/sql-dialect-and-driver-traps/) 2번 참고).

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| 1. 도구의 실행 방식 재현 | 도구가 무엇으로 감싸는지 안다 | 래퍼 한 줄 | 재현한 경계가 도구의 실제 설정과 어긋나도 모른다 | SQL 성질(멱등·경계 데이터)을 여러 픽스처로 반복 검증 |
| 2. 실제 도구 경로 | 도구 API로 버전 단위 적용을 조절할 수 있다 | 컨텍스트·스키마 재구성 | 버전당 한 번만 돈다 — 반복·멱등 검증 불가 | "이 파일이 실제 업그레이드에서 성공하나" |

**결론**: 둘은 같은 SQL의 다른 성질을 본다.\
SQL 자체의 성질(덮어쓰기·멱등·빈 DB 무동작)은 방안 1로 여러 픽스처에서 반복하고, 도구가 그 파일을 실제 업그레이드 경로에서 받아들이는지는 방안 2 하나로 확인한다 — 이 사례는 처음에 1만 두었다가 리뷰에서 2를 더했다.\
방안 1만 쓸 때는 래퍼에 "도구와 같은 경계"라는 근거를 주석으로 남겨, 도구의 실행 방식이 바뀌면 함께 의심하게 한다.

검증 기록: 2026-10-12 — 사건 기록 대조·추상화(Claude 초안).

## 방안 비교 — 가짜 레이아웃 API 는 "닫으면 이웃이 깨어난다"를 모른다

같은 원리(변형 A — 더블이 검증 대상 동작을 구현하지 않으면 결과가 결함과 무관하다)가 **도킹 레이아웃 라이브러리**에서 나타난 사례.\
파일 미리보기를 덮개(화면 위에 얹는 층)에서 도킹 탭으로 바꿨다. 트리에서 `Esc` 를 누르면 미리보기 탭을 닫고 포커스를 트리로 돌려준다.\
실제 라이브러리는 탭을 닫으면 **이웃 탭을 활성화**하고, 이웃이 터미널 같은 패널이면 그 패널은 "활성화될 때" 스스로 포커스를 잡는다 — 이 모든 것이 닫기 호출 안에서 **동기로** 일어난다.\
그래서 `Esc` 처리에서 트리에 준 포커스가 이웃의 포커스에 덮였고, 이어 누른 `↑`·`Enter` 가 셸로 들어갔다(덮개 시절엔 아래 층이 다시 활성화되지 않아 없던 일이다).\
기존 테스트는 레이아웃 API 의 `close` 가 가짜라 이웃 활성화가 없었다 — 모두 초록이었다.\
처음 세운 원인 가설("이웃이 마운트될 때 포커스를 잡는다")도 틀렸다. 실제 라이브러리를 jsdom 에 세운 뒤에야 재현됐고, 원인은 마운트가 아니라 **활성화 알림**에서 잡는 포커스였다.

```text
[가짜 API]   esc ─▶ tree.focus() · api.close(preview)   (아무 일 없음)        ─▶ 포커스 = 트리 ✓  (초록)
[실제]       esc ─▶ tree.focus() · api.close(preview)
                                     └▶ 이웃 탭 활성화 ─▶ onActiveChange ─▶ term.focus()   ─▶ 포커스 = 터미널 ✗
[고침]       esc ─▶ api.close(preview) ─▶ (이웃이 포커스를 가져감) ─▶ tree.focus()          ─▶ 포커스 = 트리 ✓
```

### 방안 A — 레이아웃 API 를 가짜로 둔다 (처음 형태)
```tsx
const api = { close: vi.fn(), panels: [] };                 // 닫기는 기록만 — 이웃 활성화 없음
render(<Tree layout={api} />);
press("Escape");
expect(api.close).toHaveBeenCalled();
expect(document.activeElement).toBe(tree);                  // 무엇이 포커스를 뺏을 수 있는지를 표현하지 못한다
```

### 방안 B — 실제 라이브러리를 jsdom 에 세우고, 잎 패널만 동작을 흉내 낸 대역으로 (이 사례에서 적용)
```tsx
beforeAll(() => {                                           // jsdom 에 없는 브라우저 API 만 채운다
  globalThis.ResizeObserver ??= class { observe() {} unobserve() {} disconnect() {} };
  Range.prototype.getClientRects = () => emptyRects;
  Element.prototype.scrollIntoView ??= function () {};
});

function GrabsFocus({ api }: PanelProps) {                  // 터미널 대역: 실제 터미널처럼
  const ref = useRef<HTMLTextAreaElement>(null);
  useEffect(() => {
    ref.current?.focus();                                    // 마운트될 때
    const d = api.onDidActiveChange(() => { if (api.isActive) ref.current?.focus(); });   // 활성화될 때
    return () => d.dispose();
  }, [api]);
  return <textarea className="stub-term" ref={ref} />;
}

render(<RealDockLayout components={{ term: GrabsFocus, preview: Viewer, tree: Tree }} />);
openPreview("a.md"); focus(tree);
press("Escape");
expect(document.activeElement).toBe(tree);                  // 고친 줄을 지우면 → expected <textarea class="stub-term"> to be <div class="tree">
```
고친 코드는 순서 하나다.
```tsx
case "Escape":
  closePreview(dock);            // 이웃이 활성화되며 포커스를 가져간다
  treeEl.focus();                // 그 뒤에 되찾는다
```

| 방안 | 전제 | 비용 | 실패 모드 | 맞는 조건 |
|------|------|------|-----------|-----------|
| A. 가짜 레이아웃 API | 검증할 동작이 우리 코드 안에서 끝난다 | 거의 없음 | 라이브러리가 호출 안에서 일으키는 부수 효과(이웃 활성화·포커스 이동)를 표현하지 못해 늘 초록 | 호출 여부·인자만 볼 때 |
| B. 실제 라이브러리 + 잎 대역 | 라이브러리가 jsdom 에서 돌고, 빠진 브라우저 API 를 채울 수 있다 | 설치 코드·느린 테스트 · 대역이 실제 패널의 포커스 규칙을 흉내 내야 한다 | 대역이 흉내 내지 않은 규칙(비동기 포커스·다음 프레임)은 여전히 못 본다 · 같은 테스트로 닫기와 포커스의 **순서**까지 고정하지는 못했다(순서를 바꿔도 통과하는 경로가 남아 한계로 적음) | 라이브러리의 상태 전이가 검증 대상일 때 |

**결론**: "누가 포커스·상태를 바꿀 수 있는가"가 검증 대상이면, 그것을 바꾸는 주체(라이브러리)는 진짜로 두고 그 주체가 깨우는 잎만 대역으로 둔다 — 대역은 실제 패널의 규칙(마운트·활성화 때 포커스)을 그대로 흉내 내야 한다.\
가짜 API 는 호출 여부만 확인할 때 싸고 충분하다. 그러나 이 사례처럼 덮개 → 탭으로 구조를 바꾸면 "전에는 없던 라이브러리 동작"이 생기므로, 그 경계의 테스트를 실제 라이브러리로 옮긴다.\
실제 라이브러리 테스트는 원인 가설을 가르는 데도 썼다 — 같은 방식으로 "다른 경로에서도 포커스가 새어 나간다"는 추론을 돌려 통과(반증)함을 보이고, 지키는 줄을 지우면 실패함을 확인해 테스트로 남겼다.\
검증 기록: 2026-12-19 사건 기록·리뷰 기록·고친 뒤 코드와 테스트 대조·추상화(Claude 초안). 실패 메시지는 기록된 고장 내기 결과다.
