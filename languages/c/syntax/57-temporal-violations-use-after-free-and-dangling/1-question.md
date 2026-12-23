# c/syntax/57 — 시간 위반 — 해제 후 사용과 매달린 포인터: 「**해제는 포인터를 바꾸지 않는다 — 남은 포인터가 가리키는 것은 할당기의 것이거나 다음 주인의 것이다**」 — 질문

## 이 파일을 푸는 법

- **예측 문항은 소스만 보고 적어 본 뒤** 답을 연다. 「무엇이 찍히나」보다 **「이 포인터가 가리키던 객체는 지금 살아 있나, 죽었다면 그 자리에 지금 무엇이 있나」** 를 먼저 적는다.
- **「표준이 정한 것」 · 「라이브러리(glibc)가 한 것」 · 「이 판의 컴파일러나 도구가 한 것」을 갈라** 적어라. 수명이 끝난 뒤에 나온 값과 종료 코드는 전부 뒤의 둘이다.
- 문항 끝마다 스스로 물어라 — 「**죽지 않았다면 누구의 값을 읽었고 누구의 값을 바꿨나**」.
- `struct session` 은 20바이트, 포인터는 8바이트다. 종료 코드 139 는 `SIGSEGV`, 134 는 `SIGABRT` 로 끝난 것이다.

## 질문

<!-- 질문 하나 = 번호 하나. 그 질문이 쓰는 소스는 번호 줄 아래에 둔다. 유형: (왜) / (예측) / (경계) / (연결) -->

1. (예측) ★ `s57a.c` 를 `./x f` · `./x r` · `./x b` 로 세 번 돌린다. 세 실행 각각에서 `stale` 로 읽은 `is_admin` 은 몇이고, `user` 자리에는 `"alice"` 가 남아 있나? 죽는 실행이 있나? `user` 가 바뀌었다면 그 값을 적은 것은 누구인가?

```c
/* s57a.c */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct session { char user[16]; int is_admin; };

static void show(const char *label, const struct session *view) {
    uint64_t low, high;
    memcpy(&low, view->user, 8);
    memcpy(&high, view->user + 8, 8);
    printf("%s : user[0..7] = %#llx · user[8..15] = %#llx · is_admin = %d\n",
           label, (unsigned long long)low, (unsigned long long)high, view->is_admin);
}

int main(int argc, char **argv) {
    if (argc < 2) return 2;
    struct session *old = malloc(sizeof *old);
    if (!old) return 2;
    memset(old, 0, sizeof *old);
    strcpy(old->user, "alice");
    old->is_admin = 7;
    struct session *stale = old;
    uintptr_t old_address = (uintptr_t)old;
    show("before free", stale);
    free(old);
    switch (argv[1][0]) {
    case 'f':
        show("right after", stale);
        break;
    case 'r': {
        struct session *fresh = malloc(sizeof *fresh);
        if (!fresh) return 2;
        memset(fresh, 0, sizeof *fresh);
        strcpy(fresh->user, "mallory");
        fresh->is_admin = 1;
        printf("same address : %s\n", (uintptr_t)fresh == old_address ? "yes" : "no");
        show("after reuse", stale);
        free(fresh);
        break;
    }
    case 'b': {
        char *other = malloc(200);
        if (!other) return 2;
        memset(other, 'B', 200);
        printf("same address : %s\n", (uintptr_t)other == old_address ? "yes" : "no");
        show("after other", stale);
        free(other);
        break;
    }
    }
    return 0;
}
```

조건 — gcc 13.3.0 · glibc 2.39 · x86-64 Linux · `-std=c17 -O0`. 돌린 파일의 `f` 에는 견주는 줄이 하나 더 있는데 여기서는 뺐다.

2. (왜) 「해제한 메모리를 읽으면 Segmentation fault 가 나거나 쓰레기 값이 나온다 — 그러니 값이 멀쩡하게 나오면 해제 후 사용은 아니다」라는 말이 틀린 까닭을 둘로 나눠 설명하라 — (가) 표준은 해제된 객체와 그 객체를 가리키던 포인터에 대해 무엇을 말하나 (나) 실제로 그 자리에서 읽힐 수 있는 것은 어떤 것들인가. 그리고 아래 실험이 주소를 `free` 앞에서 정수로 옮겨 둔 까닭은 무엇인가?

```c
    struct session *old = malloc(sizeof *old);
    uintptr_t old_address = (uintptr_t)old;
    free(old);
    struct session *fresh = malloc(sizeof *fresh);
    printf("same address : %s\n", (uintptr_t)fresh == old_address ? "yes" : "no");
```

조건 — gcc 13.3.0 · glibc 2.39 · x86-64 Linux.

3. (예측) `s57b.c` 를 `./x o` 와 `./x l` 로 돌린다. `o` 에서 `guest` 의 `is_admin` 은 몇으로 찍히나 — `guest` 에게 권한을 주는 줄이 소스에 있나? `l` 은 어디까지 찍고 어느 줄에서 멈추겠는가? 멈추는 줄은 낡은 포인터로 쓴 줄인가?

```c
/* s57b.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct session { char user[16]; int is_admin; };

static struct session *cached;

__attribute__((noinline)) static void promote_cached(void) { cached->is_admin = 1; }
__attribute__((noinline)) static void rename_cached(const char *name) { strcpy(cached->user, name); }

static struct session *open_session(const char *user) {
    struct session *created = malloc(sizeof *created);
    if (!created) exit(2);
    strcpy(created->user, user);
    created->is_admin = 0;
    return created;
}

int main(int argc, char **argv) {
    if (argc < 2) return 2;
    setvbuf(stdout, NULL, _IONBF, 0);
    struct session *first = open_session("alice");
    struct session *second = open_session("bob");
    cached = first;
    switch (argv[1][0]) {
    case 'o': {
        free(first);
        struct session *guest = open_session("guest");
        promote_cached();
        printf("guest : user = \"%s\" · is_admin = %d\n", guest->user, guest->is_admin);
        free(guest);
        free(second);
        break;
    }
    case 'l': {
        free(second);
        free(first);
        rename_cached("alice-renamed");
        puts("after stale write");
        struct session *third = open_session("carol");
        puts("after first malloc");
        struct session *fourth = open_session("dave");
        puts("after second malloc");
        printf("third = \"%s\" · fourth = \"%s\"\n", third->user, fourth->user);
        break;
    }
    }
    return 0;
}
```

조건 — gcc 13.3.0 · glibc 2.39 · x86-64 Linux · `-std=c17 -Wall -Wextra -O0`(경고 0). 이 판의 glibc 는 해제된 작은 블록을 크기별 목록에 넣고, 목록의 다음 블록을 가리키는 값을 **해제된 블록의 데이터 자리 맨 앞**에 적어 둔다.

4. (예측) `s57c.c` 를 `d` · `a` · `n` · `F` · `A` 로 다섯 번 돌린다. 다섯 가운데 glibc 가 메시지를 찍고 134 로 끝내는 것은 어느 것이고 끝까지 가는 것은 어느 것인가? 끝까지 가는 실행이 있다면 마지막 `printf` 들은 무엇을 찍겠는가 — 그때 그 블록의 주인은 몇인가?

```c
/* s57c.c */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BLOCK 24

__attribute__((noinline)) static void release(void *block) { free(block); }

int main(int argc, char **argv) {
    if (argc < 2) return 2;
    setvbuf(stdout, NULL, _IONBF, 0);
    char *first = malloc(BLOCK);
    char *second = malloc(BLOCK);
    if (!first || !second) return 2;
    uintptr_t first_address = (uintptr_t)first;
    switch (argv[1][0]) {
    case 'd':
        release(first);
        release(first);
        puts("d : second free returned");
        break;
    case 'a':
        release(first);
        release(second);
        release(first);
        puts("a : third free returned");
        break;
    case 'n': {
        release(first);
        char *owner = malloc(BLOCK);
        if (!owner) return 2;
        strcpy(owner, "owner data");
        printf("n : owner has the old address : %s\n", (uintptr_t)owner == first_address ? "yes" : "no");
        release(first);
        puts("n : second free returned");
        char *intruder = malloc(BLOCK);
        if (!intruder) return 2;
        printf("n : intruder has the same address : %s\n", (uintptr_t)intruder == (uintptr_t)owner ? "yes" : "no");
        strcpy(intruder, "intruder data");
        printf("n : owner reads \"%s\"\n", owner);
        break;
    }
    case 'F':
    case 'A': {
        void *filler[7];
        for (int i = 0; i < 7; i++) filler[i] = malloc(BLOCK);
        for (int i = 0; i < 7; i++) release(filler[i]);
        release(first);
        if (argv[1][0] == 'A') release(second);
        release(first);
        puts("second free of first returned");
        for (int i = 0; i < 7; i++) filler[i] = malloc(BLOCK);
        char *one = malloc(BLOCK);
        char *two = malloc(BLOCK);
        char *three = malloc(BLOCK);
        printf("one == first : %s · three == one : %s\n",
               (uintptr_t)one == first_address ? "yes" : "no",
               (uintptr_t)three == (uintptr_t)one ? "yes" : "no");
        (void)two;
        break;
    }
    }
    return 0;
}
```

조건 — gcc 13.3.0 · glibc 2.39 · x86-64 Linux · `-std=c17 -Wall -Wextra -O0`(경고 0). 이 판의 glibc 는 해제된 작은 블록을 크기마다 **일곱**까지 스레드별 캐시에 넣고, 캐시가 찬 뒤의 것은 다른 목록(fastbin)에 넣는다. 두 목록 모두 나중에 넣은 것을 먼저 내준다.

5. (경계) 아래 네 조각은 각각 수명이 끝난 객체를 읽는다. 조각마다 **어느 읽기가 수명 밖인지**를 짚고 고친 꼴을 써라. 이 판에서 `a` 와 `b` 가운데 하나는 첫 해제 뒤에 죽고 하나는 끝까지 돈다 — 어느 쪽이 도는가, 무엇이 둘을 가르나? `g` 에서 `*third` 는 999 를 찍겠는가? `l` 의 `*best` 는 호출 직후에 무엇을 찍고, 다른 함수를 한 번 부른 뒤에는 어떻게 되겠는가?

```c
struct link_first { struct link_first *next; long value; long extra; };
struct link_last  { long value; long extra; struct link_last *next; };

/* a */ for (struct link_first *node = head; node != NULL; node = node->next)
            free(node);

/* b */ for (struct link_last *node = head; node != NULL; node = node->next)
            free(node);

/* g */ long *items = malloc(4 * sizeof *items);      /* items[i] = 100 + i */
        long *third = &items[2];
        long *grown = realloc(items, 64 * sizeof *items);
        grown[2] = 999;
        printf("%ld\n", *third);

/* l */ static int *smallest(void) {
            int numbers[4] = {40, 10, 30, 20};
            int *best = &numbers[0];
            for (int i = 1; i < 4; i++) if (numbers[i] < *best) best = &numbers[i];
            return best;
        }
```

조건 — gcc 13.3.0 · glibc 2.39 · x86-64 Linux · `-O0`. `g` 의 `realloc` 은 블록을 다른 자리로 옮겼다고 하자. 이 판의 glibc 는 해제된 작은 블록의 데이터 자리 가운데 **앞 16바이트**만 고쳐 쓴다.

6. (예측) 아래 `r` 조각을 gcc `-O0` · gcc `-O2` · clang `-O2` 로 빌드해 돌린다. 세 빌드에서 `stale->is_admin` 으로 찍히는 값이 모두 같겠는가? `-O2` 빌드가 찍는 값은 「옛 값 7」 아니면 「새 값 1」 가운데 하나라고 장담할 수 있나? 그럴 수 없다면 컴파일러는 어떤 전제에서 그렇게 해도 되는가? 그리고 `v` 조각은 gcc `-O0` 에서 glibc 의 메시지와 함께 134 로 끝난다 — clang `-O2` 에서도 그렇다고 장담할 수 있나?

```c
struct session { char user[16]; int is_admin; };

/* r */ struct session *old = malloc(sizeof *old);
        old->is_admin = 7;
        struct session *stale = old;
        uintptr_t old_address = (uintptr_t)old;
        free(old);
        struct session *fresh = malloc(sizeof *fresh);
        strcpy(fresh->user, "mallory");
        fresh->is_admin = 1;
        printf("same address : %s\n", (uintptr_t)fresh == old_address ? "yes" : "no");
        printf("is_admin = %d\n", stale->is_admin);
        free(fresh);

/* v */ static void close_by_value(struct session *target) { free(target); target = NULL; }
        /* main 안 */
        struct session *current = malloc(sizeof *current);
        close_by_value(current);
        close_by_value(current);
        puts("second close returned");
```

조건 — gcc 13.3.0 · clang 18.1.3 · glibc 2.39 · x86-64 Linux · `-std=c17`. `fresh` 의 내용은 `stale` 을 거치는 줄 말고는 어디서도 읽히지 않는다.

7. (경계) `s57e.c` 의 네 경우를 gcc `-O0` 으로 돌린다. 경우마다 **첫 닫기 뒤에 `current` 와 `alias` 가 각각 널인지**를 적고, 그 다음 줄에서 무슨 일이 일어나는지를 적어라. 해제 뒤에 널을 넣는 관례가 막아 준 것은 넷 가운데 어느 것이고, 막지 못한 것은 어느 것인가 — 막지 못한 까닭은 경우마다 같은가?

```c
struct session { char user[16]; int is_admin; };

static void close_by_value(struct session *target) {
    free(target);
    target = NULL;
}

static void close_by_address(struct session **target) {
    free(*target);
    *target = NULL;
}

    /* main 안 */
    struct session *current = open_session();
    struct session *alias = current;

/* v */ close_by_value(current);
        close_by_value(current);

/* p */ close_by_address(&current);
        close_by_address(&current);

/* u */ close_by_address(&current);
        printf("%d\n", current->is_admin);

/* x */ close_by_address(&current);
        close_by_address(&alias);
```

조건 — gcc 13.3.0 · glibc 2.39 · x86-64 Linux · `-std=c17 -Wall -Wextra -pedantic -O0`(경고 0). `open_session` 은 `malloc` 으로 받은 세션의 포인터를 돌려준다.

8. (경계) `s57f.c` 를 ASan 빌드(`-fsanitize=address`)로 만들어 인자 `1` · `1000000` · `20000000` 으로 돌린다. 세 실행 모두 `cached_is_admin()` 은 해제된 세션을 읽는다. ASan 이 셋을 모두 보고하겠는가? 보고하지 않는 실행이 있다면 그때 찍히는 `is_admin` 은 몇이겠는가? ASan 이 해제 후 사용을 알아보는 방식에서 그 까닭을 설명하라. 그리고 같은 소스를 `gcc -Wall -Wextra` 로 컴파일하면 경고가 나겠는가?

```c
/* s57f.c */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct session { char user[16]; int is_admin; };

static struct session *cached;

__attribute__((noinline)) static int cached_is_admin(void) { return cached->is_admin; }

int main(int argc, char **argv) {
    if (argc < 2) return 2;
    long churn = strtol(argv[1], NULL, 10);
    struct session *old = malloc(sizeof *old);
    if (!old) return 2;
    strcpy(old->user, "alice");
    old->is_admin = 0;
    cached = old;
    uintptr_t old_address = (uintptr_t)old;
    free(old);
    long reused_at = -1;
    struct session *owner = NULL;
    for (long i = 0; i < churn; i++) {
        struct session *next = malloc(sizeof *next);
        if (!next) return 2;
        strcpy(next->user, "mallory");
        next->is_admin = 1;
        if ((uintptr_t)next == old_address) { reused_at = i; owner = next; break; }
        free(next);
    }
    printf("churn %ld : old address reused at %ld\n", churn, reused_at);
    printf("cached->is_admin = %d\n", cached_is_admin());
    free(owner);
    return 0;
}
```

조건 — gcc 13.3.0 · x86-64 Linux · `-std=c17 -O0 -g -fsanitize=address` · `ASAN_OPTIONS` 는 주지 않는다.

9. (경계) 다음 여덟을 「표준이 정한 것」 / 「라이브러리(glibc)가 한 것」 / 「컴파일러나 도구가 한 것」으로 나눠라. 그 가운데 프로그램이 이미 UB 를 일으킨 뒤라 그렇게 보였을 뿐인 것에는 따로 표시하라 — ① `free(NULL)` 은 아무 일도 하지 않는다 ② 같은 포인터를 곧바로 두 번 `free` 했더니 「double free detected in tcache 2」와 함께 134 로 끝났다 ③ 해제된 블록의 앞 16바이트에 프로그램이 넣지 않은 값이 들어 있다 ④ 해제한 바로 뒤에 같은 크기를 청하니 방금 해제한 주소가 돌아왔다 ⑤ 해제된 포인터는 역참조하지 않고 값을 견주기만 해도 동작이 정의되지 않는다 ⑥ 낡은 포인터로 읽은 값이 최적화 수준을 올리자 「다음 주인의 값」에서 「옛 값」으로 바뀌었다 ⑦ `realloc` 은 옛 객체를 해제하고 새 객체의 포인터를 돌려준다 ⑧ 해제 뒤 같은 크기를 이천만 번 할당하고 해제하자 ASan 이 낡은 포인터의 읽기를 보고하지 않았다.

조건 — gcc 13.3.0 · clang 18.1.3 · glibc 2.39 · x86-64 Linux.

10. (연결) ★ 연결 풀을 다루는 코드가 아래처럼 쓰여 있다. 서버를 내릴 때 `close_all()` 을 한 번 부르는 테스트는 통과한다. 이 코드에서 수명이 끝난 객체를 건드리는 자리를 모두 찾아라. `close_all()` 이 지금 통과하는 것은 무엇 덕분인가? `close_all()` 을 두 번 부르면 무슨 일이 일어나겠는가? 32바이트 이상의 줄로 `handle` 을 부르면 `printf` 는 그 연결의 번호를 찍겠는가, 그 뒤에는 어떻게 끝나겠는가? 고친 코드를 써라.

```c
struct connection { int id; char *buffer; struct connection *next; };

static struct connection *pool_head;

static void drop(struct connection *target) {
    free(target->buffer);
    free(target);
}

static void close_all(void) {
    for (struct connection *each = pool_head; each != NULL; each = each->next)
        drop(each);
}

static int send_line(struct connection *target, const char *line) {
    if (strlen(line) >= 32) { drop(target); return -1; }
    strcpy(target->buffer, line);
    return 0;
}

static void handle(struct connection *target, const char *line) {
    if (send_line(target, line) < 0) {
        printf("send failed on connection %d\n", target->id);
        drop(target);
    }
}
```

조건 — gcc 13.3.0 · glibc 2.39 · x86-64 Linux · `-O0`. 연결은 `malloc` 으로 받아 `pool_head` 목록의 앞에 끼우고 `buffer` 는 `malloc(32)` 로 받는다. `struct connection` 에서 `id` 는 0바이트째, `buffer` 는 8바이트째, `next` 는 16바이트째에 있다. 이 판의 glibc 는 해제된 작은 블록의 데이터 자리 가운데 앞 16바이트만 고쳐 쓴다.

## 실행 환경

**환경** — gcc 13.3.0 · clang 18.1.3 · glibc 2.39 · x86-64 Linux · 페이지 4096바이트 · 기본 `-std=c17 -Wall -Wextra` · 셸 `LC_ALL=C`.

**핵심 확인 방법은 해제한 뒤의 때를 바꿔 가며 같은 포인터로 읽고 쓴 실행** — 1번은 **세 때마다 그 자리에 있는 것이 누구의 것인지**, 3번은 **멈추는 줄이 쓴 줄과 다르다는 것**을 적어야 답이다.
지역 변수의 주소를 `return &local` 로 곧바로 돌려준 여섯 빌드와 곧바로 두 번 `free` 한 프로그램의 ASan 보고 전문은 묻지 않는다 — [28번 형제](../28-choosing-among-four-storage-durations/) (5)절과 [37번 형제](../37-malloc-calloc-realloc-free/) (6)절이 정본이다.
선행 — [37번 형제](../37-malloc-calloc-realloc-free/) · [38번 형제](../38-expressing-ownership-conventions-in-code/).

## 복습 기록

| 날짜 | 결과 | 틀린 질문 | 다음 복습 |
|------|------|-----------|-----------|
| | | | |
