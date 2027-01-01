# testing/22-fuzzing-and-sanitizers — 질문

## 질문

1. (왜) 아래 다섯 줄을 지나야 파서의 나머지가 실행된다. 길이가 5 이상인 무작위 바이트열을 넣으면 이 다섯 줄을 지날 확률은 얼마인가? 분기 하나가 처음 실행될 때마다 그 입력을 남겨 다음 입력의 재료로 쓰면 필요한 시도의 크기가 어떻게 달라지나? 그렇게 달라지는 까닭은 무엇인가?

```c
if (size < 5) return -1;
if (data[0] != 'F') return -1;
if (data[1] != 'U') return -1;
if (data[2] != 'Z') return -1;
if (data[3] != 'Z') return -1;
```

2. (왜) 기본 블록 A ~ E 를 가진 함수가 두 번 실행됐고, 지나간 차례는 아래와 같다. "실행된 블록의 집합"만 기록하는 엔진은 둘째 실행을 어떻게 다루나? AFL 은 무엇을 세어 이 둘을 구별하나? 또 AFL 이 같은 곳을 지난 횟수를 정확한 수가 아니라 `1, 2, 3, 4-7, 8-15, 16-31, 32-127, 128+` 구간으로 나눠 보는 까닭은 무엇인가?

```text
첫째 실행: A → B → C → D → E
둘째 실행: A → B → D → C → E
```

3. (경계) 아래 두 명령은 둘 다 "줄인다"고 부른다. 각각 무엇을 줄이고, 줄이는 동안 무엇이 그대로 남아야 하나? 각각 언제 쓰나?

```sh
./fuzz_record -merge=1 corpus_min/ corpus/
./fuzz_record -minimize_crash=1 -runs=100000 crash-5b6561594fd1c29968f77b9e8f0abc1d84ca6b15
```

4. (연결) 새니타이저를 켠 빌드로 기존 단위 테스트만 돌리는 팀과, 새니타이저 없이 퍼징만 돌리는 팀이 있다. 두 팀은 각각 어떤 잘못을 놓치나? 둘을 함께 써야 하는 까닭을 서로의 한계로 설명하라. AddressSanitizer 를 운영 빌드에 켜 두자는 제안에는 무엇이라고 답하겠는가?

5. (예측) 아래 파서에 세 가지 방법으로 입력을 넣는다. ① 길이 0 ~ 16 의 균등 무작위 바이트열을 1억 번(AddressSanitizer 빌드) ② 커버리지 유도 퍼징을 새니타이저 없이 2,000만 번 ③ 커버리지 유도 퍼징을 AddressSanitizer 빌드로. 방법마다 무엇이 보고되거나 보고되지 않을지 예측하고 까닭을 말하라. ②가 끝난 뒤 남은 말뭉치를 ③의 빌드로 다시 실행하면 어떻게 되겠는가?

```c
int parse_record(const uint8_t *data, size_t size) {
  if (size < 5) return -1;
  if (data[0] != 'F') return -1;
  if (data[1] != 'U') return -1;
  if (data[2] != 'Z') return -1;
  if (data[3] != 'Z') return -1;
  uint8_t claimed = data[4];
  size_t actual = size - 5;
  uint8_t *body = malloc(actual);
  if (actual > 0 && body == NULL) return -1;
  memcpy(body, data + 5, actual);
  unsigned sum = 0;
  for (size_t i = 0; i < claimed; i++)
    sum += body[i];
  free(body);
  return (int)(sum & 0xff);
}
```

6. (경계) 속성 기반 테스트와 커버리지 유도 퍼징은 둘 다 입력을 기계가 만든다. 입력을 얻는 곳과 기본으로 쓰는 오라클은 각각 어떻게 다른가? 다음 셋에는 어느 쪽을 먼저 걸겠는가: ㉠ 할인 규칙이 여럿 겹치는 주문 금액 계산 ㉡ 사용자가 올린 이미지 파일을 푸는 C 디코더 ㉢ Java 로 쓴 인코더와 디코더 한 쌍. 둘을 한 테스트에서 함께 쓰려면 어떻게 하나?

7. (예측) `Quote` 는 문자열을 따옴표로 감싸면서 0x20 미만의 제어 문자를 `fmt.Sprintf("\\x%x", c)` 로 쓴다. `Unquote` 는 `\x` 뒤에 16진수 두 자리가 오지 않으면 패닉하지 않고 오류값을 돌려준다. 아래 두 타깃을 `go test -fuzz` 로 각각 돌리면 결과가 어떻게 다르겠는가? 실패한 쪽에서 엔진은 무엇을 어디에 남기고, 그 뒤 `-fuzz` 없이 `go test` 만 돌리면 무슨 일이 일어나나?

```go
func FuzzA(f *testing.F) {
	f.Add("abc")
	f.Fuzz(func(t *testing.T, s string) {
		Unquote(Quote(s))
	})
}

func FuzzB(f *testing.F) {
	f.Add("abc")
	f.Fuzz(func(t *testing.T, s string) {
		got, err := Unquote(Quote(s))
		if err != nil || got != s {
			t.Fatalf("round trip %q: got %q, %v", s, got, err)
		}
	})
}
```

8. (장애 진단) 아래 타깃을 AddressSanitizer 빌드로 퍼징했다. 초당 100만 번을 돌았는데 로그의 마지막 줄은 아래와 같고, 계측 지점은 모두 19곳이다. `parse_record` 안에 결함이 있다는 것은 다른 경로로 알고 있다. 왜 못 찾았나? 고칠 길을 둘 이상 들어라.

```c
int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
  if (size < 4) return 0;
  size_t n = size - 4;
  uint32_t stored;
  memcpy(&stored, data + n, 4);
  if (stored != fnv1a(data, n)) return 0;
  parse_record(data, n);
  return 0;
}
```

```text
#20000000	DONE   cov: 10 ft: 15 corp: 10/69b lim: 20 exec/s: 1111111 rss: 690Mb
```

9. (장애 진단) 퍼저가 남긴 `crash-…` 파일을 같은 바이너리에 다시 넣었더니 통과한다. 말뭉치의 파일 수는 계속 느는데 로그의 `cov:` 는 그대로다. 타깃의 어떤 성질이 깨졌다고 의심하나? 그런 코드의 예를 들고 대처를 말하라. 좋은 퍼즈 타깃이 갖출 조건을 이것 말고 둘 더 들어라.

10. (연결) 퍼징으로 찾은 결함을 고쳤고 CI 는 초록이다. 석 달 뒤 리팩터링에서 같은 결함이 다시 들어왔는데 CI 는 여전히 초록이었다. 무엇을 남기지 않았나? 퍼징을 CI 에 거는 두 갈래를 말하고, 퍼저가 "아무것도 찾지 못했다"는 결과가 뜻하는 것과 뜻하지 않는 것을 말하라.

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
