# c/syntax/57 — 시간 위반 — 해제 후 사용과 매달린 포인터: 「**해제는 포인터를 바꾸지 않는다 — 남은 포인터가 가리키는 것은 할당기의 것이거나 다음 주인의 것이다**」 — 정리 (힌트)

이 주제는 여러 형제가 넘긴 자리에서 시작한다. [37번 형제](../37-malloc-calloc-realloc-free/) (6)절은 곧바로 두 번 `free` 한 프로그램이 glibc 의 메시지와 함께 134 로 끝나는 것과 ASan 의 보고를 보이고, 「다른 크기 · 다른 차례에서 잡히는지」와 「보통 빌드에서 읽힌 값」은 싣지 않았다. [28번 형제](../28-choosing-among-four-storage-durations/) (5)절은 지역 변수의 주소를 돌려준 함수가 컴파일러에 따라 죽기도 하고 맞는 값을 내기도 하는 것을 보이고 「왜 최악인가」를 이 편으로 넘겼다(그 논증은 [`languages/c-cpp-csharp.md`](../../../c-cpp-csharp.md)에 있어 가리키기만 한다). 여기서는 그 둘을 편다 — 수명이 끝난 객체를 가리키는 포인터로 읽고 쓰면 **무엇이 읽히고 무엇이 바뀌나**, 두 번 해제하면 **언제 잡히고 언제 지나가나**, 그런 포인터를 만드는 코드는 어떤 꼴인가다. [54번](../54-signed-integer-overflow/) · [55번](../55-strict-aliasing-rule/) · [56번](../56-spatial-violations-out-of-bounds-and-null/)이 연 축(미정의 동작)의 넷째 편이고, [56번](../56-spatial-violations-out-of-bounds-and-null/)이 「범위 밖」을 봤다면 이 편은 「수명 밖」을 본다. 뒤로는 목록의 58번(UB 를 잡는 도구)이 잇는다. 소스는 질문 글의 해당 질문에 그 질문이 쓰는 만큼 실려 있고 여기는 필요한 줄만 싣는다.

핵심 확인 방법은 둘째 — **해제한 뒤의 「때」를 바꿔 가며 같은 포인터로 읽고 쓴 실행**이다. 같은 위반이 해제한 바로 뒤, 같은 크기를 다시 받은 뒤, 다른 크기를 받은 뒤에 서로 다른 것을 보여 주는데, 그 어느 것도 프로그램을 죽이지 않았다는 것이 이 편의 내용이다.

## 이 주제가 쓰는 확인 방법

| 확인 방법 | 이 주제에서 | 상태 |
|---|---|---|
| ① 컴파일 진단 | gcc 의 `-Wuse-after-free` · `-Wdangling-pointer` 가 나는 파일과 0건인 파일((7)) | 씀 |
| ★ ② 실행 출력 | **핵심** — 해제 뒤의 때 셋((1)) · 낡은 포인터로 쓴 뒤((2)) · 이중 해제의 다섯 차례((3)) | 씀 |
| ③ 기계어(`objdump -d` · `strings`) | `malloc` · `free` 호출의 수와 사라진 문자열((5)) | 씀 |
| ④ sanitizer · 분석기 | ASan 이 잡는 것과 격리가 비워진 뒤 놓치는 것 · `-fanalyzer`((7)) | 씀 |
| 시간 측정 | — | 해당 없음 |

## 이 판

```text
gcc (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0
Ubuntu clang version 18.1.3 (1ubuntu1)
ldd (Ubuntu GLIBC 2.39-0ubuntu8.13) 2.39
x86_64 · Linux 7.0 · 페이지 4096바이트 · sizeof(struct session)=20 · sizeof(void *)=8
```

종료 코드 139 는 128 + 11(SIGSEGV), 134 는 128 + 6(SIGABRT)이다([56번 형제](../56-spatial-violations-out-of-bounds-and-null/) 「이 판」).

## 실행마다 달라지는 항목 / 달라지지 않는 항목

- **달라지는 것** — 해제된 블록의 앞 16바이트에서 읽힌 값((1)), (2)의 `l` 이 134 로 끝나는지 139 로 끝나는지, (4)의 `l` 을 gcc `-O2` 로 돌려 읽은 값, (3)의 `n` 에서 `-O2` 빌드의 `owner` 가 찍은 바이트. 주소와 glibc 의 난수가 실행마다 바뀌기 때문이다. 표에는 `(실행마다 다른 값)` 으로 적었다.
- **달라지지 않은 것** — 종료 코드(위의 한 줄을 빼고), 「같은 주소인가」의 답, `-O0` 에서 `owner` 가 읽은 문자열, 경고의 수, ASan 이 다시 내주기 시작한 횟수. 표의 칸마다 두 번 이상 돌려 같았다.
- **빌드에 따라 달라지는 것** — (1) · (2) · (3) · (4) · (6)의 결과 가운데 여럿이 최적화 수준에서 갈렸다. 그 가운데 (1)과 (6)의 차이가 (5)절의 내용이다.

## 한눈에 — 쉽게 말하면

**`free` 는 「방을 비웠다」고 프런트에 알리는 것이고, 손에 든 열쇠는 그대로다.**

- **열쇠는 여전히 문을 연다.** 방에는 청소 도구가 놓여 있거나 다음 손님의 짐이 있다. → **해제 후 읽기는 할당기의 값이나 다음 주인의 값을 돌려준다**
- **그 방에 물건을 두면 다음 손님의 짐이 바뀐다.** → **해제 후 쓰기는 다른 객체를 바꾼다**
- **방을 두 번 반납하면 프런트는 같은 방을 두 손님에게 내준다.** → **이중 해제는 한 블록의 주인을 둘로 만든다**
- **내 열쇠를 버려도 복사해 준 열쇠는 남는다.** → **`p = NULL` 은 그 이름 하나만 지킨다**

> **시간 위반(temporal violation)** — 객체의 수명 밖에서 그 메모리를 건드리는 것. 객체의 범위 밖을 건드리는 공간 위반과 나란한 말이다(네 축의 분류는 [`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/)).

> **매달린 포인터(dangling pointer)** — 가리키던 객체의 수명이 끝났는데 남아 있는 포인터. 형제 글들이 「댕글링」이라고 적은 것과 같다.

## 이 주제가 답하려는 질문

원고가 없는 문법 주제라 「문제」 대신 이 세 질문을 둔다.

1. ★ **해제한 포인터로 읽고 쓰면 무엇이 읽히고 무엇이 바뀌나 — 왜 죽지 않나.**
2. **이중 해제는 언제 잡히고 언제 지나가나, 지나가면 무엇이 남나.**
3. **어떤 코드가 매달린 포인터를 만들고, `p = NULL` 관례는 그 가운데 무엇을 막나.**

## 동작 방식

### (1) 해제 후 읽기 — 읽히는 것은 할당기의 것이거나 다음 주인의 것이다

**언제 쓰나** — 「해제한 메모리를 읽으면 죽거나 쓰레기가 나온다」고 믿고 테스트 통과를 근거로 삼으려 할 때.

```c
struct session { char user[16]; int is_admin; };
    /* main 안 */
    struct session *old = malloc(sizeof *old);       /* user = "alice", is_admin = 7 */
    struct session *stale = old;                     /* 같은 주소를 든 둘째 포인터 */
    uintptr_t old_address = (uintptr_t)old;          /* 주소는 해제 전에 정수로 적어 둔다 */
    free(old);
    /* f : 곧바로 stale 로 읽는다
       r : 같은 크기를 다시 받아 "mallory" · is_admin = 1 을 넣은 뒤 stale 로 읽는다
       b : 200바이트를 받은 뒤 stale 로 읽는다 */
```

`show` 는 `user` 의 앞 8바이트와 뒤 8바이트를 정수로, `is_admin` 을 그대로 찍는다. 전체 소스는 질문 글 1번에 있다.

```text
===== s57a.c — gcc -std=c17 -Wall -Wextra -pedantic -O0 · ./x <때> — stale 로 읽은 것 (모두 exit 0) =====
때                    | 새 블록이 같은 주소 | user[0..7]               | user[8..15]        | is_admin
해제 전                | —               | 0x6563696c61 ("alice")   | 0                  | 7
f 해제한 바로 뒤        | —               | 주소 >> 12 와 같은 값      | (실행마다 다른 값)   | 7
r 같은 크기를 받은 뒤    | yes             | 0x79726f6c6c616d ("mallory") | 0              | 1
b 다른 크기를 받은 뒤    | no              | (실행마다 다른 값)         | (실행마다 다른 값)   | 7
```

- ★ **세 실행 모두 값을 찍고 종료 코드 0 이다.** 죽지도 않고 「쓰레기」만 나오지도 않았다. `is_admin` 은 `f` 와 `b` 에서 해제 전의 7 그대로였다.
- ★ **`f` 에서 바뀐 앞 16바이트는 할당기가 적은 것이다.** glibc 는 해제된 작은 블록을 스레드별 캐시(tcache)에 넣으면서 블록의 데이터 자리에 `next` 와 `key` 두 칸을 겹쳐 쓴다(`tcache_entry`). `next` 는 `PROTECT_PTR` 로 가려 적는데, 그 매크로는 자리의 주소를 12비트 민 값과 다음 포인터를 XOR 한다. 목록이 비어 있어 다음이 널이었으므로 주소 >> 12 가 그대로 남았다 — 프로그램이 찍어 견준 결과가 `yes` 였다. `key` 는 이중 해제를 알아보려고 적는 값이다((3)).
- ★ **`r` 에서 읽힌 것은 다음 주인의 데이터다.** 같은 크기의 `malloc` 이 방금 해제한 주소를 돌려줬고, `stale` 은 새 객체의 `"mallory"` 와 1 을 읽었다. 주소를 다시 내주는 것은 잘못이 아니다 — 표준은 연이은 할당이 내주는 공간의 차례와 이웃함을 정하지 않고(7.24.3), 방금 비운 자리를 먼저 주는 것은 이 판 glibc 의 선택이다. 이 줄의 실험은 [`cs/language/09`](../../../../cs/language/09-memory-management-models/) 실험 3 이 먼저 보였다 — 여기는 때를 셋으로 나눈 것이 더한 것이다.
- **`b` 는 `f` 와 같다.** 크기가 다른 요청은 다른 블록을 받았고 해제된 블록은 캐시에 남았다. 「언제 다음 주인이 드나」는 그 뒤의 할당 크기와 차례가 정한다 — 그래서 같은 버그가 입력에 따라 옛 값도 남의 값도 낸다.
- **표준은 이 가운데 무엇도 약속하지 않는다.** 할당된 객체의 수명은 할당에서 해제까지이고, 수명 밖의 객체를 가리키면 동작이 정의되지 않는다(N3220 7.24.3 · 6.2.4). 한 걸음 더 나가, 객체의 수명이 끝난 뒤에는 그 포인터의 **값을 쓰는 것**부터 UB 이고 포인터 객체의 표현이 불확정이 된다. 부록 J.2 도 「`free` 나 `realloc` 으로 해제된 공간을 가리키는 포인터의 값이 쓰이는 것」을 UB 로 든다. 이 실험이 주소를 해제 전에 정수로 적어 둔 것은 그래서다([30번 형제](../30-initialization-rules-and-indeterminate-values/) (6)절과 같은 꼴).
- **이 표는 `-O0` 의 것이다.** gcc `-O2` 와 clang `-O2` 는 `r` 에서 다른 것을 찍었다 — (5)절.

### (2) 해제 후 쓰기 — 다음 주인의 값을 바꾸거나 할당기의 목록을 망가뜨린다

**언제 쓰나** — 죽은 줄이나 이상한 값이 나온 줄을 보고 그 줄을 고치려 할 때. 쓴 줄은 다른 곳에 있다.

```c
static struct session *cached;                   /* 다른 곳이 들고 있는 포인터 */

__attribute__((noinline)) static void promote_cached(void) { cached->is_admin = 1; }
__attribute__((noinline)) static void rename_cached(const char *name) { strcpy(cached->user, name); }
```

`main` 은 세션 둘(`first` · `second`)을 열고 `cached = first` 로 둔다. `o` 는 `first` 를 해제하고 새 세션 `guest` 를 연 뒤 `promote_cached()` 를 부른다. `l` 은 `second` · `first` 차례로 해제하고 `rename_cached("alice-renamed")` 를 부른 뒤 세션 둘을 더 연다.

```text
===== s57b.c — -std=c17 -Wall -Wextra (네 빌드 모두 경고 0) · ./x <경우> =====
            | gcc -O0 · gcc -O2 · clang -O0                                   | clang -O2
o           | guest : is_admin = 1 · exit 0                                   | guest : is_admin = 0 · exit 0
l           | after stale write · after first malloc ·                        | 끝까지 감 · exit 0
            | 「malloc(): unaligned tcache chunk detected」 · exit 134 (드물게 139) |
```

- ★ **`o` — 한 번도 건드리지 않은 `guest` 가 관리자가 됐다.** `guest` 가 `first` 의 주소를 받았고, `cached` 를 든 코드가 옛 세션에 쓴다고 믿고 쓴 1 이 새 세션에 들어갔다. 종료 코드 0, 경고 0 이다. 이 꼴에서는 권한을 올린 줄(`promote_cached`)과 권한을 읽는 줄 어디에도 잘못이 없어 보인다 — 잘못은 `cached` 를 남긴 채 해제한 줄이다.
- ★ **`l` — 쓴 줄은 조용했고, 멈춘 것은 그 뒤 두 번째 `malloc` 이다.** 해제된 `first` 의 앞 8바이트는 캐시 목록의 `next` 였다((1)). 그 자리에 문자열이 덮였고, 첫 `malloc` 이 `first` 를 내주면서 망가진 `next` 를 목록의 머리로 삼았으며, 둘째 `malloc` 이 그 값을 꺼내다 정렬 검사에서 멈췄다(`tcache_get_n` 의 `aligned_OK`). [56번 형제](../56-spatial-violations-out-of-bounds-and-null/) (2)절의 「쓴 자리와 증상이 나는 자리가 다르다」가 시간 축에서 되풀이된 것이다.
- **그 검사는 우연히 통과되기도 한다.** gcc `-O0` 으로 200번 돌려 185번은 134, 15번은 메시지 없이 139 였다(`-O2` 는 60번 가운데 57 · 3). 검사는 푼 주소의 아래 4비트가 0 인지를 본다. 덮인 첫 글자 `a`(0x61)의 아래 4비트가 1 이므로, `first` 의 주소를 12비트 민 값의 아래 4비트도 1 이면 XOR 이 0 이 돼 검사를 지나가고, 엉뚱한 주소를 읽다 죽는다. 그 네 비트를 함께 찍어 400번 돌리자 검사를 지나간 27번이 모두 1 이었고, 나머지 373번에는 1 이 없었다(열여섯 가운데 하나꼴).
- **clang `-O2` 는 두 경우 모두 달랐다.** `o` 는 0 을 찍었고 `l` 은 끝까지 갔다. 메모리에 쓰인 것과 찍힌 것이 다를 수 있다는 것은 (5)절이 다룬다. `l` 이 왜 지나갔는지는 캐지 않았다.

### (3) 이중 해제 — glibc 가 잡는 꼴과 한 블록이 두 주인에게 가는 꼴

**언제 쓰나** — 「이중 해제는 어차피 glibc 가 잡아 죽인다」고 믿을 때.

```c
#define BLOCK 24
    char *first = malloc(BLOCK), *second = malloc(BLOCK);
/* d */ release(first); release(first);
/* a */ release(first); release(second); release(first);
/* n */ release(first); char *owner = malloc(BLOCK); strcpy(owner, "owner data");
        release(first);                              /* 낡은 포인터로 한 번 더 */
        char *intruder = malloc(BLOCK); strcpy(intruder, "intruder data");
/* F */ /* 같은 크기 일곱을 받아 해제한 뒤 */ release(first); release(first);
/* A */ /* 같은 크기 일곱을 받아 해제한 뒤 */ release(first); release(second); release(first);
        /* 일곱을 다시 받고 */ char *one = malloc(BLOCK), *two = malloc(BLOCK), *three = malloc(BLOCK);
```

`release` 는 `free` 를 부르는 인라인되지 않는 함수다. 전체 소스는 질문 글 4번에 있다.

```text
===== s57c.c — gcc -O0 · clang -O0 (-std=c17 -Wall -Wextra, 경고 0) · 두 빌드가 같았다 =====
d : 「free(): double free detected in tcache 2」 · exit 134
a : 「free(): double free detected in tcache 2」 · exit 134
n : owner 가 옛 주소를 받음 · 둘째 free 통과 · intruder 가 owner 와 같은 주소 · owner reads "intruder data" · exit 0
F : 「double free or corruption (fasttop)」 · exit 134
A : 둘째 free 통과 · one == first : yes · three == one : yes · exit 0
```

- **`d` 와 `a` 는 잡혔다.** `free` 는 블록의 `key` 칸이 캐시의 표시와 같으면 그 크기의 캐시 목록을 처음부터 끝까지 걸어 같은 블록이 있는지 본다(`_int_free` 의 주석 「This test succeeds on double free」). 그래서 사이에 다른 해제가 낀 `a` 도 잡힌다.
- ★ **`n` 은 지나갔다 — 그 사이에 블록이 새 주인에게 갔기 때문이다.** 캐시에서 꺼낼 때 `key` 가 0 으로 지워지므로(`tcache_get_n`) 둘째 `free(first)` 는 할당기가 보기에 **`owner` 의 블록을 처음 해제하는 것**과 가를 수 없다. 살아 있는 `owner` 의 블록이 캐시로 돌아갔고, 다음 `malloc` 이 그것을 `intruder` 에게 줬다. 한 블록의 주인이 둘이 됐고 `owner` 는 자기가 쓴 적 없는 `"intruder data"` 를 읽었다. 메시지도 신호도 없다.
- **`F` 는 다른 검사에 걸렸다.** 캐시는 크기마다 일곱(`TCACHE_FILL_COUNT 7`)까지만 담는다. 일곱이 찬 뒤의 해제는 fastbin 으로 가고, 거기서 이중 해제를 보는 검사는 「목록의 맨 위가 지금 넣으려는 블록인가」다(소스의 주석 「Check that the top of the bin is not the record we are going to add」).
- ★ **`A` 는 그 검사를 지나갔다.** 사이에 `second` 가 끼면 맨 위는 `second` 라 `first` 가 두 번 들어간다. 그 뒤 `malloc` 이 같은 주소를 두 번 내줬다(`three == one`). `n` 과 같은 결말 — 두 주인 — 을 새 주인 없이 만든 것이다.
- **표준의 문장은 하나다.** `free` 의 인자가 이미 `free` 나 `realloc` 으로 해제된 공간이면 동작이 정의되지 않는다(N3220 7.24.3.3). 위의 메시지 둘은 glibc 의 검사이고, 검사가 보는 것은 「이 블록이 지금 빈 목록의 어디에 있나」이지 「이 포인터가 해제된 적이 있나」가 아니다.
- **`-O2` 에서는 `n` 과 `A` 의 줄이 달라졌다.** `d` · `a` · `F` 는 네 빌드가 같았다. `n` 의 `owner` 는 `-O2` 에서 읽을 수 없는 바이트를 찍었고, `A` 는 두 `-O2` 빌드에서 `one == first : no` 였다. 칸마다의 까닭은 캐지 않았다.

### (4) 매달린 포인터를 만드는 꼴 넷

**언제 쓰나** — 해제와 반환이 있는 코드를 쓰거나 검토할 때. 만드는 꼴은 몇 가지로 되풀이된다.

```c
/* a */ for (struct link_first *node = head; node != NULL; node = node->next)
            release(node);                           /* next 가 구조체의 맨 앞 */
/* b */ for (struct link_last *node = head; node != NULL; node = node->next)
            release(node);                           /* next 가 구조체의 16바이트째 */
/* g */ long *third = &items[2];
        long *grown = realloc(items, 64 * sizeof *items);   /* 다른 자리로 옮겨졌다 */
        grown[2] = 999;                              /* 그 뒤 *third 를 읽는다 */
/* l */ static int *smallest(void) {
            int numbers[4] = {40, 10, 30, 20};
            int *best = &numbers[0];
            for (int i = 1; i < 4; i++) if (numbers[i] < *best) best = &numbers[i];
            return best;
        }
```

`a` 와 `b` 는 노드 셋짜리 목록을 돌며 해제하고, `l` 은 `smallest()` 가 돌려준 포인터를 곧바로 읽고 다른 함수를 부른 뒤 한 번 더 읽는다.

```text
===== s57d.c — 네 빌드 (-std=c17 -Wall -Wextra) =====
             | gcc -O0                 | gcc -O2                    | clang -O0               | clang -O2
경고          | 1건 (g)                 | 3건 (g · l 둘)              | 0건                     | 0건
a next 맨 앞  | freed 1 · exit 139      | 같음                       | 같음                    | 같음
b next 맨 뒤  | freed 1 2 3 · exit 0    | 같음                       | 같음                    | 같음
g 옛 원소     | grown[2] = 999 · *third = 102 · exit 0 | 같음        | 같음                    | 같음
l 지역 배열   | before = 10 · after = -1 | before = after = (실행마다 다른 값) | before = 10 · after = -1 | before = 0 · after = 1
```

- ★ **순회하며 해제 — `node = node->next` 는 해제된 노드를 읽는다.** `a` 는 첫 해제 뒤 죽었고 `b` 는 끝까지 갔다. 다른 것은 멤버의 차례뿐이다. (1)에서 본 대로 이 판의 glibc 는 해제된 블록의 앞 16바이트만 고쳐 쓴다 — `next` 가 그 안에 있으면 엉뚱한 값을 따라가고, 그 뒤에 있으면 옛 값이 남아 「맞게」 돈다. 구조체에 멤버 하나를 더해 차례가 바뀌는 날 드러나는 버그다. 고친 꼴은 해제하기 **전에** 다음을 꺼내 두는 것이다(`next = node->next; release(node); node = next;` — 네 빌드에서 exit 0).
- ★ **자란 배열의 옛 원소 포인터 — `realloc` 이 옮기면 원소를 가리키던 포인터는 모두 낡는다.** `grown[2]` 는 999 인데 `*third` 는 102 였다. 죽지 않고 **옛 값**을 낸다 — 갱신이 반영되지 않는 꼴로 드러난다. 표준은 `realloc` 이 옛 객체를 해제하고 새 객체의 포인터를 돌려준다고 적는다(7.24.3.7). 옮겨졌는지와 무관하게 옛 포인터는 쓰지 않고, 원소는 포인터 대신 인덱스로 들고 있는다(실패했을 때의 원본은 [37번 형제](../37-malloc-calloc-realloc-free/) (3)절).
- ★ **끝난 함수의 지역 객체 — 값은 다음 호출이 그 자리를 쓸 때까지 남아 있다.** `-O0` 두 빌드에서 `*best` 는 처음에 맞는 값 10 이었고, 다른 함수를 한 번 부른 뒤 −1 이 됐다. 자동 객체의 수명은 그 블록의 실행이 끝날 때까지다(6.2.4). 지역 변수의 주소를 `return &local` 로 곧바로 돌려주는 꼴과 컴파일러마다 갈리는 여섯 빌드는 [28번 형제](../28-choosing-among-four-storage-durations/) (5)절이, 블록 안의 복합 리터럴은 [27번 형제](../27-compound-literals/) (3)절이 정본이다. 이 줄이 더한 것은 **원소를 가리키는 포인터를 거치면 gcc `-O0` 의 경고가 없다**는 것이다.
- **넷째는 한 객체를 두 곳이 들고 한쪽이 해제하는 것이다.** (2)의 `cached` 가 그것이다. 캐시 · 콜백에 넘긴 인자 · 다른 구조체의 멤버처럼 「복사된 포인터」가 있는 한, 해제하는 쪽은 나머지가 낡았다는 것을 알릴 수단이 없다. 누가 해제하는지 정하는 관례는 [38번 형제](../38-expressing-ownership-conventions-in-code/)가 정본이다.

### (5) 컴파일러는 해제된 포인터가 쓰이지 않는다고 놓는다 — 사라진 저장과 사라진 해제

**언제 쓰나** — 「어차피 같은 주소니 옛 포인터로 새 객체를 봐도 된다」거나 「이중 해제는 실행하면 드러난다」고 넘기려 할 때.

```text
===== s57a.c 의 r — 같은 크기를 다시 받아 "mallory" · 1 을 넣고 stale 로 읽는다 (모두 exit 0) =====
           | 새 블록이 같은 주소 | stale 로 읽은 user[0..7]        | is_admin | 바이너리의 malloc 호출 · "mallory"
gcc   -O0  | yes             | 0x79726f6c6c616d ("mallory")  | 1        | 3 · 있음
clang -O0  | yes             | 0x79726f6c6c616d ("mallory")  | 1        | 3 · 있음
gcc   -O2  | yes             | (실행마다 다른 값)              | 7        | 3 · 없음
clang -O2  | no              | (실행마다 다른 값)              | 7        | 1 · 없음
```

```text
===== s57g.c 의 r — 같은 차례인데 찍는 것은 stale->is_admin 하나 (질문 글 6번 · 모두 exit 0 · 두 번씩 같았다) =====
gcc -O0 · clang -O0 : same address : yes · is_admin = 1
gcc -O1 · gcc -O2   : same address : yes · is_admin = 0
clang -O1           : same address : no  · is_admin = 7
clang -O2           : same address : no  · is_admin = 0
```

```text
===== s57e.c 의 v 와 x · s57g.c 의 v — 같은 블록을 두 번 해제한다 =====
gcc -O0 · gcc -O2 · clang -O0 : 「free(): double free detected in tcache 2」 · exit 134
clang -O2                     : 끝까지 감 · exit 0 · s57e 의 바이너리에 free 호출 0개
```

- ★ **gcc `-O2` 에서는 같은 주소인데 새 주인의 값이 보이지 않았다.** 새 블록에 `"mallory"` 와 1 을 넣는 저장이 통째로 사라졌다 — 바이너리에 그 문자열이 없다(`strings` 로 0건). `stale` 로 읽힌 것은 옛 7 이다.
- ★ **옛 값도 새 값도 아닌 것이 나오기도 했다.** `s57g.c` 는 해제 전에 `is_admin` 을 읽는 줄이 없다. gcc `-O1` · `-O2` 와 clang `-O2` 는 7 도 1 도 아닌 0 을 찍었다 — 7 을 넣는 저장까지 사라진 것으로 보인다. 「낡은 포인터로 읽으면 옛 값 아니면 새 값」이라는 셈은 성립하지 않는다.
- ★ **clang `-O2` 에서는 다시 받는 일 자체가 사라졌다.** 소스에 셋인 `malloc` 호출이 바이너리에 하나다. 「같은 주소인가」가 `no` 가 됐다.
- ★ **clang `-O2` 는 이중 해제도 지웠다.** `s57e.c` 의 `v` 와 `x` 는 나머지 세 빌드에서 134 로 끝났는데 이 빌드에서는 조용히 끝까지 갔다. 「실행하면 glibc 가 잡는다」는 해제가 바이너리에 남아 있는 빌드에서만 할 수 있는 말이다.
- **이렇게 읽을 수 있다** — 표준에서 해제된 포인터의 값은 쓰는 것부터 UB 이므로((1)), 컴파일러는 새로 받은 블록을 다른 어떤 포인터로도 읽을 수 없다고 놓아도 된다. GCC 문서는 `malloc` 류 함수가 돌려준 포인터가 「함수가 돌아올 때 유효한 다른 어떤 포인터와도 겹치지 않는다」고 적고, 읽히기 전에 다른 저장에 덮이는 저장(dead store)을 지우는 `-ftree-dse` 가 `-O1` 부터 기본이라고 적는다. 읽는 쪽이 없다고 본 저장과, 쓰이지 않는다고 본 할당이 지워진 것으로 보인다. 실제로 어느 최적화가 한 일인지는 가르지 않았다 — 확인한 것은 호출의 수와 문자열이 없다는 것까지다.
- **그래서 「같은 주소」에 기댄 코드는 빌드마다 다른 프로그램이 된다.** 낡은 포인터로 읽는 값이 `-O0` 에서는 다음 주인의 것, gcc `-O2` 에서는 옛 것이었다. 컴파일러의 이 추론의 정본은 [`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/)이다.

### (6) `free(p); p = NULL;` — 그 이름 하나만 지킨다

**언제 쓰나** — 해제 뒤 널을 넣는 관례를 쓸지, 그것으로 충분한지 정할 때.

```c
static void close_by_value(struct session *target)    { free(target); target = NULL; }
static void close_by_address(struct session **target) { free(*target); *target = NULL; }
    /* main 안 */
    struct session *current = open_session();
    struct session *alias = current;             /* 같은 객체를 가리키는 둘째 이름 */
/* v */ close_by_value(current);    close_by_value(current);
/* p */ close_by_address(&current); close_by_address(&current);
/* u */ close_by_address(&current); current->is_admin 을 읽는다;
/* x */ close_by_address(&current); close_by_address(&alias);
```

```text
===== s57e.c — gcc -O0 · gcc -O2 · clang -O0 (-std=c17 -Wall -Wextra -pedantic) — clang -O2 는 (5)절 =====
v : current is non-null · alias is non-null · 「free(): double free detected in tcache 2」 · exit 134
p : current is null · alias is non-null · second close returned · exit 0
u : exit 139
x : closed through current · 「free(): double free detected in tcache 2」 · exit 134
```

- ★ **효과 하나 — 같은 이름으로 한 번 더 해제해도 아무 일이 없다.** `p` 의 둘째 호출은 `free(NULL)` 이 됐고 표준은 널이면 아무 일도 하지 않는다고 적는다(7.24.3.3 — 실행은 [37번 형제](../37-malloc-calloc-realloc-free/) (6)절).
- ★ **효과 둘 — 같은 이름으로 쓰면 널 역참조가 된다.** `u` 는 네 빌드에서 139 였다. 조용히 남의 값을 읽는 (1)보다 낫다. 다만 죽는 것은 운영체제가 낮은 주소를 비워 둔 덕이고 큰 오프셋에서는 죽지 않을 수 있다([56번 형제](../56-spatial-violations-out-of-bounds-and-null/) (5)절).
- ★ **한계 하나 — 사본은 그대로다.** `p` 에서 `current` 는 널이 됐는데 `alias` 는 널이 아니었고, `x` 는 그 `alias` 로 한 번 더 해제해 134 로 끝났다. 널을 넣는 것은 그 변수 하나를 바꿀 뿐 같은 주소를 든 다른 포인터를 찾아 주지 않는다. `alias` 가 널이 아니라고 찍은 것은 이 판의 관찰이다 — 표준에서는 해제 뒤의 `alias` 를 널과 견주는 것도 (1)의 「값을 쓰는 것」이다.
- ★ **한계 둘 — 값으로 받은 함수 안에서 넣은 널은 밖에 닿지 않는다.** `close_by_value` 는 매개변수(사본)만 널로 만들었고 `v` 의 `current` 는 널이 아닌 채 남아 둘째 호출이 이중 해제가 됐다. 호출한 쪽의 포인터를 지우려면 그 포인터의 주소(`struct session **`)를 받아야 한다.
- **관례는 「주인이 하나」일 때만 닫힌다.** 한 객체의 포인터를 한 곳만 들고 그곳이 해제와 널 대입을 함께 하면 이 절의 두 효과로 충분하다. 포인터가 복사돼 있으면 관례가 아니라 설계(누가 주인인가 · 빌린 쪽은 언제까지 쓰나)가 답이다 — [38번 형제](../38-expressing-ownership-conventions-in-code/).

### (7) 도구가 보는 것과 못 보는 것 — 경고 · 분석기 · ASan 의 격리

**언제 쓰나** — 「경고가 없고 ASan 을 켠 테스트가 통과했다」를 근거로 삼으려 할 때.

```text
===== 이 편의 소스 일곱 — gcc 13.3 (-std=c17 -Wall -Wextra) · -fanalyzer 는 -O0 · clang 18.1 의 경고는 모두 0건 =====
소스 (무엇이 들었나)                  | gcc -O0 | gcc -O2 | gcc -fanalyzer 가 낸 해제 관련 경고
s57a (같은 함수 안의 해제 후 읽기)      | 4건     | 5건     | 0건
s57b (전역 포인터를 거친 쓰기)          | 0건     | 0건     | use-after-free 1건
s57c (함수를 거친 이중 해제 다섯)        | 0건     | 0건     | double-free 1건
s57d (순회 · realloc · 지역 배열)      | 1건     | 3건     | use-after-free 2건
s57e (널 대입 관례)                   | 0건     | 2건     | double-free 2건 · null-dereference 1건
s57f (아래 — 여러 번 할당한 뒤 읽기)     | 0건     | 0건     | use-after-free 1건
s57h (질문 10번의 연결 풀)             | 0건     | 4건     | double-free 1건 · use-after-free 2건
```

```text
===== s57f.c — gcc -O0 -g -fsanitize=address · ./x <해제 뒤 같은 크기를 할당하고 해제한 횟수> =====
1          : heap-use-after-free · exit 1
1000000    : heap-use-after-free · exit 1
20000000   : old address reused at 9542211 · cached->is_admin = 1 · exit 0
(ASAN_OPTIONS=quarantine_size_mb=1) 1000000 : old address reused at 37388 · cached->is_admin = 1 · exit 0
```

- **컴파일 경고는 해제와 사용이 한 함수 안에 보일 때 났다.** GCC 문서는 `-Wuse-after-free` 를 해제 함수의 호출로 불확정이 된 포인터의 사용을 알리는 경고라고 적고, `-Wall` 에 수준 2 가 든다고 적는다. 전역 포인터를 거친 `s57b` 와 함수를 거친 `s57c` 는 두 수준에서 0건이었다. clang 은 일곱 소스에서 한 건도 내지 않았다.
- **`-fanalyzer` 는 함수를 넘어 보았지만 전부는 아니었다.** `s57c` 의 다섯 차례 가운데 한 건을 냈고, `s57a` 에서는 해제 후 사용 대신 초기화되지 않은 값의 경고 2건을 냈다.
- ★ **ASan 은 이 편의 위반을 모두 그 줄에서 잡았다.** (1) ~ (6)의 경우 가운데 잘못이 없는 둘(`s57d` 의 고친 순회 · `s57e` 의 `p`)만 조용했고, 나머지는 `heap-use-after-free` · `double-free` · `stack-use-after-return` 으로 보고됐다((6)의 `u` 는 널 역참조라 `SEGV`). 보통 빌드에서 지나갔던 (3)의 `n` 과 `A` 도 `double-free` 였다.
- ★ **그 힘은 격리(quarantine)에서 나온다.** ASan 의 설명은 해제된 메모리를 격리에 넣고 접근 금지로 표시한다고 적는다. 해제한 블록을 곧바로 다시 내주지 않으므로 낡은 포인터가 닿는 자리는 「다음 주인」이 아니라 접근 금지 구역이다 — (3)의 `n` 에서 `owner` 가 옛 주소를 받지 못한 것이 그래서다.
- ★ **격리에는 크기가 있다.** 위키의 플래그 표는 `quarantine_size_mb` 의 기본값을 256 으로, 값을 줄이면 놓치는 것이 늘 수 있다고 적는다. `s57f.c` 에서 같은 크기를 백만 번 할당하고 해제한 뒤에는 잡혔지만, 이천만 번을 시키자 9542211 번째에 옛 주소가 다시 나왔고 그 뒤의 읽기는 보고 없이 1 을 돌려줬다. 「ASan 이 조용하다」는 「해제 후 사용이 없다」가 아니다 — 해제와 사용 사이에 할당이 많이 낀 경우가 빠진다.
- **끝난 함수의 지역 객체는 이 판에서 설정 없이 잡혔다.** (4)의 `l` 은 `stack-use-after-return` 으로 보고됐고 `ASAN_OPTIONS=help=1` 이 `detect_stack_use_after_return` 의 현재 값을 `true` 로 찍었다. 위키의 플래그 표는 기본값을 `false` 로, Clang 18.1 문서는 「available by default」로 적는다 — 판마다 다르므로 그 값을 직접 확인한다. 끄고 돌리자 `before = 10 · after = 10` 을 찍고 종료 코드 0 이었다.
- **프로그램이 직접 굴리는 풀은 따로 표시해 주지 않으면 ASan 이 보지 못한다.** 크게 한 번 받아 나눠 쓰고 「반납」을 자기 목록에만 적는 할당기에서는 `free` 가 불리지 않으므로 접근 금지 표시도 없다([`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/) 실험 3 이 공간 쪽에서 보인 것과 같은 까닭). 큰 블록 하나를 넷으로 나눠 목록으로 돌려주는 짧은 조각을 ASan 빌드로 돌리자, 반납한 칸을 낡은 포인터로 읽어도 보고 없이 다음 주인의 1 이 나왔다. 풀이 반납한 칸을 [직접 접근 금지로 표시](https://github.com/google/sanitizers/wiki/AddressSanitizerManualPoisoning)(`ASAN_POISON_MEMORY_REGION`)하게 고치면 같은 읽기가 `use-after-poison` 으로 보고됐다.
- **도구의 전체 그림과 플래그의 조합은 목록의 58번 주제의 몫이다.** 여기는 「무엇이 빠지나」까지다.

## 문법 — 형태와 규칙

### 형태

```c
free(p);            /* p 가 가리키던 객체의 수명이 끝난다 — p 를 널로 만들어 주지 않는다 */
*p                  /* UB */
p == q              /* UB — 해제된 포인터는 값을 쓰는 것부터 */
free(p);            /* UB — 이중 해제 */
p = NULL;           /* 이 이름만 널이 된다 */
free(p);            /* 널이면 아무 일도 없다 */
```

이 조각은 형태만 보인다. 출력은 모두 (1) ~ (7)의 파일에서 받은 것이다.

### 금지 사례 — 어느 것이 무슨 층인가

| 쓴 꼴 | 이 판에서 본 것 | 층 | 절 |
|---|---|---|---|
| 해제한 포인터로 읽기 | 할당기의 값 · 옛 값 · 다음 주인의 값 — 모두 exit 0 | UB | (1) |
| 해제한 포인터로 쓰기 | 다음 주인의 멤버가 바뀜 · 뒤의 `malloc` 에서 134 | UB | (2) |
| 같은 포인터를 두 번 `free` | 134 로 잡히거나, 한 블록이 두 번 나감 | UB | (3) |
| `for (n = head; n; n = n->next) free(n);` | 멤버의 차례에 따라 139 또는 조용 | UB | (4) |
| `realloc` 뒤에 옛 원소 포인터 쓰기 | 옛 값 · exit 0 | UB | (4) |
| 지역 객체를 가리키는 포인터를 돌려주기 | 처음엔 맞는 값 · 다른 호출 뒤 바뀜 | UB | (4) |
| 해제된 포인터의 값을 비교 · 출력 | 이 판에서는 비트가 남아 보임 | UB | (1) · (5) |
| 값으로 받은 매개변수에 `NULL` 대입 | 호출한 쪽은 그대로 | 정의된 동작 · 효과 없음 | (6) |

### 규칙 불릿

- ★ **해제하는 줄을 쓸 때 「이 주소를 든 포인터가 또 어디에 있나」를 센다.**
- **해제한 객체의 멤버는 해제 전에 꺼낸다.** 순회의 `next` 가 대표다.
- ★ **`realloc` 뒤에는 돌려받은 포인터만 쓴다. 원소는 인덱스로 들고 있는다.**
- **지역 객체의 주소는 그 함수보다 오래 사는 곳에 넣지 않는다.**
- **해제와 널 대입은 주인의 변수에 함께 한다.** 함수로 감싸려면 포인터의 주소를 받는다.

## 어디서 틀리나

### 1. 「해제한 메모리를 읽으면 죽는다(또는 쓰레기가 나온다)」

(1)의 세 실행은 모두 종료 코드 0 이었고 `is_admin` 은 옛 값 그대로이거나 다음 주인의 값이었다. 그럴듯한 값이 나오므로 테스트가 통과한다.

### 2. 「이중 해제는 glibc 가 잡아 준다」

(3)의 `n` 과 `A` 는 메시지 없이 지나가 한 블록의 주인이 둘이 됐고, (5)에서 clang `-O2` 는 잡히던 이중 해제까지 지웠다. glibc 의 검사는 빈 목록의 일부만 본다.

### 3. 「`free(p); p = NULL;` 을 지키면 해제 후 사용은 없다」

(6)에서 `alias` 는 널이 되지 않았고, 값으로 받은 함수 안의 널 대입은 호출한 쪽에 닿지 않았다. 관례가 지키는 것은 그 이름 하나다.

### 4. 「주소가 같으니 옛 포인터로 새 객체를 봐도 된다」

(5)에서 gcc `-O2` 는 같은 주소인데 옛 값을 읽었다. 표준에서 그 포인터는 값을 쓰는 것부터 UB 이고 컴파일러는 그것에 기대어 저장을 지운다.

### 5. 「순회하며 해제하는 루프가 지금 잘 돈다」

(4)의 `b` 는 `next` 가 구조체의 16바이트째에 있어서 돌았다. 멤버의 차례나 할당기가 바뀌면 `a` 가 된다.

## 구현 세부사항 대 언어 보장

| 층 | 뜻 | 이 주제에서 | 근거 |
|---|---|---|---|
| ★ **표준** | 어느 구현에서도 같다 | 할당된 객체의 수명은 해제까지 · 수명 밖의 객체를 가리키는 것과 그 포인터의 값을 쓰는 것은 UB · 이중 해제는 UB · `free(NULL)` 은 아무 일도 없음 · `realloc` 은 옛 객체를 해제함 | N3220 6.2.4 · 7.24.3 · 7.24.3.3 · 7.24.3.7 · 부록 J.2 |
| **구현 정의** | 문서화 의무 | 해당 없음 — 이 편이 본 차이는 아래 두 층의 것이다 | — |
| **라이브러리** | 이 판의 glibc | 해제된 블록의 앞 16바이트에 `next` 와 `key` · 같은 크기의 다음 `malloc` 이 방금 해제한 주소를 돌려줌 · 캐시는 크기마다 일곱 · 「double free detected in tcache 2」 · 「(fasttop)」 · 「unaligned tcache chunk detected」 | (1) · (2) · (3) |
| **컴파일러 구현** | 이 판이 한 것 | `-O2` 에서 사라진 저장 · 사라진 `malloc` 과 `free` · 경고의 수 · ASan 의 격리 크기와 지역 객체 검사의 기본값 | (5) · (7) |
| ★ **UB** | 아무 일이나 | 해제 후 읽기와 쓰기 · 이중 해제 · 끝난 함수의 지역 객체 접근 — 「옛 값」 · 「다음 주인의 값」 · 「134」 · 「139」 · 「조용히 끝까지」는 모두 이 판의 관찰이다 | (1) ~ (6) |

## 언제 쓰고 언제 안 쓰나

| 상황 | 쓴다 | 안 쓴다 |
|---|---|---|
| 목록을 돌며 해제 | 해제 전에 `next` 를 지역 변수로 꺼낸다 | `node = node->next` 를 해제 뒤에 |
| 자라는 배열의 원소 기억 | 인덱스 | 원소의 주소 |
| `realloc` 의 결과 | 돌려받은 포인터로 바꿔 쓴다 | 옛 포인터와 견주거나 옛 포인터로 읽기 |
| 함수에서 여러 값 돌려주기 | 호출한 쪽의 버퍼에 쓰거나 할당해서 돌려준다 | 지역 배열 · 지역 변수의 주소 |
| 해제 뒤의 변수 | 주인의 변수에 `NULL` 을 넣는다 | 사본이 있는데 널 대입에 기대기 |
| 닫는 함수의 시그니처 | 포인터의 주소(`T **`)를 받아 안에서 지운다 | 값으로 받아 안에서 `NULL` 대입 |
| 실패 경로의 정리 | 한 곳에서 한 번([13번 형제](../13-goto-cleanup-idiom/)) | 부른 쪽과 불린 쪽이 둘 다 해제 |
| 이상한 값 · 엉뚱한 줄의 죽음 조사 | 그 주소를 마지막으로 해제한 곳을 찾는다(ASan 의 「freed by」) | 증상이 난 줄만 고치기 |

## 핵심 문장

1. ★ **`free` 는 포인터를 널로 만들어 주지 않는다. 객체의 수명이 끝나면 그 포인터는 값을 쓰는 것부터 UB 다.**
2. ★ **해제 후 읽기는 죽지 않았다 — 해제한 바로 뒤에는 할당기가 적은 16바이트와 옛 값이, 같은 크기를 다시 받은 뒤에는 다음 주인의 값이 읽혔다.**
3. **해제 후 쓰기는 다음 주인의 멤버를 바꾸거나 할당기의 목록을 망가뜨리고, 증상은 뒤의 다른 줄에서 난다.**
4. ★ **glibc 의 이중 해제 검사는 빈 목록의 일부만 본다 — 블록이 새 주인에게 간 뒤의 둘째 해제와 fastbin 의 A-B-A 는 지나가 한 블록의 주인이 둘이 됐다.**
5. **매달린 포인터를 만드는 꼴은 넷이다 — 해제한 노드의 `next` · 옮겨진 배열의 옛 원소 · 끝난 함수의 지역 객체 · 두 곳이 든 포인터의 한쪽 해제.**
6. **컴파일러는 해제된 포인터가 쓰이지 않는다고 놓는다 — `-O2` 에서 새 주인의 저장이 사라지고 clang 은 이중 해제까지 지웠다.**
7. ★ **`p = NULL` 은 그 이름 하나를 지킨다. 사본과 값으로 받은 매개변수에는 닿지 않는다.**
8. **ASan 은 해제된 블록을 격리해 잡는다 — 격리가 돌아 그 주소가 다시 나간 뒤의 사용은 놓쳤다.**

## 관련 자료

- [37번 형제 — `malloc` · `calloc` · `realloc` · `free`](../37-malloc-calloc-realloc-free/) — `free(NULL)` 과 곧바로 두 번 해제한 실행, ASan 의 보고 전문, `realloc` 이 실패했을 때.
- [38번 형제 — 소유권 관례를 코드로 드러내기](../38-expressing-ownership-conventions-in-code/) — 누가 해제하는지를 시그니처와 이름으로 말하는 법. 이 편의 (6)이 가리키는 「설계」다.
- [28번 형제 — 네 저장 기간](../28-choosing-among-four-storage-durations/) · [27번 형제 — 복합 리터럴](../27-compound-literals/) — 지역 변수의 주소를 곧바로 돌려준 여섯 빌드와 블록 밖에서 읽은 복합 리터럴.
- [13번 형제 — `goto` 정리 관용구](../13-goto-cleanup-idiom/) — 정리 경로를 하나로 모으는 법. 깨지면 이 편의 (3)이 된다.
- [16번 형제](../16-array-pointer-decay-and-function-parameters/) · [20번 형제](../20-null-terminated-strings-and-string-literals/) — `return arr;` 가 만드는 것과, 문자열 리터럴은 거기에 해당하지 않는다는 것.
- [30번 형제 — 초기화와 불확정 값](../30-initialization-rules-and-indeterminate-values/) — 해제된 포인터를 읽지 않고 주소를 견주는 꼴.
- [54번](../54-signed-integer-overflow/) · [55번](../55-strict-aliasing-rule/) · [56번 형제](../56-spatial-violations-out-of-bounds-and-null/) — 같은 축의 앞 세 편.
- [`cs/language/09` — 메모리 관리 모델](../../../../cs/language/09-memory-management-models/) — 수동 관리가 다른 모델과 어떻게 다른가, 다음 주인의 데이터를 읽은 실험.
- [`cs/os/11` — 힙 할당](../../../../cs/os/11-heap-allocation/) — 덩어리와 빈 목록, tcache · fastbin 의 자리. 이 편 (1) ~ (3)이 기대는 할당기의 구조다.
- [`cs/language/20` — 미정의 동작 · 경계 검사 · 메모리 안전](../../../../cs/language/20-undefined-behavior-and-memory-safety/) · [`cs/security/24` — 버퍼 오버플로 · UAF · 완화책](../../../../cs/security/24-memory-safety-exploits/) — 네 축의 분류와, 해제 후 사용을 공격으로 쓰는 쪽.
- [`languages/c-cpp-csharp.md`](../../../c-cpp-csharp.md) — 이 실패가 왜 정합성 도메인에서 최악인가.

## 용어 풀이

> **수명(lifetime)** — 객체의 저장 공간이 예약돼 있다고 보장되는 실행 구간. 할당된 객체는 할당에서 해제까지다.

> **tcache** — glibc 가 스레드마다 두는 작은 블록의 캐시. 크기마다 목록 하나, 목록마다 일곱까지 담는다.

> **fastbin** — glibc 가 작은 블록을 합치지 않고 쌓아 두는 목록. 캐시가 찬 뒤의 해제가 간다.

> **격리(quarantine)** — ASan 이 해제된 블록을 곧바로 다시 내주지 않고 접근 금지로 표시해 붙잡아 두는 곳.

> **이중 해제(double free)** — 이미 해제한 블록을 한 번 더 해제하는 것.

## 더 들어가면

- **(2) · (3)에서 `-O2` 의 줄이 달라진 까닭** — 칸마다 캐지 않았다. clang `-O2` 의 `l` 이 끝까지 간 것과 두 `-O2` 빌드의 `A` 가 `no` 를 찍은 것은 기계어를 보면 가를 수 있을 것이다.
- **`MALLOC_PERTURB_`** — `mallopt(3)` 은 해제된 바이트를 정한 값으로 채워 「해제된 메모리의 값을 다시 쓰는」 오류를 찾는 데 쓸 수 있다고 적는다. 이 판에서 `MALLOC_PERTURB_=165` 로 (1)의 `f` 를 돌리자 `is_admin` 은 7 그대로였다. glibc 2.39 의 `_int_free` 는 블록을 캐시에 넣으면 채우는 함수(`free_perturb`)에 닿기 전에 돌아간다. 캐시를 끄고(`GLIBC_TUNABLES=glibc.malloc.tcache_count=0`) 돌리면 뒤 8바이트가 `0xa5` 로 채워졌는데, 채우는 길이가 덩어리 크기에서 16을 뺀 만큼(이 블록은 16바이트)이라 17바이트째부터 있는 `is_admin` 은 역시 7 이었다.
- **캐시와 fastbin 밖의 큰 블록** — 이웃과 합쳐지고 다른 검사를 받는다. 돌리지 않았다([`cs/os/11`](../../../../cs/os/11-heap-allocation/)).
- **`-Wuse-after-free=3`** — GCC 문서는 이 수준이 해제된 포인터를 `==` 로 견주는 것까지 알린다고 적는다. `realloc` 뒤에 「옮겨졌나」를 묻는 옛 코드가 그 대상이다. 돌리지 않았다.
- **스레드 사이의 해제 후 사용 · 하드웨어 태깅 · Valgrind** — 다루지 않았다. 목록의 58번 주제 근처다.

## 실행 환경

**기준 소스** — C23 대응 공개 초안 [**N3220**](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf)에서 다음 문장을 본문에서 직접 찾아 읽었다 — 6.2.4 의 「If an object is referred to outside of its lifetime, the behavior is undefined. **If a pointer value is used in an evaluation after the object the pointer points to (or just past) reaches the end of its lifetime, the behavior is undefined.** The representation of a pointer object becomes indeterminate when the object the pointer points to (or just past) reaches the end of its lifetime.」과 자동 객체의 「its lifetime extends from entry into the block with which it is associated until execution of that block ends in any way」 · 7.24.3 의 「The order and contiguity of storage allocated by successive calls to the aligned_alloc, calloc, malloc, and realloc functions is unspecified.」과 「The lifetime of an allocated object extends from the allocation until the deallocation.」 · 7.24.3.3 의 「If ptr is a null pointer, no action occurs. Otherwise, if the argument does not match a pointer earlier returned by a memory management function, or **if the space has been deallocated by a call to free or realloc, the behavior is undefined**.」 · 7.24.3.7 의 「The realloc function deallocates the old object pointed to by ptr and returns a pointer to a new object」 · 부록 J.2 의 「The value of a pointer that refers to space deallocated by a call to the free or realloc function is used」.
[glibc 2.39 `malloc/malloc.c`](https://sourceware.org/git/?p=glibc.git;a=blob;f=malloc/malloc.c;hb=glibc-2.39)(`tcache_entry` 의 `next` · `key` · `PROTECT_PTR` · `tcache_put` · `tcache_get_n` · `_int_free` 의 캐시 검사와 fastbin 검사 · `TCACHE_FILL_COUNT 7`) · [GCC 13.3 — C++ Dialect Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/C_002b_002b-Dialect-Options.html)(`-Wuse-after-free` 와 세 수준 — 이 판의 문서는 이 항목을 그 쪽에 싣는다) · [Warning Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Warning-Options.html)(`-Wall` 의 목록 · `-Wdangling-pointer`) · [Common Function Attributes](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Common-Function-Attributes.html)(`malloc` 속성의 「cannot alias any other pointer valid when the function returns」) · [Optimize Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Optimize-Options.html)(`-ftree-dse`) · [Static Analyzer Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Static-Analyzer-Options.html) · [Instrumentation Options](https://gcc.gnu.org/onlinedocs/gcc-13.3.0/gcc/Instrumentation-Options.html)(`-fsanitize=address`) · [AddressSanitizer 의 알고리즘 설명](https://github.com/google/sanitizers/wiki/AddressSanitizerAlgorithm)(「The `free`-ed memory is placed in quarantine and also poisoned.」) · [AddressSanitizer 의 플래그 표](https://github.com/google/sanitizers/wiki/AddressSanitizerFlags)(`quarantine_size_mb` · `detect_stack_use_after_return`) · [Clang 18.1 — AddressSanitizer](https://releases.llvm.org/18.1.0/tools/clang/docs/AddressSanitizer.html)(Stack Use After Return) · [`mallopt(3)`](https://man7.org/linux/man-pages/man3/mallopt.3.html)(`M_PERTURB`).
**실행 검증** — 이 문서의 출력 · 종료 코드 · 경고의 수 · 호출의 수는 「이 판」의 버전에서 실제로 돌려 받은 것이다. 셸은 `LC_ALL=C`, 코어는 `ulimit -c 0` 으로 껐다. 표는 인자마다 돌린 출력과 종료 코드를 한 줄씩 모은 요약이다(값은 그대로, 실행마다 달라지는 값만 그렇게 적었다). (2) · (3) · (4)의 소스는 GNU 속성(`noinline`)을 써서 `-pedantic` 을 뺐다. (7)의 ASan 칸은 gcc `-O0 -g` 빌드이고, clang 의 ASan 은 `ASAN_OPTIONS=symbolize=0` 으로 돌려 같은 칸에서 잡고 놓치는 것(9542211 을 포함해)만 확인했다.
**버전** — 표준의 문장은 C23 초안(N3220) 기준이다. 옛 판과의 차이는 원문을 열지 않아 적지 않았다. ASan 의 위키와 `mallopt(3)` 은 2026-12-23 에 받은 판이다.
**경계** — `free` 의 계약과 `realloc` 의 실패는 [37번 형제](../37-malloc-calloc-realloc-free/), 소유권 관례는 [38번 형제](../38-expressing-ownership-conventions-in-code/), 지역 변수의 주소를 곧바로 돌려주는 꼴은 [28번 형제](../28-choosing-among-four-storage-durations/), 할당기의 구조는 [`cs/os/11`](../../../../cs/os/11-heap-allocation/), 컴파일러의 추론은 [`cs/language/20`](../../../../cs/language/20-undefined-behavior-and-memory-safety/), 공격과 완화는 [`cs/security/24`](../../../../cs/security/24-memory-safety-exploits/), 도구의 전체는 목록의 58번 주제가 정본이다. 여기는 **수명이 끝난 객체를 가리키는 포인터가 무엇을 읽고 바꾸며 어떤 코드가 그것을 만드나**만 본다.
선행 — [37번 형제](../37-malloc-calloc-realloc-free/) · [38번 형제](../38-expressing-ownership-conventions-in-code/).
