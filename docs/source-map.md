# 원본 지도

작업하는 데에 필요한 주요정보를 원본과 함께 한곳에 모은 지도예요. 고칠 때는 **원본만** 고치고, 다른 곳에는 링크만 남겨요. AI 세션을 시작할 때도 이 파일을 먼저 읽게 해 주세요.

- 마지막 점검: 2026-12-09 · 점검한 사람: 디자이너
- 비밀번호·키는 절대 적지 않아요.
- 정해진 결정과 바뀐 결정은 [결정 로그](decision-log.md)에 있어요.

## A. 정보별 원본 표

- **담당자**: 그 정보를 최종 확인하는 한 사람이에요.
- **사본 상태**
  - **참고용**: 원본을 보여주기만 하고 따로 고치지 않아요.
  - **멈춤**: 예전 사본이라 더 이상 고치지 않아요.
  - **임시**: 원본이 생기면 정리해요.
- 원본 칸의 **(예정)**은 아직 만들지 않은 원본이에요. 만들 때까지는 사본 칸의 자료를 봐요.

| 분류 | 정보 | 원본 | 사본·참고 | 사본 상태 | 담당자 | 비고 |
|---|---|---|---|---|---|---|
| **기획·결정** | 정해진 결정 | [결정 로그](decision-log.md) | | | 디자이너 | 결정마다 고칠 문서를 결정 로그에 표시 |
| | 정책 미정 안건 | [개발 저장소 policy 문서 안건 표](https://github.com/leejss/kkokkio-ios/blob/main/docs/policy.md) | [노션 정책 확인 필요 목록](https://app.notion.com/p/41efd36a5ae78139b523d8d7e86529c7) | 멈춤 | 개발자 | 결정 로그 D-20 (2026-12-14) |
| | 출시 후 운영 목표·지표 | [운영 목표](operating-goals.md) | [개발 저장소 AnalyticsService (이벤트 이름)](https://github.com/leejss/kkokkio-ios) | 참고용 | 확인 필요 | • 북극성·입력 지표 확정 (2026-12-24, D-66·D-67)<br>• 이벤트 이름의 원본은 개발 저장소 |
| | 개발자 기획 문서 | [leejss/kkokkio-docs](https://github.com/leejss/kkokkio-docs) | | | 개발자 | • 디자이너가 볼 것: product, glossary, features<br>• 나머지는 작성 중 (2026-12-24) |
| | 일정 | [노션 일정](https://app.notion.com/p/3fffd36a5ae7802ebd83c9554c923d89) | | | 디자이너 | |
| **디자인** | 화면 디자인 | [Figma › Design v.07](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration) | • 예전 페이지 v.03–v.05<br>• [신고·차단 프로토타입](https://claude.ai/artifact/9fBRWKFkc2Q3qVTLCVPgyF) | • 멈춤 (예전 페이지)<br>• 참고용 (프로토타입) | 디자이너 | 옛 화면은 페이지 복사 말고 Figma 버전 기록으로 남기기 |
| | 디자인 시스템 | • [이 저장소 main](https://github.com/backtoooth/Kkokkio_design_system)<br>• [DESIGN.md](../DESIGN.md) | [컴포넌트 스펙 아티팩트](https://claude.ai/artifact/8ZxFYEee8WkZqe2PWbvWfn) | 참고용 | 디자이너 | |
| | 홍보 방향 | [홍보 방향](promotion.md) | | | 디자이너 | • 타겟·메시지·채널(웹사이트, 인스타그램, 스레드)·피드백 창구<br>• 채널마다 다시 적지 않고 이 문서 링크<br>• 결정 로그 D-49~D-64<br>• 웹사이트 카피 원본은 Figma 웹 카피 프레임 |
| | 용어·문구 | [용어집](glossary.md) | [UX 라이팅 스킬](../.claude/skills/kkokkio-ux-writing/SKILL.md) | 참고용 | 디자이너 | • 용어를 바꿀 땐 결정 로그에 먼저<br>• 스킬은 용어집을 읽기만 함 |
| **모션** | 모션 시스템 | [모션 저장소 `ui/`](https://github.com/backtoooth/kkokkio_motion/tree/main/ui) 폴더별 README (값 표 + SwiftUI 코드) | • [노션 모션 핸드오프](https://app.notion.com/p/428fd36a5ae7800d80b4fa09530f2049) (영상)<br>• [노션 모션 토큰](https://app.notion.com/p/428fd36a5ae781daa13cc11222a3dddd)<br>• [v7 프로토타입](https://claude.ai/artifact/BWjqV85ut2kfgy6FooaUYM)<br>• [모션 목록](https://claude.ai/artifact/VHMB7bCE9aNw25TYajg26N) | 참고용 | 디자이너 | • AI가 읽고 구현하도록 값과 코드로 설명<br>• 영상은 느낌 확인용 |
| | 캐릭터 애니메이션 | [모션 저장소 `rive/`](https://github.com/backtoooth/kkokkio_motion/tree/main/rive) | • [구글 드라이브](https://drive.google.com/drive/folders/1uHt8ekh3S8qHEOxNDe168Myn2qtPHL0Z) (전달용)<br>• Rive 에디터 작업본<br>• 앱 안 파일 | 참고용 | 디자이너 | • 앱 안 파일 교체는 개발자<br>• 입력값·상태는 riv 파일 안이 기준<br>• 결정 로그 D-65 |
| **개발** | 기능 동작·화면 규칙 | [개발 저장소 spec 문서](https://github.com/leejss/kkokkio-ios/blob/main/docs/spec.md) | [노션 기능 리스트](https://app.notion.com/p/406fd36a5ae780c79e4cf677af6bfb25) | 멈춤 (10/27 이후) | 개발자 | 고칠 게 있으면 개발자에게 요청 |
| | 서버·환경 설정 | [개발 저장소 infrastructure 문서](https://github.com/leejss/kkokkio-ios/blob/main/docs/infrastructure.md) | | | 개발자 | 비밀번호·키는 비밀번호 관리 도구에만 |
| **검수** | 디자인 QA | (예정) 구글 시트 | • [노션 디자인 QA 이슈 로그](https://app.notion.com/p/42afd36a5ae781c388faccf8f514629b)<br>• [노션 화면별 디자인 QA](https://app.notion.com/p/42afd36a5ae78161a1f4de3e0e681925)<br>• [개발 저장소 design-qa 화면 매핑](https://github.com/leejss/kkokkio-ios/blob/main/docs/design-qa.md) | • 임시 (노션 2개)<br>• 참고용 (design-qa) | 디자이너 | • 기록은 디자이너, 고치는 건 개발자<br>• 시트로 옮긴 날부터 노션은 멈춤 |
| | 버그·요청 이슈 | [leejss/kkokkio-docs 이슈](https://github.com/leejss/kkokkio-docs/issues) | • [이슈 템플릿](https://github.com/leejss/kkokkio-docs/blob/main/.github/ISSUE_TEMPLATE/bug_report.md)<br>• [이슈 등록 스킬](../.claude/skills/kkokkio-issue/SKILL.md) | 참고용 | 확인 필요 | • 등록은 누구나, 고치는 건 개발자<br>• 본문 칸은 템플릿이 원본, 스킬은 읽기만 함<br>• 결정 로그 D-45 |

## B. 현재 버전표

빌드가 올라가거나 기준 파일이 바뀌면 이 표부터 고쳐요. '확인 필요'는 아직 기록으로 확인하지 못한 값이에요.

| 대상 | 현재 기준 | 위치 | 마지막 확인 | 확인 필요 |
|---|---|---|---|---|
| 앱 빌드 | • **꼬끼오 1.0 (7)**: 2026-12-16 App Store 심사 통과·출시<br>• 꼬끼오DEV 1.0 (29)<br>• 첫 심사 1.0 (16)은 신고·차단 기능이 없어 반려 | • App Store<br>• TestFlight<br>• App Store Connect | 12/17 | |
| Figma 기준 페이지 | • Design v.07<br>• 버전 기록 `꼬끼오 DEV 1.0(29) / 꼬끼오 1.0(7) 2차 심사제출` | [Kkokkio](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio) | 12/14 | • 신고·차단 화면은 [신고 플로우 섹션](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio?node-id=2227-18696)에 있음 (RPT·BLK·DEL, 사진 메뉴 HOME-06)<br>• 내 사진 삭제 메뉴는 [HOME-06-003](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio?node-id=2302-11510)과 [HOME-06-004](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio?node-id=2306-11554) 두 화면 (12/14 HOME-06-002에서 번호 바꿈) |
| 디자인 시스템 | • v.03<br>• 컴포넌트 48개<br>• [최근 변경](https://github.com/backtoooth/Kkokkio_design_system/commit/7794285) | [이 저장소 main](https://github.com/backtoooth/Kkokkio_design_system) | 12/09 | |
| 모션 프로토타입 | v7 | [모션 저장소 `ui/day-flow`](https://github.com/backtoooth/kkokkio_motion/tree/main/ui/day-flow) | 12/23 | |
| 홈 꼬끼 | `kk_kkokki_v04.riv` (상태 0–4) | • [모션 저장소 `rive/kkokki`](https://github.com/backtoooth/kkokkio_motion/tree/main/rive/kkokki)<br>• 앱 사용 중 | 12/23 | |
| 미션 시작 꼬끼 | `wake-mission-start.riv` (앱, 12/05) | • [개발 저장소](https://github.com/leejss/kkokkio-ios/tree/main/kkokkio/Resources/Rive)<br>• 예전 이름 `kk_mission_start_v01.riv`: [모션 저장소 `rive/mission-start`](https://github.com/backtoooth/kkokkio_motion/tree/main/rive/mission-start) · 드라이브 · Rive 에디터 (세 파일 내용은 같음) | 12/23 | 드라이브·모션 저장소의 파일 이름 정리 (결정 로그 D-43) |
| 온보딩 꼬끼 | • `kk_kkokki_onboarding_v02.riv`<br>• 디자이너가 고른 최종본 (12/01 11:41 작업) | • [모션 저장소 `rive/onboarding`](https://github.com/backtoooth/kkokkio_motion/tree/main/rive/onboarding)<br>• 드라이브 `rive 파일 › v04`<br>• Rive 에디터 `kk-kkokki-onboarding-v02` | 12/23 | 디자이너는 Rive로 바꿨다고 확인했지만, 개발 저장소 main(12/11 기준)은 아직 Lottie(`kkokki_background.json`, `kkokki_character.json`)를 써요. 다른 브랜치에 있는지, 언제 들어가는지 확인 필요 |
| 기능 스펙 | • [spec 문서](https://github.com/leejss/kkokkio-ios/blob/main/docs/spec.md)<br>• [최근 변경](https://github.com/leejss/kkokkio-ios/commit/101b8c6) | [개발 저장소](https://github.com/leejss/kkokkio-ios) | 12/06 | |

## C. 이름·표기 규칙

파일·번호·기록의 이름 규칙이에요. 서비스·캐릭터·호칭·말투·그룹 같은 **용어**는 [용어집](glossary.md)에 있어요.

| 대상 | 규칙 | 예시 | 상태 | 근거 |
|---|---|---|---|---|
| Rive 파일 | `kk_대상_v두자리.riv` (온보딩만 하이픈) | `kk_mission_start_v01.riv` | 유효 | |
| 화면 번호 | 영역-화면-상태 | • HOME-02-001<br>• SET-05-003 | 유효 | |
| GitHub 이슈 | • 제목: `[기능 이름] 어디서 무엇이 안 되는지`<br>• 종류는 라벨(`bug` 등)로 구분 | [초대 링크] 앱 미설치자가 초대 웹페이지에서 App Store로 이동할 수 없음 | 유효 | D-45 |
| Figma 버전 저장 | • 제목: '버전 (빌드) · 단계'<br>• 설명: 무엇·기준·링크·남은 것 | 1.0 (16) · 심사제출 | 확인 필요 | |
| 커밋 메시지 | • 앞에 작업 종류<br>• 뒤에 한국어 설명 | • docs: …<br>• feat: … | 유효 | |
| 브랜치 이름 | • `작업종류/짧은-설명`<br>• 작업 종류는 커밋 메시지 규칙과 같게(`docs`, `feat`, `fix`)<br>• 영어 소문자, 단어 사이는 하이픈<br>• 클라우드 세션을 포함해 모든 브랜치에 적용 | • docs/issue-rules<br>• fix/appstore-button | 유효 | D-46, D-62 |

## D. 계정·서비스 소유표

비밀번호·API 키는 이 파일에 적지 않아요. 위치 칸에는 항상 "비밀번호 관리 도구"만 써요.

| 서비스 | 용도 | 소유자 | 함께 쓰는 사람 | 비밀번호 위치 |
|---|---|---|---|---|
| GitHub backtoooth | • 디자인 시스템 저장소<br>• 모션 저장소 | 디자이너 | 개발자(읽기) | 비밀번호 관리 도구 |
| GitHub leejss | • iOS 저장소<br>• 백엔드 저장소<br>• 초대 웹 저장소 | 개발자 | 디자이너(읽기) | 비밀번호 관리 도구 |
| Figma | Kkokkio_01_Exploration | 디자이너 | 개발자 | 비밀번호 관리 도구 |
| Notion | 사이드 프로젝트 | 디자이너 | 개발자 | 비밀번호 관리 도구 |
| Rive | backtooth 워크스페이스 | 디자이너 | | 비밀번호 관리 도구 |
| Google Drive | [riv 파일 공유 드라이브](https://drive.google.com/drive/folders/1uHt8ekh3S8qHEOxNDe168Myn2qtPHL0Z) | 디자이너 | | 비밀번호 관리 도구 |
| • Apple Developer<br>• App Store Connect | • 앱 서명<br>• 심사<br>• TestFlight | 확인 필요 | 확인 필요 | 비밀번호 관리 도구 |
| Supabase | 로그인 | 개발자 (확인 필요) | | 비밀번호 관리 도구 |
| Cloudflare (Workers·R2) | • API<br>• 파일 저장<br>• 초대 웹 | 개발자 (확인 필요) | | 비밀번호 관리 도구 |
| Kakao Developers | 카카오 로그인 | 개발자 (확인 필요) | | 비밀번호 관리 도구 |
| Google Cloud | Google 로그인 | 확인 필요 | | 비밀번호 관리 도구 |
| 도메인 | 초대 링크 주소 | 확인 필요 | | 비밀번호 관리 도구 |

## E. 갱신 규칙

1. **원본만 고쳐요.** 다른 곳에 같은 내용을 복사하지 말고 링크를 걸어요.
2. **결정이 나면** [결정 로그](decision-log.md)에 한 줄 추가 → '반영할 곳' 적기 → 다 고치면 '반영'을 ✅로.
3. **결정이 바뀌면** 예전 결정을 지우지 않고 '대체됨' 표로 옮긴 뒤, 새 결정과 서로 번호로 연결해요.
4. **빌드가 올라가면** B 버전표와 Figma 버전 기록을 같이 갱신해요.
5. **매주 월요일 10분 점검**: 맨 위 '마지막 점검' 날짜를 고치고, B 표의 '마지막 확인'과 결정 로그의 '반영' ⬜ 줄을 확인해요.
6. **AI에게 일을 맡길 때** 이 파일을 먼저 읽게 하고, 결과물이 원본 위치에 들어갔는지 확인해요.
7. **질문에는 설명 대신 원본 링크로 답해요.** 채팅에 내용을 옮겨 적으면 그게 또 하나의 사본이 돼요.
