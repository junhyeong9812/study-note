# issue/shell/errexit-ignored-in-condition — 정리 (힌트)

## 전체 흐름

```
digest() ( set -euo pipefail                         몸이 errexit에 기댄다
  files=$(find src -type f | sort)    ← find 실패 (pipefail → 대입 rc 1)
  sha256sum … <<< "$files" | sha256sum | cut …   ← 마지막 명령 rc 0
)

부르는 꼴                          errexit     find 실패 뒤                 함수 rc · 출력
──────────────────────────────────────────────────────────────────────────────────────
out=$(digest)                      켜짐        그 줄에서 하위 셸 종료       1 · 빈 값
out=$(digest) || die               꺼짐 ┐      끝까지 감                    0 · 일부만 센 값
if out=$(digest); then             꺼짐 ├─▶   (몸 안의 set -e도 무효)      0 · 일부만 센 값  → then 분기
digest && next                     꺼짐 ┘                                   0               → next 실행

매뉴얼: 조건 문맥에서 실행되는 함수·복합 명령 안의 명령은 -e의 영향을 받지 않는다
        그 안에서 -e를 켜도 그 호출을 담은 명령이 끝날 때까지 효과가 없다

[교정] set -e에 기대지 않는다
  found=$(find …)            || exit 1
  sorted=$(sort <<< "$found") || exit 1
  sums=$(… <<< "$sorted")     || exit 1
  echo "$result"              ← 끝에 한 번 (실패하면 빈 출력 + 비0)

[같은 꼴] 검사를 하나 빠뜨리면
  mapfile -t items < …        ← 부르는 셸의 readonly items → 실패, 옛 값으로 계속 → rc 0
  mapfile -t items < … || exit 1
```

## 핵심 문장

- bash는 `if`·`while` 조건, `&&`·`||` 목록의 앞쪽, `!` 부정 안에서 errexit를 끈다 — 그 자리에서 부른 함수의 몸 전체도 꺼진 채로 돈다.
- 함수 몸에서 `set -e`를 다시 켜도, 몸을 하위 셸로 둬도 소용없다 — 호출을 담은 명령이 끝날 때까지 효과가 없다.
- errexit가 꺼지면 함수의 종료 코드는 마지막 명령의 것이다 — 중간 단계의 실패는 일부만 처리한 값과 종료 0으로 바뀐다.
- `x=$(f) || die`처럼 실패를 잡으려고 쓴 꼴이 오히려 함수 안의 실패를 감춘다.
- 실패가 중요한 함수는 단계마다 `|| exit 1`로 직접 잡고, 결과는 끝에 한 번 낸다 — 부르는 꼴과 상관없이 같게 동작한다.
- 직접 잡는 방식은 한 줄만 빠뜨려도 그 줄의 실패가 그대로 삼켜진다 — 단계마다 실패를 일부러 일으켜 본다.
