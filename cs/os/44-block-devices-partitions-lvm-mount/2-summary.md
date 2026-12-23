# os/44-block-devices-partitions-lvm-mount — 디스크는 섹터의 배열이고, 파티션과 LVM이 그 배열을 나누고 묶으며, mount가 파일 시스템을 디렉터리 트리의 한 자리에 붙인다 — 정리 (힌트)

## 해결하는 문제

이 주제가 메우는 자리부터 적는다.
[21-files-and-descriptors](../21-files-and-descriptors/2-summary.md)는 경로와 inode를, [22-file-system-implementation](../22-file-system-implementation/2-summary.md)은 "블록 배열 위에 얹은 자료구조"로서의 파일 시스템을, [architecture/16-storage-media-workload](../../architecture/16-storage-media-workload/2-summary.md)는 그 배열을 내주는 매체(HDD · SSD)를 다뤘다. 그런데 그 둘 사이가 비어 있다. 파일 시스템이 올라앉는 "블록 배열"은 디스크 한 대가 아니라 그 일부이거나 여러 대를 묶은 것이고, 만든 파일 시스템은 누군가 디렉터리 트리에 붙여야 경로로 보인다.
여기서는 그 사이의 층을 차례로 정의한다. 블록 장치, 파티션, 볼륨 관리(LVM), 파일 시스템을 만드는 일, mount와 fstab이다. 큐에서 요청의 차례를 정하는 I/O 스케줄러와 디스크의 건강 기록도 같은 자리에서 본다.
뒤로는 [23-crash-consistency-and-journaling](../23-crash-consistency-and-journaling/2-summary.md)(마운트 옵션 `errors=remount-ro`와 fsck)과 [32-raid](../32-raid/2-summary.md)(디스크 여럿으로 고장을 견디기), [28-containers-namespaces-cgroups](../28-containers-namespaces-cgroups/2-summary.md)(프로세스마다 다른 마운트 표)로 넘어간다. 부팅 때 루트를 붙이는 차례는 [39-boot-and-init-systemd](../39-boot-and-init-systemd/2-summary.md)가 다뤘다.

서버에 새 디스크를 한 대 꽂았다. 애플리케이션이 `/data/app.log`에 쓰게 하려면 무엇이 더 있어야 하나. 디스크는 번호 붙은 섹터를 읽고 쓸 뿐이고 `/data`라는 이름을 모른다. 그 사이에 정해야 할 것이 넷 있다.

- 디스크의 어느 구간을 쓸 것인가. 한 대를 통째로 쓰지 않을 수도 있고, 한 대로 모자랄 수도 있다.
- 그 구간에 파일과 디렉터리를 어떤 자료구조로 적을 것인가.
- 그 자료구조를 디렉터리 트리의 어느 경로에서 보이게 할 것인가.
- 재부팅한 뒤에도 같은 장치가 같은 경로에 붙게 하려면 무엇을 적어 둘 것인가.

땅에 빗대면 이렇다. 땅 한 필지(디스크)를 측량해 구획으로 나누고(파티션), 여러 필지를 합쳐 필요한 크기로 다시 나누고(LVM), 그 위에 건물을 짓고(파일 시스템), 건물에 주소를 붙여야(mount) 우편물이 온다. 주소록(fstab)이 없으면 다음 날 집배원은 그 건물을 찾지 못한다. 똑같은 구조다. 아래 표는 층마다 무엇을 주고 그 정보가 어디에 적혀 있는지 보여 준다.

| 층 | 위층에 주는 것 | 정보가 적힌 곳 | 만드는 도구 |
|---|---|---|---|
| 블록 장치 | 번호 붙은 섹터의 배열 | 커널이 장치를 찾아 만든다(`/dev` · `/sys/block`) | 드라이버 |
| 파티션 | 그 배열의 한 구간 | 디스크 앞머리의 파티션 표(GPT · MBR) | `sfdisk` · `parted` |
| LVM | 장치 여럿을 묶어 다시 나눈 가상 장치 | 각 장치 앞머리의 LVM 메타데이터 | `pvcreate` · `vgcreate` · `lvcreate` |
| 파일 시스템 | 이름 · 디렉터리 · 권한이 있는 파일 | 그 장치 안의 슈퍼블록과 inode | `mkfs` |
| mount | 디렉터리 트리 안의 경로 | 커널의 마운트 표(메모리), 부팅용은 `/etc/fstab` | `mount` · systemd |

## 동작·원리

### 블록 장치 — 번호 붙은 섹터의 배열과 그 이름

```text
   write("/data/app.log")
        │
   VFS · 파일 시스템(ext4 · xfs)        파일의 몇 번째 바이트 → 장치의 몇 번째 블록
        │
   device mapper(LVM · dm-crypt)        가상 장치의 섹터 → 아래 장치의 섹터   (없을 수 있다)
        │
   파티션                               구간 안의 섹터 → 디스크 전체에서의 섹터
        │
   블록 층(blk-mq) · I/O 스케줄러       요청을 큐에 넣고 차례를 정한다
        │
   드라이버(NVMe · SCSI)  →  디스크     LBA n 부터 k 섹터를 읽어라 · 써라
```

- *블록 장치*: 고정 크기 블록의 배열로 보이고 아무 위치나 읽고 쓸 수 있는 장치다. `/dev` 아래의 장치 파일로 나타나고, `ls -l`의 첫 글자가 `b`다. 장치 파일의 정체는 이름이 아니라 **major · minor 번호 한 쌍**이다. major가 드라이버를, minor가 그 드라이버 안의 몇 번째 장치인지를 가리킨다(커널 문서 admin-guide/devices).
  - SCSI · SATA 디스크는 첫 16대(`sda` ~ `sdp`)가 major 8이고 디스크마다 minor를 16개씩 쓴다. `sda`가 0, `sdb`가 16이고 그 사이가 파티션이라 파티션은 15개까지다(같은 문서). 그보다 많은 파티션은 major 259("Block Extended Major")에서 번호를 동적으로 받고, NVMe는 디스크와 파티션이 모두 259에서 받는다(아래 실험).
- *섹터*: 블록 장치의 주소 단위다. 커널과 도구는 장치의 크기와 위치를 512바이트 섹터의 수로 센다(`blockdev --getsz`의 설명 "size in 512-byte sectors"). 섹터의 번호를 LBA(logical block address)라 부른다.
  - 장치가 알리는 블록 크기는 둘이다. `logical_block_size`는 장치가 주소로 가리킬 수 있는 가장 작은 단위이고 보통 512바이트다. `physical_block_size`는 장치가 한 번에 원자적으로 쓸 수 있는 가장 작은 단위이고, 4 KB 섹터를 쓰면서 512바이트로 보이게 하는 디스크에서는 더 크다(커널 문서 ABI/stable/sysfs-block). 파티션 도구가 파티션의 시작을 장치가 알린 I/O 단위나 1 MiB 경계에 맞추는 까닭이 여기 있다(sfdisk(8) — 첫 파티션의 기본 시작이 1 MiB). 어긋나면 파일 시스템의 블록 하나가 물리 섹터 둘에 걸친다.
- 이름은 믿을 것이 못 된다. `/dev/sdb` 같은 이름은 커널이 장치를 찾은 차례로 붙는다. fstab(5)는 장치 이름이 "하드웨어를 찾는 차례의 우연"이라 디스크를 더하거나 빼면 바뀔 수 있다고 적고, 그래서 `UUID=`나 `LABEL=`로 적기를 권한다.
  - 파일 시스템의 UUID와 LABEL은 **파일 시스템 안**(슈퍼블록)에 적힌 값이다. `PARTUUID`와 `PARTLABEL`은 **파티션 표**에 적힌 값이다(fstab(5) — GPT에서 지원). 그래서 `mkfs`를 다시 하면 앞의 것이, 파티션 표를 다시 만들면 뒤의 것이 바뀐다.
  - udev가 그 값을 읽어 `/dev/disk/by-uuid/<UUID>` 같은 심볼릭 링크를 만들어 둔다(작성 환경의 udev 규칙 `60-persistent-storage.rules`). 작성 환경의 `/etc/fstab`은 이 경로로 루트를 적는다.

(실험, 리눅스 7.0 · Ubuntu 24.04 · util-linux 2.39.3 · 일반 사용자, 2026-12-24 — `lsblk`에서 loop 장치는 뺐다)

```text
$ lsblk -o NAME,MAJ:MIN,RM,SIZE,RO,TYPE,FSTYPE,MOUNTPOINTS
NAME        MAJ:MIN RM   SIZE RO TYPE FSTYPE   MOUNTPOINTS
nvme0n1     259:0    0 476.9G  0 disk
|-nvme0n1p1 259:1    0     1G  0 part vfat     /boot/efi
`-nvme0n1p2 259:2    0 475.9G  0 part ext4     /
$ cat /sys/block/nvme0n1/size
1000215216
$ cat /sys/block/nvme0n1/nvme0n1p2/start
2203648
$ stat -c '%n dev=%Hd:%Ld' /
/ dev=259:2
```

- `size`는 512바이트 섹터의 수다. 1000215216 × 512 = 512,110,190,592바이트이고 이것이 476.9 GiB다(직접 계산).
- 파티션 `nvme0n1p2`는 디스크의 2203648번 섹터에서 시작한다. 파일 시스템이 "내 0번 블록"이라 부르는 곳이 디스크에서는 그 자리다.
- 루트의 파일에 `stat`을 하면 장치 번호가 259:2로 나온다. [21-files-and-descriptors](../21-files-and-descriptors/2-summary.md)가 적은 대로 inode 번호는 파일 시스템 안에서만 고유하다. 그 "어느 파일 시스템인가"를 가리키는 값이 이 번호다.

### 파티션 — 디스크 한 대를 구간으로 나눈 표

- *파티션*: 디스크의 연속한 한 구간이다. 커널에게는 (시작 섹터, 길이) 한 쌍일 뿐이다. 파티션에 대한 I/O는 섹터 번호에 시작 섹터를 더해 디스크로 내려간다. 구간의 목록은 디스크 앞머리의 *파티션 표*에 적혀 있고, 커널은 디스크를 찾았을 때 그 표를 읽어 파티션마다 블록 장치를 만든다(커널 소스 block/partitions/core.c).
- 표의 형식은 둘이 쓰인다.

```text
  MBR(옛 방식)                          GPT
  ┌──────────────────────────┐          ┌───────────────────────────────────────┐
  │ LBA 0  부트 코드 440바이트│          │ LBA 0   보호용 MBR (종류 0xEE 하나)    │
  │        파티션 칸 4개      │          │ LBA 1   GPT 헤더 (서명 "EFI PART"·CRC) │
  │        서명 0xAA55        │          │ LBA 2~  파티션 칸의 배열               │
  └──────────────────────────┘          │         … 파티션들 …                   │
  칸 하나: 시작 32비트 · 길이 32비트     │ 끝쪽    파티션 칸의 배열(사본)         │
                                        │ 마지막  GPT 헤더(사본)                 │
                                        └───────────────────────────────────────┘
                                        칸 하나: 종류 GUID · 고유 GUID · 시작 64비트 · 끝 64비트 · 이름
```

- MBR의 칸은 시작 섹터와 섹터 수를 32비트로 적는다(커널 소스 include/linux/msdos_partition.h `start_sect` · `nr_sects`). 512바이트 섹터에서 2³² × 512바이트 = 2 TiB가 한계다(직접 계산). 칸도 넷뿐이라 더 나누려면 확장 파티션이라는 우회를 써야 한다(같은 파일의 `DOS_EXTENDED_PARTITION`).
- GPT(GUID Partition Table)의 칸은 시작과 끝을 64비트로 적고, 종류를 가리키는 GUID와 그 파티션 고유의 GUID(= `PARTUUID`), 이름을 함께 적는다(커널 소스 block/partitions/efi.h `gpt_entry`). 헤더에는 헤더 자신의 CRC32와 칸 배열의 CRC32, 사본 헤더의 위치(`alternate_lba`)가 있다(`gpt_header`).
  - 헤더와 칸 배열을 디스크의 끝에 한 벌 더 둔다. 첫 헤더가 깨졌을 때 파티션 도구는 사본으로 표를 읽고 고친다(아래 실험). 커널은 더 조심스럽다. 첫 헤더가 깨졌으면 커널 명령줄에 `gpt`를 주지 않는 한 사본을 보지 않는다. 크기를 잘못 알리는 장치 때문이고, 사본을 쓸지는 사람이 정하게 한 것이다(block/partitions/efi.c `find_valid_gpt`의 주석). 둘 다 읽혔을 때는 서로를 가리키는지와 사본이 디스크의 마지막 섹터에 있는지를 확인해 아니면 경고를 낸다(`compare_gpts`).
  - LBA 0에는 디스크 전체를 종류 `0xEE` 파티션 하나로 적은 *보호용 MBR*을 둔다(efi.h `EFI_PMBR_OSTYPE_EFI_GPT`). GPT를 모르는 옛 도구가 디스크를 "비어 있다"고 보고 덮어쓰지 않게 하는 것이다.
- 종류 GUID는 표지일 뿐이다. "리눅스 파일 시스템" · "LVM" 같은 종류는 도구와 부트 과정이 참고하는 값이고, 커널의 GPT 읽기 코드(efi.c)는 종류에 따라 쓸 수 있는 것을 가르지 않는다(RAID 종류만 따로 표시해 소프트웨어 RAID 드라이버에 알린다). 펌웨어가 읽는 ESP가 그 표지를 쓰는 예다(39번).
- 표를 고친 뒤에는 커널이 다시 읽어야 한다. 커널은 디스크를 찾았을 때 읽은 표를 메모리에 들고 있다. `partprobe`는 "파티션 표가 바뀌었음을 커널에 알리는" 프로그램이다(partprobe(8)).

### 실험: 64 MiB 이미지 파일에 GPT를 만들고 바이트로 읽는다

파티션 도구는 보통 파일에도 그대로 동작한다. 64 MiB 파일에 16 MiB짜리 리눅스 파티션과 나머지를 차지하는 LVM 파티션을 만들고 앞머리를 읽었다.

(실험, util-linux 2.39.3의 `sfdisk` · `xxd`, 2026-12-24 — GUID는 앞 여덟 글자만 남겼고 `sfdisk -d`의 머리 줄은 일부만 두었다)

```text
$ truncate -s 64M disk.img
$ printf 'label: gpt\nsize=16MiB, type=linux, name="data"\ntype=lvm, name="pv"\n' | sfdisk disk.img
$ sfdisk -d disk.img
label: gpt
first-lba: 2048
last-lba: 131038
disk.img1 : start=2048,  size=32768, type=0FC63DAF-…, uuid=2EA18EF8-…, name="data"
disk.img2 : start=34816, size=94208, type=E6D6D379-…, uuid=FBFFA58C-…, name="pv"

$ xxd -s 512 -l 96 disk.img                      # LBA 1 = GPT 헤더
00000200: 4546 4920 5041 5254 0000 0100 5c00 0000  EFI PART....\...
00000210: 4e54 e18a 0000 0000 0100 0000 0000 0000  NT..............
00000220: ffff 0100 0000 0000 0008 0000 0000 0000  ................
00000230: deff 0100 0000 0000 15b5 0ecd 643e b844  ............d>.D
00000240: be3c 2ef6 e0d4 2416 0200 0000 0000 0000  .<....$.........
00000250: 8000 0000 8000 0000 7ae6 96cb 0000 0000  ........z.......
```

- 0x218의 `01`이 이 헤더의 위치(LBA 1), 0x220의 `ffff 0100`이 사본 헤더의 위치(0x1ffff = 131071, 마지막 섹터)다. 리틀 엔디언이다.
- 0x228이 쓸 수 있는 첫 섹터(0x800 = 2048), 0x230이 마지막 섹터(0x1ffde = 131038)다. 0x250은 칸의 수 128과 칸 하나의 크기 128바이트다. 128 × 128바이트 = 32섹터이므로 끝에서 사본 헤더 1섹터와 사본 배열 32섹터를 빼면 131038이 된다(직접 계산).
- 2번 파티션의 종류 `E6D6D379-…`는 커널 소스의 `PARTITION_LINUX_LVM_GUID`와 같은 값이다.
- LBA 0의 446바이트째부터 읽으면 종류 `ee`, 시작 1, 길이 0x1ffff인 칸 하나와 서명 `55aa`가 있다. 보호용 MBR이다.

같은 파일로 고장 둘과 디스크가 커진 경우를 만들었다.

```text
$ dd if=/dev/zero of=broken.img bs=512 seek=1 count=1 conv=notrunc      # LBA 1 을 0 으로
$ sfdisk -l broken.img
The primary GPT table is corrupt, but the backup appears OK, so that will be used.
(파티션 둘이 그대로 나온다)

$ dd if=/dev/zero of=nogpt.img bs=512 seek=131071 count=1 conv=notrunc  # 마지막 섹터까지 0 으로
$ sfdisk -l nogpt.img
Disklabel type: dos
nogpt.img1          1 131071  131071  64M ee GPT

$ truncate -s 128M grown.img                                            # 디스크가 두 배로 커졌다
$ sfdisk -l grown.img
GPT PMBR size mismatch (131071 != 262143) will be corrected by write.
The backup GPT table is not on the end of the device.
```

- 첫 헤더만 깨지면 `sfdisk`는 사본으로 표를 읽는다(커널은 위에 적은 대로 사본을 스스로 쓰지 않으므로, 이 상태로 재부팅하기 전에 도구로 표를 다시 써서 고친다). 둘 다 깨지면 보호용 MBR만 보여, 디스크 전체가 종류 `ee` 파티션 하나로 나온다. 파티션 안의 데이터는 그대로인데 구간의 목록을 잃은 것이다.
- 디스크를 키우면 사본 헤더가 더는 끝에 있지 않다. 클라우드 볼륨을 키운 뒤 커널 로그에 `GPT:Alternate GPT header not at the end of the disk.`가 찍히는 까닭이다(efi.c의 같은 문구). 이 상태에서 `sfdisk -N 2`로 2번 파티션을 끝까지 늘리자 표가 새 끝에 맞춰 다시 쓰였고 2번의 끝이 129023에서 262110으로 바뀌었다. 뒤 실험에서 1번 파티션에 만들어 둔 ext4도 그대로 읽혔다.

### LVM — 장치 여럿을 풀로 묶고 다시 나눈다

파티션은 구간이 고정이다. 뒤에 다른 파티션이 붙어 있으면 늘릴 수 없고, 디스크 한 대를 넘지 못한다. LVM(Logical Volume Manager)은 장치와 파일 시스템 사이에 한 단을 더 넣어 이 둘을 푼다.

```text
   물리 장치        /dev/sdb1            /dev/sdc1
                       │ pvcreate           │ pvcreate
   PV              ┌───────────┐       ┌───────────┐       같은 크기의 조각(PE)으로 나뉜다
                   │PE│PE│PE│PE│       │PE│PE│PE│PE│
                   └───────────┘       └───────────┘
                       └────── vgcreate vg0 ──────┘
   VG  vg0         [ PE 의 풀 : 쓰인 것 · 남은 것 ]
                       │ lvcreate -n data            │ lvcreate -n logs
   LV              /dev/vg0/data                  /dev/vg0/logs       ← 가상 블록 장치. 여기에 mkfs
                   (sdb1 의 PE 4개 + sdc1 의 PE 2개)
```

- LVM의 낱말 셋은 lvm(8)의 정의 그대로다. 물리 장치 하나가 *PV*(physical volume), PV 하나 이상의 모음이 *VG*(volume group), VG에서 떼어 낸 가상 블록 장치가 *LV*(logical volume)다. LV의 블록이 어느 PV의 어디에 놓이는지는 커널의 device mapper가 처리한다(같은 글).
  - *PE*(physical extent): PV를 나누는 고정 크기의 조각이고 할당의 단위다. 크기는 VG를 만들 때 정한다(vgcreate(8) `-s`). lvm2의 기본값은 4 MiB다(lvm2 소스 lib/config/defaults.h `DEFAULT_EXTENT_SIZE` 4096 KB).
  - `pvcreate`는 장치의 512바이트째에 LVM 라벨을, 그 뒤에 VG의 메타데이터(글자로 된 사본)를 쓴다. 기본 설정에서 데이터가 놓이는 첫 PE는 장치의 1 MiB 자리에서 시작한다. PV는 파티션이 아니라 디스크를 통째로 써서 만들 수도 있다(pvcreate(8)).
- *device mapper*: 가상 블록 장치의 섹터 구간마다 "어느 target이 처리하는가"를 적은 표를 커널에 싣는 틀이다. 표의 한 줄은 `시작_섹터 섹터_수 target 인자…` 꼴이다(dmsetup(8) TABLE FORMAT). `linear` target은 그 구간을 다른 장치의 한 구간으로 옮긴다. 커널 문서는 이것을 "논리 볼륨 관리자의 기본 부품"이라 부른다(admin-guide/device-mapper/linear). 암호화(`crypt`) · 스냅샷 · thin도 같은 틀의 target이다.

```text
  # dmsetup table vg0-data          (예시 — 돌리지 않음. 표의 꼴은 dmsetup(8))
  0        16777216 linear 8:17 2048
  16777216  8388608 linear 8:33 2048
```

- 위 표는 12 GiB짜리 LV의 앞 8 GiB(16777216섹터)가 `8:17`(`sdb1`)의 2048번 섹터부터, 뒤 4 GiB가 `8:33`(`sdc1`)의 2048번 섹터부터 놓였다는 뜻이다. LV의 20,000,000번 섹터는 둘째 줄에 들고, `sdc1`의 20,000,000 − 16,777,216 + 2,048 = 3,224,832번 섹터다(직접 계산).
- 이 한 단이 주는 것은 셋이다.
  - **온라인 확장**: `lvextend`가 VG의 남은 PE를 LV에 더한다. 표에 줄이 하나 늘 뿐이라 쓰는 중에 된다. VG가 모자라면 디스크를 더해 `vgextend`한다.
  - **옮기기**: `pvmove`가 쓰인 PE를 다른 PV로 옮긴다. 도중에 끊겨도 인자 없이 다시 실행하면 마지막 체크포인트에서 이어 간다(pvmove(8)). 고장이 의심되는 디스크를 서비스 중에 비울 수 있다.
  - **스냅샷**: 한 시점의 LV를 따로 보이게 한다. 백업을 뜨는 동안 원본은 계속 쓴다(lvcreate(8) `-s`).
- 치르는 것도 있다. 층이 하나 늘고, LV가 여러 PV에 걸치면 그 가운데 한 대만 잃어도 LV가 깨진다. 묶는 것은 중복이 아니다. 고장을 견디는 일은 [32-raid](../32-raid/2-summary.md)의 몫이다.
- 스냅샷은 두 방식이고 가득 찼을 때가 다르다.

| | COW 스냅샷(`lvcreate -s -L 크기`) | thin 스냅샷(thin pool 안) |
|---|---|---|
| 공간 | 만들 때 VG에서 따로 잡는다 | pool의 블록을 원본과 함께 쓴다 |
| 원본에 쓸 때 | 바뀌기 전 덩어리를 스냅샷마다 먼저 복사한다(쓰기 한 번에 복사가 더 든다) | 새 블록에 쓴다 |
| 가득 차면 | 스냅샷이 무효가 되고 오류를 낸다 | pool 전체의 쓰기가 멈춘다 |

- COW 스냅샷의 공간은 원본의 20%면 흔히 충분하다고 lvcreate(8)이 적는다. 다 차면 스냅샷은 "쓸모없어지고 비활성화돼 오류를 돌려준다"(커널 문서 device-mapper/snapshot). 원본은 남는다.
- *thin provisioning*: LV의 블록을 만들 때가 아니라 **쓸 때** pool에서 잡는다. 그래서 LV의 가상 크기가 실제 저장 공간보다 클 수 있다(lvmthin(7)). 10 GiB pool에 100 GiB LV를 만들 수 있다는 뜻이다.
  - pool이 가득 차면 기본 동작은 쓰기를 최대 60초 큐에 쌓아 두고 기다리는 것이고, 그 안에 pool이 늘지 않으면 오류를 돌려준다(lvmthin(7) "Thin Pool Data Exhaustion"). lvmthin(7)은 가득 차기 전에 늘리지 않으면 pool이 망가져 고치기 어렵거나 불가능할 수 있다고 적는다. 자동 확장(`thin_pool_autoextend_threshold`)은 100으로 두면 꺼지고, lvm2 소스의 기본값이 100이다.
- 이 절의 LVM 명령은 돌리지 않았다. 작성 환경에 LVM이 없고 root 권한이 필요하다. 설명은 매뉴얼과 커널 문서를 옮긴 것이다.

### 파일 시스템을 만든다 — 장치에 자료구조를 쓴다

- `mkfs`는 블록 장치에 빈 파일 시스템의 자료구조를 쓴다. 슈퍼블록 · 비트맵 · inode 테이블이 무엇인지는 [22-file-system-implementation](../22-file-system-implementation/2-summary.md)이 다뤘다. 여기서 볼 것은 **장치와 파일 시스템이 따로**라는 점이다.
- 파일 시스템은 자기 크기를 슈퍼블록에 적어 둔다. 아래 장치가 커져도 그 값은 그대로다. 장치를 키운 뒤에는 파일 시스템도 따로 키워야 한다.
  - `resize2fs`는 ext4를 마운트한 채 키울 수 있고, 줄일 때는 마운트를 풀어야 한다. 파티션이나 LV의 크기는 건드리지 않는다(resize2fs(8)).
  - `xfs_growfs`는 반대로 마운트돼 있어야 키울 수 있다(xfs_growfs(8)).
  - 줄일 때는 차례가 뒤집힌다. 파일 시스템을 먼저 줄이고 장치를 줄인다(resize2fs(8)). 거꾸로 하면 파일 시스템의 뒷부분이 잘려 나간다.
  - `lvextend -r`은 LV를 늘린 뒤 파일 시스템에 맞는 명령(`resize2fs` · `xfs_growfs`)까지 불러 준다(lvextend(8) `--resizefs`).
- 무엇이 들어 있는지는 장치의 정해진 자리에 적힌 서명으로 안다. `blkid`와 `lsblk -f`가 그것을 읽어 종류 · UUID · LABEL을 보여 준다(blkid(8)). ext4의 UUID는 `mkfs`가 슈퍼블록에 적은 값이다.
- 지운 블록을 장치에 알리는 일도 이 층의 것이다. SSD와 thin pool은 "이 블록은 이제 안 쓴다"를 알아야 공간을 되찾는다. 마운트 옵션 `discard`는 블록을 놓을 때마다 알리고, `fstrim`은 마운트된 파일 시스템의 안 쓰는 블록을 한꺼번에 알린다. fstrim(8)은 대부분의 서버에 주 1회면 충분하다고 적는다.

### 실험: 마운트하지 않고 파티션 안을 읽고, 장치를 키운다

앞 실험의 이미지에서 1번 파티션의 자리(2048섹터 = 1,048,576바이트)에 ext4를 만들었다. 파일 하나를 넣어 만들고, 마운트 없이 읽었다.

(실험, e2fsprogs 1.47.0 · util-linux 2.39.3, 2026-12-24 — UUID는 앞 여덟 글자만 남겼고 `blkid`의 칸은 일부만 두었다. 둘째 블록의 `dumpe2fs` · `e2fsck` 출력도 해당 줄만 추렸다)

```text
$ mke2fs -q -t ext4 -L data -d seed -E offset=1048576 disk.img 16M
$ blkid -p disk.img
disk.img: PTUUID="cd0eb515-…" PTTYPE="gpt"
$ blkid -p -O 1048576 -S 16777216 disk.img
disk.img: LABEL="data" UUID="dcd81fc4-…" BLOCK_SIZE="4096" TYPE="ext4" USAGE="filesystem"
$ debugfs -R 'cat /hello.txt' 'disk.img?offset=1048576'
hello from partition 1
```

- 장치의 맨 앞에서 보면 파티션 표가, 1,048,576바이트 뒤에서 보면 ext4가 보인다. 파티션이 하는 일은 그 더하기다.
- `sfdisk -d`가 보여 준 파티션의 `uuid=2EA18EF8-…`와 `blkid`가 보여 준 파일 시스템의 `UUID="dcd81fc4-…"`는 다른 값이다. 앞의 것이 `PARTUUID`다.
- 마운트하지 않아도 파일은 읽힌다. 파일 시스템은 장치 위의 자료구조이고, mount는 그것을 경로에 붙이는 별개의 일이다.

```text
$ truncate -s 32M fs.img && mke2fs -q -t ext4 fs.img
$ dumpe2fs -h fs.img | grep '^Block count'
Block count:              8192
$ truncate -s 64M fs.img                     # 장치만 두 배로
$ dumpe2fs -h fs.img | grep '^Block count'
Block count:              8192
$ resize2fs fs.img
The filesystem on fs.img is now 16384 (4k) blocks long.
$ cp fs.img cut.img && truncate -s 48M cut.img && e2fsck -fn cut.img     # 사본의 장치만 줄였다
The filesystem size (according to the superblock) is 16384 blocks
The physical size of the device is 12288 blocks
Either the superblock or the partition table is likely to be corrupt!
```

- 장치를 64 MiB로 키워도 블록 수는 8192(× 4 KiB = 32 MiB)다. `resize2fs`를 돌린 뒤에야 16384가 됐다.
- 장치만 줄이면 파일 시스템이 자기 크기라고 믿는 곳이 장치 밖이 된다.

### mount — 파일 시스템을 디렉터리 트리의 한 자리에 붙인다

```text
   mount 전                       mount("/dev/vg0/data", "/data", "ext4", …) 뒤
   /                               /
   ├── etc                         ├── etc
   └── data   (루트 fs 의 디렉터리)  └── data  ← 여기서부터는 다른 파일 시스템의 뿌리
        └── old.txt                      ├── app.log        (old.txt 는 가려져 보이지 않는다)
                                         └── lost+found
```

- *mount*: `source`가 가리키는 파일 시스템(흔히 장치의 경로)을 `target` 경로에 붙이는 시스템 콜이다. `CAP_SYS_ADMIN`이 필요하다(mount(2)). 붙은 뒤로 그 경로는 그 파일 시스템의 뿌리를 가리키고, 그 디렉터리에 원래 있던 내용은 지워지는 것이 아니라 **가려진다**(mount(8) — "become invisible").
  - 흔한 오해: "마운트는 디스크를 연결하는 일이다." 장치는 이미 커널에 붙어 있다. mount가 하는 일은 이름 공간(디렉터리 트리)에 한 줄을 더하는 것이다. 그래서 장치 없는 파일 시스템(`proc` · `tmpfs`)도 mount한다.
- 지원하는 종류는 `/proc/filesystems`에 있고, 종류마다의 옵션은 `data` 인자의 문자열로 넘어간다(mount(2)).
- 플래그는 두 층에 걸린다(mount(2) "Additional mount flags").
  - **마운트 지점마다**: `nodev` · `noexec` · `nosuid` · `noatime` · `relatime`, 그리고 `ro`.
  - **슈퍼블록마다**(그 파일 시스템의 모든 마운트가 함께 쓴다): `sync` · `dirsync` · `lazytime` 등. `ro`는 여기에도 걸 수 있다. 마운트 지점과 슈퍼블록 가운데 어느 쪽에도 읽기 전용이 걸려 있지 않아야 쓸 수 있다.
  - 접근 시각은 2.6.30부터 `relatime`이 기본이다. atime이 mtime이나 ctime보다 이르거나 같을 때, 또는 하루 넘게 묵었을 때만 고친다(같은 글).
- `mount(2)` 하나가 플래그에 따라 다섯 가지 일을 한다(같은 글). 새 마운트, 다시 마운트(`MS_REMOUNT` — 풀지 않고 옵션만 바꾼다), bind 마운트(`MS_BIND` — 이미 보이는 디렉터리를 다른 경로에도 보이게 한다), 전파 종류 바꾸기, 옮기기(`MS_MOVE`)다.
  - bind 마운트에 `MS_REMOUNT|MS_BIND|MS_RDONLY`를 걸면 **그 경로로만** 읽기 전용이 된다. 같은 파일 시스템의 다른 마운트는 그대로다.
  - 전파(shared · private · slave)는 "이 마운트 아래에서 일어난 mount가 짝이 되는 마운트에도 나타나는가"를 정한다. 마운트 표는 mount namespace마다 따로다(28번). systemd는 부팅 때 모든 마운트를 shared로 바꾼다(mount_namespaces(7)).
- 지금 무엇이 어디에 붙어 있는지는 `/proc/self/mountinfo`가 정본이다. `findmnt`가 이것을 읽는다.

(실험, 리눅스 7.0, 2026-12-24 — 작성 환경의 `/proc/self/mountinfo` 128줄 가운데 둘)

```text
33 2 259:2 / / rw,relatime shared:1 - ext4 /dev/nvme0n1p2 rw
35 30 0:29 / /dev/shm rw,nosuid,nodev shared:4 - tmpfs tmpfs rw,inode64
```

- 칸은 차례로 마운트 ID · 부모 ID · `major:minor` · 그 파일 시스템 안의 어느 디렉터리가 뿌리인가 · 마운트 지점 · **마운트마다의 옵션** · 선택 칸(`shared:1`) · `-` · 종류 · source · **슈퍼블록의 옵션**이다(proc_pid_mountinfo(5)).
- 루트의 `259:2`가 위에서 본 `nvme0n1p2`의 번호다. `tmpfs`는 장치가 없어 major가 0이다.
- 푸는 것은 `umount(2)`다. 그 파일 시스템의 파일이 열려 있거나 어떤 프로세스의 작업 디렉터리가 그 안이면 `EBUSY`로 실패한다(umount(2) · umount(8)). `MNT_DETACH`(`umount -l`)는 트리에서 당장 떼어 내고 실제 해제는 쓰는 곳이 없어질 때로 미룬다. 쓰던 프로세스는 계속 쓰므로 그 상태로 장치를 빼면 데이터를 잃을 수 있다. 쓰는 프로세스는 `fuser -vm <마운트 지점>`으로 찾는다(fuser(1)).

### fstab — 부팅 때 무엇을 어디에 붙일지 적은 표

마운트 표는 커널의 메모리에 있다. 재부팅하면 없다. `/etc/fstab`은 "부팅 때 이것들을 붙여라"를 적은 글자 파일이다.

```text
# <무엇을>                                  <어디에>  <종류> <옵션>           <dump> <fsck 차례>
/dev/disk/by-uuid/<UUID>                    /         ext4   defaults          0      1
UUID=<UUID>                                 /data     ext4   defaults,nofail   0      2
```

- 칸은 여섯이다(fstab(5)). 장치(이름 · `UUID=` · `LABEL=` · `PARTUUID=`), 마운트 지점, 종류, 옵션, dump 여부, fsck의 차례다. 여섯째 칸은 루트가 1, 나머지가 2이고 0이면 검사하지 않는다. systemd는 이 칸을 검사하는가(0인가 아닌가)로만 읽고 차례는 버린다. 루트를 검사한다면 다른 것보다 먼저 한다(systemd-fstab-generator(8)).
- `defaults`는 커널과 파일 시스템의 기본 옵션을 쓴다는 뜻이고, 보통 `rw` · `suid` · `dev` · `exec` · `auto` · `nouser` · `async`다(같은 글).
- systemd를 쓰는 배포판에서 부팅 때 fstab을 읽는 것은 systemd다. 부팅 초기에 `systemd-fstab-generator`가 줄마다 mount 유닛을 만든다(systemd-fstab-generator(8)). 그래서 fstab을 고친 뒤 `systemctl daemon-reload`를 하라고 fstab(5)가 적는다.
  - 로컬 파일 시스템의 mount 유닛은 `local-fs.target`보다 먼저 끝나야 하고, `local-fs.target`이 그 유닛을 **필요로 한다**(`Requires=`). 한 줄이라도 실패하면 `local-fs.target`이 실패하고, 이 타깃의 유닛 파일에는 `OnFailure=emergency.target`이 적혀 있다(작성 환경 systemd 255의 `local-fs.target`). `emergency.target`은 root 로그인을 받는 비상 셸(`emergency.service`)만 띄운다. 데이터 디스크 한 대 때문에 서버가 SSH도 없이 서는 길이다.
  - 옵션 `nofail`을 주면 그 관계가 "원한다"(`Wants=`)로 약해지고 차례 제약도 빠진다. 부팅은 그 마운트를 기다리지 않고, 성공 여부와 상관없이 이어진다(systemd.mount(5)).
  - 마운트 지점 디렉터리가 없으면 systemd의 mount 유닛은 그것을 만들고 붙인다(systemd.mount(5) `Where=`). 손으로 부르는 `mount`는 없는 경로에 붙이지 못한다(mount(2) `ENOENT`).
- 고친 fstab은 재부팅 전에 검사할 수 있다. `findmnt --verify`가 줄마다 장치와 마운트 지점이 있는지 본다.

(실험, util-linux 2.39.3 · 일반 사용자, 2026-12-24 — 시험용 파일에 없는 UUID와 없는 디렉터리를 적었다. 넷 가운데 두 줄과 그 결과만 추렸다)

```text
$ cat fstab.test
UUID=00000000-0000-4000-8000-000000000001   /data      ext4  defaults         0 2
tmpfs                                       /scratch   tmpfs size=64m,nofail  0 0
$ findmnt --verify --tab-file fstab.test
/data
   [E] unreachable on boot required target: No such file or directory
   [E] unreachable on boot required source: UUID=00000000-0000-4000-8000-000000000001
/scratch
   [E] unreachable on boot required target: No such file or directory
```

- 없는 UUID와 없는 마운트 지점을 잡았다. 종료 코드는 1이었다. 일반 사용자로는 장치를 읽지 못해 "적은 종류가 실제와 같은가"는 경고(`cannot detect on-disk filesystem type`)로만 나왔다.

### I/O 스케줄러 — 큐에서 요청의 차례를 정한다

요청을 어떤 차례로 내보내면 헤드가 덜 움직이는가(SCAN · SSTF)와 리눅스의 `none`은 [architecture/16-storage-media-workload](../../architecture/16-storage-media-workload/2-summary.md)가 다뤘다. 여기서는 그 스케줄러가 스택의 어디에 있고 무엇을 고를 수 있는지만 본다.

- 블록 층(blk-mq)에는 큐가 두 단이다. CPU(나 NUMA 노드)마다 있는 소프트웨어 큐와 장치의 하드웨어 큐다. 스케줄러가 붙어 있거나 요청을 합치려 할 때는 소프트웨어 큐를 거치고, 아니면 곧바로 하드웨어 큐로 보낸다. 스케줄러는 그 두 단 사이에서 차례를 정한다. 같은 큐 안의 요청끼리만 다룬다(커널 문서 block/blk-mq).
- 장치마다 따로 고른다. `/sys/block/<장치>/queue/scheduler`를 읽으면 고를 수 있는 이름이 나오고 지금 것이 `[ ]` 안에 있다. 이름을 쓰면 바뀐다(커널 문서 block/switching-sched).

| 이름 | 하는 일 | 맞는 자리 |
|---|---|---|
| `none` | 차례를 바꾸지 않는다 | 위치 비용이 없고 큐가 여럿인 장치(NVMe) |
| `mq-deadline` | 섹터 순으로 묶어 내보내되 요청마다 마감 시각을 둔다(섹터 순만 따르면 먼 자리의 요청이 끝없이 밀린다). 읽기를 먼저 주고, 읽기를 앞세운 횟수를 세어 쓰기가 굶지 않게 한다 | 회전 디스크, 큐가 하나인 장치 |
| `kyber` | 읽기와 동기 쓰기의 목표 지연 둘을 두고 그에 맞춰 요청을 조인다 | 큐가 여럿인 빠른 장치에서 지연을 지키고 싶을 때 |
| `bfq` | 프로세스 · cgroup마다 몫을 나눠 준다. 기본 설정은 처리량보다 지연을 앞세운다 | 대화형 작업의 응답이 중요한 느린 장치 |

- 표의 근거는 커널 문서 block/deadline-iosched(`read_expire` · `writes_starved`) · kyber-iosched · bfq-iosched와 커널 소스 block/Kconfig.iosched의 설명이다("맞는 자리" 열 가운데 `none`과 `mq-deadline`은 아래 기본값에서 미뤄 적었다).
- 공짜가 아니다. bfq 문서는 요청 하나를 다루는 데 드는 시간을 bfq 1.9 µs, mq-deadline 0.7 µs로 적는다(옛 노트북 CPU에서 잰 값). 요청이 초당 수십만 개인 장치에서는 이 값이 처리량의 상한이 된다.
- 커널이 처음 고르는 값은 이렇다. 하드웨어 큐가 하나인 장치는 `mq-deadline`, 여럿이면 `none`이다(커널 소스 block/elevator.c의 주석 "For single queue devices, default to using mq-deadline"). 예외가 둘 있다. 큐가 여럿이라도 태그(요청 번호)를 큐끼리 나눠 쓰는 장치는 `mq-deadline`이고, 드라이버가 기본 스케줄러를 끄면(`BLK_MQ_F_NO_SCHED_BY_DEFAULT`) `none`이다(같은 파일). 작성 환경의 NVMe는 하드웨어 큐가 24개이고 `[none] mq-deadline`이었다(실험, 2026-12-24).

### 디스크 상태 점검 — 장치가 스스로 적는 건강 기록

- *SMART*(Self-Monitoring, Analysis and Reporting Technology): 디스크가 자기 신뢰성을 지켜보고 고장을 예고하며 자가 검사를 돌리게 하는 기능이다. 대부분의 ATA · SCSI 디스크와 SSD에 들어 있고 `smartctl`로 읽는다(smartctl(8)).
- `smartctl -H`의 "실패"는 장치가 이미 고장 났거나 24시간 안의 고장을 스스로 예고한다는 뜻이다(같은 글). 거꾸로 통과는 장치가 스스로 실패를 알리지 않았다는 것뿐이다. ATA에서 이 판정은 장치가 돌려주는 참 · 거짓 값 하나다(같은 글).
- 속성마다 정규화된 값과 임계값이 있다. 값이 임계값 **이하**로 내려가면 그 속성이 실패한 것이다. 종류가 Pre-fail이라는 것만으로는 고장이 임박했다는 뜻이 아니다(같은 글).
- 자가 검사는 `-t short`(보통 10분 안)와 `-t long`이 있다. 서비스 중에 돌릴 수 있지만 장치의 성능이 떨어질 수 있다(같은 글).
- NVMe는 SMART 로그의 "Critical Warning" 바이트로 건강을 알린다(같은 글).
- 무엇을 볼지(재할당 · 보류 섹터)와 RAID · 체크섬과의 관계는 [32-raid](../32-raid/2-summary.md) · [33-data-integrity-checksums](../33-data-integrity-checksums/2-summary.md)에 있다. 느려진 것인지는 [31-os-observability-tools](../31-os-observability-tools/2-summary.md)의 `iostat`으로 본다.
- 이 절의 명령은 돌리지 않았다. 작성 환경에 `smartctl`이 없고 root 권한이 필요하다.

## 쓰이는 자료구조·알고리즘

- **구간 표** — 파티션 표와 device mapper 표는 둘 다 "(시작, 길이) → 대상"의 목록이다. 섹터 번호가 어느 구간에 드는지 찾고 구간의 시작을 뺀 뒤 대상의 시작을 더한다. 구간을 다루는 구조는 [data-structure/30-interval-tree](../../data-structure/30-interval-tree/2-summary.md).
- **간접 참조 한 단** — LV의 조각 → PV의 조각, UUID → 장치 이름. 사이에 표를 한 단 넣으면 아래를 바꿔도 위가 그대로다. 페이지 테이블([10-paging-and-tlb](../10-paging-and-tlb/2-summary.md))과 같은 생각이다.
- **체크섬(CRC32)** — GPT 헤더와 칸 배열의 손상을 알아낸다. 사본이 있어야 알아낸 뒤에 고칠 수 있다. [33-data-integrity-checksums](../33-data-integrity-checksums/2-summary.md).
- **copy-on-write** — 스냅샷은 바뀌는 덩어리만 복사한다. [05-fork-exec-wait](../05-fork-exec-wait/2-summary.md)의 fork가 페이지에 쓰는 것과 같은 기법이다.
- **트리** — 마운트는 부모 ID로 이어진 트리다. 같은 자리에 겹쳐 붙이면 나중 것이 앞의 것의 자식이 된다(proc_pid_mountinfo(5)).
- **정렬 구조와 FIFO** — mq-deadline은 섹터 순 정렬과 마감 시각 순 대기열을 함께 둔다. [architecture/16-storage-media-workload](../../architecture/16-storage-media-workload/2-summary.md)의 3절.

## 적용 — 풀어나가는 법

쉬운 예부터. USB 메모리를 꽂으면 데스크톱이 알아서 `/media/…`에 붙여 준다. 장치가 나타나고(블록 장치), 그 안의 파티션과 파일 시스템을 알아보고(서명), 경로에 붙인다(mount). 서버에서도 같은 구조다. 다만 자동으로 해 주는 것이 없고, 재부팅 뒤에도 같아야 하고, 쓰는 중에 늘려야 한다. 아래 명령은 root가 필요해 돌리지 않았다. 시작은 늘 지금의 모습을 읽는 것이다. `lsblk -f`가 장치 → 파티션 → LV의 트리와 파일 시스템을, `findmnt -T <경로>`가 그 경로가 속한 마운트를 보여 준다.

### 1. 새 디스크를 `/data`로 — 층을 아래에서부터 쌓는다

```bash
sfdisk /dev/sdb <<< 'label: gpt
type=lvm'                                 # 파티션 표와 파티션 하나
pvcreate /dev/sdb1                        # LVM 이 쓰는 장치로 표시
vgcreate vg0 /dev/sdb1                    # PV 를 풀로 묶는다
lvcreate -n data -L 100G vg0              # 풀에서 100 GiB 를 떼어 가상 장치로
mkfs.ext4 -L data /dev/vg0/data           # 그 위에 파일 시스템
mkdir -p /data
mount /dev/vg0/data /data
```

- 스크립트에서는 `/dev/mapper/vg0-data`가 아니라 `/dev/vg0/data` 꼴을 쓴다. lvm(8)은 `/dev/mapper`의 이름이 내부용이고 꼴이 바뀔 수 있다고 적는다.
- VG를 다 쓰지 않고 남겨 둔다. 남은 PE가 있어야 뒤에 LV를 늘리고 스냅샷을 만든다.

### 2. 재부팅 뒤에도 붙게 한다 — 그리고 재부팅 전에 확인한다

```bash
blkid /dev/vg0/data                       # UUID 를 읽는다
echo 'UUID=<그 값>  /data  ext4  defaults,nofail  0 2' >> /etc/fstab
findmnt --verify                          # 줄마다 장치와 마운트 지점을 검사한다
systemctl daemon-reload                   # systemd 가 fstab 을 다시 읽게 한다
umount /data && mount /data               # fstab 의 줄만으로 붙는지 본다
```

- `nofail`을 줄지는 그 데이터 없이 서버가 떠도 되는가로 정한다. 주면 부팅은 되지만 애플리케이션이 빈 `/data`(루트 파일 시스템의 디렉터리)에 쓰기 시작할 수 있다. 서비스의 유닛에 `RequiresMountsFor=/data`를 걸어 마운트가 없으면 서비스가 뜨지 않게 한다(systemd.unit(5) — 유닛의 의존은 [45-linux-service-management](../45-linux-service-management/2-summary.md)).

## 장애 시나리오와 대처

### 1. fstab 한 줄 때문에 서버가 비상 셸에서 멈춘다

- **현상**: 재부팅한 서버가 올라오지 않는다. SSH가 안 된다.
- **보이는 형태**: 콘솔이 root 암호를 묻는 비상 셸에 서 있다. 그 전에 어떤 장치를 기다리는 작업이 오래 걸리다 실패한다. 원격에서는 "부팅이 안 된다"로만 보인다.
- **원인**: fstab에 적힌 장치가 없다. 디스크를 뗐거나, `mkfs`를 다시 해 UUID가 바뀌었거나, 줄에 오타가 있다. 그 줄에 `nofail`이 없어 mount 유닛이 `local-fs.target`의 필수 조건이 됐고, 타깃이 실패해 `emergency.target`으로 넘어갔다.
- **대처**: 콘솔에서 그 줄을 주석으로 막거나 고치고 재부팅한다. 없어도 부팅돼야 하는 데이터 디스크에는 `nofail`을 준다. fstab을 고친 날에는 재부팅 전에 `findmnt --verify`와 `mount -a`로 확인한다.

### 2. 디스크를 더했더니 다른 디스크가 `/data`에 붙었다

- **현상**: 디스크를 한 대 더하고 재부팅했더니 `/data`가 비어 있거나 엉뚱한 내용이다.
- **보이는 형태**: 애플리케이션이 `No such file or directory`를 내거나 빈 상태로 새로 시작한다. `lsblk`를 보면 어제의 `sdb`가 오늘은 `sdc`다.
- **원인**: fstab에 `/dev/sdb1`처럼 이름으로 적었다. 이름은 커널이 장치를 찾은 차례로 붙으므로 디스크가 늘면 밀린다.
- **대처**: fstab과 스크립트에는 `UUID=`나 `LABEL=`, LV라면 `/dev/vg0/data`를 쓴다. 이 셋은 내용이나 메타데이터에 적힌 값이라 꽂는 자리와 차례에 따라 바뀌지 않는다.

### 3. 마운트가 안 된 채 쓴 데이터가 루트를 채우고, 마운트하자 "사라졌다"

- **현상**: 루트 파일 시스템이 갑자기 찼다. 또는 `/data`를 마운트하고 나니 어제 쓴 파일이 없다.
- **보이는 형태**: `No space left on device`가 `/data` 아래의 쓰기에서 난다. `df /data`의 장치가 루트의 장치다. 마운트한 뒤에는 `du`로 세어도 루트의 쓰인 양이 맞지 않는다.
- **원인**: `/data`의 마운트가 실패했거나(`nofail`) 아직 안 됐는데 애플리케이션이 그 디렉터리에 썼다. 그 파일은 루트 파일 시스템에 있다. 나중에 마운트하면 그 디렉터리의 내용은 가려져 보이지 않고 공간만 차지한다.
- **대처**: `findmnt -T <경로>`로 어디에 쓰이고 있는지 확인한다. 가려진 파일은 마운트를 풀어야 보인다. 풀 수 없으면 루트를 다른 자리에 bind 마운트해 그 아래로 본다. 서비스가 마운트를 필수 조건으로 삼게 한다.

### 4. 볼륨을 늘렸는데 `df`가 그대로다

- **현상**: 클라우드 볼륨을 키우거나 `lvextend`를 했는데 여유 공간이 늘지 않는다.
- **보이는 형태**: `lsblk`의 크기는 늘었고 `df`의 크기는 옛 값이다. 쓰기는 여전히 `No space left on device`다.
- **원인**: 층 가운데 하나만 키웠다. 디스크는 컸는데 파티션이 그대로이거나, LV는 컸는데 파일 시스템이 그대로다. 파일 시스템의 크기는 슈퍼블록의 값이다.
- **대처**: `lsblk`로 아래에서부터 크기를 읽어 어느 층에서 멈췄는지 찾는다. 그 층부터 위로 키운다. 차례는 파티션(표의 끝 값) → PV(`pvresize`) → LV(`lvextend -r -L +50G vg0/data`가 파일 시스템까지 키운다)이고, VG가 모자라면 디스크를 더해 `vgextend`한다. LVM이 없으면 파티션 다음이 `resize2fs` · `xfs_growfs`다. 디스크를 키운 뒤 GPT 경고가 나오면 파티션 도구가 사본 헤더를 끝으로 옮기게 한다.

### 5. 스냅샷이나 thin pool이 가득 찼다

- **현상**: 백업용 스냅샷이 읽히지 않는다. 또는 thin LV 위의 서비스들이 한꺼번에 쓰기에서 멈춘다.
- **보이는 형태**: COW 스냅샷은 읽기가 오류로 돌아온다. thin pool은 `lvs`의 Data%가 100이고, 그 위의 쓰기가 한동안(기본 60초) 멈췄다가 오류로 돌아온다.
- **원인**: 스냅샷을 만든 뒤 원본에 쓴 양이 COW 공간을 넘었다. thin은 가상 크기의 합이 pool보다 큰데 실제로 그만큼 썼다. 지운 파일의 블록을 `discard`로 돌려주지 않아 pool에서는 계속 쓰인 것으로 남았을 수도 있다.
- **대처**: 스냅샷은 백업이 끝나면 지운다. 오래 둘 것이면 사용률을 감시해 `lvextend`한다. thin pool은 자동 확장을 켜고(임계값을 100 아래로) VG에 여유를 남기며, Data%에 알림을 건다. 주기로 `fstrim`을 돌린다.

## 핵심 문장

- 블록 장치는 번호 붙은 섹터의 배열이다. 정체는 major · minor 번호이고 `/dev/sdb` 같은 이름은 찾은 차례라서 바뀐다.
- 파티션은 디스크의 한 구간이고 그 목록이 파티션 표다. GPT는 헤더와 칸 배열을 디스크의 앞과 끝에 두 벌 두고 CRC로 확인한다. 표를 잃어도 데이터는 그대로다.
- LVM은 장치를 조각(PE)의 풀로 묶고 device mapper의 구간 표로 가상 장치를 만든다. 쓰는 중에 늘리고 옮길 수 있지만 묶는 것이 중복은 아니다.
- 장치의 크기와 파일 시스템의 크기는 따로다. 늘릴 때는 아래층부터, 줄일 때는 위층부터 한다.
- mount는 파일 시스템을 디렉터리 트리의 한 경로에 붙이는 일이고, 그 자리에 있던 내용은 가려진다. 마운트 표는 메모리에 있어서 부팅 때의 것은 fstab에 UUID로 적는다.
- fstab의 한 줄이 실패하면 `nofail`이 없는 한 부팅이 비상 셸로 간다. 고친 뒤에는 재부팅 전에 `findmnt --verify`로 확인한다.

## 관련 주제·근거

- 선행
  - [21-files-and-descriptors](../21-files-and-descriptors/2-summary.md) — 경로 · inode · 장치 번호 · [architecture/16-storage-media-workload](../../architecture/16-storage-media-workload/2-summary.md) — 매체의 비용 모델과 요청 정렬
  - [22-file-system-implementation](../22-file-system-implementation/2-summary.md) — 슈퍼블록 · inode · VFS · [40-users-permissions-and-capabilities](../40-users-permissions-and-capabilities/2-summary.md) — `CAP_SYS_ADMIN` · `nosuid`가 막는 것
- 후속 · 연결
  - [23-crash-consistency-and-journaling](../23-crash-consistency-and-journaling/2-summary.md) — fsck · `errors=remount-ro` · [24-fsync-and-durability](../24-fsync-and-durability/2-summary.md) — 장치의 쓰기 캐시
  - [32-raid](../32-raid/2-summary.md) — 디스크 여럿으로 고장 견디기 · [33-data-integrity-checksums](../33-data-integrity-checksums/2-summary.md) — SMART가 보지 못하는 조용한 손상
  - [28-containers-namespaces-cgroups](../28-containers-namespaces-cgroups/2-summary.md) — mount namespace · [39-boot-and-init-systemd](../39-boot-and-init-systemd/2-summary.md) — ESP와 루트를 붙이는 차례 · [45-linux-service-management](../45-linux-service-management/2-summary.md) — 유닛의 의존
  - [31-os-observability-tools](../31-os-observability-tools/2-summary.md) — `iostat` · [37-os-symptom-index](../37-os-symptom-index/2-summary.md) — `ENOSPC` · `EROFS` · `EIO`의 색인
- 매뉴얼(man7.org — man-pages 6.20 · util-linux · lvm2 · e2fsprogs · systemd의 2026-12-24 판)
  - mount(2) — 다섯 가지 동작 · 플래그의 두 층 · `relatime` <https://man7.org/linux/man-pages/man2/mount.2.html> · umount(2) — `EBUSY` · `MNT_DETACH` · mount(8) — 가려지는 내용 · `discard`
  - proc_pid_mountinfo(5) — 칸의 뜻 <https://man7.org/linux/man-pages/man5/proc_pid_mountinfo.5.html> · mount_namespaces(7) — 전파 종류와 systemd의 shared
  - fstab(5) — 여섯 칸 · `UUID=` 권장 · `defaults` <https://man7.org/linux/man-pages/man5/fstab.5.html> · systemd.mount(5) — `nofail` · `local-fs.target`과의 의존 · systemd-fstab-generator(8)
  - lvm(8) — PV · VG · LV의 정의 · `/dev/VG/LV` 이름 <https://man7.org/linux/man-pages/man8/lvm.8.html> · pvcreate(8) · vgcreate(8) · lvcreate(8)(`-s`) · lvextend(8)(`-r`) · pvmove(8) · lvmthin(7) <https://man7.org/linux/man-pages/man7/lvmthin.7.html> · dmsetup(8)(표의 꼴)
  - resize2fs(8) · xfs_growfs(8) · blkid(8) · lsblk(8) · findmnt(8)(`--verify`) · fstrim(8) · partprobe(8) · sfdisk(8) · blockdev(8) · systemd.unit(5) · fuser(1) · smartctl(8)(smartmontools 저장소의 `src/smartctl.8.in` <https://github.com/smartmontools/smartmontools>)
- 커널 문서와 소스(태그 v7.0) <https://github.com/torvalds/linux/tree/v7.0>
  - Documentation/admin-guide/devices.txt(major 8 · 259) <https://docs.kernel.org/admin-guide/devices.html> · Documentation/ABI/stable/sysfs-block(`logical_block_size` · `physical_block_size` · `scheduler`)
  - block/partitions/efi.h · efi.c(GPT 헤더와 칸의 구조 · 사본 검사 · 경고 문구) · core.c · include/linux/msdos_partition.h(MBR 칸) · block/elevator.c · block/Kconfig.iosched
  - admin-guide/device-mapper/linear · snapshot · thin-provisioning <https://docs.kernel.org/admin-guide/device-mapper/index.html>
  - block/blk-mq · switching-sched · deadline-iosched · kyber-iosched · bfq-iosched <https://docs.kernel.org/block/index.html>
- lvm2 소스 lib/config/defaults.h(`DEFAULT_EXTENT_SIZE` · `DEFAULT_THIN_POOL_AUTOEXTEND_THRESHOLD` — main 가지, 2026-12-24) <https://github.com/lvmteam/lvm2> · 교재: OSTEP 39장 "Files and Directories" <https://pages.cs.wisc.edu/~remzi/OSTEP/>
- 실험 목록(리눅스 7.0, Ubuntu 24.04, x86-64, 일반 사용자, sudo 없이, 2026-12-24)
  - `lsblk` · `/sys/block` · `stat`으로 장치 번호와 섹터 수 읽기 · `/proc/self/mountinfo` 읽기 · NVMe의 스케줄러와 하드웨어 큐 수 · 설치된 `local-fs.target` 유닛 파일 읽기
  - 64 MiB 이미지에 `sfdisk`로 GPT 만들기 · `xxd`로 헤더와 보호용 MBR 읽기 · 첫 헤더와 사본 헤더를 지운 뒤의 `sfdisk -l` · 이미지를 128 MiB로 키운 뒤의 경고와 파티션 늘리기
  - 파티션 자리에 `mke2fs -E offset=`으로 ext4 만들기 · `blkid -p -O` · `debugfs`로 마운트 없이 읽기 · `truncate`와 `resize2fs` · `e2fsck -fn` · 시험용 fstab에 `findmnt --verify --tab-file`
  - 돌리지 않은 것: `mount` · `umount`(root가 필요하고 일반 사용자의 user namespace도 작성 환경에서 막혀 있다), LVM 명령 전부와 `dmsetup`(LVM이 설치돼 있지 않다), `smartctl`, 스케줄러 바꾸기, fstab 오류로 비상 셸에 들어가는 부팅, `partprobe`. 이것들은 매뉴얼과 커널 문서의 설명을 옮겼다
