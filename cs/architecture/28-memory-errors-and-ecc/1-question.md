# architecture/28-memory-errors-and-ecc — 질문

## 질문

1. (왜) DRAM의 셀 하나는 무엇과 무엇으로 이루어지고, 비트 하나를 무엇으로 나타내나? 가만히 두면 값이 사라지는 까닭은 무엇이며 그것을 막는 동작은 무엇인가? 그 동작은 회로로 보면 어떤 다른 동작과 같은가? 이 구조에서 "쓴 값과 다른 값이 읽힐" 약점을 세 가지 들어라.

2. (경계) ECC가 있는 서버의 DIMM 하나에서 정정된 오류(CE)가 지난달에는 0건, 이번 달에는 300건 났다. 동료가 "메모리 오류는 우주선 때문에 무작위로 나는 것이고 어차피 고쳐졌으니 그냥 두자"고 말한다. 소프트 오류와 하드 오류의 차이로 이 말을 따져라. 대규모 현장 조사가 알려 준 것 가운데 이 판단에 쓸 것을 둘 들어라. 반대로 "CE가 한 번이라도 나면 바로 바꾼다"는 정책은 무엇이 문제인가?

3. (예측) 아래 코드는 64비트 정수 1000의 비트 하나를 뒤집는다. 세 값이 각각 원래 값과 얼마나 다른지 어림하라(정확한 수가 아니어도 된다). 이런 값이 금액 변수에 들어갔을 때 프로그램은 예외나 형식 오류로 알아챌 수 있는가? 까닭은?

   ```java
   long amount = 1000;
   long a = amount ^ 1L;           // 0번 비트
   long b = amount ^ (1L << 40);   // 40번 비트
   long c = amount ^ (1L << 63);   // 63번 비트
   ```

4. (왜) 두 서버에서 메모리 모듈의 정보를 읽었다. 어느 쪽이 ECC 메모리인가? 남는 비트는 누가, 언제 계산하고 언제 확인하나? 확인한 결과는 세 가지 가운데 하나다. 각각 무엇이며 CE와 UE는 어느 것인가? 이 장치의 용량 비용은 몇 %인가?

   ```text
   서버 가   Total Width: 64 bits   Data Width: 64 bits
   서버 나   Total Width: 72 bits   Data Width: 64 bits
   ```

5. (예측) 아래는 데이터 64비트에 검사 비트 8개를 붙인 72비트 부호의 해독기다. `w[1..71]`은 1비트 오류를 고칠 수 있는 부호이고 `w[0]`은 전체 패리티다. 한 단어에서 비트가 1개 · 2개 · 3개 · 4개 뒤집혔을 때 이 해독기가 돌려줄 수 있는 보고를 각각 예측하라. 3개일 때 생길 수 있는 가장 위험한 결과는 무엇이며 왜 그렇게 되나? 그때 로그에는 무엇이 남나?

   ```java
   static Report decode(boolean[] w) {
       int s = 0;
       boolean par = false;
       for (int p = 0; p < 72; p++) if (w[p]) { s ^= p; par ^= true; }
       if (s == 0 && !par) return Report.NONE;
       if (par) {
           if (s >= 72) return Report.UE;
           w[s] ^= true;
           return Report.CE;
       }
       return Report.UE;
   }
   ```

6. (장애 진단) 코드도 부하도 바뀌지 않았는데 DB 프로세스가 죽었다. 커널 로그와 설정은 아래와 같다(로그는 커널 소스의 꼴로 지은 예시). 무슨 일이 있었나? 커널이 이 프로세스를 죽인 까닭은 무엇인가? 이 설정에서 프로세스는 손상이 검출된 순간에 죽었나, 다른 때에 죽었나? 같은 손상이 "디스크에서 읽어 온 뒤 고치지 않은 파일 페이지"에 났다면 결과는 어떻게 달랐겠는가? 이어서 할 일을 둘 들어라.

   ```text
   Memory failure: 0x1a2b3c: Sending SIGBUS to postgres:4242 due to hardware memory corruption
   Memory failure: 0x1a2b3c: recovery action for dirty LRU page: Recovered

   vm.memory_failure_recovery = 1
   vm.memory_failure_early_kill = 0
   HardwareCorrupted:     4 kB
   ```

7. (계산) 오래 읽히지 않는 메모리에 소프트 오류가 무작위로 떨어진다. 단어는 134,217,728개(2^27)이고 어떤 기간에 오류가 200,000개 떨어진다(예시로 크게 잡은 수). 오류 n개가 단어 m개에 무작위로 떨어질 때 같은 단어에 둘이 모이는 쌍의 기댓값은 약 n² ÷ 2m이다. (가) 그 기간 내내 한 번도 스크러빙하지 않을 때와 (나) 기간을 열로 나눠 그때마다 스크러빙할 때, 2비트 오류가 되는 단어는 각각 몇 개쯤인가? (나)는 (가)의 몇 분의 일이며, 식에 n²이 있는데도 왜 그 비율이 되나? 스크러빙으로 사라지지 않는 오류는 어떤 것인가?

8. (왜) 아래 두 코드를 권한 없는 프로세스가 수백만 번 돌린다. `X`와 `Y`는 같은 뱅크의 서로 다른 행에 있는 주소다. 어느 쪽이 접근하지 않은 다른 행의 비트를 바꿀 수 있나? 다른 쪽은 왜 바꾸지 못하나? `clflush`가 없으면 어떻게 되나? 운영체제의 메모리 보호가 이것을 막지 못하는 까닭과, SECDED ECC가 완전한 방어가 되지 못하는 까닭을 각각 설명하라.

   ```text
   code A:                 code B:
     mov (X), %eax           mov (X), %eax
     mov (Y), %ebx           clflush (X)
     clflush (X)             mfence
     clflush (Y)             jmp B
     mfence
     jmp A
   ```

9. (예측) 아래 코드는 같은 레코드의 같은 비트를 뒤집되 때만 다르다. 두 경우에 저장되는 바이트는 같은가? 저장한 것을 다시 읽어 CRC를 확인하면 (가)와 (나)는 각각 어떤 결과가 나오나? 이 결과로, 검사합이 있는 파일 시스템을 ECC 없는 기계에서 쓸 때 잡히는 손상과 잡히지 않는 손상을 갈라 설명하라. 애플리케이션은 검사합을 어디에서 계산해야 하나?

   ```java
   String record = "{\"account\":\"A-1001\",\"amount\":1000}";

   byte[] a = record.getBytes(UTF_8);
   long crcA = crc(a);
   a[31] ^= 0x08;          // (가)
   store(a, crcA);

   byte[] b = record.getBytes(UTF_8);
   b[31] ^= 0x08;          // (나)
   long crcB = crc(b);
   store(b, crcB);
   ```

10. (연결) 하나뿐인 데이터를 쥔 파일 서버에서 아래를 읽었다. 동료가 "`HardwareCorrupted`가 0이니 이 기계의 메모리에는 오류가 난 적이 없다"고 말한다. 이 말을 판단하라. 이어서, 메모리에서 바뀐 값이 오류도 로그도 없이 디스크까지 가는 길을 넷 들고, 길마다 무엇으로 막거나 줄이는지 적어라.

    ```text
    $ ls /sys/devices/system/edac/mc/
    power  subsystem  uevent
    $ grep HardwareCorrupted /proc/meminfo
    HardwareCorrupted:     0 kB
    ```
