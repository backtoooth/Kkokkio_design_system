# 원본 지도

"어떤 정보는 어디가 원본인가"를 한곳에 모은 지도예요. 고칠 때는 **원본만** 고치고, 다른 곳에는 링크만 남겨요. AI 세션을 시작할 때도 이 파일을 먼저 읽게 해 주세요.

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
| | 정책 미정 안건 | [노션 정책 확인 필요 목록](https://app.notion.com/p/41efd36a5ae78139b523d8d7e86529c7) | [개발 저장소 policy 문서 안건 표](https://github.com/leejss/kkokkio-ios/blob/main/docs/policy.md) | 임시 | 디자이너 | 노션과 개발 문서 중 원본을 아직 정하는 중 (결정 로그 D-20) |
| | 일정 | [노션 일정](https://app.notion.com/p/3fffd36a5ae7802ebd83c9554c923d89) | | | 디자이너 | |
| **디자인** | 화면 디자인 | [Figma › Design v.06](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration) | 예전 페이지 v.03–v.05 | 멈춤 | 디자이너 | 옛 화면은 페이지 복사 말고 Figma 버전 기록으로 남기기 |
| | 디자인 시스템 | • [이 저장소 main](https://github.com/backtoooth/Kkokkio_design_system)<br>• [DESIGN.md](../DESIGN.md) | [컴포넌트 스펙 아티팩트](https://claude.ai/artifact/8ZxFYEee8WkZqe2PWbvWfn) | 참고용 | 디자이너 | |
| | 용어·문구 | (예정) 용어집 `docs/glossary.md` | [UX 라이팅 스킬 용어집](../.claude/skills/kkokkio-ux-writing/references/glossary-and-examples.md) | 임시 | 디자이너 | 만들기 전까지는 아래 C 표가 기준 |
| **모션** | 모션 시스템 | (예정) [모션 저장소](https://github.com/backtoooth/kkokkio_motion) 글 문서 (값 표 + SwiftUI 코드) | • [노션 모션 핸드오프](https://app.notion.com/p/428fd36a5ae7800d80b4fa09530f2049) (영상)<br>• [노션 모션 토큰](https://app.notion.com/p/428fd36a5ae781daa13cc11222a3dddd)<br>• [v7 프로토타입](https://claude.ai/artifact/BWjqV85ut2kfgy6FooaUYM)<br>• [모션 목록](https://claude.ai/artifact/VHMB7bCE9aNw25TYajg26N) | 참고용 | 디자이너 | • AI가 읽고 구현하도록 값과 코드로 설명<br>• 영상은 느낌 확인용 |
| | 캐릭터 애니메이션 | [riv 파일 구글 드라이브](https://drive.google.com/drive/folders/1uHt8ekh3S8qHEOxNDe168Myn2qtPHL0Z) | • Rive 에디터 작업본<br>• [모션 저장소](https://github.com/backtoooth/kkokkio_motion)<br>• 앱 안 파일 | 참고용 | 디자이너 | • 앱 안 파일 교체는 개발자<br>• 입력값·상태는 riv 파일 안이 기준 |
| **개발** | 기능 동작·화면 규칙 | [개발 저장소 spec 문서](https://github.com/leejss/kkokkio-ios/blob/main/docs/spec.md) | [노션 기능 리스트](https://app.notion.com/p/406fd36a5ae780c79e4cf677af6bfb25) | 멈춤 (10/27 이후) | 개발자 | 고칠 게 있으면 개발자에게 요청 |
| | 서버·환경 설정 | [개발 저장소 infrastructure 문서](https://github.com/leejss/kkokkio-ios/blob/main/docs/infrastructure.md) | | | 개발자 | 비밀번호·키는 비밀번호 관리 도구에만 |
| **검수** | 디자인 QA | (예정) 구글 시트 | • [노션 디자인 QA 이슈 로그](https://app.notion.com/p/42afd36a5ae781c388faccf8f514629b)<br>• [노션 화면별 디자인 QA](https://app.notion.com/p/42afd36a5ae78161a1f4de3e0e681925)<br>• [개발 저장소 design-qa 화면 매핑](https://github.com/leejss/kkokkio-ios/blob/main/docs/design-qa.md) | • 임시 (노션 2개)<br>• 참고용 (design-qa) | 디자이너 | • 기록은 디자이너, 고치는 건 개발자<br>• 시트로 옮긴 날부터 노션은 멈춤 |

## B. 현재 버전표

빌드가 올라가거나 기준 파일이 바뀌면 이 표부터 고쳐요. '확인 필요'는 아직 기록으로 확인하지 못한 값이에요.

| 대상 | 현재 기준 | 위치 | 마지막 확인 | 확인 필요 |
|---|---|---|---|---|
| 앱 빌드 | 1.0 (16) | TestFlight | 12/06 | 심사 제출 여부 |
| Figma 기준 페이지 | Design v.06 | [Kkokkio_01_Exploration](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration) | 12/06 | 버전 기록 이름 저장 (예: `1.0 (16) · 심사제출`) |
| 디자인 시스템 | • v.03<br>• 컴포넌트 48개<br>• [최근 변경](https://github.com/backtoooth/Kkokkio_design_system/commit/7794285) | [이 저장소 main](https://github.com/backtoooth/Kkokkio_design_system) | 12/09 | |
| 모션 프로토타입 | v7 | [모션 저장소](https://github.com/backtoooth/kkokkio_motion/tree/claude/zealous-gates-9p788l) | 12/04 | 최종본(main)에 합치기 |
| 홈 꼬끼 | `kk_kkokki_v04.riv` (상태 0–4) | • [드라이브](https://drive.google.com/drive/folders/1uHt8ekh3S8qHEOxNDe168Myn2qtPHL0Z)<br>• 앱 사용 중 | 12/06 | |
| 미션 시작 꼬끼 | `kk_mission_start_v01.riv` | • [드라이브](https://drive.google.com/drive/folders/1uHt8ekh3S8qHEOxNDe168Myn2qtPHL0Z)<br>• Rive 에디터<br>• 모션 저장소 | 12/04 | 앱 파일 `wake-mission-start.riv`와 같은 파일인지 |
| 온보딩 꼬끼 | `kk-kkokki-onboarding-v02` | Rive 에디터 | 12/04 | 앱 온보딩의 Lottie 교체 계획 |
| 기능 스펙 | • [spec 문서](https://github.com/leejss/kkokkio-ios/blob/main/docs/spec.md)<br>• [최근 변경](https://github.com/leejss/kkokkio-ios/commit/101b8c6) | [개발 저장소](https://github.com/leejss/kkokkio-ios) | 12/06 | |

## C. 이름·표기 규칙

| 대상 | 규칙 | 예시 | 상태 | 근거 |
|---|---|---|---|---|
| 서비스 이름 | • 꼬끼오<br>• Kkokkio | | 유효 | 결정 로그 D-01 |
| 캐릭터 | • 꼬끼<br>• 파일명은 kkokki | `kk_kkokki_v04.riv` | 유효 | 결정 로그 D-03 |
| 사용자 관계 호칭 | 친구 | | 유효 | 결정 로그 D-04 |
| 꼬끼 말투 | 문장 끝 '~꼬' | | 유효 | 결정 로그 D-05 |
| 모임 단위 | 그룹 ('방장'과 섞여 쓰임) | 그룹 나가기 | 확인 필요 | 결정 로그 D-13 |
| Rive 파일 | `kk_대상_v두자리.riv` (온보딩만 하이픈) | `kk_mission_start_v01.riv` | 유효 | |
| 화면 번호 | 영역-화면-상태 | • HOME-02-001<br>• SET-05-003 | 유효 | |
| QA 이슈 | • DQA-번호<br>• 빌드는 '빌드16' | DQA-110 | 유효 | |
| Figma 버전 저장 | • 제목: '버전 (빌드) · 단계'<br>• 설명: 무엇·기준·링크·남은 것 | 1.0 (16) · 심사제출 | 확인 필요 | |
| 커밋 메시지 | • 앞에 작업 종류<br>• 뒤에 한국어 설명 | • docs: …<br>• feat: … | 유효 | |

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
