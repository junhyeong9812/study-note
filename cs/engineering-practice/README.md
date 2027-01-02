# 엔지니어링 실천 — `cs/engineering-practice/` 커리큘럼

> **생성 문서** — `docs/plans/2026-09-27/cs-fundamentals-roadmap/curriculum.md` §17에서 `scripts/notes/gen_area_readme.py`로 만든다. 직접 고치지 말고 커리큘럼을 고친 뒤 재실행한다.
> 번호 = 권장 학습 순서. 상태: `미작성` · `원고 있음` · `초안(Claude)` · `검수 완료`. ⚠ 깨지면·🔧·📚 세부는 커리큘럼 본문에 있다.
> 현황: 미작성 0 · 원고 있음 0 · 초안(Claude) 25 · 검수 완료 0

> SWEBOK v4의 Requirements·Configuration Management·Process·Management·Professional Practice·Economics KA를 개발자 시점으로 압축. 기존 agile-and-squad·development-standards(4축)·three-virtues가 들어온다.
> 뼈대: SWEBOK v4, SWE@G 9·16·18·23·24장(16·18 `[?]`), DORA, Google eng-practices, ISO/IEC/IEEE 29148.

## 주제 목록

| # | 주제 | 요지 | 등급 | 상태 | 노트 |
|---|---|---|---|---|---|
| 01 | `lifecycle-and-agile` | 개발 수명 주기·애자일·스쿼드 | 필수 | 초안(Claude) | [01-lifecycle-and-agile](01-lifecycle-and-agile/) · [../engineering/agile-and-squad](../engineering/agile-and-squad/) |
| 02 | `requirements-engineering` | 요구 도출·명세·검증·추적 | 권장 | 초안(Claude) | [02-requirements-engineering](02-requirements-engineering/) |
| 03 | `version-control-and-git-internals` | 스냅샷·객체 모델·브랜치·병합 | 필수 | 초안(Claude) | [03-version-control-and-git-internals](03-version-control-and-git-internals/) |
| 04 | `branching-strategies` | git-flow vs trunk-based·피처 플래그 | 필수 | 초안(Claude) | [04-branching-strategies](04-branching-strategies/) |
| 05 | `code-review` | 리뷰의 목적·기준·크기 | 필수 | 초안(Claude) | [05-code-review](05-code-review/) |
| 06 | `ci-cd-pipelines` | 지속적 통합·전달·배포 파이프라인 | 필수 | 초안(Claude) | [06-ci-cd-pipelines](06-ci-cd-pipelines/) |
| 07 | `build-systems-and-reproducibility` | 증분 빌드·캐시·재현 가능 빌드 | 권장 | 초안(Claude) | [07-build-systems-and-reproducibility](07-build-systems-and-reproducibility/) |
| 08 | `container-image-optimization` | 멀티스테이지 빌드, 최소 베이스(distroless·slim·alpine의 musl 함정), 레이어 순서와 빌드 캐시, `.dockerignore`, 이미지 크기가 pull·스케일 아웃·롤백 시간에 주는 영향 | 권장 | 초안(Claude) | [08-container-image-optimization](08-container-image-optimization/) |
| 09 | `dora-metrics` | 배포 빈도·리드 타임·변경 실패율·복구 시간·재작업률 | 권장 | 초안(Claude) | [09-dora-metrics](09-dora-metrics/) |
| 10 | `technical-debt` | 기술부채 4사분면·상환 전략 | 권장 | 초안(Claude) | [10-technical-debt](10-technical-debt/) |
| 11 | `documentation-practices` | 문서 유형(튜토리얼·방법·레퍼런스·설명)·문서 신선도 | 권장 | 초안(Claude) | [11-documentation-practices](11-documentation-practices/) |
| 12 | `estimation-and-planning` | 추정·불확실성 원뿔·계획 | 권장 | 초안(Claude) | [12-estimation-and-planning](12-estimation-and-planning/) |
| 13 | `build-vs-buy-and-adoption` | 직접 만들기 vs SaaS·OSS 도입: 핵심·범용 판별, 총소유비용(운영·온콜 포함), 종료 비용·데이터 반출, 벤더 종속, OSS 건강도(유지보수자·라이선스) | 권장 | 초안(Claude) | [13-build-vs-buy-and-adoption](13-build-vs-buy-and-adoption/) |
| 14 | `quality-standards` | 품질 표준(코드 품질 기준) | 권장 | 초안(Claude) | [14-quality-standards](14-quality-standards/) · [../engineering/development-standards/quality-standards](../engineering/development-standards/quality-standards/) |
| 15 | `security-standards` | 보안 표준(개발 보안 기준) | 권장 | 초안(Claude) | [15-security-standards](15-security-standards/) · [../engineering/development-standards/security-standards](../engineering/development-standards/security-standards/) |
| 16 | `operational-standards` | 운영 표준 | 권장 | 초안(Claude) | [16-operational-standards](16-operational-standards/) · [../engineering/development-standards/operational-standards](../engineering/development-standards/operational-standards/) |
| 17 | `legal-standards` | 법률 표준(개인정보·라이선스 등) | 권장 | 초안(Claude) | [17-legal-standards](17-legal-standards/) · [../engineering/development-standards/legal-standards](../engineering/development-standards/legal-standards/) · [../index.md](../index.md) · [../README.md](../README.md) |
| 18 | `engineering-virtues` | 게으름·조급함·오만 — 개발자 태도 | 심화 | 초안(Claude) | [18-engineering-virtues](18-engineering-virtues/) · [../foundations/three-virtues](../foundations/three-virtues/) |
| 19 | `practice-symptom-index` | 역색인: 머지 지옥, CI 불신, 배포 공포, 리뷰 병목, "이건 왜 이렇게 했지?" | 필수 | 초안(Claude) | [19-practice-symptom-index](19-practice-symptom-index/) |
| 20 | `practice-incidents` | 실사건: Knight Capital(2012-08-01, 수동 배포 누락 서버 + 재사용된 플래그로 45분 4.4억 달러 손실) · Cloudflare WAF 규칙 전역 즉시 배포(2019-07-02 — 알고리즘 관점은 algorithm/43) | 권장 | 초안(Claude) | [20-practice-incidents](20-practice-incidents/) |
| 21 | `debugging-methodology` | 디버깅 방법(읽는 자리: 05 뒤, 06 앞). 결함·감염·실패의 사슬, 재현 → 가설과 예측 → 시험, 둘로 나눠 좁히기(`git bisect`·건너뛰기·가끔만 실패하는 재현), 입력 줄이기(ddmin·1-minimal), 진단의 두 조건과 회귀 테스트, 디버거·로그·추적 가운데 고르기 | 권장 | 초안(Claude) | [21-debugging-methodology](21-debugging-methodology/) |
| 22 | `infrastructure-as-code-and-gitops` | 코드형 인프라와 GitOps(읽는 자리: 08 뒤, 09 앞). 명령과 선언, 설정·상태·실제의 견줌, 상태 파일(묶음·잠금·비밀값)과 드리프트, plan → apply 검토(추측 계획·저장한 계획·replace), 저장소를 정본으로 두고 끌어다 맞추기(OpenGitOps 네 원칙·밀어 넣기와 끌어오기·selfHeal·prune) | 권장 | 초안(Claude) | [22-infrastructure-as-code-and-gitops](22-infrastructure-as-code-and-gitops/) |
| 23 | `ai-assisted-development` | AI 와 함께 개발하기(읽는 자리: 21 뒤). 코딩 에이전트에게 일을 맡기고 확인하는 법 — 병목이 확인하는 쪽으로 옮겨 감(DORA 2024·2025·METR), 작은 단위(설명·인수 조건·고칠 곳), 검증 루프(돌려 볼 검사·증거로 받는 보고·부탁과 강제), 리뷰 부담(만든 쪽이 승인하지 못함·새 의존성), 권한과 비밀값(무시한 파일·환경 변수·작업 트리), 지침 파일 | 권장 | 초안(Claude) | [23-ai-assisted-development](23-ai-assisted-development/) |
| 25 | `release-management-and-versioning` | 릴리스 관리와 버전(읽는 자리: 06 뒤). 내는 쪽의 버전 규칙(SemVer 의 공개 API·낸 판은 고치지 않기·우선순위, CalVer, 빌드 식별자), 태그와 `git describe`, 변경 기록(Keep a Changelog·Conventional Commits), 릴리스 브랜치(자르는 점·체리픽 뒤 다시 시험·지원 기간), 산출물 승격(다이제스트와 움직이는 태그), 되돌리는 단위(릴리스 = 산출물 + 설정, yank·deprecate·retract) | 권장 | 초안(Claude) | [25-release-management-and-versioning](25-release-management-and-versioning/) |
| 26 | `platform-engineering-and-golden-paths` | 플랫폼 엔지니어링과 표준 경로(읽는 자리: 16 뒤). 요청표의 줄과 셀프서비스(백로그 결합·이용률과 기다림), 플랫폼의 정의와 가장 얇은 플랫폼, 표준 경로(의견이 들어 있고 지원받는 길·벗어남의 비용·기본값에 든 표준), 복사하는 템플릿과 참조하는 기본값·카탈로그, 플랫폼을 제품으로(의무와 당김·처음 만들 것), 재는 것(만족·효율·전달·채택) | 권장 | 초안(Claude) | [26-platform-engineering-and-golden-paths](26-platform-engineering-and-golden-paths/) |
