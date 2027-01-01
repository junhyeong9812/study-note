# java/syntax/63 — JDBC 문장과 트랜잭션: 연결·`PreparedStatement`·`ResultSet`·자동 커밋과 `rollback` — 질문

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. ★ 같은 프로그램을 드라이버 jar 가 있는 클래스패스와 없는 클래스패스로 돌리면 각각 무엇이 찍히는가 (예측)

```java
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;

public class Main {
    public static void main(String[] args) {
        for (String url : new String[] { "jdbc:h2:mem:shop", "jdbc:acme://db.example/shop" }) {
            try (Connection con = DriverManager.getConnection(url)) {
                System.out.println(url + " -> 연결됨, autoCommit=" + con.getAutoCommit());
            } catch (SQLException e) {
                System.out.println(url + " -> " + e.getSQLState() + " " + e.getMessage());
            }
        }
    }
}
```

```text
(ㄱ) java -cp h2-2.6.260.jar Main.java
(ㄴ) java Main.java
```

조건 — `h2-2.6.260.jar` 는 H2 데이터베이스와 그 JDBC 드라이버가 든 jar 다. 이 jar 안에는 `META-INF/services/java.sql.Driver` 라는 파일이 있고 내용은 `org.h2.Driver` 한 줄이다. `jdbc:h2:mem:shop` 은 H2 가 받는 URL 이고, `jdbc:acme:` 로 시작하는 URL 을 받는 드라이버는 어느 쪽 클래스패스에도 없다.

- (ㄱ)에서 두 URL 은 각각 어떤 줄을 찍는가? `autoCommit=` 뒤에는 무엇이 오는가?
- 이 소스에는 `org.h2.Driver` 라는 이름도 `Class.forName` 도 없다. (ㄱ)에서 `DriverManager` 는 H2 의 드라이버를 어떻게 찾았는가?
- (ㄴ)에서 첫 URL 은 어떻게 끝나는가 — `ClassNotFoundException` 인가, 다른 예외인가? 그렇게 되는 까닭은 무엇인가?
- (ㄴ)의 두 줄을 견주면 「jar 를 빠뜨렸다」와 「URL 을 잘못 적었다」를 메시지로 가를 수 있는가?

2. 이 프로그램이 찍는 `a` ~ `g` 는 각각 무엇인가 (예측)

```java
import java.sql.*;

public class Main {
    public static void main(String[] args) throws SQLException {
        try (Connection con = DriverManager.getConnection("jdbc:h2:mem:shop");
             Statement st = con.createStatement()) {
            st.execute("CREATE TABLE item (id INT PRIMARY KEY, name VARCHAR(20), price INT)");

            int a = st.executeUpdate("INSERT INTO item VALUES (1, 'pen', 500), (2, 'ink', 3000), (3, 'cap', 800)");
            int b = st.executeUpdate("UPDATE item SET price = price + 100 WHERE price < 1000");
            int c = st.executeUpdate("UPDATE item SET price = 0 WHERE id = 99");
            boolean d = st.execute("SELECT name FROM item");
            boolean e = st.execute("DELETE FROM item WHERE id = 3");
            System.out.println("a=" + a + " b=" + b + " c=" + c + " d=" + d + " e=" + e);

            try {
                ResultSet rs = st.executeQuery("UPDATE item SET price = 1 WHERE id = 1");
                System.out.println("f: ResultSet 을 받았다");
            } catch (SQLException ex) {
                System.out.println("f: SQLException");
            }
            try (ResultSet rs = st.executeQuery("SELECT price FROM item WHERE id = 1")) {
                rs.next();
                System.out.println("g=" + rs.getInt(1));
            }
        }
    }
}
```

- `a` · `b` · `c` 는 각각 몇인가? `c` 를 만든 문장은 예외를 던지는가?
- `d` 와 `e` 는 각각 `true` 인가 `false` 인가? `e` 의 값은 「`DELETE` 가 실패했다」를 뜻하는가?
- `f` 줄에는 둘 가운데 어느 것이 찍히는가? 그 까닭을 `executeQuery` 가 돌려주기로 한 것으로 설명하라.
- 「id 가 99 인 상품의 값을 고쳤는데 그런 상품이 없었다」를 코드가 알아채려면 무엇을 봐야 하는가?

3. ★ 같은 입력 셋을 이어 붙인 문장과 자리표 문장에 넣으면 각각 몇 행이 나오는가 (예측)

```java
import java.sql.*;

public class Main {
    static int byConcat(Connection con, String name) throws SQLException {
        String sql = "SELECT id FROM member WHERE name = '" + name + "'";
        try (Statement st = con.createStatement(); ResultSet rs = st.executeQuery(sql)) {
            int n = 0;
            while (rs.next()) n++;
            return n;
        }
    }

    static int byPlaceholder(Connection con, String name) throws SQLException {
        try (PreparedStatement ps = con.prepareStatement("SELECT id FROM member WHERE name = ?")) {
            ps.setString(1, name);
            try (ResultSet rs = ps.executeQuery()) {
                int n = 0;
                while (rs.next()) n++;
                return n;
            }
        }
    }

    public static void main(String[] args) throws SQLException {
        try (Connection con = DriverManager.getConnection("jdbc:h2:mem:shop")) {
            try (Statement st = con.createStatement()) {
                st.execute("CREATE TABLE member (id INT PRIMARY KEY, name VARCHAR(30))");
                st.executeUpdate("INSERT INTO member VALUES (1, 'kim'), (2, 'lee'), (3, 'o''brien')");
            }
            for (String name : new String[] { "lee", "o'brien", "x' OR '1'='1" }) {
                String left, right;
                try { left = byConcat(con, name) + "행"; } catch (SQLException e) { left = "SQLException"; }
                try { right = byPlaceholder(con, name) + "행"; } catch (SQLException e) { right = "SQLException"; }
                System.out.println(name + " | 이어 붙임: " + left + " | 자리표: " + right);
            }
            try (PreparedStatement ps = con.prepareStatement("SELECT id FROM member WHERE id > ? AND name <> ?")) {
                ps.setInt(1, 1);
                try (ResultSet rs = ps.executeQuery()) {
                    System.out.println("(가) 실행됨");
                } catch (SQLException e) {
                    System.out.println("(가) SQLException");
                }
                ps.setString(2, "lee");
                try (ResultSet rs = ps.executeQuery()) {
                    int n = 0;
                    while (rs.next()) n++;
                    System.out.println("(나) " + n + "행");
                }
                ps.setInt(1, 0);
                try (ResultSet rs = ps.executeQuery()) {
                    int n = 0;
                    while (rs.next()) n++;
                    System.out.println("(다) " + n + "행");
                }
            }
        }
    }
}
```

- 입력 `lee` · `o'brien` · `x' OR '1'='1` 마다 「이어 붙임」과 「자리표」는 각각 무엇을 찍는가(몇 행 또는 `SQLException`)?
- 셋째 입력에서 두 쪽의 결과가 갈리는 까닭을, 이어 붙인 뒤의 SQL 문장을 직접 적어서 설명하라.
- (가) · (나) · (다)는 각각 무엇을 찍는가? (다)에서 둘째 자리에는 어떤 값이 쓰이는가?
- 조회할 테이블의 이름을 바깥에서 받아 `SELECT id FROM ? WHERE id = 1` 처럼 자리표로 넣으려 한다. 되는가? 안 된다면 무엇으로 막는가?

4. ★ 값이 `NULL` 인 행이 섞인 결과를 읽으면 (가) ~ (마)는 무엇을 찍는가 (예측)

```java
import java.sql.*;

public class Main {
    public static void main(String[] args) throws SQLException {
        try (Connection con = DriverManager.getConnection("jdbc:h2:mem:shop");
             Statement st = con.createStatement()) {
            st.execute("CREATE TABLE item (id INT PRIMARY KEY, name VARCHAR(20), price INT)");
            st.executeUpdate("INSERT INTO item VALUES (1, 'pen', 500), (2, 'ink', NULL), (3, 'cap', 0)");

            try (ResultSet rs = st.executeQuery("SELECT id, name, price FROM item ORDER BY id")) {
                int sum = 0, free = 0;
                while (rs.next()) {
                    int price = rs.getInt("price");
                    if (price == 0) free++;
                    sum += price;
                }
                System.out.println("(가) sum=" + sum + " free=" + free);
            }
            try (ResultSet rs = st.executeQuery("SELECT price FROM item WHERE id = 2")) {
                rs.next();
                Integer boxed = rs.getObject("price", Integer.class);
                int prim = rs.getInt("price");
                System.out.println("(나) boxed=" + boxed + " prim=" + prim + " wasNull=" + rs.wasNull());
            }
            try (ResultSet rs = st.executeQuery("SELECT price FROM item WHERE id = 1")) {
                System.out.println("(다) " + rs.getInt(1));
            } catch (SQLException e) {
                System.out.println("(다) SQLException");
            }
            try (ResultSet rs = st.executeQuery("SELECT price FROM item WHERE id = 99")) {
                System.out.println("(라) next=" + rs.next());
            }
            try (ResultSet rs = st.executeQuery("SELECT max(price) FROM item WHERE id = 99")) {
                boolean has = rs.next();
                System.out.println("(마) next=" + has + " max=" + rs.getInt(1));
            }
        }
    }
}
```

- (가)의 `sum` 과 `free` 는 각각 몇인가? 이 코드가 「무료 상품」으로 센 것 가운데 잘못 센 것은 어느 행인가?
- (나)의 `boxed` · `prim` · `wasNull` 은 각각 무엇인가?
- (다)는 값을 찍는가 `SQLException` 을 찍는가? 그 까닭은 무엇인가?
- (라)와 (마)는 둘 다 「id 가 99 인 행」을 찾는다. `next` 의 값이 서로 같은가? (마)의 `max` 에 찍힌 수를 그대로 믿어도 되는가?
- (가)를 `NULL` 인 값은 세지도 더하지도 않게 고치려면 반복문 안을 어떻게 바꾸는가?

5. 조회 결과를 메서드 밖으로 넘기는 코드와 문장 하나로 조회 둘을 겹친 코드는 각각 어떻게 끝나는가 (예측)

```java
import java.sql.*;

public class Main {
    static ResultSet findAll(Connection con) throws SQLException {
        try (Statement st = con.createStatement()) {
            return st.executeQuery("SELECT id, name FROM team ORDER BY id");
        }
    }

    public static void main(String[] args) throws SQLException {
        try (Connection con = DriverManager.getConnection("jdbc:h2:mem:club")) {
            try (Statement st = con.createStatement()) {
                st.execute("CREATE TABLE team (id INT PRIMARY KEY, name VARCHAR(10))");
                st.execute("CREATE TABLE player (id INT PRIMARY KEY, team_id INT, name VARCHAR(10))");
                st.executeUpdate("INSERT INTO team VALUES (1, 'red'), (2, 'blue')");
                st.executeUpdate("INSERT INTO player VALUES (1, 1, 'kim'), (2, 1, 'lee'), (3, 2, 'park')");
            }

            try {
                ResultSet rs = findAll(con);
                while (rs.next()) System.out.println("(가) " + rs.getString("name"));
            } catch (SQLException e) {
                System.out.println("(가) SQLException");
            }

            try (Statement st = con.createStatement()) {
                ResultSet teams = st.executeQuery("SELECT id, name FROM team ORDER BY id");
                while (teams.next()) {
                    System.out.println("(나) " + teams.getString("name"));
                    ResultSet players = st.executeQuery("SELECT name FROM player WHERE team_id = " + teams.getInt("id"));
                    while (players.next()) System.out.println("(나)   " + players.getString(1));
                }
            } catch (SQLException e) {
                System.out.println("(나) SQLException");
            }
        }
    }
}
```

- (가)는 팀 이름을 찍는가 `SQLException` 을 찍는가? `findAll` 이 반환하는 순간 `ResultSet` 은 어떤 상태인가?
- (나)는 어디까지 찍고 어떻게 끝나는가? `red` 팀의 선수는 모두 찍히는가, `blue` 는 찍히는가?
- (나)가 그렇게 끝나는 까닭을 `Statement` 하나가 가질 수 있는 열린 결과의 수로 설명하라.
- (가)와 (나)를 각각 어떻게 고치는가?

6. ★ 둘째 문장이 실패하는 이체를 자동 커밋을 켠 채와 끈 채로 돌리면 다른 연결은 무엇을 보는가 (예측)

```java
import java.sql.*;

public class Main {
    static final String URL = "jdbc:h2:mem:bank;DB_CLOSE_DELAY=-1";

    static String read(Connection c) throws SQLException {
        try (Statement st = c.createStatement();
             ResultSet rs = st.executeQuery("SELECT id, balance FROM account ORDER BY id")) {
            StringBuilder sb = new StringBuilder();
            while (rs.next()) sb.append(rs.getString(1)).append('=').append(rs.getInt(2)).append(' ');
            return sb.toString().trim();
        }
    }

    static void transfer(Connection a, Connection b, String tag) {
        try (Statement st = a.createStatement()) {
            st.executeUpdate("UPDATE account SET balance = balance - 300 WHERE id = 'A'");
            System.out.println(tag + " ① b 가 본 값: " + read(b));
            st.executeUpdate("UPDATE account SET balance = balance + 300 WHERE idd = 'B'");
            a.commit();
        } catch (SQLException e) {
            System.out.println(tag + " ② SQLException");
            try { a.rollback(); } catch (SQLException e2) { System.out.println(tag + " rollback 실패"); }
        }
        try { System.out.println(tag + " ③ b 가 본 값: " + read(b)); } catch (SQLException e) { throw new IllegalStateException(e); }
    }

    public static void main(String[] args) throws SQLException {
        try (Connection a = DriverManager.getConnection(URL); Connection b = DriverManager.getConnection(URL)) {
            try (Statement st = a.createStatement()) {
                st.execute("CREATE TABLE account (id VARCHAR(1) PRIMARY KEY, balance INT)");
                st.executeUpdate("INSERT INTO account VALUES ('A', 1000), ('B', 1000)");
            }
            transfer(a, b, "(가)");

            try (Statement st = a.createStatement()) { st.executeUpdate("UPDATE account SET balance = 1000"); }
            a.setAutoCommit(false);
            transfer(a, b, "(나)");
        }
    }
}
```

조건 — 둘째 `UPDATE` 는 열 이름을 `idd` 로 잘못 적어 언제나 `SQLException` 을 던진다. `a` 와 `b` 는 같은 메모리 DB 에 붙은 서로 다른 연결이고 `b` 는 조회만 한다. 이 DB 에서 한 연결이 커밋하지 않은 변경은 다른 연결에 보이지 않는다.

- (가)의 ① · ③ 은 각각 어떤 값을 찍는가? `catch` 안의 `a.rollback()` 은 A 의 잔액을 되돌리는가?
- (나)의 ① · ③ 은 각각 어떤 값을 찍는가?
- (가)와 (나)의 차이를 만든 줄은 어느 것인가? 그 줄이 없을 때 첫 `UPDATE` 는 언제 커밋됐는가?
- (가)에서 `rollback()` 이 예외 없이 끝났다고 하자. 그것으로 「되돌렸다」고 말할 수 있는가?

7. ★ 다섯 가지로 쓴 이체 가운데 컴파일되지 않는 것은 무엇이고, 나머지는 실패한 이체 뒤에 잔액을 어떻게 남기는가 (예측)

```java
import java.sql.*;

public class Main {
    static final String URL = "jdbc:h2:mem:bank;DB_CLOSE_DELAY=-1";

    // (가)
    static void transferA(int amount) throws SQLException {
        try (Connection con = DriverManager.getConnection(URL); Statement st = con.createStatement()) {
            con.setAutoCommit(false);
            st.executeUpdate("UPDATE account SET balance = balance + " + amount + " WHERE id = 'B'");
            st.executeUpdate("UPDATE account SET balance = balance - " + amount + " WHERE id = 'A'");
            con.commit();
        } catch (SQLException e) {
            con.rollback();
            throw e;
        }
    }

    // (나)
    static void transferB(int amount) throws SQLException {
        try (Connection con = DriverManager.getConnection(URL); Statement st = con.createStatement()) {
            con.setAutoCommit(false);
            st.executeUpdate("UPDATE account SET balance = balance + " + amount + " WHERE id = 'B'");
            st.executeUpdate("UPDATE account SET balance = balance - " + amount + " WHERE id = 'A'");
            con.commit();
        }
    }

    // (다)
    static void transferC(int amount) throws SQLException {
        try (Connection con = DriverManager.getConnection(URL); Statement st = con.createStatement()) {
            con.setAutoCommit(false);
            try {
                st.executeUpdate("UPDATE account SET balance = balance + " + amount + " WHERE id = 'B'");
                st.executeUpdate("UPDATE account SET balance = balance - " + amount + " WHERE id = 'A'");
            } catch (SQLException e) {
                System.out.println("  이체 실패: " + e.getSQLState());
            }
            con.commit();
        }
    }

    // (라)
    static void transferD(int amount) throws SQLException {
        try (Connection con = DriverManager.getConnection(URL); Statement st = con.createStatement()) {
            con.setAutoCommit(false);
            try {
                st.executeUpdate("UPDATE account SET balance = balance + " + amount + " WHERE id = 'B'");
                st.executeUpdate("UPDATE account SET balance = balance - " + amount + " WHERE id = 'A'");
                con.commit();
            } catch (SQLException e) {
                con.rollback();
                throw e;
            }
        }
    }

    // (마)
    static void transferE(int amount) throws SQLException {
        try (Connection con = DriverManager.getConnection(URL); Statement st = con.createStatement()) {
            con.setAutoCommit(false);
            try {
                st.executeUpdate("UPDATE account SET balance = balance + 10 WHERE id = 'B'");
                Savepoint sp = con.setSavepoint();
                try {
                    st.executeUpdate("UPDATE account SET balance = balance + " + amount + " WHERE id = 'B'");
                    st.executeUpdate("UPDATE account SET balance = balance - " + amount + " WHERE id = 'A'");
                } catch (SQLException e) {
                    con.rollback(sp);
                }
                con.commit();
            } catch (SQLException e) {
                con.rollback();
                throw e;
            }
        }
    }
}
```

조건 — `account` 에는 `balance >= 0` 이라는 `CHECK` 제약이 있고 A 와 B 는 1000 에서 시작한다. 메서드마다 잔액을 1000 으로 되돌린 뒤 `amount` 에 5000 을 넣어 한 번씩 부른다. 그래서 B 에 더하는 첫 `UPDATE` 는 성공하고 A 에서 빼는 둘째 `UPDATE` 가 제약 위반으로 `SQLException` 을 던진다. 이 DB 는 문장 하나가 실패해도 트랜잭션을 열어 둔 채 다음 문장을 받는다. 호출이 끝난 뒤 새 연결로 잔액을 읽는다.

- 다섯 메서드 가운데 컴파일되지 않는 것은 어느 것이고, 컴파일러는 어느 줄의 무엇을 찾지 못하는가?
- (다) · (라) · (마)는 각각 예외를 던지며 끝나는가 정상으로 반환하는가? 호출 뒤 A 와 B 의 잔액은 각각 얼마인가?
- (나)에는 `rollback()` 이 없다. 예외가 `try` 를 빠져나가며 연결이 닫힐 때 B 에 더한 5000 이 어떻게 되는지를 JDBC 의 문서는 정해 두었는가?
- (다)에서 돈이 생겨난 까닭은 무엇인가? 이 DB 가 아니라 「문장이 실패하면 그 트랜잭션의 뒤 문장을 모두 거부하는」 DB 였다면 결과가 달랐겠는가?
- (마)에서 `con.rollback(sp)` 가 되돌린 것과 되돌리지 않은 것은 각각 무엇인가?

8. 다섯 문장은 각각 어느 `catch` 로 들어가고 `SQLState` 의 앞 두 글자는 무엇인가 (예측)

```java
import java.sql.*;

public class Main {
    static String run(Statement st, String sql) {
        try {
            st.executeUpdate(sql);
            return "성공";
        } catch (SQLIntegrityConstraintViolationException e) {
            return "X " + e.getSQLState();
        } catch (SQLSyntaxErrorException e) {
            return "Y " + e.getSQLState();
        } catch (SQLTransientException e) {
            return "Z " + e.getSQLState();
        } catch (SQLException e) {
            return "W " + e.getSQLState();
        }
    }

    public static void main(String[] args) throws SQLException {
        try (Connection con = DriverManager.getConnection("jdbc:h2:mem:shop");
             Statement st = con.createStatement()) {
            st.execute("CREATE TABLE member (id INT PRIMARY KEY, email VARCHAR(20) NOT NULL UNIQUE)");
            st.executeUpdate("INSERT INTO member VALUES (1, 'a@example.com')");

            System.out.println("(1) " + run(st, "INSERT INTO member VALUES (2, 'a@example.com')"));
            System.out.println("(2) " + run(st, "INSERT INTO member VALUES (3, NULL)"));
            System.out.println("(3) " + run(st, "INSERT INTO membr VALUES (4, 'd@example.com')"));
            System.out.println("(4) " + run(st, "INSERT INTO member VALUES (5, 'a-very-long-address@example.com')"));
            System.out.println("(5) " + run(st, "UPDATE member SET email = 'z@example.com' WHERE id = 99"));
        }
    }
}
```

조건 — `email` 은 `VARCHAR(20)` 이고 (4)의 값은 31글자다. (3)은 테이블 이름을 `membr` 로 잘못 적었다.

- (1) ~ (5)는 각각 `X` · `Y` · `Z` · `W` · `성공` 가운데 무엇을 찍는가? 예외인 것은 `SQLState` 의 앞 두 글자도 적어라.
- (1)과 (2)는 어긴 제약이 다르다. 같은 `catch` 로 들어가는가? 둘을 코드에서 가르려면 무엇을 보는가, 그것은 드라이버를 바꿔도 그대로인가?
- 실패하면 같은 문장을 세 번까지 다시 보내는 재시도를 이 `run` 에 두려 한다. (1) ~ (4) 가운데 다시 보내서 성공할 수 있는 것이 있는가? `Z` 의 `catch` 는 어떤 오류를 위한 자리인가?
- `catch (SQLException e)` 를 맨 위로 옮기면 어떻게 되는가?

9. 생성된 키를 받는 두 가지와 가운데가 실패하는 묶음 둘은 각각 무엇을 찍는가 (예측)

```java
import java.sql.*;
import java.util.Arrays;

public class Main {
    static String items(Connection con) throws SQLException {
        try (Statement st = con.createStatement(); ResultSet rs = st.executeQuery("SELECT item FROM orders ORDER BY id")) {
            StringBuilder sb = new StringBuilder();
            while (rs.next()) sb.append(rs.getString(1)).append(' ');
            return sb.toString().trim();
        }
    }

    static void batch(Connection con, String tag, String... names) throws SQLException {
        try (PreparedStatement ps = con.prepareStatement("INSERT INTO orders (item) VALUES (?)")) {
            for (String name : names) {
                ps.setString(1, name);
                ps.addBatch();
            }
            System.out.println(tag + " addBatch 뒤: " + items(con));
            int[] counts = ps.executeBatch();
            System.out.println(tag + " 성공 " + Arrays.toString(counts));
        } catch (BatchUpdateException e) {
            System.out.println(tag + " 실패 " + Arrays.toString(e.getUpdateCounts()));
        }
    }

    public static void main(String[] args) throws SQLException {
        try (Connection con = DriverManager.getConnection("jdbc:h2:mem:shop")) {
            try (Statement st = con.createStatement()) {
                st.execute("CREATE TABLE orders (id BIGINT AUTO_INCREMENT PRIMARY KEY, item VARCHAR(10) NOT NULL UNIQUE)");
            }
            try (PreparedStatement ps = con.prepareStatement("INSERT INTO orders (item) VALUES (?)", Statement.RETURN_GENERATED_KEYS)) {
                ps.setString(1, "pen");
                ps.executeUpdate();
                try (ResultSet keys = ps.getGeneratedKeys()) {
                    System.out.println("(가) " + (keys.next() ? "id=" + keys.getLong(1) : "키 없음"));
                }
            }
            try (PreparedStatement ps = con.prepareStatement("INSERT INTO orders (item) VALUES (?)")) {
                ps.setString(1, "ink");
                ps.executeUpdate();
                try (ResultSet keys = ps.getGeneratedKeys()) {
                    System.out.println("(나) " + (keys.next() ? "id=" + keys.getLong(1) : "키 없음"));
                }
            }

            batch(con, "(다)", "cap", "pen", "nib");
            System.out.println("(다) 끝: " + items(con));

            con.setAutoCommit(false);
            batch(con, "(라)", "box", "ink", "bag");
            con.rollback();
            System.out.println("(라) 끝: " + items(con));
        }
    }
}
```

조건 — `item` 에는 `UNIQUE` 제약이 있다. (다)의 `pen` 과 (라)의 `ink` 는 이미 있는 값이라 그 삽입은 실패한다. 이 드라이버는 묶음 가운데 하나가 실패해도 나머지 명령을 계속 실행한다. `Statement.EXECUTE_FAILED` 의 값은 -3 이다.

- (가)와 (나)는 각각 무엇을 찍는가? 둘의 차이를 만든 것은 무엇인가?
- (다)의 「addBatch 뒤」 줄에는 `cap` 이 보이는가? 그 까닭은 무엇인가?
- (다)는 「성공」 줄을 찍는가 「실패」 줄을 찍는가? 대괄호 안의 수 셋은 무엇인가? (다)가 끝난 뒤 테이블에 있는 `item` 을 차례로 적어라.
- (라)가 끝난 뒤 테이블에 있는 `item` 은 무엇인가? (다)와 갈린 까닭은 무엇인가?
- 「묶어 보내면 전부 들어가거나 하나도 안 들어간다」는 말은 맞는가?

10. ★ 주문을 넣는 이 메서드는 다섯 호출에서 각각 무엇을 남기는가 — 고칠 곳을 모두 찾아라 (연결)

```java
import java.sql.*;

public class Main {
    static final String URL = "jdbc:h2:mem:shop;DB_CLOSE_DELAY=-1";

    static void placeOrder(Connection con, String item, int qty) {
        try {
            Statement st = con.createStatement();
            ResultSet rs = st.executeQuery("SELECT stock FROM item WHERE name = '" + item + "'");
            rs.next();
            int stock = rs.getInt(1);
            if (stock < qty) {
                System.out.println("  재고 부족: " + stock);
                return;
            }
            st.executeUpdate("UPDATE item SET stock = stock - " + qty + " WHERE name = '" + item + "'");
            st.executeUpdate("INSERT INTO orders (item, qty) VALUES ('" + item + "', " + qty + ")");
            System.out.println("  주문 완료");
        } catch (SQLException e) {
            System.out.println("  주문 실패: " + e.getSQLState());
        }
    }

    static String state(Connection con) throws SQLException {
        StringBuilder sb = new StringBuilder("item:");
        try (Statement st = con.createStatement()) {
            try (ResultSet rs = st.executeQuery("SELECT name, stock FROM item ORDER BY id")) {
                while (rs.next()) sb.append(' ').append(rs.getString(1)).append('=').append(rs.getObject(2));
            }
            sb.append(" | orders:");
            try (ResultSet rs = st.executeQuery("SELECT item, qty FROM orders ORDER BY id")) {
                while (rs.next()) sb.append(' ').append(rs.getString(1)).append('x').append(rs.getInt(2));
            }
        }
        return sb.toString();
    }

    public static void main(String[] args) throws SQLException {
        try (Connection con = DriverManager.getConnection(URL); Connection other = DriverManager.getConnection(URL)) {
            try (Statement st = con.createStatement()) {
                st.execute("CREATE TABLE item (id INT PRIMARY KEY, name VARCHAR(20) UNIQUE, stock INT)");
                st.execute("CREATE TABLE orders (id BIGINT AUTO_INCREMENT PRIMARY KEY, item VARCHAR(20), qty INT CHECK (qty <= 10))");
                st.executeUpdate("INSERT INTO item VALUES (1, 'pen', 50), (2, 'ink', NULL), (3, 'kid''s cap', 5)");
            }
            Object[][] calls = { {"pen", 3}, {"pen", 20}, {"ink", 1}, {"kid's cap", 1}, {"nib", 1} };
            for (Object[] c : calls) {
                System.out.println("placeOrder(" + c[0] + ", " + c[1] + ")");
                placeOrder(con, (String) c[0], (Integer) c[1]);
                System.out.println("  " + state(other));
            }
        }
    }
}
```

조건 — `main` 은 `placeOrder` 를 (`pen`, 3) · (`pen`, 20) · (`ink`, 1) · (`kid's cap`, 1) · (`nib`, 1) 의 차례로 부르고, 호출마다 다른 연결 `other` 로 두 테이블을 읽어 찍는다. `ink` 의 `stock` 은 `NULL` 이다(아직 재고를 세지 않았다). `orders.qty` 에는 10 이하라는 `CHECK` 제약이 있다. `nib` 이라는 상품은 없다.

- 다섯 호출은 각각 「주문 완료」 · 「재고 부족」 · 「주문 실패」 가운데 무엇을 찍는가?
- 둘째 호출 뒤 `pen` 의 재고는 몇이고 `orders` 에는 무엇이 있는가? 재고와 주문이 어긋난 까닭은 무엇인가? `catch` 에 `con.rollback()` 한 줄을 더하면 고쳐지는가?
- 셋째 호출이 찍은 줄은 사실과 맞는가? 어느 메서드의 어떤 규칙 때문인가?
- 넷째 호출이 실패한 까닭은 상품이 없어서인가? 다섯째 호출은 「없는 상품」을 어디에서, 어떤 꼴로 알아채는가?
- 이 메서드가 호출마다 닫지 않고 남기는 것은 무엇인가?
- 고칠 곳을 넷 이상 찾아 각각 무엇으로 바꾸는지 적어라.

## 실행 환경

**환경** — Temurin JDK 21.0.5 · H2 2.6.260(메모리 DB · `com.h2database:h2` jar 하나) · `java -cp h2-2.6.260.jar Main.java`.

질문의 소스는 모두 그대로 돌린 것이다. 7번의 소스는 메서드만 실었다 — (가)는 따로 컴파일했고, (나) ~ (마)는 조건에 적은 차례로 불러 돌렸다.
예측 문항은 **소스만 보고 찍힐 값과 남을 행을 적은 뒤** 답을 연다. 「무엇이 찍히나」보다 **「예외가 나지 않았다는 것이 무엇까지 말해 주나」** 를 먼저 적는다.
`SQLState` 의 다섯 글자나 메시지의 글자를 외우는 것은 묻지 않는다 — 어느 줄에서, 어떤 종류의 실패가 나는지를 묻는다.
선행 — [26번](../26-try-with-resources/).

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
