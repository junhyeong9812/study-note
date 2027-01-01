# data-structure/36-standard-collections-map — 질문

## 질문

1. (왜) 표준 컬렉션 하나를 "이름 · 구조 · 계약이 적힌 곳" 세 칸으로 읽는다고 하자. 정렬 맵(`std::map` · `TreeMap` · `BTreeMap`)과 JavaScript의 `Map`을 예로, ① C++ 표준 ② Java와 Rust의 클래스 문서 ③ ECMAScript 명세가 각각 무엇까지 약속하는지 말하라. 약속한 곳이 표준 · 명세인지 구현의 문서인지에 따라 무엇이 달라지나?
2. (예측) 아래 Python 코드는 `list`와 `collections.deque`에 같은 수 n개를 넣고 세 가지 읽기를 2만 번씩 잰다. n을 10만 → 20만 → 40만 → 80만으로 키우면 세 시간(`t_list` · `t_deque` · `t_end`)은 각각 어떻게 변하나? 그렇게 보는 근거는 무엇인가? 같은 "덱"인 C++ `std::deque` · Rust `VecDeque` · Java `ArrayDeque`에서는 가운데 칸 읽기가 각각 어떻게 되나?

   ```python
   import timeit
   from collections import deque

   lst = list(range(n)); dq = deque(range(n)); mid = n // 2
   t_list  = min(timeit.repeat(lambda: lst[mid],  number=20000, repeat=5))
   t_deque = min(timeit.repeat(lambda: dq[mid],   number=20000, repeat=5))
   t_end   = min(timeit.repeat(lambda: dq[n - 1], number=20000, repeat=5))
   ```

3. (경계) "해시 맵에 넣은 뒤, 돌아 나온 차례 그대로 응답 목록을 만든다"는 코드를 Java `HashMap` · C++ `std::unordered_map` · Python `dict` · Go `map` · Rust `HashMap` · JavaScript `Map`으로 각각 썼다. 넣은 차례가 나온다고 약속된 것은 어느 것인가? 나머지 가운데 Go가 특히 테스트를 가끔만 실패하게 만드는 까닭은 무엇인가? 차례가 필요할 때 고치는 길 둘을 들어라.
4. (예측) 아래 Java 메서드를 `new ArrayList<>()` · `new ArrayDeque<>()` · `new CopyOnWriteArrayList<>()`로 한 번씩 부른다. 셋 각각에 대해 ① 예외가 나는가 ② `seen`에 무엇이 쌓이는가 ③ 끝난 뒤 컬렉션에 무엇이 남는가를 예측하라. 이 결과에서 "예외가 났으니 컬렉션은 그대로다"라는 생각이 왜 틀렸는지 말하라.

   ```java
   static void run(Collection<Integer> c) {
       c.addAll(List.of(1, 2, 3, 4, 5, 6));
       StringBuilder seen = new StringBuilder();
       try {
           for (Integer x : c) {
               seen.append(x).append(' ');
               if (x % 2 == 0) c.remove(x);   // remove(Object)
           }
           System.out.println("본 것: " + seen + "| 남은 것: " + c);
       } catch (RuntimeException e) {
           System.out.println("본 것: " + seen + "| " + e.getClass().getName() + " | 남은 것: " + c);
       }
   }
   ```

5. (예측) 아래 Python 코드가 끝났을 때 `seen`과 `c`는 각각 무엇인가? 예외는 나는가? 같은 일을 `dict`(키가 같은 여섯 수)로 하면 어떻게 달라지나? `list`에서 이런 결과가 나오는 까닭을 반복자가 쥐고 있는 것으로 설명하라.

   ```python
   c = [1, 2, 4, 5, 6, 8]
   seen = []
   for x in c:
       seen.append(x)
       if x % 2 == 0:
           c.remove(x)
   ```

6. (경계) 아래 Go 코드의 두 루프는 둘 다 "돌면서 지운다". (가) 슬라이스 루프는 몇 번 돌려고 하며, 끝까지 가는가? (나) 맵 루프에서 지워진 키는 그 뒤의 순회에 나오는가? 각각을 Go 명세의 어느 문장이 정하는지 말하라. 맵에 돌면서 **넣으면** 그 키는 같은 순회에 나오는가?

   ```go
   s := []int{1, 2, 3, 4, 5, 6}
   for i, x := range s {
       if x%2 == 0 {
           s = append(s[:i], s[i+1:]...)
       }
   }

   m := map[int]bool{1: true, 2: true, 3: true, 4: true, 5: true, 6: true}
   for k := range m {
       for d := 2; d <= 6; d += 2 {
           if d != k {
               delete(m, d)
           }
       }
   }
   ```

7. (왜) 아래 C++ 코드는 컨테이너 넷에서 첫 원소의 반복자 `it`와 포인터 `p`를 잡아 둔 뒤 원소를 하나 넣는다. 넣은 뒤 `it`와 `p`를 써도 되는지를 컨테이너마다 말하라(`vector`는 용량이 꽉 차 있었고, `unordered_map`은 이 넣기로 다시 해시가 일어났다고 하자). 답이 갈리는 까닭을 각 컨테이너의 구조로 설명하라.

   ```cpp
   std::vector<int>             v{1, 2, 3, 4};
   std::deque<int>              d{1, 2, 3, 4};
   std::list<int>               l{1, 2, 3, 4};
   std::unordered_map<int, int> u{{1, 0}, {2, 0}, {3, 0}, {4, 0}};

   auto vi = v.begin(); int* vp = &v.front();   v.push_back(5);
   auto di = d.begin(); int* dp = &d.front();   d.push_back(5);
   auto li = l.begin(); int* lp = &l.front();   l.push_back(5);
   auto ui = u.begin(); auto* up = &*u.begin(); u.insert({5, 0});
   ```

8. (장애 진단) 만료된 항목을 지우는 정리 작업을 돌린 뒤에도 만료된 항목이 일부 남아 있다. 오류 로그는 없고, 다시 돌리면 조금 더 지워진다. 남는 것은 만료된 항목이 목록에서 이웃해 있을 때뿐이다. 순회 중 수정의 다섯 갈래 가운데 어디에 해당하나? 어떤 컬렉션에서 이렇게 되고 왜 예외가 없나? 무엇을 세어 확인하고, 어떻게 고치나(언어를 가리지 않는 공통된 생각 하나와 예 둘)? C++에서 같은 실수를 했다면 증상과 확인 방법이 어떻게 달라지나?
9. (연결) 수 `5 1 4 2 6 3`을 표준 우선순위 큐에 넣고 하나를 꺼낸다. Java `PriorityQueue` · Python `heapq` · Go `container/heap` · Rust `BinaryHeap` · C++ `std::priority_queue`에서 각각 무엇이 나오나? 구조는 모두 같은데 무엇이 갈리는가? Python과 Go의 것이 "컬렉션 타입이 아니다"라는 말은 무슨 뜻인가? 한 언어에서 다른 언어로 옮길 때 방향을 뒤집는 법은?

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
