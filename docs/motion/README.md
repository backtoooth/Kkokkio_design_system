# 마스코트 모션 — 리서치 요약과 결정 사항

마지막 업데이트: 2026-11-21

## 1. 만들려는 모션

Figma: [Kkokkio_01_Exploration](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=1128-4114)
- 1번 화면 `AUTH-02-001-온보딩` (node `1128:4114`)
- 2번 화면 `AUTH-02-002-온보딩` (node `1128:4142`)

| 단계 | 내용 |
|---|---|
| 1번 화면 | 말풍선 4줄이 좌우로 끝없이 흘러가요. 줄마다 방향이 달라요 *(가정이에요. 디자이너에게 확인이 필요해요)* |
| 1 → 2번 전환 | 말풍선들이 아래로 우르르 무너지며 화면 밖으로 사라지고, 캐릭터가 위에 등장해요 |
| 2번 화면 | 캐릭터가 제자리에서 걷는 모습이 무한 반복돼요 |

참고 모션: 당근 만보기 화면. 3D 렌더 캐릭터가 0.8초 걷기 루프로 걷고, 뒤로 배경이 흘러가요. 당근이 실제로 어떤 방식으로 구현했는지는 공개된 자료가 없어요.

## 2. 결정 사항: 부분별로 툴을 나눠요

| 부분 | 툴 | 이유 |
|---|---|---|
| A. 흘러가는 말풍선 | SwiftUI 코드 | 글자가 실제 텍스트라 수정이 쉽고 가벼워요 |
| B. 무너지는 전환 | SwiftUI 코드 (바닥에 쌓여야 하면 SpriteKit 물리) | A에서 그린 말풍선을 그대로 떨어뜨려 이음새가 자연스러워요 |
| C. 캐릭터 등장 + 걷기 루프 | **Rive** | 평면 2D 그래픽이라 벡터가 선명하고 가벼워요. 상태 머신으로 등장 → 걷기 자동 전환이 돼요 |

영상 하나로 전체를 만들지 않아요(클링 등). 문구를 바꿀 수 없고, 타이밍이 어긋나고, 파일이 무거워져요.

### B. 전환 타이밍 초안
| 시간 | 움직임 |
|---|---|
| 0.0초 | 말풍선 흐름 정지 |
| 0.0~0.3초 | 위쪽 줄부터 시차를 두고 떨어지기 시작 |
| 각 말풍선 약 0.6초 | ease-in으로 점점 빨라지며 낙하, ±15~30° 랜덤하게 기울어지며 화면 밖으로 |
| 0.2초~ | 배경색이 그라데이션에서 노랑으로 바뀌고, 제목 문구 교체 |
| 0.3초~ | 캐릭터 "등장" 상태 → 자동으로 "걷기" 무한 루프 |

## 3. 모션 토큰 (작게 시작해요)

Apple 스프링 프리셋에 이름만 붙여서 써요.

| 토큰 | SwiftUI | 용도 |
|---|---|---|
| `motion.quick` | `.snappy(duration: 0.2)` | 버튼, 토글 |
| `motion.standard` | `.smooth(duration: 0.3)` | 바텀시트, 카드 |
| `motion.playful` | `.bouncy(duration: 0.4)` | 보상, 축하 연출 |
| `motion.loop` | `.linear` + 반복 | 로딩 |

**easing 용어 정리**
- **ease-out**: 빠르게 시작해서 천천히 멈춰요. 무언가 나타날 때 써요.
- **ease-in**: 천천히 시작해서 빠르게 빠져요. 무언가 사라질 때 써요.
- **ease-in-out**: 화면 안에서 위치를 옮길 때 써요.
- **linear**: 같은 속도로 계속 움직여요. 무한 반복에 써요.

## 4. 캐릭터 부위 구조 (Rive용)

좌우는 화면에서 보는 기준이에요.

```
mascot
├─ foot_left / foot_right
├─ head_body        ⚠️ 머리와 몸통을 나눠야 해요 → head_base + body
├─ body_detail      wing_shadow, belly_shading
├─ string           string_line, string_bulb   (부리 아래 빨간 줄)
├─ head             blush_left/right, comb, hair_curl, hair_curl_inner,
│                   eye_left/right, beak, mouth_line
├─ clock            clock_frame, clock_face, clock_hands ⚠️ 시침·분침 분리 필요, clock_center
├─ wing_left
└─ wing_right
```

| 부위 | 걷기 루프에서의 움직임 | 우선순위 |
|---|---|---|
| 발 | 번갈아 들어 올리고 살짝 회전 | 필수 |
| 몸통 | 한 걸음마다 위아래로 통통 | 필수 |
| 머리 | 몸통보다 살짝 늦게 따라감 | 필수 (머리·몸통 분리 필요) |
| 바닥 그림자 | 몸이 올라가면 작아짐 (Figma의 `Ellipse 6`) | 필수 |
| 날개 + 시계 | 작게 흔들림 | 권장 |
| 볏, 빨간 줄 | 반 박자 늦게 흔들림 | 권장 |
| 눈 깜빡임, 시곗바늘 회전 | 재미 요소 | 선택 |

분리 원칙:
- 가려진 부분까지 이어서 그려요.
- 관절(회전 중심)이 자연스럽게 겹치게 해요.
- 블러는 그라데이션으로 바꿔요.

## 5. `.ai` → Rive 변환에서 확인된 것

- 원본 `.ai`는 PDF 호환 형식이라 벡터를 꺼낼 수 있었어요. 레이어는 `Layer 1` 하나뿐이고, 도형 22개에 이름이 없었어요.
- 날개 아래 그림자는 흐림 효과가 들어간 이미지였어요. 이걸 벡터 도형(회색, 투명도 0.8)으로 바꿨어요.
- 그라데이션은 색 단계를 3개로 줄였어요. 원본과 비교해 보면 눈으로는 같아요 (`assets/mascot/preview/compare.png`).
- Illustrator 원본을 직접 편집하려면 Adobe Illustrator (Beta)의 MCP 기능이 필요해요. 디자이너 맥에서 Illustrator와 AI 도구를 연결하는 방식이에요.

## 6. 리서치 요약

**사례**
- **토스:** 3D가 필요한 부분만 PNG 시퀀스로 Lottie에 넣어요.
- **듀오링고:** Rive 상태 머신을 써요. 몸 동작과 입 모양을 각각 별도 상태로 둬요.

**도구 선택 기준**
- 정해진 대로 재생만 하면 Lottie, 앱 상태에 반응해야 하면 Rive를 써요.
- 3D 질감의 캐릭터라면 투명 HEVC 영상이나 Lottie + PNG 시퀀스를 써요.

**2026년 최근 동향**
- Rive가 3D 기능을 얼리 액세스로 공개했어요 (7월). 출시용으로는 아직 이르다고 봐요.
- Rive가 AI 에이전트용 도구를 내놨어요: Rive CLI, 텍스트 형식 RML(9월), 공식 MCP.
- Rive iOS 6.29 (10월): 메인 스레드 멈춤 문제가 고쳐졌고, 기존 API는 deprecated 되어 새 Swift Concurrency API를 써야 해요.
  - Metal 성능이 점점 떨어지는 이슈 #413은 아직 열려 있어요. 화면을 오래 띄워두는 테스트가 필요해요.
- lottie-ios 4.6.1 (6월): 안정적이에요.
- dotLottie iOS 0.17: 상태 머신 기능이 아직 실험 단계예요.

**성능·안정성 체크리스트**
- 화면 밖이나 백그라운드에서는 애니메이션을 멈춰요.
- 마스코트 인스턴스는 화면에 하나만 둬요.
- 로드에 실패하면 정지 이미지를 보여줘요.
- iOS '동작 줄이기' 설정에 대응해요.
- 마스코트 뷰는 `allowsHitTesting(false)`로 터치를 막아요.
- 지원하는 가장 오래된 기기에서 Instruments로 측정해요.

**주요 출처**
- [토스 Lottie 사례](https://lottiefiles.com/kr/case-studies/toss)
- [Rive × Duolingo](https://rive.app/blog/duolingo-s-ai-powered-video-call-brings-lily-to-life)
- [rive-ios releases](https://github.com/rive-app/rive-ios/releases)
- [Rive MCP 문서](https://rive.app/docs/editor/ai/mcp)
- [Lottie 4.0 for iOS](https://medium.com/airbnb-engineering/announcing-lottie-4-0-for-ios-d4d226862a54)
- [HEVC with Alpha (WWDC19)](https://developer.apple.com/videos/play/wwdc2019/506/)
- [Illustrator (Beta) AI 도구 연결](https://helpx.adobe.com/illustrator/desktop/connect-with-other-apps-and-tools/about-using-ai-tools-with-illustrator.html)
