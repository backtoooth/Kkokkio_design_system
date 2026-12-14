# 꼬끼오 토큰 정리안

> 토큰 정리안: Primitive·Semantic 값, 글자·간격·모서리·그림자·그라디언트, 컴포넌트 규칙, 검토 기록
>
> 기준 Figma 파일: [Kkokkio_01_Exploration](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration) · 2026-11-09 기준

SEED 구조를 참고한 계획이에요. 원본값 층은 **Primitive**, 의미 층은 **Semantic**이에요. 층 이름은 토큰 경로에 넣지 않아요. 결정하신 내용을 모두 반영했어요.

## 이름 규칙 한눈에

### 두 층이 하는 일

- **Primitive**는 값 목록이에요. "노랑 400은 #FFED76", "간격 x4는 16"처럼 값에 번호만 붙여요. 어디에 쓰는지는 담지 않아요.
- **Semantic**은 쓰임 이름이에요. "주요 버튼 배경 = 노랑 400"처럼 Primitive를 가리켜요. 나중에 값을 바꿀 때는 Semantic이 가리키는 곳만 바꾸면 돼요.
- **어느 것을 쓸지:**
  - **색:** 반드시 Semantic만 써요. 팔레트를 직접 쓰지 않아요.
  - **글자·간격:** Semantic이 있으면 Semantic, 없으면 Primitive를 바로 써요.
  - **Radius·그림자:** SEED처럼 Primitive 한 층만 있어서 바로 써요.

| 종류 | Primitive 형식 · 예 | Semantic 형식 · 예 |
| --- | --- | --- |
| **색** | palette/{계열}/{단계} palette/yellow/400 | {속성}/{역할}/{변형}/{상태} bg/brand/solid/pressed |
| **그라디언트** | 팔레트 색을 씀 | gradient/{쓰임}/{변형} gradient/screen/sky |
| **글자 크기·행간·굵기** | font-size/{t단계} · line-height/{t단계} · font-weight/{굵기} font-size/t5, font-weight/bold | 없음 (스타일로 묶어서 씀) |
| **글자 스타일** | text-style/{t단계}-{굵기} text-style/t5-bold | text-style/{역할}/{변형} text-style/label/lg |
| **간격** | dimension/{x단계} dimension/x4 (= 16) | spacing/{x\|y}/{관계} spacing/y/between-text |
| **Radius** | radius/{r1–r6 · full} radius/r4 | 없음 (SEED와 같음) |
| **그림자** | shadow/{s1–s3} shadow/s2 | 없음 (SEED와 같음) |

글자 스타일은 칸 수로 구분해요. 두 칸(`text-style/t5-bold`)이면 Primitive, 세 칸(`text-style/label/lg`)이면 Semantic이에요.

### 색 Semantic 이름 읽는 법

예: `bg/brand/solid/pressed` → "배경 · 브랜드 · 진한 면 · 눌렸을 때" = 노란 버튼을 누른 순간의 배경색

① 속성 bg

- **fg** 글자·아이콘
- **bg** 배경
- **stroke** 테두리

② 역할 brand

- **layer** 밑에 깔리는 면
- **neutral** 일반 요소
- **brand** 브랜드·주요 행동
- **critical · warning · positive · informative** 상태 알림
- **overlay** 딤
- **on-brand · on-neutral · on-critical** 진한 브랜드·검정·빨강 면 위 글자
- **transparent** 판 위에 겹치는 눌림 덧칠
- **static-white** 항상 흰색 (사진·색 배경 위 글자와 반투명 흰 면)

③ 변형 solid

- 글자: **default** → **muted** → **subtle** (진함 → 옅음)
- 채움: **solid** 진한 면, **muted** 중간 면, **weak** 옅은 면
- layer: **basement** 바닥 → **default** 기본 → **floating** 떠 있는 면

④ 상태 pressed

- **enabled** 기본
- **pressed** 눌림
- **selected** 선택
- **disabled** 비활성

### 배경(bg)은 "면"과 "채움" 두 종류예요

SEED도 같은 방식이에요. **역할 칸이 `layer`면 면, 그 외는 채움**이에요.

- **면**은 화면, 시트, 모달처럼 위에 다른 것을 올리는 판이에요.
  - 화면 배경 → `bg/layer/basement`
  - 시트·모달 → `bg/layer/floating`
  - 반투명 탭 바 → `bg/layer/glass`
- **채움**은 버튼, 칩, 카드처럼 판 위에 올라가는 요소를 칠하는 색이에요.
  - 노란 버튼 → `bg/brand/solid`
  - 회색 버튼·홈 빈 카드 → `bg/neutral/weak`
- **고르는 순서:** "이 위에 다른 요소를 올리나?" → 예면 layer, 아니면 neutral·brand에서 진하기(solid·weak)를 골라요.

이번에 고친 세 곳이에요.
① 잠금화면 정지 버튼과 홈 빈 카드가 면 토큰(layer/basement)을 쓰던 걸 채움(neutral/weak)으로 옮겼어요.
② 탭 선택 표시를 `bg/neutral/muted/selected` → `bg/neutral/weak/selected`로 바꿨어요.
③ 비활성을 `bg/neutral/default/disabled` → `bg/neutral/weak/disabled`로 바꿨어요.

### 표시

- [고정] 다크 모드를 넣어도 바뀌지 않아야 하는 색이에요.
- [새로] 이번에 추가하거나 바꾼 값이에요.
- [기억] 나중에 다시 볼 고려사항이에요.

## 검토 기록

| 항목 | Figma 시안 | 정할 것 |
| --- | --- | --- |
| [정함] **5 · 팝업·시트 설명 글자색** | [test 페이지 · 5번 보드](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=310-3352) | 설명은 `fg/neutral/default`(#111111). 회색 버튼 위 글자는 진해서 한 단계 옅은 `gray/700`으로 바꿨어요. |
| [정함] **10 · 간격 Semantic 토큰** | [test 페이지 · 10번 보드](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=310-3418) | `between-groups` · `component-default` · `between-text` · `header-gutter`를 뺐어요. `between-items`는 `between-list`로 이름을 바꿨어요. 남은 건 4개예요. |
| [정함] **모달 크기** | [모달 크기 비교 보드](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=343-4388) | SEED 방식으로 정했어요. "컴포넌트로 넘길 값"에 규칙을 적었어요. |
| [정함] **카테고리별 테스트 화면** | [Color](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=313-3352) · [Typography](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=314-3352) · [Spacing](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=315-3352) · [Dimension](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=316-3352) · [Radius](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=316-3430) · [그림자·층](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=317-3352) · [Gradient](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=317-3422) | 검토 결과 문제 없음. 변수·컴포넌트로는 등록하지 않았어요. |
| [정함] **다크 모드 색** | [디자인 시스템\_다크모드](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=355-6232) | 다크 화면 수정본을 바탕으로 Semantic Dark 값을 채웠어요. gray 650·850과 상태 색 밝은 단계(red·orange·green/300, sky/400)를 더했어요. 시안의 #FAFAFA는 gray/00으로, 카드의 곱하기 블렌드는 Normal로 바꿨어요. |
| [정함] **스타일 등록** | [스타일 검토 보드](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=368-4972) | 글자 스타일 68개(Semantic 12, Primitive 56)는 Typography 변수에 연결했어요. 그림자 3개는 색을 palette에, 그라디언트 6개는 정지점을 palette에 연결했어요. 사진 페이드의 투명한 시작점만 연결하지 않았어요. |
| [정함] **다크 모드 그라디언트** | [86–91 화면](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=355-6232) | 스타일에는 모드가 없어서 다크용 `gradient/screen/dark`(gray/650 → gray/900)를 따로 만들었어요. 다크에서는 노랑·하늘색 화면 배경이 모두 이 그라디언트로 바뀌어요. |
| [정함] **다크 탭 바 · 컬렉션 구조** | [92 · 93 화면](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration?node-id=355-6232) | gray/950은 만들지 않아요. 탭 바 배경은 새 토큰 `bg/layer/glass`(Light 흰색 α0.6, Dark gray/800 α0.8)로 바꾸고, 라벨은 일반 글자 토큰(선택 default, 비선택 subtle)을 따라가요. 컬렉션은 Primitive(색) · Semantic(Light·Dark) · Spacing · Dimension · Radius · Typography 여섯 개로 나눴어요. |

## 기억해 둘 것

- [기억] **비활성 버튼:** 배경은 보통 회색 버튼과 같은 `gray/200`이고, 글자색(`gray/600`)으로 구분해요. 화면에 적용해 보고 다시 봐요.
- [기억] **muted와 subtle:** Light에서는 둘 다 `gray/700`이지만, Dark에서는 muted `gray/100`, subtle `gray/500`으로 달라져서 둘 다 남겨요.
- [기억] **잠금화면 136 "7:00":** 시스템에서 빠져요. 화면 전용 메모로 남길지는 나중에 정해요.
- [기억] **홈 빈 카드·잠금화면 정지 버튼:** 채움 토큰으로 옮기면서 색이 `#F5F5F5` → `#F1F1F1`로 아주 조금 진해져요.

## 색 · Primitive

계열 안에서 숫자가 작을수록 밝아요. 모든 계열이 900까지예요. 다크 모드를 위해 gray에 650·850과 반투명 800-a80을, 상태 색에 밝은 단계를 더했어요. Banner·Callout 연한 배경을 위해 red·orange·green·sky에 /100(라이트)과 /900(다크)을 더했어요.

| 이름 | 값 | 쓰임 |
| --- | --- | --- |
| 회색 | | |
| palette/gray/00 | #FFFFFF | 흰 표면 (다크 모드에서 바뀌는 흰색) |
| palette/gray/100 | #F5F5F5 | 화면 배경 |
| palette/gray/200 | #F1F1F1 | 회색 버튼, 탭 선택 표시, 홈 빈 카드, 비활성 배경 |
| palette/gray/250 [새로] | #ECECEC | 회색 버튼·비활성 배경 (bg/neutral/weak, 200과 300 사이) |
| palette/gray/300 [새로] | #E8E8E8 | 회색 버튼 눌림 |
| palette/gray/400 | #DDDDDD | 구분선 (예비) |
| palette/gray/500 | #C4C4C4 | 글자가 아닌 요소 (촬영 후 셔터) |
| palette/gray/600 | #949494 | 비활성 글자·아이콘·테두리 (흰 배경 3:1) |
| palette/gray/650 [새로] | #7E7E7E | 다크: 회색 버튼 눌림, 팝업 배경 그라디언트 시작색 |
| palette/gray/700 | #6B6B6B | 보조 글자, 회색 버튼 글자 |
| palette/gray/800 | #3F3F3F | 다크: 떠 있는 면(시트·팝업), 흰 표면 눌림 |
| palette/gray/850 [새로] | #2A2A2A | 다크: 기본 표면 (옵션 항목 등) |
| palette/gray-alpha/800-a80 [새로] | #3F3F3F α0.8 | 다크: 반투명 탭 바 |
| palette/gray/900 | #111111 | 기본 글자 |
| 노랑 | | |
| palette/yellow/100 | #FFFBE4 | 선택 배경 |
| palette/yellow/200 | #FEF2A5 | 배경 그라디언트 |
| palette/yellow/300 | #FFF08D | 200과 400 사이 (예비) |
| palette/yellow/400 | #FFED76 | 브랜드 주색 |
| palette/yellow/500 | #F5E054 | 강조 테두리, 노란 버튼 눌림 |
| palette/yellow/600 | #A6941B | 흰 배경 3:1. 테두리·아이콘 (예비) |
| palette/yellow/700 | #847616 | 흰 배경 4.6:1 (예비. 흰 배경 위 브랜드 글자는 쓰지 않기로 함) |
| palette/yellow/800 | #6C6112 | 흰 배경 6.3:1 (예비) |
| palette/yellow/900 | #554C0E | 노랑 위 글자, 선택 글자 |
| 빨강 | | |
| palette/red/100 | #FDECEC | Banner·Callout critical 연한(파스텔) 배경 (2026-11-19 #FFEFEF → #FDECEC) |
| palette/red/300 [새로] | #FF8A8A | 다크 critical 글자·테두리 (#3F3F3F 위 4.6:1) |
| palette/red/500 | #F84E4F | 배경 그라디언트 시작색 |
| palette/red/600 [새로] | #E12B2C | critical 테두리·빨간 버튼 (2026-11-19, 앱 분위기에 맞춰 밝게) |
| palette/red/650 [새로] | #D02223 | critical 글자 (2026-11-19, 밝은 배경 모두에서 4.5:1 이상) |
| palette/red/700 | #BA1819 | 빨간 버튼 눌림 (2026-11-19 #CC3334 → #BA1819) |
| palette/red/900 [새로] | #3B1B1B | 다크: critical 연한 배경 |
| 주황 | | |
| palette/orange/100 [새로] | #FFF3E6 | Banner·Callout warning 연한 배경 |
| palette/orange/300 [새로] | #F5A35C | 다크 warning 글자 (#3F3F3F 위 5.2:1) |
| palette/orange/700 [새로] | #A8550A | warning 글자 (#BA530B → 진하게) |
| palette/orange/900 [새로] | #3A2614 | 다크: warning 연한 배경 |
| 초록 | | |
| palette/green/100 [새로] | #E8F6EE | Banner·Callout positive 연한 배경 |
| palette/green/300 [새로] | #4CC98F | 다크 positive 글자 (#3F3F3F 위 5.0:1) |
| palette/green/700 [새로] | #1A7F52 | positive 글자 |
| palette/green/900 [새로] | #14301F | 다크: positive 연한 배경 |
| 하늘 | | |
| palette/sky/100 [새로] | #EAF5FE | Banner·Callout informative 연한 배경 |
| palette/sky/300 | #A0D6FC | 배경 그라디언트 |
| palette/sky/400 [새로] | #66B5F2 | 다크 informative 글자 (#3F3F3F 위 4.7:1) |
| palette/sky/700 [새로] | #1F6FB5 | informative 글자 |
| palette/sky/900 [새로] | #122B42 | 다크: informative 연한 배경 |
| 크림 | | |
| palette/cream/200 | #FEEABA | 배경 그라디언트 끝색 |
| 고정 (static) | | |
| palette/static-white/default [고정] | #FFFFFF | 사진 위 글자 |
| palette/static-white/a80 [고정] | #FFFFFF α0.8 | 반투명 흰 면 (진함) |
| palette/static-white/a60 [고정] [새로] | #FFFFFF α0.6 | 반투명 흰 면 (옅음). α0.7을 합침 |
| palette/static-white/a10 [고정] [새로] | #FFFFFF α0.1 | 다크: 판 위 눌림 덧칠 |
| palette/static-black/a50 [고정] [새로] | #000000 α0.5 | 사진 카드 하단 페이드 |
| palette/static-black/a13 [고정] | #000000 α0.13 | 그림자 s1·s3 |
| palette/static-black/a05 [고정] | #000000 α0.05 | 그림자 s2 |
| palette/static-dim/a65 [고정] | #282828 α0.65 | 딤 (모달·바텀시트 뒤) |

## 색 · Semantic

| 이름 | Light | Dark | 쓰는 곳 |
| --- | --- | --- | --- |
| fg · 글자와 아이콘 | | | |
| fg/neutral/default/enabled | gray/900 | gray/00 | 제목, 본문, 설명 (팝업·시트 포함), 카드 이름, 15·14 화면 글자 |
| fg/neutral/muted/enabled [새로] | gray/700 | gray/100 | 회색 버튼 글자 (검토 결과 gray/800 → 한 단계 옅은 gray/700) |
| fg/neutral/subtle/enabled | gray/700 | gray/500 | 보조 링크, 항목명, 요일·칩·탭 비선택, 꺼진 요일, 빈 카드 안내, 카메라 안내 |
| fg/neutral/default/disabled [새로] [기억] | gray/600 | gray/600 | 비활성 글자 (gray/700 → 600, 다크도 Figma 값 gray/600) |
| fg/brand/default/selected | yellow/900 | yellow/400 | 선택된 옵션·요일·칩 글자 |
| fg/on-brand/solid/enabled | yellow/900 | yellow/900 | 노란 버튼 라벨 |
| fg/static-white/default/enabled [고정] | static-white/default | static-white/default | 사진 카드 위 이름·시각 |
| fg/static-black/default/enabled [고정] [새로] | gray/900 | gray/900 | 흰 버튼(whiteSolid) 글자·아이콘 (2026-11-19) |
| fg/critical/default/enabled | red/650 | red/300 | 오류 안내 (글자·아이콘) |
| fg/warning/default/enabled [새로] | orange/700 | orange/300 | 주의 안내 |
| fg/positive/default/enabled [새로] | green/700 | green/300 | 성공·완료 안내 |
| fg/informative/default/enabled [새로] | sky/700 | sky/400 | 정보 안내 |
| fg/brand/default/enabled [새로] | yellow/900 | yellow/400 | 노란 강조 글자·아이콘, Loader brand |
| fg/on-neutral/solid/enabled [새로] | gray/00 | gray/900 | 진한 판 위 글자 (Toast, Tooltip, HelpBubble, 검정 버튼) |
| fg/on-critical/solid/enabled [새로] | static-white/default | static-white/default | 빨간 버튼 라벨 |
| bg · 면 (layer) | | | |
| bg/layer/basement/enabled | gray/100 | gray/900 | 화면 배경 |
| bg/layer/default/enabled | gray/00 | gray/850 | 옵션 항목, 요일 버튼, 칩(비선택), 홈 카드, 토글 손잡이 |
| bg/layer/default/pressed [새로] | gray/300 | gray/800 | 흰 표면 눌림 (화면 배경과 구분되게 gray/100 → 300) |
| bg/layer/floating/enabled | gray/00 | gray/800 | 바텀시트, 권한 팝업, 미션 성공 모달 |
| bg/layer/glass/enabled [새로] | static-white/a60 | gray-alpha/800-a80 | 하단 탭 바 (반투명, 다크에서 어두운 유리로 바뀜) |
| bg · 채움 | | | |
| bg/neutral/weak/enabled [새로] | gray/250 | gray/700 | 회색 버튼, 홈 빈 카드, 잠금화면 정지 버튼 |
| bg/neutral/weak/pressed [새로] | gray/300 | gray/650 | 회색 버튼 눌림 |
| bg/neutral/weak/selected [새로] | gray/250 | gray/700 | 하단 탭 선택 표시 |
| bg/neutral/weak/disabled [새로] [기억] | gray/250 | gray/700 | 비활성 버튼 |
| bg/brand/solid/enabled | yellow/400 | yellow/400 | 주요 버튼, 허용 버튼, 카메라 업로드 |
| bg/brand/solid/pressed | yellow/500 | yellow/500 | 노란 버튼 눌림 |
| bg/brand/solid/selected | yellow/400 | yellow/400 | "평일" 칩 선택, 토글 켜짐 |
| bg/brand/weak/selected | yellow/100 | yellow/900 | 요일 버튼·옵션 항목 선택 |
| bg/neutral/solid/enabled [새로] | gray/900 | gray/00 | 검정 버튼, Toast·Tooltip 판, 셔터 안쪽 |
| bg/neutral/solid/pressed [새로] | gray/800 | gray/300 | 검정 버튼 눌림, 셔터 눌림 |
| bg/neutral/muted/enabled [새로] | gray/400 | gray/650 | 토글 꺼짐, Avatar 바탕, 촬영 후 셔터 |
| bg/brand/weak/enabled [새로] | yellow/100 | yellow/900 | Banner·Callout brand 배경 |
| bg/critical/solid/enabled | red/600 | red/600 | 빨간 버튼, 알림 점 |
| bg/critical/solid/pressed | red/700 | red/700 | 빨간 버튼 눌림 |
| bg/critical/weak/enabled [새로] | red/100 | red/900 | Banner·Callout critical 배경 |
| bg/warning/weak/enabled [새로] | orange/100 | orange/900 | Banner·Callout warning 배경 |
| bg/positive/weak/enabled [새로] | green/100 | green/900 | Banner·Callout positive 배경 |
| bg/informative/weak/enabled [새로] | sky/100 | sky/900 | Banner·Callout informative 배경 |
| bg/transparent/default/pressed [새로] | static-black/a05 | static-white/a10 | 판 위 눌림 덧칠 (ListRow 눌림, 칩·옵션 선택+눌림) |
| bg/static-white/solid/enabled [고정] [새로] | static-white/a80 | static-white/a80 | 잠금화면 슬라이더·방 이름 캡슐 (bg/glass/strong에서 변경) |
| bg/static-white/weak/enabled [고정] [새로] | static-white/a60 | static-white/a60 | 하늘색 화면 빈 카드, 빈 카드 "+" 원 (탭 바는 bg/layer/glass로 옮김) |
| bg/static-white/strong/enabled [고정] [새로] | static-white/default | static-white/default | 색 배경 위 흰 버튼(ActionButton whiteSolid) 바탕 (2026-11-19) |
| bg/static-white/strong/pressed [고정] [새로] | gray/300 | gray/300 | 흰 버튼 눌림 (2026-11-19) |
| bg/overlay/default/enabled [고정] | static-dim/a65 | static-dim/a65 | 모달·팝업 뒤 딤, 바텀시트 뒤 딤 |
| stroke · 테두리 | | | |
| stroke/brand/weak/selected | yellow/400 | yellow/400 | 요일 버튼·옵션 항목 선택 테두리, 카메라 프리뷰 테두리 |
| stroke/brand/solid/enabled | yellow/500 | yellow/500 | 홈 본인 카드 강조 |
| stroke/critical/default/enabled | red/600 | red/300 | 입력창 오류 테두리 (TextField error), Callout critical 테두리 |
| stroke/neutral/default/enabled [새로] | gray/600 | gray/500 | outlineStrong 버튼·칩 |
| stroke/neutral/default/disabled [새로] | gray/300 | gray/800 | 비활성 테두리 (TextField·Checkbox·Radio) |
| stroke/neutral/muted/enabled [새로] | gray/400 | gray/700 | 구분선, outlineWeak 칩, 촬영 후 셔터 고리 |
| stroke/neutral/weak/enabled [새로] | gray/500 | gray/650 | Radio 선택 안 됨 테두리, Checkbox 선택 안 됨 눌림 (흰 바탕 약 1.7:1, 접근성 예외) |
| stroke/neutral/subtle/enabled [새로] | gray/300 | gray/800 | 카드 안 얇은 구분선(0.5, 아코디언 펼침 위) |

### 상태 색을 이렇게 고른 이유

- **critical** `#E12B2C` — 2026-11-19에 #CC3334가 칙칙하다는 판단으로 밝게 바꿨어요(사용자가 Callout에서 직접 지정한 색). 눌림은 `#BA1819`, 연한 배경은 `#FDECEC`. 다크 글자·테두리(red/300)와 다크 연한 배경(red/900)은 그대로예요. #E12B2C는 화면 배경(#F5F5F5) 위 4.2:1, 연한 배경(#FDECEC) 위 4.0:1로 작은 글자 기준(4.5:1)에 못 미쳐서, **글자용(`fg/critical`)만 한 단계 진한 `#D02223`(red/650)으로 나눴어요.** 테두리·버튼은 #E12B2C 그대로예요.
- **warning** `#A8550A` — 꼬끼오는 브랜드가 노랑이에요. 경고까지 노랑이면 주요 버튼과 경고가 구분되지 않아서 진한 주황으로 옮겼어요. 화면 배경 위에서도 4.5:1을 넘게 #BA530B에서 바꿨어요. SEED는 warning이 노랑이에요.
- **positive** `#1A7F52` — 노랑·하늘·크림 위에서 튀지 않는 차분한 초록이에요.
- **informative** `#1F6FB5` — 하늘색(#A0D6FC)과 같은 파랑 계열이라 기존 배경과 이어져요.
- 넷 다 흰 배경에서 4.5:1을 넘어요. 연한 배경(`bg/{tone}/weak/enabled`)은 Banner·Callout용으로 추가했어요(라이트 /100, 다크 /900).

## 그라디언트

모두 위에서 아래로(180°) 흘러요. Figma에서 읽은 정지점 위치를 CSS 값으로 옮겼어요.

| 이름 | 미리보기 | CSS 값 | 화면 |
| --- | --- | --- | --- |
| gradient/screen/yellow [고정] |  | linear-gradient(180deg, #FEF2A5 -19.3%, #F5F5F5 58.1%)  yellow/200 → gray/100 | 06, 08, 09, 10 |
| gradient/screen/sky [고정] |  | linear-gradient(180deg, #A0D6FC -19.3%, #F5F5F5 58.1%)  sky/300 → gray/100 | 11, 12 |
| gradient/screen/sky-cream [고정] |  | linear-gradient(180deg, #A0D6FC 0%, #A0D6FC 60.1%, #FEEABA 105.5%)  sky/300 → cream/200 | 15, 20 |
| gradient/screen/red-cream [고정] |  | linear-gradient(180deg, #F84E4F 0%, #FEEABA 105.5%)  red/500 → cream/200 | 54 |
| gradient/screen/dark [고정] [새로] |  | linear-gradient(180deg, #7E7E7E -19.3%, #111111 58.1%)  gray/650 → gray/900 (다크 모드 화면 배경) | 다크 86–91 |
| gradient/glow/waiting [새로] |  | #FFED76 40% (원에 레이어 흐림 100) | 홈 기상 대기 |
| gradient/glow/mission [새로] |  | #FF6D6E 40% | 홈 인증 시간 |
| gradient/glow/success [새로] |  | linear #83C8F3 → #F9F2C2 | 홈 인증 성공 (아래쪽 원은 방향이 달라 스타일 미연결) |
| gradient/glow/fail [새로] |  | #FFB176 40% | 홈 인증 실패 |
| gradient/glow/off [새로] |  | #BABABA 40% | 홈 알람 꺼짐 |
| gradient/photo/bottom-fade [고정] [새로] |  | linear-gradient(180deg, rgba(0,0,0,0) 49.8%, rgba(0,0,0,.5) 100%)  투명 → static-black/a50 | 13, 20, 50 |

## 글자 대비 (기준 4.5:1, 비활성은 예외)

국제 접근성 기준(WCAG)처럼 비활성 글자는 대비 기준에서 빼요. 나머지 글자는 흰 배경과 화면 배경(#F5F5F5) 모두에서 4.5:1 이상이어야 해요.

| 글자 | 배경 | 대비 | 쓰는 곳 |
| --- | --- | --- | --- |
| #111111 | #FFFFFF | 18.9:1 통과 | fg/neutral/default — 흰 표면, 팝업·시트 설명 |
| #111111 | #F5F5F5 | 17.3:1 통과 | fg/neutral/default — 화면 배경 |
| #111111 | #A0D6FC | 12.2:1 통과 | 15·20 화면 하늘색 배경 |
| #111111 | #F84E4F | 5.6:1 통과 | 54 "빨리 미션 인증하기" |
| #6B6B6B | #F1F1F1 | 4.7:1 통과 | fg/neutral/muted — 회색 버튼 (gray/700) |
| #6B6B6B | #FFFFFF | 5.3:1 통과 | fg/neutral/subtle — 흰 표면 |
| #6B6B6B | #F5F5F5 | 4.9:1 통과 | fg/neutral/subtle — 화면 배경 |
| #554C0E | #FFED76 | 7.3:1 통과 | fg/on-brand — 노란 버튼 |
| #554C0E | #FFFBE4 | 8.3:1 통과 | fg/brand/selected — 선택 항목 |
| #D02223 | #FFFFFF | 5.3:1 통과 | fg/critical — 흰 배경 |
| #D02223 | #F5F5F5 | 4.9:1 통과 | fg/critical — 화면 배경 |
| #D02223 | #FDECEC | 4.7:1 통과 | fg/critical — Callout critical 아이콘·연한 배경 |
| #E12B2C | #F5F5F5 | 4.2:1 (테두리 3:1 통과, 글자에는 안 씀) | stroke/critical — 화면 배경 |
| #FFFFFF | #E12B2C | 4.58:1 통과 | fg/on-critical — 빨간 버튼 |
| #FFFFFF | #BA1819 | 6.5:1 통과 | fg/on-critical — 빨간 버튼 눌림 |
| #A8550A | #FFFFFF | 5.3:1 통과 | fg/warning — 흰 배경 |
| #A8550A | #F5F5F5 | 4.9:1 통과 | fg/warning — 화면 배경 |
| #1A7F52 | #FFFFFF | 5.0:1 통과 | fg/positive |
| #1F6FB5 | #FFFFFF | 5.3:1 통과 | fg/informative |
| #FFFFFF | #111111 | 18.9:1 통과 | 다크 · fg/neutral/default — 화면 배경 |
| #FFFFFF | #2A2A2A | 14.4:1 통과 | 다크 · fg/neutral/default — 기본 표면 |
| #C4C4C4 | #2A2A2A | 8.2:1 통과 | 다크 · fg/neutral/subtle — 기본 표면 |
| #C4C4C4 | #3F3F3F | 6.0:1 통과 | 다크 · fg/neutral/subtle — 떠 있는 면 |
| #F5F5F5 | #6B6B6B | 4.9:1 통과 | 다크 · fg/neutral/muted — 회색 버튼 |
| #FFED76 | #554C0E | 7.3:1 통과 | 다크 · fg/brand/selected — 선택 항목 |
| #FF8A8A | #3F3F3F | 4.6:1 통과 | 다크 · fg/critical — 떠 있는 면 |
| #F5A35C | #3F3F3F | 5.2:1 통과 | 다크 · fg/warning — 떠 있는 면 |
| #4CC98F | #3F3F3F | 5.0:1 통과 | 다크 · fg/positive — 떠 있는 면 |
| #66B5F2 | #3F3F3F | 4.7:1 통과 | 다크 · fg/informative — 떠 있는 면 |
| 잴 수 없음: 사진 카드 위 흰 글자(하단 페이드 α0.5로 보강), 14 잠금화면 일러스트 위 검정 글자. 배경이 이미지라 위치마다 대비가 달라요. | | | |

## Typography

폰트는 Pretendard예요. 행간은 SEED 값을 그대로 썼고, SEED에 없는 크기는 앞뒤 단계의 비율로 계산했어요. 굵기는 4종이에요. 136과 시간 피커는 Semantic에서 뺐어요.

| 단계 | font-size | line-height | 출처 |
| --- | --- | --- | --- |
| t1 | font-size/t1 = 11 | line-height/t1 = 15 | SEED (10/14에서 11/15로 올림) |
| t2 | font-size/t2 = 12 | line-height/t2 = 16 | SEED |
| t3 | font-size/t3 = 14 | line-height/t3 = 19 | SEED |
| t4 | font-size/t4 = 16 | line-height/t4 = 22 | SEED |
| t5 | font-size/t5 = 18 | line-height/t5 = 24 | SEED |
| t6 | font-size/t6 = 20 | line-height/t6 = 27 | SEED |
| t7 | font-size/t7 = 22 | line-height/t7 = 30 | SEED |
| t8 | font-size/t8 = 24 | line-height/t8 = 32 | SEED |
| t9 | font-size/t9 = 26 | line-height/t9 = 35 | SEED |
| t10 | font-size/t10 = 28 | line-height/t10 = 38 | SEED |
| t11 | font-size/t11 = 30 | line-height/t11 = 40 | 계산 (28/38과 32/42 사이) |
| t12 | font-size/t12 = 36 | line-height/t12 = 47 | 계산 (32/42와 40/52 사이) |
| t13 | font-size/t13 = 42 | line-height/t13 = 54 | 계산 (40/52와 48/60 사이) |
| t14 | font-size/t14 = 48 | line-height/t14 = 60 | SEED |

### 굵기 · Primitive

font-weight/regular 400 · font-weight/medium 500 · font-weight/semibold 600 · font-weight/bold 700

font-family/primary = Pretendard (본문) · font-family/point = OkDanDan (강조·포인트 글자, 2026-11-19 추가. 홈 그룹 이름 GroupTitle, Mission Card 제목. 텍스트 스타일 없이 font-size 변수와 함께 연결)

| Semantic 스타일 | Primitive 스타일 | 값 | 쓰는 곳 |
| --- | --- | --- | --- |
| 제목 | | | |
| text-style/title/lg | text-style/t9-bold | 26 / 35 Bold | 화면 안내 제목 (06, 08–12) |
| text-style/title/md | text-style/t8-bold | 24 / 32 Bold | 온보딩 질문 제목, 바텀시트 제목, 내용 대화상자(Dialog) 제목 (미션 성공 포함) |
| text-style/title/sm | text-style/t7-bold | 22 / 30 Bold | 확인 대화상자(AlertDialog) 제목 (권한 팝업) |
| 버튼·라벨 (크기별) | | | |
| text-style/label/lg | text-style/t5-bold | 18 / 24 Bold | 큰 버튼 (large 58) |
| text-style/label/md | text-style/t5-semibold | 18 / 24 Semibold | 중간 버튼 (높이 44): 요일 버튼 선택 |
| text-style/label/sm | text-style/t3-semibold | 14 / 19 Semibold | 작은 버튼: 칩 선택, 카드 이름 |
| text-style/label/xs | text-style/t1-semibold | 11 / 15 Semibold | 하단 탭 라벨 선택 |
| 본문 | | | |
| text-style/body/lg | text-style/t6-regular | 20 / 27 Regular | 옵션 리스트 항목 (선택 시 t6-semibold) |
| text-style/body/md | text-style/t5-regular | 18 / 24 Regular | 요일 버튼 비선택, 모달·팝업 설명 |
| text-style/body/sm | text-style/t4-regular | 16 / 22 Regular | 질문·시트 설명 |
| text-style/caption/md | text-style/t3-regular | 14 / 19 Regular | 카드 시각, 칩 비선택, 카메라 안내 |
| text-style/caption/sm | text-style/t2-regular | 12 / 16 Regular | 홈 꺼진 요일 (켜진 요일은 t2-bold) |

### 버튼 라벨을 크기별로 나눈 이유

버튼은 종류(노랑·회색·흰색 등)와 크기별로 컴포넌트가 여러 개 생겨요. 라벨 스타일은 **크기(lg·md·sm·xs)만** 정하고, 색은 버튼 종류가 정해요. 그래서 버튼 종류가 늘어도 라벨 스타일은 늘어나지 않아요.

예: 노란 큰 버튼 = `text-style/label/lg` + `fg/on-brand/solid/enabled`, 회색 큰 버튼 = `text-style/label/lg` + `fg/neutral/muted/enabled`

### Primitive를 바로 쓰는 곳 (허용)

한 화면에서만 쓰는 글자예요. SEED도 이런 글자는 스케일 스타일을 바로 써요. Primitive 스타일은 SEED·토스처럼 14단계 × 굵기 4종, 56개를 모두 만들어 두었어요(`text-style/t1-regular` ~ `t14-bold`). 어떤 글자든 스타일을 붙이고, 변수를 글자에 직접 연결하지 않아요.

- `text-style/t14-bold` — "기상미션 시작!" (15)
- `text-style/t13-bold` — 카메라 남은 시간
- `text-style/t12-bold` — 홈 알람 시각, "빨리 미션 인증하기"
- `text-style/t11-medium · t11-regular` — 기상미션 시작 설명, 잠금화면 날짜
- `text-style/t10-semibold · t7-regular` — 시간 피커 선택 값 · 비선택 값 (01)
- `text-style/t8-medium` — 잠금화면 "기상미션 하기"
- `text-style/t5-medium · t4-medium · t4-semibold` — 확인 시트 항목명·"요일 반복 건너뛰기", 홈 날짜, "나중에 초대할래요"

## Spacing · Dimension

### Primitive · SEED 방식 (x1 = 4px)

dimension/x0\_5 = 2 · dimension/x1 = 4 · dimension/x1\_5 = 6 · dimension/x2 = 8 · dimension/x2\_5 = 10 · dimension/x3 = 12 · dimension/x3\_5 = 14 · dimension/x4 = 16 · dimension/x4\_5 = 18 · dimension/x5 = 20 · dimension/x5\_5 = 22 · dimension/x6 = 24 · dimension/x7 = 28 · dimension/x8 = 32 · dimension/x9 = 36 · dimension/x10 = 40 · dimension/x11 = 44 · dimension/x12 = 48 · dimension/x12\_5 = 50 · dimension/x13 = 52 · dimension/x14\_5 = 58 · dimension/x16 = 64 · dimension/x18 = 72

### Semantic 4개

- **컬렉션:** 색과 달리 모드가 필요 없어서 Semantic에서 빼고, 모드가 하나인 `Spacing` 컬렉션으로 옮겼어요. 값은 `Dimension` 컬렉션에 연결돼 있어요.
- **이번에 뺀 것:** `between-groups`(24), `component-default`(8), `between-text`(6), `header-gutter`(20). 그 자리는 Primitive `dimension/x6` · `x2` · `x1_5` · `x5`를 바로 써요.
- **이름 변경:** `between-items` → `between-list`
- **이전에 뺀 것:** 시트·모달·헤더–리스트처럼 한정적인 이름, `between-buttons`, `content-to-action`, `between-rows`.

| Semantic 이름 | 값 | 쓰는 곳 | 반복 정도 |
| --- | --- | --- | --- |
| 가로 (spacing/x) | | | |
| spacing/x/global-gutter | x4\_5 · 18 | 화면 좌우 여백 (온보딩, 하단 버튼, 진행 바, 홈 위 문구). 홈 멤버카드 그리드만 예외로 10(dimension/x2_5) | 거의 모든 화면 |
| spacing/x/between-chips | x3\_5 · 14 | 칩 사이 | 02 화면 한 곳 (빼기 후보였지만 유지) |
| 세로 (spacing/y) | | | |
| spacing/y/between-list | x4 · 16 | 목록 항목 사이, 시트 내용–버튼 | between-items에서 이름 변경 |
| spacing/y/title-to-content | x14\_5 · 58 | 화면 제목 영역–본문 | 온보딩 3화면 |

크기 Semantic(`size/*`)은 기초 토큰에서 뺐어요. SEED처럼 버튼 높이 같은 크기는 나중에 컴포넌트를 만들 때 컴포넌트 안에서 정해요.

## Radius · Primitive 한 층

| 이름 | 값 | 쓰는 곳 | 바뀐 점 |
| --- | --- | --- | --- |
| radius/r1 | 6 | 작은 표시 (잠금화면 정지 사각형) | — |
| radius/r2 | 10 | 요일 버튼 | — |
| radius/r3 | 14 | 옵션 리스트 항목 | — |
| radius/r4 | 16 | 주요·회색 버튼, 모달 버튼 | — |
| radius/r5 | 20 | 홈 카드, 시간 피커 선택 줄, 모달·팝업 (SEED 방식) | 카드 18 → 20, 팝업 16 → 20, 미션 성공 28 → 20 |
| radius/r6 | 28 | 바텀시트 | 시트 30 → 28 |
| radius/full | 9999 | 진행 바, 칩, 탭 바, 탭 선택 표시, 캡슐, 토글, 아바타, 마스코트 원, 카메라 원형 버튼 | 100 · 999 · 9999 · 13 합침 |

## 그림자 · 층 (Elevation)

그림자는 SEED처럼 Primitive 한 층이에요. 층의 높낮이는 그림자보다 배경 토큰(`bg/layer/*`, `bg/overlay`)으로 나타내요.

| 이름 | 값 | 쓰는 곳 |
| --- | --- | --- |
| shadow/s1 [고정] | 0 1 4 0 · static-black/a13 | 잠금화면 정지 버튼, Slider 손잡이, CameraIconButton, InviteButton |
| shadow/s2 [고정] | 0 4 10 3 · static-black/a05 | 하단 탭 바, Toast, Snackbar |
| shadow/s3 [고정] | 0 4 16 0 · static-black/a13 | 예비 (모달은 딤 위라 쓰지 않음) |

| 층 단계 | 꼬끼오 요소 | 배경 | 그림자 |
| --- | --- | --- | --- |
| Global 0 · 바닥 | 화면 배경 | bg/layer/basement | 없음 |
| Global 1 · 기본 표면 | 옵션 항목, 요일 버튼, 칩, 홈 카드 | bg/layer/default | 없음 |
| Global 2 · 바텀시트 | 입력 정보 확인 시트 (05) | bg/overlay/default + bg/layer/floating | 없음 (딤으로 구분) |
| Global 3 · 대화상자 | 권한 팝업 (09–12), 미션 성공 모달 (19) | bg/overlay/default + bg/layer/floating | 없음 (딤으로 구분) |
| Local 2 · 떠 있는 요소 | 하단 탭 바 | bg/layer/glass | shadow/s2 |
| Local 2 · 떠 있는 버튼 | 잠금화면 정지 버튼 | bg/neutral/weak | shadow/s1 |
| Local 3 · 잠깐 뜨는 알림 | Toast, Snackbar | bg/neutral/solid (Toast) · bg/layer/floating (Snackbar) | shadow/s2 |

## 컴포넌트로 넘길 값

기초 토큰에서는 뺐지만, 컴포넌트를 만들 때 써야 하는 규칙이에요.

| 컴포넌트 | 규칙 | 쓰는 토큰 |
| --- | --- | --- |
| **바텀시트** | 화면 좌우 바깥 8, 안쪽 좌우 28. 폭 = 화면 폭 − 16 (402에서 386). 뒤에 딤, 그림자 없음. 시각 보정: 제목·설명·내용 슬롯은 좌우 2 안쪽(dimension/x0_5) | dimension/x2 · x7, radius/r6, bg/layer/floating, bg/overlay/default |
| **모달·팝업** [SEED 방식] | 폰: 폭 = 안전 영역 폭의 **90%** (402에서 362, 양옆 20). 태블릿(md 이상): 폭 **480**, 화면 끝과 최소 20. 최대 높이 화면의 80%, 넘치면 안쪽 스크롤. 안쪽 24, 설명–버튼 32. **AlertDialog**(확인): 제목 title/sm, 제목–설명 10, **가운데 정렬**. **Dialog**(내용): 제목 title/md, 제목–설명 6, 왼쪽 정렬, 내용 슬롯(최소 높이 없음, 내용 높이에 맞춤). 버튼은 ActionButton large(높이 58), 2개면 꽉 채움·간격 8. 뒤에 딤, 그림자 없음. **시각 보정:** 제목·설명·내용 슬롯은 버튼보다 좌우 2 안쪽(dimension/x0_5) | dimension/x6 · x8 · x2_5 · x1_5 · x2 · x14_5 (버튼 높이), radius/r5 · r4 (버튼), text-style/title/sm · title/md, text-style/body/md, bg/layer/floating, bg/overlay/default |
| **홈 카드 (멤버 그리드)** | 인원별 배치 **확정**. 2명: 1열×2, 382×285 · 3명: 1열×3, 382×187.3 · 4명: 1열×4, 382×138.5 · 5·6명: 2열×3, 187×138.5 · 7·8명: 2열×4, 187×138.5. 그리드 좌우 여백은 예외로 10(dimension/x2_5), 위 문구는 global-gutter 18. 5~8명은 `Size=compact`. 한 화면의 카드는 모두 같은 크기, 화면 높이 874 고정·스크롤 없음. 2~4명·7~8명은 하단 탭 위 여백 8, 5·6명은 7·8명과 같은 카드 크기를 써서 아래가 남아요. 홀수면 마지막 카드는 왼쪽 칸. 세로로 찍은 사진을 카드에 꽉 채워 잘라 보여줘요 | dimension/x2 · x2_5, spacing/x/global-gutter, radius/r5 |
| **홈 카드 배경 일러스트** | 캔버스 **1440 × 1120 (9:7)**, 중심 (720, 560). 카드를 꽉 채우고(FILL) 가운데 기준으로 잘림. 보이는 세로 범위: 2명·5~8명 거의 전체, 3명 y 207~913, 4명 y 299~821. **잘리지 않는 영역**(필수) 가로 전체 × y 299~821. **얼굴 안전영역**(권장) 가로 전체 × y 445~675 → 마스코트 얼굴은 중심에 지름 230 이하. 위 y 299~445·아래 y 675~821은 배지·이름 글자 자리(4명 카드 기준). empty 카드에는 얼굴 그림을 쓰지 않음. **크기별 확대**: 이미지는 1장, MemberCard `Size=regular`(2~4명, 1배)와 `Size=compact`(5~8명, 187×138.5, 같은 이미지를 가운데 기준 **2배 확대**). 2배일 때 보이는 범위 x 360~1080 · y 293~827, 얼굴(지름 230)은 약 60px로 2~4명 카드(약 61px)와 거의 같은 크기이고 위·아래 글자 자리와 겹치지 않음. 바깥 장식은 잘려도 됨. 카드 글자 자리가 바뀌면 다시 계산 | Figma: Components › Illustration Guide · MemberCard 배경 (9:7) |
| **옵션 목록 항목** | 높이 **72** (74에서 4의 배수로 맞춤) | dimension/x18, radius/r3, text-style/body/lg |
| **ActionButton 높이** | xsmall 32 · small 36 · medium 50 · large 58. 눌리는 영역은 최소 44×44 | dimension/x8 · x9 · x12_5 · x14_5 |
| **Chip 높이** | small 32 · medium 36 · large 40. 칩은 medium 버튼(44)보다 작게 써요 | dimension/x8 · x9 · x10 |
| **ActionButton ghost** | 글자색은 fg/neutral/subtle (default에서 두 단계 약하게), 굵기는 한 단계 낮춰 large text-style/label/md · 나머지 text-style/label/sm (SemiBold). disabled 글자색은 fg/neutral/default/disabled | fg/neutral/subtle |
| **ActionButton loading** | 크기·색은 enabled와 같고, 아이콘·라벨은 숨기고 가운데 Loader(xsmall·small 16, medium·large 24)를 라벨 색으로 보여줘요. 누를 수 없어요 | Loader |
| **Toast** | 버튼 없음, 3초 뒤 사라짐. 화면 아래쪽, BottomActionBar가 있으면 그 위로 12. 폭은 좌우 18을 뺀 FILL | bg/neutral/solid, fg/on-neutral/solid, text-style/body/sm, radius/r3, shadow/s2 |
| **Snackbar** | 실행 버튼 1개(ActionButton ghost). 5초 뒤 사라지고 버튼을 누르면 바로 닫혀요. 위치는 Toast와 같아요. Tone은 앞 아이콘 색만 바꿔요 | bg/layer/floating, text-style/body/sm, radius/r3, shadow/s2 |
| **Tooltip · HelpBubble** | Tooltip: 짧은 한 줄, 글자 길이만큼 늘어나요. HelpBubble: 폭 260, 설명은 줄바꿈, 닫기를 누를 때까지 남아요. Placement top·bottom × Arrow start·center·end | bg/neutral/solid, fg/on-neutral/solid, radius/r2 · r3, text-style/caption/md · label/sm |
| **Banner** | 화면 위쪽(상단 바 StepNavigation·TopNavigation 아래), 폭 402 꽉 참, 둥글기 없음. 해결하거나 닫을 때까지 남아요. Tone 6가지 | bg/{tone}/weak/enabled, fg/{tone}/default/enabled, spacing/x/global-gutter |
| **Callout** | 본문 폭 366(FILL) 둥근 판, 닫기 없음. **링크 글자는 한 줄이라 줄바꿈되지 않아요. 공백 포함 20자 이내**로 써요(글자 영역 302 기준 한글 최대 약 24자, 넘으면 잘려요). 테두리 1과 아이콘은 Tone 색. Message 글자색만 예외로 토큰이 아닌 #111111 불투명도 80%예요(규칙 70%의 임시 예외, 다크 모드에서 바뀌지 않아요). 아이콘은 Tone별 꽉 찬 아이콘 24: neutral·brand·informative `info-fill`, critical·warning `exclamation-fill`, positive `check-fill` | bg/{tone}/weak/enabled, stroke/critical/default · fg/{tone}/default (테두리·아이콘), radius/r3, text-style/label/sm · caption/md |
| **TextField** | 높이 58(ActionButton large와 같음). 입력 칸은 흰 판 + 테두리(enabled stroke/neutral/muted 1, disabled stroke/neutral/default/disabled 1)이고 입력 전후 모양이 같아요. 방 이름은 10자 제한이라 Count에 "0/10"처럼 보여줘요. focused 노란 테두리 2, error 빨간 테두리 + 빨간 도움말 | dimension/x14_5, radius/r3, stroke/brand/solid · stroke/critical · stroke/neutral/default/disabled · stroke/neutral/muted, bg/layer/default, text-style/body/sm |
| **HeroTextField** | 한 화면에서 글자 쓰기가 주요 행동일 때(예: 방 이름). 테두리 없이 가운데 큰 글자(t13-medium 42) + 아래 글자 수. Filled × State(enabled·focused·error·disabled)는 TextField와 같고, focused는 커서 2×44, error는 도움말·글자 수 빨강 | text-style/t13-medium · caption/md, fg/neutral/default · muted · subtle, fg/critical, fg/brand/default, dimension/x5 · x2 · x0_5 · x11 |
| **ListRow · ListGroup · ListHeader** | ListRow 폭 366(화면에서 FILL), 좌우 16·위아래 14, 글자 body/sm. ListGroup 흰 카드 r4, 위아래 8, 화면 좌우 18, 카드 사이 14, 카드 안 구분선 없음. 묶음 제목은 카드 안 label/sm. ListHeader large는 탭 첫 화면 제목(TopNavigation과 같은 높이 60, 위아래 8, 제목 칸 44 가운데) | spacing/x/global-gutter, dimension/x2 · x3_5 · x4, radius/r4, bg/layer/default, bg/transparent/default/pressed, text-style/body/sm · label/sm · title/sm |
| **Checkbox · Radio** | 24, 눌리는 영역은 44×44로 넓혀요. Checkbox box는 radius/r2, line은 체크만 | bg/brand/solid, fg/on-brand/solid, Radio stroke/neutral/weak · Checkbox stroke/neutral/muted (선택 안 됨) · 비활성 fg/neutral/default/disabled (Checkbox box 선택 안 됨 비활성 테두리는 stroke/neutral/default/disabled) |
| **MemberSelectRow** | 바텀시트에서 멤버 한 명 고르기. 높이 52, Avatar 52 + 이름 + Checkbox, 사이 12. 줄 사이 16은 목록 프레임에서. disabled는 이름 비활성 글자색 + 아바타 바탕 비활성 · 실루엣 40%(토큰 없음) | dimension/x3, spacing/y/between-list, text-style/label/lg, fg/neutral/default · fg/neutral/default/disabled, bg/transparent/default/pressed, bg/neutral/weak/disabled |
| **SelectBox sm · SelectBoxGroup** | SelectBox Size=sm은 시트 안 목록 항목: 최소 334×52, 안쪽 위아래 14·좌우 16, 글자 body/sm(선택 t4-semibold), 선택 안 됨 테두리 subtle. SelectBoxGroup은 sm 2~6개를 사이 10으로 쌓은 묶음(폭 334) | dimension/x13 · x3_5 · x4 · x2_5, radius/r3, stroke/neutral/subtle, bg/brand/weak/selected, stroke/brand/weak/selected, text-style/body/sm · t4-semibold |
| **MenuRow · MenuList** | 시트 안 행동 메뉴. MenuRow 338×50, 아이콘 22 + 글자 body/sm, 사이 12. enabled 안쪽 위아래 14·좌우 0, pressed 좌우 16 + 바탕 pressed r2. Tone critical은 글자·아이콘 모두 critical. MenuList는 2~3줄, 줄 사이 없음 | dimension/x5_5 · x3 · x3_5 · x4, radius/r2, bg/transparent/default/pressed, fg/neutral/default · fg/critical/default, text-style/body/sm |
| **UserRow** | 사람 + 작은 버튼 줄(차단한 사용자 목록). 366×60, 안쪽 위아래 14·좌우 16, 사이 12. Avatar 24 원 + 이름 body/sm + 버튼 높이 32(바탕 neutral/weak, 글자 t3-bold muted) | dimension/x3_5 · x4 · x3 · x8, radius/full, bg/neutral/muted · bg/neutral/weak, fg/neutral/muted, bg/transparent/default/pressed, text-style/body/sm · t3-bold |
| **Loader · Skeleton** | Loader small 16 · medium 24 · large 40, Figma에는 멈춘 모양만(1바퀴 약 0.8초). Skeleton은 회색 판 하나, 반짝임 없음 | fg/neutral/subtle · fg/brand/default · fg/on-brand, bg/neutral/weak |
| **ProgressBar · Slider** | ProgressBar 두께는 regular 6 하나, Tone은 brand·neutral·critical. 가로형과 세로형(카메라 미리보기 오른쪽, 아래에서부터 채움, 시간 배지는 세로 회전 title/lg)이 있어요. Fill로 남은 양을 표시. 카메라 인증 시간은 10분이고 촬영→업로드 확인까지 계속 흘러요. 남은 시간 3분 이하면 Tone=critical(막대·시간 배경 빨강). Slider 막대 6, 손잡이 24(누르면 28), 값 말풍선은 Tooltip | dimension/x1_5, text-style/t13-bold · title/lg · caption/md, bg/brand/solid, bg/critical/solid, fg/on-critical, bg/neutral/weak, shadow/s1 |
| **카메라 화면** | CameraShutter 88(고정 크기), CameraIconButton 원 48 + 라벨(아이콘 선 굵기 2), CameraFrame(미리보기 4:3, 382×509, radius/r6, 세로 ProgressBar 포함), PhotoThumbnail(찍은 사진 4:3, 366×275, radius/r6, 노란 테두리 1). 밝은 화면이라 일반 테마 토큰을 써요 | dimension/x12, radius/r6, stroke/brand/weak/selected |
| **MemberCard 상태** | Status waiting·done·missed·off·empty·disabled·deleted, Size regular·compact. 내 카드도 다른 카드와 같아요(테두리 없음). done은 사진 + 하단 페이드 + 이름·시각. empty는 InviteButton(44)을 누르면 바로 초대 공유. disabled(차단한 멤버)는 empty 무늬 흑백 + 비활성 바탕 + 이름, + 없음. deleted(사진을 지운 멤버)는 일러스트 + 이름·시각 | gradient/photo/bottom-fade, text-style/label/sm, bg/neutral/weak/disabled |

출처: Figma Kkokkio\_01\_Exploration › "디자인 시스템" 섹션, test 페이지 검토 보드, SEED Design System(seed-design.io) Foundations 문서. AI용 문서(tokens.json, llms.txt)는 아직 만들지 않았어요. 여기 적은 토큰은 모두 Figma 변수·스타일로 등록돼 있어요(2026-11-09 Figma와 대조).
