# c/syntax/57 — 시간 위반 — 해제 후 사용과 매달린 포인터: 「**해제는 포인터를 바꾸지 않는다 — 남은 포인터가 가리키는 것은 할당기의 것이거나 다음 주인의 것이다**」 — 정답

## 정답

<!-- 1-question.md 의 번호와 1:1 대응. 질문 하나 = 답 하나. -->

### 1. 셋 다 종료 코드 0 — `f` 와 `b` 는 `is_admin` 7 에 `user` 는 할당기가 적은 값, `r` 은 다음 주인의 `"mallory"` 와 1

**출력**

```text
===== s57a.c — gcc -std=c17 -O0 · ./x <때> — stale 로 읽은 것 =====
f : user[0..7] = (주소 >> 12 와 같은 값) · user[8..15] = (실행마다 다른 값) · is_admin = 7 · exit 0
r : same address : yes · user[0..7] = 0x79726f6c6c616d · user[8..15] = 0 · is_admin = 1 · exit 0
b : same address : no · user[0..7] = (실행마다 다른 값) · user[8..15] = (실행마다 다른 값) · is_admin = 7 · exit 0
```

**왜 그런가**

- **세 읽기는 모두 수명이 끝난 객체를 읽는 UB 다.** 그런데 죽는 실행은 없다. 해제된 블록은 여전히 프로세스의 힙 안에 매핑돼 있다.
- **`f` — `user` 의 16바이트는 glibc 가 적었다.** 해제된 작은 블록은 스레드별 캐시에 들어가고, 그 블록의 데이터 자리 앞에 `next` 와 `key` 두 칸이 겹쳐 쓰인다. `"alice"` 는 사라졌다. 17바이트째부터는 건드리지 않아 `is_admin` 은 7 그대로다.
- **`r` — 다음 주인의 것이다.** 같은 크기의 `malloc` 이 방금 해제한 주소를 돌려줬다(`same address : yes`). 0x79726f6c6c616d 은 `"mallory"` 의 바이트다. `stale` 은 새 세션의 이름과 권한을 읽었다.
- **`b` — 크기가 다른 요청은 다른 블록을 받았다.** 해제된 블록은 캐시에 남아 `f` 와 같은 모습이다.
- ★ **그럴듯한 값이 나온다는 것이 문제다.** `is_admin` 은 세 번 모두 「있을 법한 값」이었다. 어느 값이 나오는지는 해제 뒤에 어떤 크기의 할당이 몇 번 있었나가 정한다.
- **이 답은 `-O0` 의 것이다.** `-O2` 에서는 `r` 이 달라졌다(6번).

### 2. 표준은 객체도 포인터의 값도 쓰지 말라고 할 뿐 「죽는다」를 약속하지 않는다 — 읽히는 것은 옛 값 · 할당기의 값 · 다음 주인의 값이다

**왜 그런가**

- **(가) 표준** — 할당된 객체의 수명은 할당에서 해제까지다. 수명 밖의 객체를 가리키면 동작이 정의되지 않는다. 더 나아가 객체의 수명이 끝난 뒤에는 그 포인터의 **값을 쓰는 것**부터 UB 이고, 포인터 객체의 표현이 불확정이 된다. 「신호가 난다」거나 「값이 지워진다」는 말은 없다.
- **(나) 읽힐 수 있는 것** — 셋이다. 할당기가 건드리지 않은 자리의 **옛 값**, 할당기가 빈 블록에 적어 둔 **관리 정보**, 그 주소를 다시 받은 **다음 주인의 데이터**. 셋 다 유효한 메모리에서 읽히므로 신호가 없다.
- **멀쩡한 값은 증거가 되지 못한다.** 옛 값이 남아 있으면 「맞는 값」이고, 다음 주인의 값도 같은 타입이면 「있을 법한 값」이다.
- **주소를 정수로 옮겨 둔 까닭** — `free(old)` 뒤에 `old == fresh` 라고 쓰면 해제된 포인터의 값을 쓰는 것이라 그 비교부터 UB 다. 해제 **전에** 정수로 바꿔 두면 견주는 것은 정수 둘이다. 주소가 같다는 관찰을 UB 없이 하려는 것이다.

### 3. `o` 는 `is_admin = 1` — 권한을 주는 줄은 `guest` 를 건드린 적이 없다. `l` 은 두 줄을 찍고 둘째 `malloc` 에서 134

**출력**

```text
===== s57b.c — gcc -std=c17 -Wall -Wextra -O0 (경고 0) =====
o : guest : user = "guest" · is_admin = 1 · exit 0
l : after stale write · after first malloc · 「malloc(): unaligned tcache chunk detected」 · exit 134
```

**왜 그런가**

- **`o`** — `first` 를 해제한 뒤 연 `guest` 가 `first` 의 주소를 받았다. `cached` 는 아직 그 주소를 들고 있고 `promote_cached()` 는 옛 세션에 쓴다고 믿고 1 을 썼다. 그 1 이 `guest` 에 들어갔다. 소스에 `guest` 의 권한을 올리는 줄은 없다.
- ★ **`o` 에서 잘못된 줄은 쓰는 줄도 읽는 줄도 아니다.** `cached` 에 사본을 남긴 채 `first` 를 해제한 줄이다.
- **`l`** — `second` · `first` 차례로 해제하면 `first` 의 데이터 자리 맨 앞에 「다음은 `second`」가 적힌다. `rename_cached` 의 `strcpy` 가 그 자리를 문자열로 덮었다. 이 줄은 조용하다.
- ★ **멈춘 줄은 쓴 줄이 아니다.** 첫 `malloc` 은 목록의 머리인 `first` 를 내주면서 망가진 「다음」을 새 머리로 삼았고, 둘째 `malloc` 이 그 값을 꺼내다 정렬 검사에서 멈췄다. 메시지는 `malloc` 안의 검사가 찍은 것이고 원인이 된 줄을 가리키지 않는다.
- **드물게 다른 꼴로 죽었다.** 200번 가운데 15번은 메시지 없이 139 였다. 망가진 값이 우연히 정렬 검사를 지나간 경우다.
- **빌드가 바뀌면 달라졌다.** clang `-O2` 는 `o` 에서 0 을 찍었고 `l` 은 끝까지 갔다.

### 4. `d` · `a` · `F` 는 134, `n` 과 `A` 는 끝까지 간다 — 지나간 둘에서 한 블록의 주인이 둘이 됐다

**출력**

```text
===== s57c.c — gcc -std=c17 -Wall -Wextra -O0 (경고 0) =====
d : 「free(): double free detected in tcache 2」 · exit 134
a : 「free(): double free detected in tcache 2」 · exit 134
n : owner has the old address : yes · second free returned · intruder has the same address : yes · owner reads "intruder data" · exit 0
F : 「double free or corruption (fasttop)」 · exit 134
A : second free of first returned · one == first : yes · three == one : yes · exit 0
```

**왜 그런가**

- **`d` · `a`** — 캐시에 넣을 때 블록에 표시(`key`)를 적어 두고, `free` 는 그 표시가 보이면 그 크기의 캐시 목록을 끝까지 걸어 같은 블록이 있는지 본다. 사이에 다른 해제가 끼어도 잡힌다.
- ★ **`n`** — 첫 해제 뒤 `owner` 가 그 블록을 받았다. 캐시에서 나갈 때 표시가 지워지므로 둘째 `release(first)` 는 할당기에게 「`owner` 의 블록을 해제한다」와 똑같이 보인다. 살아 있는 블록이 캐시로 돌아갔고 `intruder` 가 그것을 받았다. `owner` 는 `"intruder data"` 를 읽는다 — 주인이 둘이다.
- **`F`** — 일곱을 먼저 해제해 캐시를 채웠으므로 `first` 는 fastbin 으로 간다. 거기의 검사는 「목록의 맨 위가 지금 넣는 블록인가」다. 곧바로 두 번이면 걸린다.
- ★ **`A`** — 사이에 `second` 가 끼면 맨 위는 `second` 라 통과한다. `first` 가 목록에 두 번 들어갔고, 일곱을 다시 받아 캐시를 비운 뒤의 `malloc` 셋 가운데 첫째와 셋째가 같은 주소다.
- **표준에서는 다섯 모두 같은 UB 다.** 잡히고 안 잡히고는 glibc 의 검사가 빈 목록의 어디를 보는가의 차이다.
- **`-O2` 에서는 `n` 과 `A` 의 줄이 달라졌다.** 잡히는 셋은 네 빌드가 같았다.

### 5. `a` 는 죽고 `b` 는 돈다 — 가르는 것은 `next` 의 자리다. `g` 는 102, `l` 은 처음에 10 이고 다른 호출 뒤 −1

**출력**

```text
===== s57d.c — gcc -std=c17 -O0 =====
a : freed 1 · exit 139
b : freed 1 · freed 2 · freed 3 · loop finished · exit 0
g : grown[2] = 999 · *third = 102 · exit 0
l : before = 10 · after another call = -1 · exit 0
```

**왜 그런가**

- **`a` · `b` — 수명 밖의 읽기는 `node = node->next` 다.** 그 식이 평가될 때 `node` 는 이미 해제됐다. 두 루프는 똑같이 틀렸다.
- ★ **가르는 것은 멤버의 차례다.** 이 판의 glibc 는 해제된 블록의 앞 16바이트만 고쳐 쓴다. `link_first` 의 `next` 는 0바이트째라 할당기의 값으로 바뀌었고 그 엉뚱한 주소를 따라가다 죽었다. `link_last` 의 `next` 는 16바이트째라 옛 값이 남아 끝까지 돌았다.
- **고친 꼴** — 해제하기 전에 다음을 꺼낸다.

```c
for (struct link_first *node = head, *next; node != NULL; node = next) {
    next = node->next;
    free(node);
}
```

- **`g` — 수명 밖의 읽기는 `*third` 다.** `realloc` 은 옛 객체를 해제하고 새 객체를 돌려준다. `third` 는 옛 블록의 셋째 칸을 가리킨 채이고, 거기에는 옛 값 102 가 남아 있었다. 999 는 새 블록에 쓰였다. 죽지 않고 갱신이 보이지 않는 꼴이다. 고친 꼴은 원소를 인덱스(2)로 기억하고 `grown[2]` 로 읽는 것이다.
- **`l` — 수명 밖의 읽기는 돌려받은 `best` 를 거친 모든 읽기다.** `numbers` 는 `smallest` 가 끝나면 죽는다. 그 자리의 바이트는 다음 함수 호출이 스택을 쓸 때까지 남아 있어 처음에는 10 이 읽혔고, 다른 함수를 부른 뒤 −1 이 됐다. 고친 꼴은 값(`int`)을 돌려주거나 호출한 쪽의 배열에서 찾게 하는 것이다.
- **`l` 은 빌드마다 달랐다.** gcc `-O2` 는 실행마다 다른 값을, clang `-O2` 는 0 과 1 을 찍었다. gcc `-O0` 은 경고가 없었다.

### 6. 같지 않다 — `-O0` 은 1, gcc `-O2` 와 clang `-O2` 는 7 도 1 도 아닌 0 을 찍었다. 이중 해제도 clang `-O2` 에서는 조용히 지나갔다

**출력**

```text
===== s57g.c — -std=c17 · r (모두 exit 0 · 두 번씩 같았다) =====
gcc   -O0 : same address : yes · is_admin = 1
gcc   -O2 : same address : yes · is_admin = 0
clang -O2 : same address : no  · is_admin = 0

===== s57g.c — v =====
gcc   -O0 : 「free(): double free detected in tcache 2」 · exit 134
clang -O2 : second close returned · exit 0
```

**왜 그런가**

- **`-O0` 은 쓰인 대로 돈다.** 같은 주소를 다시 받았고 거기에 1 을 넣었으니 `stale` 로 1 이 읽혔다.
- ★ **`-O2` 의 0 은 옛 값도 새 값도 아니다.** 「둘 중 하나」라고 장담할 수 없다. gcc `-O2` 의 바이너리에는 `"mallory"` 문자열이 없다 — 새 블록에 넣는 저장이 사라졌다. 7 을 넣는 저장도 해제 전에 읽는 곳이 없어 사라진 것으로 보인다.
- **clang `-O2` 는 `same address` 부터 `no` 다.** 소스에 있는 `malloc` 호출 가운데 일부가 바이너리에 없다. 다시 받는 일 자체가 지워졌다.
- **전제** — 표준에서 해제된 포인터는 값을 쓰는 것부터 UB 다. 컴파일러는 UB 가 일어나지 않는다고 놓으므로 「`stale` 로 `fresh` 의 내용을 읽는 일은 없다」가 따라 나온다. 그러면 `fresh` 에 넣은 값은 아무도 읽지 않는 저장이고, 지워도 된다. GCC 문서도 `malloc` 류가 돌려준 포인터는 그때 유효한 다른 어떤 포인터와도 겹치지 않는다고 적는다.
- ★ **`v` — 장담할 수 없다.** clang `-O2` 는 `second close returned` 를 찍고 0 으로 끝났다. 쓰이지 않는 할당과 그 해제가 통째로 지워져 glibc 의 검사가 볼 것이 없었다. gcc 는 `-O2` 에서도 134 였다 — 「이중 해제는 돌려 보면 드러난다」는 컴파일러가 해제를 남겨 두었을 때의 말이다.
- **어느 최적화가 한 일인지는 가르지 않았다.** 확인한 것은 호출의 수와 문자열이 없다는 것이다.

### 7. 관례가 막은 것은 `p` 와 `u`, 막지 못한 것은 `v` 와 `x` — 까닭은 서로 다르다

**출력**

```text
===== s57e.c — gcc -std=c17 -Wall -Wextra -pedantic -O0 (경고 0) =====
v : current is non-null · alias is non-null · 「free(): double free detected in tcache 2」 · exit 134
p : current is null · alias is non-null · second close returned · exit 0
u : exit 139
x : closed through current · 「free(): double free detected in tcache 2」 · exit 134
```

**왜 그런가**

- **`p` — 막았다.** `close_by_address` 가 `current` 를 널로 만들었고 둘째 호출은 `free(NULL)` 이 됐다. 표준이 아무 일도 없다고 정한 호출이다.
- **`u` — 조용한 읽기를 죽음으로 바꿨다.** `current` 가 널이라 `current->is_admin` 은 널 역참조가 됐고 139 로 끝났다. 남의 값을 읽는 것보다 낫다. 다만 죽여 주는 것은 운영체제다.
- ★ **`v` — 널이 호출한 쪽에 닿지 않았다.** `close_by_value` 는 포인터를 값으로 받았다. `target = NULL` 은 함수 안의 사본을 바꿀 뿐이고 `main` 의 `current` 는 널이 아닌 채 남는다. 둘째 호출이 이중 해제다.
- ★ **`x` — 사본이 남았다.** `current` 는 널이 됐지만 같은 주소를 든 `alias` 는 그대로다. `alias` 로 한 번 더 닫아 이중 해제가 됐다.
- **두 실패의 까닭은 다르다.** `v` 는 함수의 시그니처가 틀린 것이라 포인터의 주소를 받게 고치면 된다. `x` 는 포인터가 둘인 것이라 널 대입으로는 고칠 수 없다 — 주인을 하나로 정해야 한다.
- **넷 모두에서 `alias` 는 널이 아니다.** 관례가 지키는 것은 그 이름 하나다. 다만 표준에서는 해제 뒤의 `alias` 를 널과 견주는 것부터 UB 라, 「널이 아니다」는 이 판에서 찍어 본 것이다.

### 8. 셋 다는 아니다 — `1` 과 `1000000` 은 보고하고 `20000000` 은 조용히 1 을 찍는다. 컴파일 경고는 0건이다

**출력**

```text
===== s57f.c — gcc -std=c17 -O0 -g -fsanitize=address · ./x <횟수> =====
1        : heap-use-after-free · exit 1
1000000  : heap-use-after-free · exit 1
20000000 : churn 20000000 : old address reused at 9542211 · cached->is_admin = 1 · exit 0
```

**왜 그런가**

- **ASan 은 해제된 블록을 격리에 넣고 접근 금지로 표시한다.** 곧바로 다시 내주지 않으므로 낡은 포인터가 닿는 자리는 금지 구역이고, 읽는 순간 보고된다. `1` 과 `1000000` 이 그것이다.
- ★ **격리에는 크기가 있다.** ASan 의 설명은 격리를 큐라고 부르고 해제된 블록이 「얼마 동안」 다시 나가지 않는다고 적는다. 플래그 표가 적는 기본 크기는 256MB 다. 이천만 번을 시키자 9542211 번째에 옛 주소가 다시 나왔다.
- ★ **다시 나간 뒤에는 금지 표시가 없다.** 그 자리는 이제 살아 있는 `owner` 의 블록이다. `cached` 로 읽는 것은 ASan 에게 유효한 접근이고, 다음 주인의 1 이 조용히 읽혔다.
- **그래서 「ASan 을 켠 테스트가 통과했다」는 해제 후 사용이 없다는 뜻이 아니다.** 해제와 사용 사이에 할당이 많이 낀 경우 — 오래 도는 서버의 흔한 꼴 — 가 빠진다.
- **컴파일 경고는 0건이었다.** 해제는 `main` 에 있고 읽기는 전역 포인터를 거친 다른 함수에 있다. `-Wuse-after-free` 는 해제와 사용이 한 함수 안에 보일 때 났다.
- **일반 빌드는 `1` 에서 이미 1 을 찍었다.** 한 번 만에 같은 주소가 돌아오기 때문이다.

### 9. ① ⑤ ⑦ 표준 · ② ③ ④ 라이브러리 · ⑥ ⑧ 컴파일러와 도구 — ② ⑥ ⑧ 은 UB 의 결과로 그렇게 보였을 뿐이다

**왜 그런가**

- **① 표준** — `free` 의 인자가 널이면 아무 일도 없다.
- **② 라이브러리 · UB 의 결과** — 이중 해제는 표준에서 UB 일 뿐이다. 메시지와 `abort` 는 glibc 의 검사가 한 일이고, 차례가 바뀌면 같은 위반이 지나간다.
- **③ 라이브러리** — glibc 가 빈 블록의 데이터 자리에 목록의 `next` 와 `key` 를 적는다. 캐시에 들어가는 작은 블록이면 프로그램이 틀렸든 아니든 그렇게 한다. 그 값을 프로그램이 **읽었다**면 그 읽기가 UB 다.
- **④ 라이브러리** — 표준은 연이은 할당이 내주는 공간의 차례를 정하지 않는다. 방금 비운 자리를 먼저 주는 것은 이 판 glibc 의 선택이다. 주소를 다시 받는 것 자체는 잘못이 아니다.
- **⑤ 표준** — 수명이 끝난 객체를 가리키던 포인터의 값을 평가에 쓰면 동작이 정의되지 않는다.
- **⑥ 컴파일러 · UB 의 결과** — 해제된 포인터가 쓰이지 않는다는 전제로 저장을 지운 것이다.
- **⑦ 표준** — `realloc` 절의 문장이다. 그래서 옛 포인터는 옮겨졌든 아니든 쓰지 않는다.
- **⑧ 도구 · UB 의 결과** — ASan 의 격리가 돌아 그 주소가 다시 나간 것이다. 프로그램은 여전히 틀렸고 도구가 보지 못했을 뿐이다.
- **「표준」 칸의 셋은 어느 C 구현에서도 같고, 나머지는 할당기 · 컴파일러 · 도구의 설정이 바뀌면 달라진다.**

### 10. 건드리는 자리는 넷 — 순회의 `each->next`, 비우지 않은 `pool_head`, 실패 경로의 `target->id`, 두 번 부른 `drop`. `close_all()` 이 통과하는 것은 `next` 가 16바이트째에 있어서다

**출력**

```text
===== s57h.c — 연결 둘 · gcc -std=c17 -O0 · ASan 은 -O0 -g -fsanitize=address =====
                    | 일반 빌드                                          | ASan
close_all 한 번      | close_all returned · exit 0                       | heap-use-after-free (close_all)
close_all 두 번      | first close_all returned · exit 139               | heap-use-after-free (close_all)
긴 줄로 handle       | send failed on connection (실행마다 다른 값) · exit 139 | heap-use-after-free (handle)
```

**왜 그런가**

- **① 순회 — `each = each->next` 가 해제된 연결을 읽는다.** (4)절의 `b` 와 같은 꼴이다. `next` 가 16바이트째에 있고 이 판의 glibc 가 앞 16바이트만 고쳐 쓰므로 옛 값이 남아 루프가 돈다. 테스트가 통과하는 것은 그 덕분이다 — 멤버의 차례를 바꾸거나 할당기가 바뀌면 죽는다.
- **② `pool_head` 가 그대로다.** `close_all()` 뒤에도 머리는 해제된 연결을 가리킨다. 두 번째 호출은 죽은 목록을 다시 걷는다. 첫 `drop` 이 `free(target->buffer)` 를 하는데, `buffer` 는 8바이트째 — 할당기가 고쳐 쓴 자리다. 프로그램이 받은 적 없는 값을 `free` 에 넘겨 139 로 끝났다(디버거로 보면 `free` 안에서 멈춰 있고 넘어간 값은 힙 주소가 아니다). 「double free」 메시지조차 나오지 않았다.
- **③ 실패 경로 — `send_line` 이 닫고 `handle` 이 또 쓴다.** 긴 줄이면 `send_line` 이 `drop(target)` 을 한다. 돌아온 `handle` 은 `target->id` 를 찍는데 `id` 는 0바이트째라 할당기의 값이 찍혔다(연결의 번호가 아니다).
- **④ 그리고 한 번 더 닫는다.** `handle` 의 `drop(target)` 은 이중 해제다. ②와 같은 까닭으로 엉뚱한 값을 `free` 에 넘겨 139 로 끝났다. 닫을 책임이 부른 쪽과 불린 쪽 **둘 다**에 있었다.
- **`drop` 이 목록에서 빼지 않는다.** 실패 경로로 닫힌 연결이 `pool_head` 목록에 남아, 죽지 않았더라도 나중의 `close_all()` 이 그것을 다시 걷는다.
- **도구** — ASan 은 세 경우 모두 첫 잘못된 읽기에서 보고했다. `gcc -Wall -Wextra` 는 `-O0` 에서 0건, `-O2` 에서 4건이었고 `-fanalyzer` 는 이중 해제 1건과 해제 후 사용 2건을 냈다.
- **고친 코드** — 닫는 곳을 하나로 하고, 닫을 때 목록에서 빼고, 호출한 쪽의 포인터를 지운다. 아래 판은 ASan 과 UBSan 을 함께 켠 빌드에서 세 경우 모두 보고 없이 종료 코드 0 이었고 실패 경로는 `send failed on connection 2` 를 찍었다.

```c
static void unlink_from_pool(struct connection *target) {
    for (struct connection **link = &pool_head; *link != NULL; link = &(*link)->next)
        if (*link == target) { *link = target->next; return; }
}

static void drop(struct connection **target) {
    if (*target == NULL) return;
    unlink_from_pool(*target);
    free((*target)->buffer);
    free(*target);
    *target = NULL;
}

static void close_all(void) {
    while (pool_head != NULL) {
        struct connection *each = pool_head;
        drop(&each);
    }
}

static int send_line(struct connection *target, const char *line) {
    if (strlen(line) >= 32) return -1;
    strcpy(target->buffer, line);
    return 0;
}

static void handle(struct connection **target, const char *line) {
    if (send_line(*target, line) < 0) {
        printf("send failed on connection %d\n", (*target)->id);
        drop(target);
    }
}
```

- **고친 판에도 남는 것이 있다.** `handle` 에 넘긴 포인터 말고 그 연결을 든 사본이 다른 곳에 있으면 그것은 여전히 낡는다. 널 대입이 지키는 것은 그 이름 하나다.

## 실행 검증

**재대조** — 블록은 전부 받은 출력에서 조립했다. 표는 인자마다 돌린 출력과 종료 코드를 한 줄씩 모은 요약이고 값은 그대로다. 표의 칸마다 두 번 이상 돌려 같았다(실행마다 달라지는 값은 그렇게 적었다). 질문 글의 1 · 3 · 4 · 8번 소스는 돌린 파일에서 주석을 뺀 것이고(1번은 `f` 의 견주는 줄도 뺐다), 그 꼴 그대로 다시 컴파일해 같은 출력을 확인했다.

**구현 의존 항목** — 다음은 이 환경에서만 그렇다.

- **1번의 세 줄 · 5번의 `a` 와 `b` · 10번의 「통과」** — glibc 2.39 가 해제된 작은 블록의 앞 16바이트에 `next` 와 `key` 를 적고, 같은 크기의 다음 요청에 그 블록을 먼저 내준다는 것.
- **3번 · 4번의 메시지와 지나가는 차례** — glibc 2.39 의 캐시(크기마다 일곱)와 fastbin 의 검사.
- **5번의 `l` · 6번의 출력 전부** — UB 의 결과다. 빌드마다 달랐다.
- **8번의 9542211** — 이 판 ASan 의 격리 크기와 이 구조체의 크기에서 나온 수다.

**구현 의존이 아닌 것** — 어느 접근이 수명 밖인가(1번 · 5번 · 10번의 판정) · 2번의 (가) · 7번에서 첫 닫기 뒤의 `current` 가 `close_by_address` 에서는 널이고 `close_by_value` 에서는 널로 바뀌지 않는다는 것 · 9번에서 「표준」으로 가른 셋. 어느 C 구현에서도 같다.

**안 돌려 본 것** — 캐시와 fastbin 밖의 큰 블록에서의 이중 해제 · 다른 할당기 · 스레드가 둘 이상일 때 · 32비트 대상 · 다른 판의 컴파일러.

## 실행 환경

이 파일의 출력 · 종료 코드 · 경고의 수는 **gcc (Ubuntu 13.3.0-6ubuntu2\~24.04.2) 13.3.0** · **clang 18.1.3** · **glibc 2.39** · x86-64 Linux 에서 실제로 돌려 얻은 것이다. 기본은 `-std=c17 -Wall -Wextra`, 셸은 `LC_ALL=C`.\
소스는 `s57a.c` \~ `s57g.c` 와 10번의 `s57h.c` 다. 질문 글에는 질문마다 그 질문이 쓰는 부분을 실었다(1 · 3 · 4 · 8번은 전체).\
규칙의 근거는 정리 글 「실행 환경」의 기준 소스(N3220 · glibc 2.39 소스 · GCC 13.3 문서 · AddressSanitizer 의 알고리즘 설명과 플래그 표 · Clang 18.1 문서 · `mallopt(3)`)다.
