# java/syntax/63 — JDBC 문장과 트랜잭션: 연결·`PreparedStatement`·`ResultSet`·자동 커밋과 `rollback` — 정리 (힌트)

이 주제는 [26번](../26-try-with-resources/)이 「`Connection` -> `Statement` -> `ResultSet` 순으로 열었으면 반대로 닫아야 한다」고 예로만 든 그 세 타입을 정면으로 다룬다. `cs/` 의 여러 글이 JDBC(Java Database Connectivity — Java 에서 데이터베이스에 SQL 을 보내는 표준 API)를 **예로** 쓴다. 트랜잭션의 원자성은 [`cs/database/13`](../../../../cs/database/13-transactions-acid/)이, 연결 풀은 [`cs/database/21`](../../../../cs/database/21-connection-pooling/)이, `@Transactional` 이 여는 경계는 [`cs/database/24`](../../../../cs/database/24-transaction-boundaries-in-app-code/)가, 값을 자리표로 보내야 하는 까닭은 [`cs/security/18`](../../../../cs/security/18-injection/)이 정본이다. 그런데 그 글들이 기대는 `setAutoCommit(false)` · `executeUpdate` · `getInt` 가 **무엇을 돌려주고 언제 던지는가**를 인출하는 주제는 이 목록에 없었다. 여기는 그 API 의 계약까지다. 이 글을 읽고 나면 프레임워크가 감싸 둔 JDBC 코드의 예외와 반쪽 커밋을 API 의 줄까지 내려가 읽을 수 있다.

## 한눈에 — 쉽게 말하면

**JDBC 는 「연결 하나 위에서 문장을 보내고 결과를 한 행씩 읽는다」는 인터페이스 묶음이다. 트랜잭션은 따로 여는 것이 아니라 연결의 상태이고, 기본값은 문장마다 커밋이다.**

- **연결 · 문장 · 결과는 인터페이스다.** → 실제 클래스는 클래스패스에 올린 드라이버의 것이다
- **실행 메서드는 셋이고 돌려주는 것이 다르다.** → 「0행이 바뀌었다」는 예외가 아니라 반환값 0 이다
- **`?` 자리에는 값이 따로 간다.** → 값에 든 따옴표가 SQL 의 문법이 되지 않는다
- **결과의 커서는 첫 행의 앞에서 시작한다.** → `next()` 를 부르기 전에는 읽을 행이 없다
- **`getInt` 는 `NULL` 을 0 으로 돌려준다.** → 0 과 `NULL` 을 가르려면 한 번 더 물어야 한다
- **연결은 자동 커밋으로 시작한다.** → `setAutoCommit(false)` 를 부르지 않으면 `rollback()` 이 되돌릴 것이 없다

```text
DriverManager / DataSource
      │ getConnection(url)
      ▼
 Connection ───── setAutoCommit(false) … commit() / rollback()      트랜잭션은 연결의 상태다
      │ createStatement() / prepareStatement(sql)
      ▼
 Statement · PreparedStatement ── executeUpdate() ──> int (바뀐 행 수)
      │ executeQuery()
      ▼
 ResultSet ── next() 로 한 행씩 ── getInt · getString · wasNull
```

> **드라이버(driver)** — `java.sql` 의 인터페이스를 한 데이터베이스에 맞게 구현한 라이브러리. jar 로 클래스패스에 올린다.

> **자동 커밋(auto-commit)** — 문장 하나가 끝날 때마다 연결이 스스로 커밋하는 모드. 새 연결의 기본값이다.

## 이 주제가 답하려는 질문

원고가 없는 API 주제라 「문제」 대신 이 세 질문을 둔다.

1. **SQL 한 줄을 보내고 결과를 받는 데 어떤 객체 셋이 어떤 차례로 쓰이고, 어떤 차례로 닫히나.**
2. ★ **`executeUpdate` 의 0, `getInt` 의 0 은 각각 무엇을 뜻하나** — 예외가 나지 않았다는 것은 무엇까지 말해 주나.
3. ★ **문장 둘을 「전부 아니면 전무」로 묶으려면 코드의 어느 줄이 있어야 하고, 그 줄이 빠지면 무엇이 남나.**

## 동작 방식

### (1) 연결 얻기 — `DriverManager` 는 URL 을 받아 줄 드라이버를 클래스패스에서 찾는다

**언제 쓰나** — 프레임워크 없이 DB 에 붙을 때. `No suitable driver` 를 읽을 때.

```java
try (Connection con = DriverManager.getConnection("jdbc:h2:mem:shop")) {
    DatabaseMetaData md = con.getMetaData();
    System.out.println("연결 클래스   = " + con.getClass().getName());
    System.out.println("JDBC        = " + md.getJDBCMajorVersion() + "." + md.getJDBCMinorVersion());
    System.out.println("autoCommit  = " + con.getAutoCommit());
}
```

```text
$ java -cp h2-2.6.260.jar E1.java          $ java E1.java        (드라이버 jar 를 뺐다)
등록된 드라이버:                              등록된 드라이버:
  org.h2.Driver 2.6                        SQLException state=08001 code=0
연결 클래스   = org.h2.jdbc.JdbcConnection     No suitable driver found for jdbc:h2:mem:shop
JDBC        = 4.3
autoCommit  = true
```

- **URL 의 꼴은 `jdbc:subprotocol:subname` 이다.** `DriverManager.getConnection` 의 문서가 적는 꼴이다. 가운데 조각이 어느 드라이버가 받을 URL 인지를 가르고, 그 뒤는 드라이버마다 다르다. `jdbc:h2:mem:shop` 은 H2 의 메모리 DB `shop` 이다.
- ★ **드라이버를 등록하는 줄은 없다.** `DriverManager` 의 문서는 초기화할 때 시스템 속성 `jdbc.drivers` 에 적힌 클래스와 「Service providers of the `java.sql.Driver` class, that are loaded via the service-provider loading mechanism」을 올린다고 적는다. H2 의 jar 에는 `META-INF/services/java.sql.Driver` 파일이 있고 그 내용이 `org.h2.Driver` 한 줄이다. 옛 코드의 `Class.forName("…Driver")` 는 이 일을 손으로 하던 것이고, 명세는 그런 코드가 고치지 않아도 계속 돈다고 적는다.
- ★ **jar 가 없으면 `ClassNotFoundException` 이 아니라 `SQLException` 이다.** 코드가 드라이버의 클래스 이름을 부르지 않기 때문이다. 메시지는 `No suitable driver found for …`, `SQLState` 는 `08001` 이었다. 없는 조각을 적은 `jdbc:nosuchdb://…` 도 글자까지 같은 꼴의 메시지였다 — 이 메시지만으로는 「jar 를 빠뜨렸다」와 「URL 을 잘못 적었다」가 갈리지 않는다.
- **`Connection` 은 인터페이스다.** 문서의 정의는 「A connection (session) with a specific database」다. 찍힌 클래스는 드라이버의 `org.h2.jdbc.JdbcConnection` 이었다. 코드는 `java.sql` 의 타입만 쓰므로 드라이버를 바꿔도 컴파일할 것이 없다.
- **문서가 권하는 길은 `DataSource` 다.** `javax.sql.DataSource` 의 문서는 이것이 「the preferred means of getting a connection」이라고 적고 구현을 셋으로 가른다 — 보통의 연결을 주는 것, 연결 풀에 드는 연결을 주는 것, 분산 트랜잭션에 쓰는 연결을 주는 것. 풀이 준 연결의 `close()` 는 연결을 끊지 않고 풀에 돌려준다. H2 에 든 `JdbcConnectionPool` 로 돌려 보니 돌려준 뒤 다시 빌린 연결이 같은 세션이었다. 풀의 크기와 기다림은 [`cs/database/21`](../../../../cs/database/21-connection-pooling/)이 정본이다.
- 이 글의 실험은 모두 H2 의 메모리 DB 다. H2 의 문서는 마지막 연결이 닫히면 메모리 DB 의 내용이 사라지고, URL 에 `;DB_CLOSE_DELAY=-1` 을 붙이면 JVM 이 사는 동안 남는다고 적는다. 연결 둘로 보는 실험에 이 옵션을 썼다.

### (2) 문장을 실행하는 세 메서드 — `executeQuery` · `executeUpdate` · `execute`

**언제 쓰나** — SQL 을 보내는 줄을 읽을 때. 「바뀐 행이 있었나」를 코드에서 확인할 때.

```java
int n = st.executeUpdate("UPDATE item SET price = price + 100 WHERE price < 1000");
ResultSet rs = st.executeQuery("SELECT id, name, price FROM item ORDER BY id");
boolean b = st.execute("SELECT count(*) FROM item");
```

```text
execute(CREATE)        -> false, updateCount=0
executeUpdate(INSERT)  -> 3                      (행 셋을 넣었다)
executeUpdate(UPDATE)  -> 1
executeUpdate(no rows) -> 0                      (WHERE id = 99 — 맞는 행이 없다)
executeUpdate(DELETE)  -> 1
execute(SELECT)        -> true, updateCount=-1
execute(UPDATE)        -> false, updateCount=1
executeQuery(UPDATE)   -> JdbcSQLNonTransientException state=90002 : Method is only allowed for a query. …
executeUpdate(SELECT)  -> JdbcSQLNonTransientException state=90001 : Method is not allowed for a query. …
```

| 메서드 | 돌려주는 것 | 쓰는 자리 |
|---|---|---|
| `executeQuery(sql)` | `ResultSet` — 문서의 말로 「never null」 | `SELECT` |
| `executeUpdate(sql)` | `int` — 바뀐 행 수, 돌려줄 것이 없는 문장이면 0 | `INSERT` · `UPDATE` · `DELETE` · DDL |
| `execute(sql)` | `boolean` — 첫 결과가 `ResultSet` 이면 `true` | 어떤 문장인지 모를 때 |

- **`Statement` 는 연결에서 만든다.** `con.createStatement()` 다. 문서는 `Statement` 를 「The object used for executing a static SQL statement and returning the results it produces」라고 적는다.
- ★ **`executeUpdate` 의 반환값은 바뀐 행 수다.** 문서는 「either (1) the row count for SQL Data Manipulation Language (DML) statements or (2) 0 for SQL statements that return nothing」이라고 적는다. 맞는 행이 없는 `UPDATE` 는 예외 없이 0 을 돌려줬다. 「그 id 가 없었다」를 알려면 이 수를 봐야 한다.
- **`execute` 의 `boolean` 은 성공 여부가 아니다.** 문서 — 「`true` if the first result is a `ResultSet` object; `false` if it is an update count or there are no results」. `UPDATE` 에 성공해도 `false` 다. 결과는 이어서 `getResultSet()` 이나 `getUpdateCount()` 로 꺼낸다. 결과가 `ResultSet` 일 때 `getUpdateCount()` 는 -1 이었다.
- ★ **문장과 메서드의 짝이 어긋나면 `SQLException` 이다.** 문서는 `executeQuery` 가 「the given SQL statement produces anything other than a single `ResultSet` object」일 때, `executeUpdate` 가 `ResultSet` 을 만드는 문장을 받았을 때 던진다고 적는다. H2 는 `executeQuery` 에 준 `UPDATE` 를 적용하지 않고 던졌다(이 드라이버의 관찰 — 실행한 뒤에 던지는 드라이버에서는 행이 바뀐 채일 수 있다).

### (3) `PreparedStatement` — 자리표 `?` 에 값을 따로 보낸다

**언제 쓰나** — 문장에 바깥에서 온 값이 들어갈 때. 같은 문장을 값만 바꿔 여러 번 보낼 때.

```java
String sql = "SELECT id, name FROM member WHERE name = '" + in + "'";        // 이어 붙임
try (Statement st = con.createStatement(); ResultSet rs = st.executeQuery(sql)) { … }

try (PreparedStatement ps = con.prepareStatement("SELECT id, name FROM member WHERE name = ?")) {   // 자리표
    ps.setString(1, in);
    try (ResultSet rs = ps.executeQuery()) { … }
}
```

```text
입력              이어 붙임                                  자리표
lee              1행 [2 lee]                               1행 [2 lee]
o'brien          JdbcSQLSyntaxErrorException state=42000   1행 [3 o'brien]
x' OR '1'='1     3행 [1 kim] [2 lee] [3 o'brien]            0행
```

- **문장의 틀을 먼저 주고 값을 나중에 채운다.** 문서의 정의는 「An object that represents a precompiled SQL statement」다. `prepareStatement(sql)` 에 `?` 가 든 문장을 주고 `setInt` · `setString` 같은 세터로 값을 넣은 뒤 **인자 없는** `executeQuery()` · `executeUpdate()` 를 부른다.
- ★ **자리의 번호는 1 부터다.** 세터의 문서가 「the first parameter is 1, the second is 2, ...」라고 적는다. `setInt(0, …)` 과 자리표가 둘인 문장의 `setInt(3, …)` 은 곧바로 `SQLException` 이었다.
- ★ **값은 값으로만 읽힌다.** 이어 붙인 문장에서는 입력의 따옴표가 문자열을 닫아 `x' OR '1'='1` 이 조건의 일부가 됐다(3행). 따옴표가 든 정상 이름 `o'brien` 은 문법 오류였다. 자리표로 보낸 같은 입력은 그 글자 그대로의 이름을 찾았다(0행 · 1행). 서버가 실제로 무엇을 받는가는 [`cs/security/18`](../../../../cs/security/18-injection/) 2절이 로그로 보인다.
- **채우지 않은 자리가 있으면 실행에서 던진다.** 둘째 자리를 비우고 실행하자 `Parameter "#2" is not set` 이었다.
- **넣은 값은 다음 실행에도 남는다.** 문서는 「parameter values remain in force for repeated use of a statement. Setting a parameter value automatically clears its previous value」라고 적는다. 첫째 자리만 다시 넣고 실행하자 둘째 자리는 앞의 값으로 돌았다. 반복문에서 한 자리를 빠뜨리면 앞 바퀴의 값이 조용히 쓰인다. `clearParameters()` 가 모두 비운다.
- ★ **자리표는 값의 자리에만 온다.** `SELECT … FROM ? WHERE …` 는 문법 오류였다(H2 는 `prepareStatement` 에서 곧바로 던졌다). 테이블 · 열의 이름은 값이 아니라서, 바깥에서 받아야 하면 허용 목록에서 고른다([`cs/security/18`](../../../../cs/security/18-injection/) 5절).
- **`NULL` 은 `setNull(자리, Types.VARCHAR)` 로 넣는다.** `setString(1, null)` 도 H2 에서 `NULL` 을 넣었다. 다만 `WHERE name = ?` 에 `null` 을 넣은 조회는 0행이었다 — SQL 에서 `NULL` 과의 `=` 비교는 참이 되지 않는다.
- **`String` 을 받는 실행 메서드는 쓰지 못한다.** `PreparedStatement` 는 `Statement` 를 이어 `executeQuery(String)` 도 갖고 있지만, 문서가 「This method cannot be called on a `PreparedStatement`」라고 적고 H2 는 `SQLException` 을 던졌다.

### (4) `ResultSet` — 커서는 첫 행의 앞에서 시작하고, `NULL` 은 0 으로 나온다

**언제 쓰나** — 조회 결과를 읽는 반복문을 쓸 때. 0 으로 나온 값이 진짜 0 인지 따질 때.

`item` 에 `(1, 'pen', 500, 0)` · `(2, 'ink', NULL, 7)` · `(3, 'cap', 0, NULL)` 이 있다.

```java
ResultSet rs = st.executeQuery("SELECT id, name, price, stock AS qty FROM item ORDER BY id");
while (rs.next()) {
    int price = rs.getInt("price");
    boolean priceNull = rs.wasNull();
    Integer boxed = rs.getObject("price", Integer.class);
    …
}
```

```text
next() 전에 getInt -> JdbcSQLNonTransientException state=02000 : No data is available
id=1 getInt=500 wasNull=false getObject(Integer.class)=500 getString=500
id=2 getInt=0   wasNull=true  getObject(Integer.class)=null getString=null
id=3 getInt=0   wasNull=false getObject(Integer.class)=0    getString=0
마지막 next() = false
빈 결과: next() = false
집계: next() = true, count = 0, max = 0, wasNull = true        (SELECT count(*), max(price) … WHERE id = 99)
```

- ★ **커서는 첫 행의 앞에 있다.** 문서 — 「Initially the cursor is positioned before the first row」. `next()` 가 다음 행으로 옮기고, 더 없으면 `false` 를 돌려준다. 그래서 `while (rs.next())` 로 돈다. `next()` 를 부르지 않고 읽자 `SQLException` 이었다.
- **한 행만 기대해도 `next()` 의 반환값을 본다.** 맞는 행이 없는 조회는 예외 없이 `next()` 가 `false` 였다. 반환값을 버리고 `getInt` 를 부르면 위의 「읽을 행이 없다」 예외가 난다.
- ★ **`getInt` 는 SQL `NULL` 을 0 으로 돌려준다.** 문서 — 「if the value is SQL `NULL`, the value returned is `0`」. id=2 의 `NULL` 과 id=3 의 0 이 똑같이 0 으로 나왔다. 가르는 길은 둘이다. 읽은 **바로 뒤에** `wasNull()` 을 부르거나 — 문서의 말로 「Reports whether the last column read had a value of SQL `NULL`」 — `getObject("price", Integer.class)` 로 `null` 이 될 수 있는 타입으로 받는다. `getString` 같은 객체를 돌려주는 게터는 `null` 을 돌려준다.
- **집계 함수의 결과는 행이 없어도 한 행이다.** `max(price)` 는 맞는 행이 없으면 `NULL` 이고 `getInt` 로 0 이 된다.
- **열은 번호나 이름으로 읽고 번호는 1 부터다.** 문서는 「Columns are numbered from 1」과 함께 이름은 대소문자를 가리지 않는다고 적는다. 이름은 `AS` 로 붙인 이름(label)이다. `getInt(0)` 과 열 수를 넘는 번호는 `SQLException` 이었다. H2 는 `AS qty` 를 붙인 열을 원래 이름 `stock` 으로도 읽어 줬다(이 드라이버의 관찰).
- **기본 `ResultSet` 은 앞으로만 간다.** 문서 — 「A default `ResultSet` object is not updatable and has a cursor that moves forward only」. `previous()` 는 `SQLException` 이었다.

### (5) 닫기 — 연결 · 문장 · 결과는 만든 차례의 거꾸로 닫힌다

**언제 쓰나** — 자원을 여는 `try` 를 쓸 때. 메서드 밖으로 `ResultSet` 을 넘기고 싶어질 때.

```java
try (Connection c = DriverManager.getConnection(url);
     Statement s = c.createStatement();
     ResultSet r = s.executeQuery("SELECT 1")) {
    r.next();
    throw new IllegalStateException("몸에서 던짐");
} catch (IllegalStateException e) { … }
```

```text
close: ResultSet                     처음            rs=false st=false con=false      (isClosed)
close: Statement                     st.close() 뒤   rs=true  st=true  con=false
close: Connection                    같은 st 를 다시 실행한 뒤  앞의 ResultSet.isClosed() = true
catch: 몸에서 던짐
```

- ★ **셋 다 `AutoCloseable` 이라 `try` 의 머리에 차례로 적는다.** 닫히는 차례는 적은 차례의 거꾸로다([26번](../26-try-with-resources/)). 몸에서 예외가 나도 셋이 모두 닫힌 **뒤에** `catch` 가 돌았다.
- ★ **문장을 닫으면 그 결과도 닫힌다.** 문서 — 「When a `Statement` object is closed, its current `ResultSet` object, if one exists, is also closed」. 그래서 메서드 안의 `try` 에서 문장을 만들고 `ResultSet` 을 반환하면 받은 쪽은 닫힌 결과를 쥔다. 행을 `List` 에 옮겨 담아 반환한다.
- ★ **문장 하나에 열린 결과는 하나다.** 문서 — 「By default, only one `ResultSet` object per `Statement` object can be open at the same time」, 그리고 `ResultSet` 은 만든 문장이 「closed, re-executed」되면 저절로 닫힌다. 같은 `Statement` 로 바깥 반복과 안쪽 조회를 함께 돌리면 안쪽 실행이 바깥 결과를 닫는다. 문장을 둘 만든다.
- **연결을 닫으면 거기서 만든 문장이 모두 닫힌다.** 명세 9.6.4.1 이 그렇게 적고, 닫힌 연결의 메서드는 `close` · `isClosed` · `isValid` 말고는 `SQLException` 을 던진다고 적는다. 닫힌 연결에서 만든 `PreparedStatement` 는 실행하자 던졌다. 다만 H2 에서 그 문장의 `isClosed()` 는 `false` 였다(이 드라이버의 관찰 — 쓸 수 있는지를 `isClosed()` 로 묻지 않는다).
- **두 번 닫아도 된다.** `Connection.close()` 와 `Statement.close()` 의 문서가 이미 닫힌 것을 닫는 일은 아무 일도 하지 않는다고 적는다.
- **닫지 않으면 DB 쪽의 자원이 남는다.** 문서는 다 쓴 자원을 곧바로 놓는 것이 「good practice」라고 적는다. 풀을 쓸 때 닫지 않은 연결은 풀로 돌아가지 않는다([`cs/database/21`](../../../../cs/database/21-connection-pooling/) 장애 1).

### (6) 자동 커밋 — 기본은 문장마다 커밋이다

**언제 쓰나** — 문장 둘 이상이 함께 성공하거나 함께 실패해야 할 때. 「롤백했는데 왜 남았나」를 따질 때.

연결 `a` 가 계좌 A 에서 B 로 300 을 옮기고, 다른 연결 `b` 가 그 사이를 들여다본다. 두 계좌는 1000 에서 시작한다.

```java
a.setAutoCommit(false);
st.executeUpdate("UPDATE account SET balance = balance - 300 WHERE id = 'A'");
st.executeUpdate("UPDATE account SET balance = balance + 300 WHERE id = 'B'");
a.commit();
```

```text
[1] 자동 커밋(기본)                          [3] setAutoCommit(false)
  첫 UPDATE 뒤   b: A=700 B=1000               첫 UPDATE 뒤   a: A=700 B=1000 | b: A=1000 B=1000
  둘째 UPDATE 뒤 b: A=700 B=1300               둘째 UPDATE 뒤 a: A=700 B=1300 | b: A=1000 B=1000
                                              commit 뒤      a: A=700 B=1300 | b: A=700 B=1300
[2] 자동 커밋, 둘째 문장이 실패               [4] setAutoCommit(false), 둘째 문장이 실패
  rollback() 예외 없음                         rollback 전    a: A=700 B=1000 | b: A=1000 B=1000
  끝난 뒤        b: A=700 B=1000               rollback 뒤    a: A=1000 B=1000 | b: A=1000 B=1000
```

- ★ **새 연결은 자동 커밋이다.** 문서 — 「By default a `Connection` object is in auto-commit mode, which means that it automatically commits changes after executing each statement」. [1]에서 첫 `UPDATE` 가 끝나자마자 다른 연결이 300 이 빠진 값을 봤다.
- ★ **자동 커밋에서는 `rollback()` 이 되돌릴 것이 없다.** [2]에서 둘째 문장이 실패했을 때 첫 문장은 이미 커밋돼 있었다. A 의 300 은 사라진 채 남았다. 왜 이것이 원자성을 깨는가는 [`cs/database/13`](../../../../cs/database/13-transactions-acid/) 장애 2 가 다룬다.
- **트랜잭션을 「여는」 메서드는 없다.** 명세 10.1 — 「there is no JDBC API to do so」. 새 트랜잭션은 문장이 그것을 필요로 할 때 저절로 시작된다. 코드가 정하는 것은 **끝**뿐이다. `setAutoCommit(false)` 뒤에는 `commit()` 이나 `rollback()` 을 부를 때까지가 한 트랜잭션이고, 그 뒤의 첫 문장이 다음 트랜잭션을 연다.
- **커밋하기 전의 변경은 자기 연결에만 보인다.** [3]에서 `a` 는 자기 변경을 보고 `b` 는 `commit` 뒤에야 봤다. 다른 연결에 무엇이 언제 보이는가는 격리 수준의 일이다 — `con.getTransactionIsolation()` 은 H2 에서 `TRANSACTION_READ_COMMITTED` 였고, 수준마다 막는 것은 [`cs/database/14`](../../../../cs/database/14-isolation-levels-and-anomalies/)가 정본이다.
- ★ **트랜잭션 도중에 `setAutoCommit(true)` 를 부르면 커밋된다.** 문서 — 「If this method is called during a transaction and the auto-commit mode is changed, the transaction is committed」. `UPDATE` 하나를 한 뒤 이 줄을 부르자 다른 연결에 곧바로 보였고 뒤이은 `rollback()` 은 아무것도 되돌리지 못했다.
- **자동 커밋에서 `commit()` · `rollback()` 을 부르는 것은 문서가 오류로 적는다.** 두 메서드의 `Throws` 에 「this `Connection` object is in auto-commit mode」가 있다. H2 는 던지지 않았다([2]) — 던지는 드라이버도 있어서([`cs/database/13`](../../../../cs/database/13-transactions-acid/) 장애 2), 예외가 없었다는 것이 「되돌렸다」는 뜻이 아니다.
- **조회도 트랜잭션 안이다.** 자동 커밋을 끈 연결은 `SELECT` 만 해도 `commit()` 이나 `rollback()` 까지 트랜잭션을 열어 둔다. 격리 수준을 `REPEATABLE_READ` 로 올린 연결은 다른 연결이 커밋한 값을 자기 `commit()` 뒤에야 봤다.

### (7) 트랜잭션의 관용구 — `commit` 은 끝에, `rollback` 은 안쪽 `catch` 에

**언제 쓰나** — JDBC 로 트랜잭션을 직접 쓸 때. 예외를 잡은 뒤에도 반쪽이 남는 코드를 볼 때.

```java
try (Connection con = DriverManager.getConnection(URL)) {
    con.setAutoCommit(false);
    try (PreparedStatement out = con.prepareStatement("UPDATE account SET balance = balance - ? WHERE id = ?");
         PreparedStatement in = con.prepareStatement("UPDATE account SET balance = balance + ? WHERE id = ?")) {
        out.setInt(1, amount); out.setString(2, from);
        int n1 = out.executeUpdate();
        in.setInt(1, amount); in.setString(2, to);
        int n2 = in.executeUpdate();
        if (n1 != 1 || n2 != 1) throw new SQLException("계좌 없음: " + n1 + "," + n2);
        con.commit();
    } catch (SQLException | RuntimeException e) {
        con.rollback();
        throw e;
    }
}
```

```text
[1] 위의 transfer (시작 A=1000 B=1000, balance >= 0 이라는 CHECK)
  A→B 300   : A=700 B=1300
  A→B 5000  : JdbcSQLIntegrityConstraintViolationException state=23513   → A=700 B=1300
  A→Z 100   : 계좌 없음: 1,0                                              → A=700 B=1300
[2] commit 도 rollback 도 없이 close           → A=1000 B=1000   (H2 는 되돌렸다)
[3] 둘째 문장의 예외를 잡고 rollback 없이 commit  → A=700 B=1000    (반쪽이 커밋됐다)
[4] 세이브포인트로 되돌린 뒤 이어서 commit        → A=700 B=1300, history 에는 뒤의 한 줄만
```

- ★ **`rollback` 은 연결이 아직 보이는 안쪽 `try` 의 `catch` 에 적는다.** 연결을 연 `try` 에 `catch` 를 붙여 거기서 `con.rollback()` 을 부르면 컴파일되지 않는다 — `try` 의 머리에 선언한 변수는 그 `catch` 에서 보이지 않고, 보인다 해도 (5)에서 본 대로 `catch` 가 돌 때는 이미 닫혀 있다.
- ★ **DB 가 던지지 않는 실패는 코드가 던진다.** 없는 계좌 `Z` 로의 입금은 예외 없이 0행이었다. 바뀐 행 수를 보고 직접 던져야 `catch` 의 `rollback` 이 앞의 출금을 되돌린다((2)).
- ★ **예외를 잡고 넘어가면 그 뒤의 `commit` 이 반쪽을 확정한다.** [3]에서 H2 는 실패한 둘째 문장만 버리고 트랜잭션을 열어 뒀다. 이어진 `commit()` 이 첫 문장만 커밋했다. 실패한 트랜잭션에서 뒤의 문장을 거부하는 DB(PostgreSQL)도 있고 그렇지 않은 DB(MySQL)도 있다. 뒤의 문장을 거부하는 PostgreSQL 에서는 `COMMIT` 도 되돌림으로 끝난다 — [`cs/database/13`](../../../../cs/database/13-transactions-acid/) 2절. 되돌릴지는 DB 가 아니라 코드가 정한다고 보고 쓴다.
- **끝내지 않고 닫은 트랜잭션의 운명은 정해져 있지 않다.** `close()` 의 문서 — 「If the `close` method is called and there is an active transaction, the results are implementation-defined」. H2 는 되돌렸다([2]). 문서는 닫기 전에 커밋하거나 롤백하라고 「strongly recommended」로 적는다.
- ★ **`rollback` 을 빠뜨린 연결을 이어 쓰면 다음 일이 앞의 반쪽을 커밋한다.** 실패한 이체를 잡기만 한 연결로 다른 `UPDATE` 를 하고 `commit()` 하자 앞의 출금(A=700)이 함께 커밋됐다. 연결 풀에서는 「다음 일」이 다른 요청이다. H2 의 풀은 돌려받을 때 되돌리고 자동 커밋을 켜 놓았지만(이 풀의 관찰), 그것에 기대지 않는다.
- **세이브포인트는 트랜잭션 안의 되돌림 지점이다.** `Savepoint sp = con.setSavepoint()` 로 찍고 `con.rollback(sp)` 로 그 뒤의 변경만 되돌린다 — 문서의 말로 「Undoes all changes made after the given `Savepoint` object was set」. 트랜잭션은 열린 채라 이어서 일하고 `commit()` 한다. 커밋한 뒤 그 세이브포인트로 되돌리려 하자 `SQLException` 이었다.
- 프레임워크의 `@Transactional` 은 이 `setAutoCommit(false)` → `commit()` / `rollback()` 을 프록시가 대신 부르는 것이다([`cs/database/24`](../../../../cs/database/24-transaction-boundaries-in-app-code/) 1절).

### (8) `SQLException` — `SQLState` · 오류 코드 · 하위 클래스로 가른다

**언제 쓰나** — `catch (SQLException e)` 안에서 「무엇이 틀렸나」를 가를 때. 다시 해 볼 오류인지 정할 때.

```java
try {
    st.executeUpdate("INSERT INTO member VALUES (1, 'b@example.com', 30)");
} catch (SQLIntegrityConstraintViolationException e) {
    …                                            // 중복 · NOT NULL · CHECK
} catch (SQLException e) {
    System.out.println(e.getSQLState() + " " + e.getErrorCode() + " " + e.getMessage());
}
```

| 무엇을 했나 | `SQLState` | 던져진 클래스의 상위 |
|---|---|---|
| 기본 키 중복 · `UNIQUE` 중복 | `23505` | `SQLIntegrityConstraintViolationException` < `SQLNonTransientException` |
| `NOT NULL` 열에 `NULL` | `23502` | 〃 |
| `CHECK` 위반 | `23513` | 〃 |
| 문법 오류 | `42001` | `SQLSyntaxErrorException` < `SQLNonTransientException` |
| 없는 테이블 · 없는 열 | `42S02` · `42S22` | 〃 |
| 열보다 긴 값 · 0 으로 나눔 | `22001` · `22012` | `SQLDataException` < `SQLNonTransientException` |
| `setQueryTimeout(1)` 을 넘긴 조회 | `57014` | `SQLTimeoutException` < `SQLTransientException` |

- **`SQLException` 은 검사 예외다.** JDBC 의 거의 모든 메서드가 `throws SQLException` 이다([25번](../25-exceptions/)).
- ★ **담긴 것은 다섯이다.** 문서가 꼽는다 — 메시지(`getMessage`), 「a "SQLstate" string」(`getSQLState`), 「an integer error code that is specific to each vendor」(`getErrorCode`), 그리고 다음 예외로 가는 사슬(`getNextException`)과 원인(`getCause`).
- ★ **드라이버를 넘어 기댈 것은 `SQLState` 의 앞 두 글자다.** 명세 8.5 의 표가 앞 두 글자(class)에 던질 클래스를 짝짓는다 — `08` 연결 · `22` `SQLDataException` · `23` `SQLIntegrityConstraintViolationException` · `42` `SQLSyntaxErrorException` · `40` `SQLTransactionRollbackException`. 뒤 세 글자와 오류 코드 · 메시지의 글자는 DB 마다 다르다. 위 표의 `23505` 같은 값은 H2 의 것이다. 메시지의 글자를 `contains` 로 찾는 코드는 드라이버를 바꾸면 깨진다.
- ★ **하위 클래스는 드라이버가 던져 줄 때만 쓸 수 있다.** 명세는 표의 클래스를 「must be thrown」으로 적지만 지키지 않는 드라이버가 있다. PostgreSQL 의 pgjdbc 42.7.15 는 DB 가 보낸 오류를 `SQLException` 을 곧바로 잇는 `PSQLException` 으로 던지고, 소스에 `SQLIntegrityConstraintViolationException` 이 나오지 않는다(소스로 본 것이고 돌리지 않았다). 그 드라이버에서는 위의 첫 `catch` 를 지나쳐 `catch (SQLException e)` 로 가므로 거기서 `SQLState` 의 앞 두 글자를 본다.
- ★ **하위 클래스의 두 갈래가 「다시 해 볼 것인가」를 말한다.** `SQLNonTransientException` 은 문서의 말로 「a retry of the same operation would fail unless the cause of the `SQLException` is corrected」이고, `SQLTransientException` 은 다시 하면 될 수도 있는 것이다. 중복 키와 문법 오류는 앞쪽이라 같은 문장을 다시 보내도 같은 예외다. 교착으로 되돌려진 트랜잭션(`40`)과 시간 초과는 뒤쪽이다.
- **시간 제한은 문장에 건다.** `setQueryTimeout(초)` 의 문서는 기본이 제한 없음이고 넘기면 `SQLTimeoutException` 을 던진다고 적는다. 1초로 걸자 1.0초 뒤에 던져졌다. DB 쪽의 시간 제한과 어느 것을 쓸지는 [`cs/database/22`](../../../../cs/database/22-database-side-timeouts/)가 다룬다.
- **사슬은 `for` 문으로 돈다.** `SQLException` 은 `Iterable<Throwable>` 이다. `for (Throwable t : e)` 는 예외 하나마다 그 원인들을 지난 뒤 다음 예외로 갔다. `e.getCause()` 만 따라가면 `setNextException` 으로 이은 쪽은 보이지 않는다.

### (9) 생성된 키와 묶어 보내기 — `getGeneratedKeys` · `addBatch` · `executeBatch`

**언제 쓰나** — DB 가 매긴 id 를 넣자마자 알아야 할 때. 같은 문장을 값만 바꿔 많이 보낼 때.

```java
try (PreparedStatement ps = con.prepareStatement(
        "INSERT INTO orders (item, qty) VALUES (?, ?)", Statement.RETURN_GENERATED_KEYS)) {
    ps.setString(1, "pen"); ps.setInt(2, 2);
    ps.executeUpdate();
    try (ResultSet keys = ps.getGeneratedKeys()) { keys.next(); long id = keys.getLong(1); }
}
```

```text
[1] RETURN_GENERATED_KEYS 를 줌   키: 열 ID = 1          옵션 없이   getGeneratedKeys().next() = false
[2] addBatch 셋 뒤 행 수 = 3 (그대로)     executeBatch = [1, 1, 1], 행 수 = 6     한 번 더 executeBatch = []
[3] 다섯 가운데 둘째(중복)와 넷째(NULL)가 실패 — 자동 커밋
    BatchUpdateException state=23505 updateCounts=[1, -3, 1, -3, 1]     → 첫째 · 셋째 · 다섯째가 남았다
[4] 셋 가운데 둘째가 실패 — setAutoCommit(false) 와 rollback
    updateCounts=[1, -3, 1]                                            → rollback 뒤 하나도 남지 않았다
```

- ★ **생성된 키는 달라고 해야 온다.** `prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)` 로 만든 문장을 실행한 뒤 `getGeneratedKeys()` 가 키가 든 `ResultSet` 을 준다. 옵션 없이 만든 문장에서 H2 는 빈 결과를 줬다 — 문서의 말로 키를 만들지 않았으면 「an empty `ResultSet` object is returned」다. MySQL 의 Connector/J 26.10.0 은 소스에서 이 경우에 `SQLException` 을 던진다(돌리지 않았다). 넣은 뒤 `SELECT max(id)` 로 찾는 코드는 다른 연결이 끼어들면 남의 id 를 집는다.
- **키 번호는 건너뛸 수 있다.** 중복으로 실패한 삽입 다음에 받은 키는 3 이 아니라 4 였다(이 DB 의 관찰).
- **`addBatch()` 는 보내지 않고 쌓는다.** 셋을 쌓은 뒤에도 행 수는 그대로였고 `executeBatch()` 가 한꺼번에 보냈다. 반환은 쌓은 차례대로의 바뀐 행 수 배열이다. 실행하고 나면 묶음은 비어, 다시 부르자 빈 배열이었다.
- ★ **묶음의 가운데가 실패하면 `BatchUpdateException` 이고, 나머지를 계속할지는 드라이버에 달렸다.** 문서 — 「a JDBC driver may or may not continue to process the remaining commands in the batch」. 계속하는 드라이버는 `getUpdateCounts()` 에 명령 수만큼의 칸을 채우고 실패한 칸에 `Statement.EXECUTE_FAILED`(-3)를 넣는다. H2 는 계속했고, 자동 커밋이라 성공한 셋이 남았다([3]).
- ★ **묶음을 「전부 아니면 전무」로 만드는 것은 트랜잭션이다.** 묶어 보낸다는 것은 왕복을 줄이는 일일 뿐 원자성을 주지 않는다. `setAutoCommit(false)` 로 감싸고 `catch` 에서 `rollback()` 하자 하나도 남지 않았다([4]).
- 묶음이 왕복을 얼마나 줄이는가와 묶음의 크기는 [`cs/reliability/40`](../../../../cs/reliability/40-batching-and-round-trips/)이 PostgreSQL 실험으로 다룬다. 그 글의 pgjdbc 는 자동 커밋에서도 묶음 전체가 실패하고 남은 행이 0 이었다 — 같은 코드의 결과가 드라이버에 따라 갈리는 자리다.

## 문법 — 형태와 규칙

이 글에 나온 타입과 메서드를 한 표로 모은다. 모두 `java.sql` 패키지(모듈 `java.sql`)이고 `DataSource` 만 `javax.sql` 이다.

| 이름 | 하는 일 | 자리 |
|---|---|---|
| `DriverManager.getConnection(url)` · `(url, user, password)` | URL 을 받아 줄 드라이버로 연결을 만든다 | (1) |
| `DataSource.getConnection()` | 설정해 둔 곳의 연결을 준다(풀이면 빌려준다) | (1) |
| `con.createStatement()` · `con.prepareStatement(sql)` | 문장 객체를 만든다 | (2) · (3) |
| `executeQuery` · `executeUpdate` · `execute` | `ResultSet` · 바뀐 행 수 · 첫 결과의 종류 | (2) |
| `ps.setInt(자리, 값)` · `setString` · `setNull(자리, Types.X)` | 자리표에 값을 넣는다. 자리는 1 부터 | (3) |
| `rs.next()` · `rs.getInt(열)` · `rs.wasNull()` · `rs.getObject(열, 타입)` | 한 행 앞으로 · 열 읽기 · 방금 읽은 것이 `NULL` 이었나 | (4) |
| `con.setAutoCommit(false)` · `commit()` · `rollback()` | 트랜잭션의 끝을 코드가 정한다 | (6) · (7) |
| `con.setSavepoint()` · `con.rollback(sp)` | 트랜잭션 안의 되돌림 지점 | (7) |
| `e.getSQLState()` · `getErrorCode()` · `getNextException()` | 오류의 분류 · DB 의 코드 · 이어진 예외 | (8) |
| `st.setQueryTimeout(초)` | 실행의 시간 제한 | (8) |
| `prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)` · `getGeneratedKeys()` | DB 가 매긴 키를 받는다 | (9) |
| `addBatch()` · `executeBatch()` | 쌓고, 한꺼번에 보낸다 | (9) |

- **번호는 모두 1 부터다.** 자리표의 자리도, 결과의 열 번호도 그렇다. 배열과 다르다.
- **인터페이스의 이음** — `PreparedStatement` 는 `Statement` 를 잇고, `Connection` · `Statement` · `ResultSet` 은 모두 `AutoCloseable` 이다. `java.io.Closeable` 은 아니다([26번](../26-try-with-resources/)).

## 어디서 틀리나

### 1. ★ `setAutoCommit(false)` 없이 `rollback()` 을 믿는다

자동 커밋에서는 문장마다 이미 커밋됐다. `rollback()` 은 예외 없이 끝날 수도 있어서 로그로는 되돌린 것처럼 보인다((6)).

### 2. ★ 예외를 잡은 자리에서 `rollback()` 을 부르지 않는다

잡고 넘어가면 뒤의 `commit()` 이 성공한 앞 문장만 확정한다. 같은 연결을 이어 쓰는 다음 일이 그 반쪽을 커밋하기도 한다((7)).

### 3. 값을 문자열로 이어 붙여 문장을 만든다

따옴표가 든 이름에서 문법 오류가 나고, 꾸민 입력에서는 조건이 바뀐다. 테이블 이름처럼 자리표가 못 가는 자리는 허용 목록으로 막는다((3)).

### 4. ★ `getInt` 의 0 을 그대로 쓴다

`NULL` 도 0 으로 나온다. 「가격이 정해지지 않았다」가 「무료」로 읽힌다. `wasNull()` 은 그 열을 읽은 바로 뒤에 불러야 한다 — 다른 열을 읽으면 그 열의 답으로 바뀐다((4)).

### 5. `next()` 의 반환값과 `executeUpdate` 의 반환값을 버린다

행이 없는 조회는 `getInt` 에서야 던지고, 맞는 행이 없는 `UPDATE` 는 아무것도 던지지 않는다((2) · (4)).

### 6. ★ 닫힌 문장의 `ResultSet` 을 반환하거나, 문장 하나로 조회 둘을 겹친다

문장을 닫거나 다시 실행하면 앞의 결과가 닫힌다. 받은 쪽의 `next()` 가 던진다((5)).

## 구현 세부사항 대 언어 보장

이 주제의 규칙은 Java 언어가 아니라 **API 의 문서**와 **드라이버**의 것이다. 어디에 적힌 규칙인지를 갈라 둔다.

| 층 | 이 주제에서 | 근거 |
|---|---|---|
| **Java 언어** | `try` 의 머리에 적은 자원은 거꾸로 닫히고 `catch` 는 그 뒤에 돈다 · 그 변수는 `catch` 에서 보이지 않는다 · `SQLException` 은 검사 예외다 | [26번](../26-try-with-resources/) · [25번](../25-exceptions/) |
| ★ **JDBC 의 문서와 명세가 약속한 것** | 새 연결은 자동 커밋 · 모드를 바꾸면 커밋 · 커서는 첫 행의 앞 · 번호는 1 부터 · `getInt` 는 `NULL` 에 0 · 문장을 닫거나 다시 실행하면 결과가 닫힌다 · 연결을 닫으면 문장이 닫힌다 · `SQLState` 의 앞 두 글자와 하위 클래스의 짝(지키지 않는 드라이버가 있다 — (8)) · 키를 만들지 않았으면 빈 결과 | Java SE 21 API 문서 · JDBC 4.3 명세 |
| ★ **문서가 「구현이 정한다」고 적은 것** | 끝내지 않은 트랜잭션을 둔 `close()` · 묶음이 실패한 뒤 나머지를 계속하는가 · 트랜잭션 도중의 `setTransactionIsolation` | `Connection` · `Statement` 의 문서 |
| **이 드라이버와 DB 의 관찰** | 자동 커밋에서 `rollback()` 이 던지지 않은 것 · 실패한 문장 뒤에도 트랜잭션이 열려 있던 것 · `executeQuery` 에 준 `UPDATE` 가 적용되지 않은 것 · `AS` 를 붙인 열을 원래 이름으로 읽은 것 · 닫힌 연결의 문장이 `isClosed()` 에 `false` 를 답한 것 · 키를 달라고 하지 않은 문장의 `getGeneratedKeys()` 가 빈 결과인 것 · `SQLState` 의 뒤 세 글자와 `90xxx` 코드 · 메시지의 글자 · 키 번호의 건너뜀 | H2 2.6.260 |

문서가 오류라고 적은 것(자동 커밋에서의 `commit()` · `rollback()`)을 H2 는 던지지 않았다. 「이 드라이버에서 예외가 안 났다」는 다른 드라이버에서의 동작을 말해 주지 않는다.

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 문장에 바깥 값이 들어간다 | `PreparedStatement` + 세터 | 문자열 이어 붙이기 |
| 값이 없는 고정된 문장 · DDL | `Statement` | — |
| 문장 둘 이상이 함께 가야 한다 | `setAutoCommit(false)` + `commit` + 안쪽 `catch` 의 `rollback` | 자동 커밋에 맡기기 |
| 한 문장짜리 변경 | 자동 커밋 그대로 | 쓸데없이 끄고 `commit` 을 잊기 |
| `NULL` 이 올 수 있는 숫자 열 | `getObject(열, Integer.class)` · `wasNull()` | `getInt` 만 |
| 넣은 행의 id | `RETURN_GENERATED_KEYS` | 넣은 뒤 `max(id)` 조회 |
| 같은 문장을 많이 | `addBatch` / `executeBatch` + 트랜잭션 | 한 건씩 자동 커밋 |
| 오류의 종류를 가른다 | `SQLState` 의 앞 두 글자 · 드라이버가 던져 주면 하위 클래스 | 메시지의 글자 |
| 조회 결과를 메서드 밖으로 | `List` 에 옮겨 담아 반환 | `ResultSet` 반환 |
| 서비스 코드의 트랜잭션 경계 | 프레임워크의 선언(`@Transactional`) | 메서드마다 손으로 쓴 `commit` / `rollback` |

## 핵심 문장

1. **연결 · 문장 · 결과는 `java.sql` 의 인터페이스이고, 구현은 클래스패스에서 찾은 드라이버의 것이다.**
2. ★ **`executeUpdate` 는 바뀐 행 수를 돌려준다. 맞는 행이 없는 것은 예외가 아니라 0 이다.**
3. ★ **자리표 `?` 의 값은 값으로만 읽힌다. 자리는 1 부터 세고, 값의 자리에만 올 수 있다.**
4. ★ **결과의 커서는 첫 행의 앞에서 시작하고, `getInt` 는 `NULL` 을 0 으로 돌려준다.**
5. **문장을 닫거나 다시 실행하면 그 결과가 닫히고, 연결을 닫으면 그 문장들이 닫힌다.**
6. ★ **새 연결은 자동 커밋이다. `setAutoCommit(false)` 가 없으면 `rollback()` 이 되돌릴 것이 없다.**
7. ★ **`rollback()` 은 예외를 잡은 안쪽 `catch` 에서 부른다. 잡고 넘어가면 뒤의 `commit()` 이 반쪽을 확정한다.**
8. **`SQLException` 은 `SQLState` 의 앞 두 글자로(드라이버가 던져 주면 하위 클래스로도) 가르고, 메시지의 글자에는 기대지 않는다.**
9. **묶어 보내기는 왕복을 줄일 뿐이다. 함께 성공하거나 함께 실패하게 하는 것은 트랜잭션이다.**

## 관련 자료

- [26번 — try-with-resources](../26-try-with-resources/) — 자원이 거꾸로 닫히는 규칙과 눌린 예외.
- [25번 — 예외](../25-exceptions/) — 검사 예외와 `catch` 의 차례.
- [`cs/database/13` — 트랜잭션과 ACID](../../../../cs/database/13-transactions-acid/) — 원자성이 왜 필요한가, 실패한 트랜잭션을 DB 마다 어떻게 다루는가.
- [`cs/database/14` — 격리 수준과 이상 현상](../../../../cs/database/14-isolation-levels-and-anomalies/) — `setTransactionIsolation` 의 상수가 뜻하는 것.
- [`cs/database/21` — 연결 풀](../../../../cs/database/21-connection-pooling/) — `DataSource` 뒤의 풀, 크기와 고갈.
- [`cs/database/24` — 애플리케이션 코드의 트랜잭션 경계](../../../../cs/database/24-transaction-boundaries-in-app-code/) — 이 글의 `commit` / `rollback` 을 프록시가 대신 부르는 방식.
- [`cs/security/18` — 인젝션](../../../../cs/security/18-injection/) — 값과 문법이 섞이는 자리, 자리표가 안 되는 곳.
- [`cs/reliability/40` — 배치와 왕복](../../../../cs/reliability/40-batching-and-round-trips/) — 묶어 보내기의 효과와 부분 실패.

## 용어 풀이

> **JDBC URL** — 어느 드라이버로 어느 데이터베이스에 붙을지를 적은 문자열. `jdbc:` 다음 조각이 드라이버를 가른다.

> **자리표(placeholder)** — 문장의 틀에 적어 두는 `?`. 실행할 때 값이 따로 채워진다.

> **`SQLState`** — 오류의 종류를 나타내는 다섯 글자. 앞 두 글자가 큰 갈래다.

> **세이브포인트(savepoint)** — 트랜잭션 안에 찍어 두는 지점. 그 뒤의 변경만 되돌릴 수 있다.

## 더 들어가면

- **`CallableStatement`** — 저장 프로시저를 부르는 문장이다. 다루지 않았다.
- **스크롤 · 갱신이 되는 `ResultSet`, `setFetchSize`** — 결과를 앞뒤로 오가거나 결과에서 곧바로 행을 고치는 길, 한 번에 가져오는 행 수다. 돌리지 않았다.
- **`java.time` 타입과 `BLOB` · `CLOB`** — `getObject(열, LocalDate.class)` 같은 타입 대응과 큰 값이다. 다루지 않았다. 시각과 세션 시간대는 [`cs/database/27`](../../../../cs/database/27-temporal-types-and-session-timezone/)이 다룬다.
- **`Spring JdbcTemplate` · JPA** — 이 API 위에 얹은 층이다. 자원 닫기와 예외의 번역을 대신한다. [`cs/database/23`](../../../../cs/database/23-orm-and-n-plus-one/) · [`cs/database/25`](../../../../cs/database/25-data-source-patterns/).
- **분산 트랜잭션(`XADataSource`)** — 연결 여럿을 한 트랜잭션으로 묶는 길이다. 원리는 [`cs/distributed/14`](../../../../cs/distributed/14-two-phase-commit/).

## 실행 환경

**기준 소스** — [Java SE 21 API 문서](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/package-summary.html)의 [`DriverManager`](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/DriverManager.html) · [`Connection`](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/Connection.html) · [`Statement`](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/Statement.html) · [`PreparedStatement`](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/PreparedStatement.html) · [`ResultSet`](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/ResultSet.html) · [`SQLException`](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/SQLException.html)과 그 하위 클래스 · [`BatchUpdateException`](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/BatchUpdateException.html) · [`javax.sql.DataSource`](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/javax/sql/DataSource.html), [JDBC 4.3 명세](https://download.oracle.com/otn-pub/jcp/jdbc-4_3-mrel3-spec/jdbc4.3-fr-spec.pdf)(2017-07) 8.5절 · 9장 · 10장 · 13.1.4절 · 15.2.5절, [H2 의 Features](https://www.h2database.com/html/features.html)(메모리 DB · `DB_CLOSE_DELAY`)를 받아 읽었다. (8)과 (9)에서 다른 드라이버를 말한 두 문장은 [pgjdbc `REL42.7.15`](https://github.com/pgjdbc/pgjdbc/blob/REL42.7.15/pgjdbc/src/main/java/org/postgresql/util/PSQLException.java)와 [Connector/J `26.10.0`](https://github.com/mysql/mysql-connector-j/blob/26.10.0/src/main/user-impl/java/com/mysql/cj/jdbc/StatementImpl.java)의 소스를 읽은 것이다.
**실행 검증** — 이 글의 출력은 Temurin **JDK 21.0.5** · **H2 2.6.260**(Maven Central 의 `com.h2database:h2` jar 하나 · 메모리 DB) · 리눅스 x86-64 에서 `java -cp h2-2.6.260.jar 파일.java` 로 실제로 돌려 받은 것이다. 출력에서는 긴 메시지의 뒤쪽(`SQL statement:` 다음과 `[코드-260]`)과 (4)의 행마다 찍은 값 가운데 하나를 줄였고, (1) · (2) · (5) · (6) · (7) · (9)는 찍힌 줄과 열의 일부만 실었고, (4) · (5) · (6) · (9)는 여러 줄의 출력을 옆으로 나란히 놓거나 한 줄로 모았고, (8)의 표는 아홉 실행의 출력을 옮긴 것이다.
**버전** — 2026-12-31 에 Maven Central 의 `maven-metadata.xml` 로 확인한 H2 의 최신 버전이 2.6.260(2026-12-18)이다. 드라이버가 알린 JDBC 버전은 4.3 이다.
**경계** — 원자성과 격리 수준의 원리 · 연결 풀 · `@Transactional` · 인젝션의 방어 · 묶음의 성능은 위 「관련 자료」의 글들이 정본이다. 여기는 **`java.sql` 의 타입과 메서드가 무엇을 돌려주고 언제 던지는가**만 다룬다. 실험의 DB 가 H2 하나라서 PostgreSQL · MySQL 의 드라이버에서 달라지는 것은 「이 드라이버의 관찰」로 갈라 적었고 돌려 보지 않았다.
선행 — [26번](../26-try-with-resources/).
