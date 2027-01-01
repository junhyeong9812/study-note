# reliability/57-dependencies-and-graceful-degradation — 질문

## 질문

1. (왜) 추천 서비스는 어떤 쇼핑몰에서는 "꼭 필요한 의존"이고 어떤 쇼핑몰에서는 "없어도 되는 의존"이다. 의존이 어느 쪽인지는 무엇이 정하나? 의존을 가르는 물음 하나를 말하고, 꼭 필요한 의존이 늘 때 부르는 쪽의 가용성이 어떻게 되는지를 99.99%짜리 시스템이 99.99%짜리 독립된 두 시스템에 기대는 경우로 계산하라. 가르는 일이 기술만의 결정이 아닌 까닭은 무엇인가?
2. (예측) 상품 쪽 하나가 상품·추천·리뷰·배송 예상일 네 의존을 부른다. 의존마다 서로 독립으로 99.9% 확률로 살아 있고, 죽은 의존은 즉시 실패한다. 넷을 모두 꼭 필요한 의존으로 둘 때와 상품만 꼭 필요한 의존으로 둘 때, 요청이 "온전한 응답 / 줄여서 응답 / 실패"로 나뉘는 비율을 각각 어림하라. 두 방식에서 같은 값은 무엇이고 그 까닭은 무엇인가?
3. (예측) 작업 스레드 20개인 서버에 초당 100건이 온다. 요청마다 상품 조회 50ms 뒤 추천을 부르고(평소 20ms), 호출자는 1000ms를 넘기면 포기한다. 추천이 30초 동안 응답하지 않는다. 추천 호출에 타임아웃이 없을 때, 타임아웃 500ms에 빈 추천을 대신 줄 때, 타임아웃 100ms에 빈 추천을 대신 줄 때 가운데 실패가 거의 줄지 않는 것과 0이 되는 것을 고르고 까닭을 계산으로 말하라. 타임아웃 값을 정하는 조건을 식으로 쓰고, 500ms를 그대로 둔 채 실패를 없애는 다른 방법 하나와 그 방법이 치르는 값을 말하라.
4. (경계) 과부하 때 요청의 일부를 버리는 것과 단계적 저하는 무엇이 다른가? 저하된 응답의 보기를 둘 들고, 단계적 저하를 설계할 때 Google SRE 책 22장이 정하라고 하는 것 셋을 말하라. 평소에 쓰이지 않는 저하 모드가 위험한 까닭과 같은 장이 드는 처방은 무엇인가?
5. (왜) AWS Builders' Library의 글은 Amazon이 폴백을 "거의 쓰지 않는다"고 적는다. 글이 정의하는 폴백은 재시도·페일오버와 무엇이 다른가? 폴백의 문제를 셋 이상 말하라. 같은 AWS의 문서는 단계적 저하는 권한다. 폴백과 단계적 저하를 "장애 때 하는 일의 양"과 "새 부하가 가는 곳"으로 견주고, 폴백을 꼭 둬야 할 때 글이 요구하는 것은 무엇인지 말하라.
6. (예측) 웹 서버 50대가 각각 초당 100쪽을 그린다. 쪽마다 배송 예상일을 서버 안의 캐시에서 읽고 적중률은 95%이며, 놓친 것만 DB로 간다. 같은 DB를 물류 쪽이 초당 300건 쓴다. DB는 초당 1000건까지 받고 넘는 몫은 고르게 실패한다. 캐시가 죽은 서버는 쪽마다 DB를 직접 읽게 돼 있다. 캐시가 0대·5대·50대 죽었을 때 DB로 가는 질의가 초당 몇 건인지 계산하라. 캐시가 죽은 서버가 그 칸을 비우도록 바꾸면 같은 세 경우의 값은 얼마인가? 캐시 한 대를 죽여 보는 시험으로는 이 문제가 보이지 않는 까닭과, 50대가 죽었을 때 배송 예상일과 상관없는 물류 쪽이 받는 피해를 말하라.
7. (경계) 정적 안정성을 정의하고, 제어 플레인과 데이터 플레인이 각각 무엇인지를 EC2의 보기로 말하라. 둘을 나눠 데이터 플레인을 더 높은 가용성으로 설계하는 까닭을 둘 이상 들어라. "두 모드 동작"은 무엇이고, 네트워크 타임아웃이 났을 때 설정을 다시 받는 보기에서 정적으로 안정한 설계는 어떻게 다르게 움직이나? 정적 안정성이 치르는 값 둘은 무엇인가?
8. (예측) 존 셋에 인스턴스를 고르게 둔다. 부하는 초당 1200건이고 인스턴스 하나가 초당 100건을 받는다. 60초에 존 하나가 통째로 사라지고, 새 인스턴스는 띄우라고 한 뒤 180초가 지나야 요청을 받는다. 지켜보는 시간은 600초다. 인스턴스를 12대 두고 그때 띄우는 방식과 18대를 미리 두는 방식에서 받지 못한 요청이 각각 몇 건인지 계산하라. 12대 방식에서 인스턴스를 띄우는 장치도 같은 장애에 걸려 있으면 몇 건이 되나? 그때 띄우는 방식이 띄우기 말고도 회복의 길에서 기대게 되는 것을 둘 이상 들어라.
9. (적용) 아래 Java 코드에서 `product`는 30ms 뒤 값을 주고, `recommendations`는 30초 동안 답하지 않고, `reviews`는 곧바로 예외를 던진다. `render`가 돌려주는 `Page`의 `status`·`recommendations`·`reviewSummary`·`degraded`는 무엇이고 대략 얼마 만에 돌아오나? `product`가 예외를 던지면 어떻게 달라지나? `degraded` 목록이 없으면 운영에서 무엇을 놓치게 되고, `orTimeout`이 지난 뒤 `recommendations`를 부르던 작업은 어떻게 되나?

   ```java
   record Page(int status, String product, List<String> recommendations, String reviewSummary, List<String> degraded) {}

   static final Duration OPTIONAL_TIMEOUT = Duration.ofMillis(100);
   static final ExecutorService executor = Executors.newVirtualThreadPerTaskExecutor();

   static <T> CompletableFuture<T> optional(String name, Supplier<T> call, T substitute, List<String> degraded) {
       return CompletableFuture.supplyAsync(call, executor)
               .orTimeout(OPTIONAL_TIMEOUT.toMillis(), TimeUnit.MILLISECONDS)
               .exceptionally(failure -> {
                   synchronized (degraded) { degraded.add(name); }
                   return substitute;
               });
   }

   static Page render(Supplier<String> product, Supplier<List<String>> recommendations, Supplier<String> reviews) {
       List<String> degraded = new ArrayList<>();
       CompletableFuture<String> productFuture = CompletableFuture.supplyAsync(product, executor);
       CompletableFuture<List<String>> recommendationFuture = optional("추천", recommendations, List.of(), degraded);
       CompletableFuture<String> reviewFuture = optional("리뷰", reviews, "", degraded);
       try {
           String name = productFuture.join();
           return new Page(200, name, recommendationFuture.join(), reviewFuture.join(), degraded);
       } catch (CompletionException failure) {
           return new Page(503, null, List.of(), "", List.of("상품"));
       }
   }
   ```
10. (장애 진단) 서비스의 인스턴스들은 1분마다 설정 저장소에서 라우팅 표를 다시 받는다. 사고 (가): 설정 저장소에 2분 동안 닿지 못하자 전 인스턴스가 요청을 보낼 곳을 잃고 오류를 냈다. 사고 (나): 차단할 계정의 목록을 같은 방식으로 받는 다른 서비스에서는 갱신이 사흘째 실패하고 있었는데 아무 증상이 없다가, 이틀 전에 막은 계정이 여전히 통과한다는 신고가 들어왔다. 두 사고의 원인을 각각 말하라. 갱신이 실패했을 때 인스턴스가 해야 하는 동작과 함께 내보내야 하는 지표는 무엇인가? (나)와 같은 값은 어떻게 다뤄야 하나?

## 복습 기록

| 날짜 | 결과 | 틀린 질문 |
|------|------|-----------|
