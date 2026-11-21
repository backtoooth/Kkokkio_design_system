# AGENTS.md — 꼬끼오(Kkokkio) 디자인 시스템

AI 코딩 에이전트(Codex, Claude Code 등)가 이 저장소에서 작업할 때 먼저 읽는 안내서예요.

## 팀과 상황
- 디자이너 1명 + iOS 개발자 1명. 둘 다 모션·인터랙션이 있는 앱은 처음 만들어요.
- 플랫폼: iOS (SwiftUI).
- 사용자(디자이너)와는 **한국어 "-해요"체**로 소통하고, 전문 용어는 풀어서 설명해요.

## 지켜야 할 제약
1. 애니메이션 때문에 앱 기능에 오류가 생기면 안 돼요.
2. 애니메이션 때문에 앱이 느려지면 안 돼요.

## 현재 진행 중인 작업
온보딩 화면의 마스코트(꼬끼오) 모션이에요. 배경 설명과 지금까지 정한 내용은 `docs/motion/README.md`에 있어요.

다음 할 일 (우선순위 순):
1. **머리·몸통 분리 초안 만들기.** `assets/mascot/rive/kk_kkokki_walk_rive_v01.svg`의 `head_body`는 머리와 몸통이 한 도형이에요. 목선에서 나누고, 몸통 윗부분을 머리 뒤로 이어 그린 초안을 만들어 디자이너에게 검토받아요.
2. 시침·분침(`clock_hands`)을 두 도형으로 나눠요.
3. 발(`foot_left`, `foot_right`)의 윗부분을 몸 안쪽까지 연장해요.
4. 디자이너가 Rive에서 "등장 → 걷기 루프" 상태 머신을 만들도록 도와요.
5. 개발자용 SwiftUI 시안 코드를 만들어요: 말풍선 마퀴(1번 화면), 말풍선이 무너지는 전환, Rive 재생.

## 폴더 구조
| 경로 | 내용 |
|---|---|
| `assets/mascot/source/` | 디자이너 원본 `.ai`, 그리고 `pdftocairo`로 변환한 원본 SVG(`*.raw.svg`) |
| `assets/mascot/rive/` | Rive로 불러올 SVG (부위별로 이름 붙인 그룹) |
| `assets/mascot/preview/` | 원본과 비교한 이미지, 부위 분해도 |
| `tools/mascot/` | 변환·분석·비교 스크립트 |
| `docs/motion/` | 리서치 요약과 결정 사항 |

## 작업 규칙
- `.ai` 원본은 직접 수정하지 않아요. 수정 결과는 버전을 올린 새 파일로 저장해요(`_v02` 등).
- SVG의 그룹·레이어 이름은 영어 snake_case로 짓고, 좌우는 **화면에서 보는 기준**이에요 (`docs/motion/README.md`의 레이어 구조를 따라요).
- SVG를 바꾸면 `tools/mascot/compare.js`로 원본과 나란히 렌더링해서, 눈으로 달라지지 않았는지 확인해요.
- 그림의 모양을 바꾸는 판단(머리·몸통 분리 등)은 초안만 만들고, 디자이너 확인을 받은 뒤 확정해요.

## 스크립트 사용법
```bash
pdftocairo -svg assets/mascot/source/kk_kkokki_act_walk_base_v01.ai /tmp/raw.svg
python3 tools/mascot/analyze_svg.py /tmp/raw.svg
python3 tools/mascot/build_rive_svg.py /tmp/raw.svg assets/mascot/rive/kk_kkokki_walk_rive_v01.svg
node tools/mascot/compare.js /tmp/raw.svg assets/mascot/rive/kk_kkokki_walk_rive_v01.svg /tmp/compare.png /tmp/exploded.png
```
- `pdftocairo`는 poppler-utils에 들어 있어요.
- `compare.js`를 돌리려면 Node와 Playwright(Chromium)가 필요해요.
- `build_rive_svg.py`의 도형 매핑은 현재 `.ai` 파일 전용이에요. 새 `.ai`가 오면 `analyze_svg.py` 결과를 보고 매핑을 다시 맞춰요.
