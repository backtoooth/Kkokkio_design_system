# 꼬끼오 디자인 시스템 계약

> AI가 와이어프레임만 보고도 꼬끼오에 맞는 디자인을 Figma로 만들 수 있게 정리한 약속이에요. 토큰 이름 규칙, 컴포넌트를 쓰는 맥락, 넣을 수 있는 값, 확인하는 법, 접근성 요구사항을 담았어요.
>
> 기준 Figma 파일: [Kkokkio_01_Exploration](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration) · Components 페이지 · 2026-11-09 Figma에서 다시 읽은 값

여기에 없는 값이나 컴포넌트를 쓰면 시스템을 우회한 거예요. 필요한 게 없으면 새로 만들지 말고 먼저 디자인 시스템 담당자에게 알려요.

- 토큰 값의 근거와 검토 기록 → [design-tokens.md](design-tokens.md)
- 토큰 이름 읽는 법 자세히 → [naming-rules.md](naming-rules.md)
- 이 문서 → 무엇을 어디서 가져와 어떻게 쓰고, 어떻게 확인하는지

## 목차

1. [어디에서 가져오나요](#1-어디에서-가져오나요)
2. [토큰 계약](#2-토큰-계약)
3. [컴포넌트 계약](#3-컴포넌트-계약)
4. [개발자에게 전할 디자인 규칙](#4-개발자에게-전할-디자인-규칙)
5. [제대로 썼는지 확인하는 법](#5-제대로-썼는지-확인하는-법)
6. [접근성 요구사항](#6-접근성-요구사항)
7. [알려진 한계](#7-알려진-한계)

---

## 1. 어디에서 가져오나요

모두 Figma 파일 Kkokkio\_01\_Exploration에서 가져와요.

| 무엇 | 위치 | 가져오는 법 |
| --- | --- | --- |
| 색 · 간격 · 크기 · 둥글기 · 글자 재료 | Figma 변수. 컬렉션 6개: `Primitive`(숨김) · `Semantic`(Light/Dark) · `Spacing` · `Dimension` · `Radius` · `Typography` | 속성 패널에서 변수를 고름. **Primitive 색은 직접 고르지 않아요** |
| 글자 스타일 | Text Style `text-style/…` | 글자에 스타일을 붙임. 크기·굵기를 직접 바꾸지 않음 |
| 그림자 | Effect Style `shadow/s1`–`s3` | 레이어에 스타일을 붙임 |
| 그라디언트 | Paint Style `gradient/…` | 채우기에 스타일을 붙임 |
| 컴포넌트 | Components 페이지, 섹션 `01 Actions` ~ `11 Icons` | Assets 패널에서 인스턴스로 놓음. **Detach 금지** |
| 브랜드·SNS 아이콘 | 섹션 `11 Icons · 아이콘`: `Icon/Alarm` · `Icon/Record` · `Icon/Settings`, `apple` · `kakao` | 인스턴스로 놓음 |
| 일반 아이콘 | 커뮤니티 라이브러리 "4,000+ Free Icons" (Hugeicons, MIT) | 컴포넌트의 아이콘 속성(Instance swap)으로 바꿈. 아이콘 구조가 `elements` › `Vector`라 바꿔도 색이 따라감 |
| SNS 브랜드 색 | 섹션 `11 Icons`의 `apple` · `kakao` 컴포넌트 | 토큰이 아니라 이 컴포넌트에서 값을 가져와요(3장 11) |

다른 라이브러리(iOS UI Kit 등)는 상태 바·홈 표시줄·공유 시트·시스템 권한 창처럼 **OS가 그리는 화면을 시안에 보여줄 때만** 써요. 꼬끼오 UI에는 쓰지 않아요.

---

## 2. 토큰 계약

### 2.1 층과 이름 형식

| 종류 | 층 | Primitive 형식 | Semantic 형식 | 화면에서 쓰는 것 |
| --- | --- | --- | --- | --- |
| 색 | 2층 | `palette/{계열}/{단계}` | `{속성}/{역할}/{변형}/{상태}` | **Semantic만** |
| 그라디언트 | 1층 | 팔레트 색을 씀 | `gradient/{쓰임}/{변형}` | 스타일 |
| 글자 스타일 | 2층 | `text-style/{t단계}-{굵기}` | `text-style/{역할}/{크기}` | Semantic 우선, 없으면 Primitive |
| 글자 재료 | 재료 | `font-size/t{n}` · `line-height/t{n}` · `font-weight/{굵기}` · `font-family/primary` · `font-family/point`(OkDanDan, 강조) | — | 직접 쓰지 않음 (스타일 안에만). 예외: OkDanDan 글자는 텍스트 스타일이 없어 `font-family/point` + `font-size`를 직접 연결 |
| 간격 | 2층 | `dimension/x{배수}` (x1 = 4, 반 단계 `_5`) | `spacing/{x\|y}/{관계}` | Semantic 우선, 없으면 Primitive |
| 크기 | 1층 | `dimension/x{배수}` | 없음 | Primitive (컴포넌트 안에서) |
| 둥글기 | 1층 | `radius/{r1–r6 · full}` | 없음 | Primitive |
| 그림자 | 1층 | `shadow/{s1–s3}` | 없음 | Primitive |

**색 Semantic 네 칸**

| 칸 | 값 |
| --- | --- |
| ① 속성 | `fg` 글자·아이콘 · `bg` 배경 · `stroke` 테두리 |
| ② 역할 | `layer` 깔리는 면 · `neutral` 일반 · `brand` 주요 행동 · `critical` 오류 · `warning` 주의 · `positive` 성공 · `informative` 안내 · `overlay` 딤 · `on-brand` / `on-neutral` / `on-critical` 진한 면 위 글자 · `static-white` 항상 흰색 · `transparent` 판 위 눌림 덧칠 |
| ③ 변형 | 글자 `default` → `muted` → `subtle` · 채움 `solid` → `muted` → `weak` · layer `basement` → `default` → `floating` · `glass` |
| ④ 상태 | `enabled` · `pressed` · `selected` · `disabled` (항상 채움) |

**bg 고르는 순서:** 위에 다른 요소를 올리나? → 예면 `bg/layer/…`. 아니면 뜻에 맞는 역할(`brand`·`neutral`·상태색) → 진하기(`solid`·`muted`·`weak`) → 상태.

**이름에 넣지 않는 것:** 화면·컴포넌트 이름, 층 이름(Primitive·Semantic), 색 이름(Semantic 안에), 픽셀 값.

### 2.2 색 Semantic (49개, 넣을 수 있는 값 전부)

`[고정]`은 다크 모드에서도 바뀌지 않는 색이에요.

| 토큰 | Light | Dark | 쓰는 곳 | Figma 범위 |
| --- | --- | --- | --- | --- |
| **fg · 글자와 아이콘** | | | | 채우기·글자·선 |
| fg/neutral/default/enabled | gray/900 | gray/00 | 제목, 본문, 기본 아이콘 | |
| fg/neutral/muted/enabled | gray/700 | gray/100 | 회색 버튼 글자 | |
| fg/neutral/subtle/enabled | gray/700 | gray/500 | 보조 글자, 비선택, ghost 버튼 글자 | |
| fg/neutral/default/disabled | gray/600 | gray/600 | 비활성 글자·아이콘 | |
| fg/brand/default/enabled | yellow/900 | yellow/400 | 노란 강조 글자, Loader brand | |
| fg/brand/default/selected | yellow/900 | yellow/400 | 선택된 요일·옵션·칩 글자 | |
| fg/on-brand/solid/enabled | yellow/900 | yellow/900 | 노란 면 위 글자 | |
| fg/on-neutral/solid/enabled | gray/00 | gray/900 | 검정 면 위 글자 (Toast, Tooltip) | |
| fg/on-critical/solid/enabled [고정] | static-white | static-white | 빨간 버튼 글자 | |
| fg/static-white/default/enabled [고정] | static-white | static-white | 사진 위 글자 | |
| fg/static-black/default/enabled [고정] | gray/900 | gray/900 | 흰 버튼 글자·아이콘 | |
| fg/critical/default/enabled | red/650 | red/300 | 오류 글자 | |
| fg/warning/default/enabled | orange/700 | orange/300 | 주의 글자 | |
| fg/positive/default/enabled | green/700 | green/300 | 성공 글자 | |
| fg/informative/default/enabled | sky/700 | sky/400 | 안내 글자 | |
| **bg · 면 (layer)** | | | | 프레임·도형 채우기 |
| bg/layer/basement/enabled | gray/100 | gray/900 | 화면 배경 | |
| bg/layer/default/enabled | gray/00 | gray/850 | 기본 판 (옵션, 카드, 입력칸) | |
| bg/layer/default/pressed | gray/300 | gray/800 | 흰 판 눌림 | |
| bg/layer/floating/enabled | gray/00 | gray/800 | 시트, 대화상자, Snackbar | |
| bg/layer/glass/enabled | static-white/a60 | gray-alpha/800-a80 | 하단 탭 바 | |
| **bg · 채움** | | | | 프레임·도형 채우기 |
| bg/neutral/solid/enabled | gray/900 | gray/00 | 검정 버튼, Toast·Tooltip 판 | |
| bg/neutral/solid/pressed | gray/800 | gray/300 | 검정 버튼 눌림 | |
| bg/neutral/muted/enabled | gray/400 | gray/650 | 토글 꺼짐, Avatar 바탕 | |
| bg/neutral/weak/enabled | gray/250 | gray/700 | 회색 버튼, 입력 전 판 | |
| bg/neutral/weak/pressed | gray/300 | gray/650 | 회색 버튼 눌림 | |
| bg/neutral/weak/selected | gray/250 | gray/700 | 하단 탭 선택 표시 | |
| bg/neutral/weak/disabled | gray/250 | gray/700 | 비활성 버튼 | |
| bg/brand/solid/enabled | yellow/400 | yellow/400 | 주요 버튼 | |
| bg/brand/solid/pressed | yellow/500 | yellow/500 | 주요 버튼 눌림 | |
| bg/brand/solid/selected | yellow/400 | yellow/400 | 칩 선택, 토글 켜짐 | |
| bg/brand/weak/enabled | yellow/100 | yellow/900 | Banner·Callout brand | |
| bg/brand/weak/selected | yellow/100 | yellow/900 | 요일·옵션 선택 | |
| bg/critical/solid/enabled | red/600 | red/600 | 빨간 버튼, 알림 점 | |
| bg/critical/solid/pressed | red/700 | red/700 | 빨간 버튼 눌림 | |
| bg/critical/weak/enabled | red/100 | red/900 | Banner·Callout critical | |
| bg/warning/weak/enabled | orange/100 | orange/900 | Banner·Callout warning | |
| bg/positive/weak/enabled | green/100 | green/900 | Banner·Callout positive | |
| bg/informative/weak/enabled | sky/100 | sky/900 | Banner·Callout informative | |
| bg/transparent/default/pressed | static-black/a05 | static-white/a10 | 판 위 눌림 덧칠 (ListRow, 선택+눌림) | |
| bg/static-white/solid/enabled [고정] | static-white/a80 | static-white/a80 | 사진·색 배경 위 반투명 흰 면 | |
| bg/static-white/weak/enabled [고정] | static-white/a60 | static-white/a60 | 색 배경 위 옅은 흰 면 | |
| bg/static-white/strong/enabled [고정] | static-white | static-white | 색 배경 위 흰 버튼 | |
| bg/static-white/strong/pressed [고정] | gray/300 | gray/300 | 흰 버튼 눌림 | |
| bg/overlay/default/enabled [고정] | static-dim/a65 | static-dim/a65 | 대화상자·시트 뒤 딤 | |
| **stroke · 테두리** | | | | 선 색 |
| stroke/neutral/default/enabled | gray/600 | gray/500 | outlineStrong | |
| stroke/neutral/default/disabled | gray/300 | gray/800 | 비활성 테두리 | |
| stroke/neutral/muted/enabled | gray/400 | gray/700 | 구분선, outlineWeak, 입력칸 테두리, Checkbox 선택 안 됨 테두리 | |
| stroke/neutral/weak/enabled | gray/500 | gray/650 | Radio 선택 안 됨 테두리(enabled·pressed), Checkbox 선택 안 됨 눌림 (접근성 예외, 6.1) | |
| stroke/neutral/subtle/enabled | gray/300 | gray/800 | 카드 안 얇은 구분선(0.5). 아코디언이 펼쳐질 때 스위치 줄과 펼친 줄 사이 (2026-11-11 추가) | |
| stroke/brand/solid/enabled | yellow/500 | yellow/500 | 포커스, 찍은 사진 | |
| stroke/brand/weak/selected | yellow/400 | yellow/400 | 요일·옵션 선택 테두리 | |
| stroke/critical/default/enabled | red/600 | red/300 | 입력 오류 테두리 | |

Primitive 팔레트(51개)는 [design-tokens.md › 색 · Primitive](design-tokens.md#색--primitive)에 있어요. 화면에서는 쓰지 않아요.

### 2.3 크기 · 간격 · 둥글기

| 토큰 | 값 | 범위 |
| --- | --- | --- |
| dimension/x0_5 · x1 · x1_5 · x2 · x2_5 · x3 · x3_5 · x4 · x4_5 · x5 · x6 · x7 · x8 · x9 · x10 · x11 · x12 · x12_5 · x13 · x14_5 · x16 · x18 | 2 · 4 · 6 · 8 · 10 · 12 · 14 · 16 · 18 · 20 · 24 · 28 · 32 · 36 · 40 · 44 · 48 · 50 · 52 · 58 · 64 · 72 | 크기·간격 |
| spacing/x/global-gutter | x4_5 = 18 | 화면 좌우 여백 |
| spacing/x/between-chips | x3_5 = 14 | 칩 사이 |
| spacing/y/between-list | x4 = 16 | 목록 항목 사이, 시트 내용–버튼 |
| spacing/y/title-to-content | x14_5 = 58 | 화면 제목 영역–본문 |
| radius/r1 · r2 · r3 · r4 · r5 · r6 · full | 6 · 10 · 14 · 16 · 20 · 28 · 9999 | 모서리 |

### 2.4 글자 · 그림자 · 그라디언트

| Semantic 글자 스타일 | 크기/행간 · 굵기 | 쓰는 곳 |
| --- | --- | --- |
| text-style/title/lg | 26/35 Bold | 화면 안내 큰 제목, 워드마크 |
| text-style/title/md | 24/32 Bold | 질문 제목 (ScreenTitle), 시트·Dialog 제목 |
| text-style/title/sm | 22/30 Bold | AlertDialog 제목, ListHeader large |
| text-style/label/lg | 18/24 Bold | ActionButton large |
| text-style/label/md | 18/24 SemiBold | ListHeader small, ghost large, 선택 요일 |
| text-style/label/sm | 14/19 SemiBold | 칩 선택, 카드 이름, ghost 작은 버튼 |
| text-style/label/xs | 11/15 SemiBold | 하단 탭 선택 |
| text-style/body/lg | 20/27 Regular | 옵션 항목 |
| text-style/body/md | 18/24 Regular | 대화상자 설명 |
| text-style/body/sm | 16/22 Regular | 설명, 입력 글자, Toast |
| text-style/caption/md | 14/19 Regular | 보조 글자, 도움말 |
| text-style/caption/sm | 12/16 Regular | 아주 작은 안내 |

Primitive 글자 스타일 `text-style/t{1–14}-{regular|medium|semibold|bold}`는 Semantic에 맞는 게 없을 때만 써요. 예: 숫자 강조 `t13-bold`(QuantityPicker, 카메라 남은 시간), 버튼 작은 라벨 `t3-bold`.

| 그림자 | 값 | 쓰는 곳 |
| --- | --- | --- |
| shadow/s1 | 0 1 4 0 · static-black/a13 | 떠 있는 버튼, Slider 손잡이, CameraIconButton, InviteButton |
| shadow/s2 | 0 4 10 3 · static-black/a05 | 하단 탭 바, Toast, Snackbar |
| shadow/s3 | 0 4 16 0 · static-black/a13 | 예비 |

그라디언트: `gradient/screen/yellow` · `screen/sky` · `screen/sky-cream` · `screen/red-cream` · `screen/dark`(다크 화면 배경) · `photo/bottom-fade`(사진 하단) · 홈 배경 번짐 `glow/waiting` · `glow/mission` · `glow/success` · `glow/fail` · `glow/off`.

### 2.5 토큰 사용 규칙

1. 색·간격·둥글기는 **토큰에 연결**해요. 숫자나 HEX를 직접 넣지 않아요.
2. 색은 **Semantic만** 써요. 팔레트(`palette/…`)를 화면에서 직접 쓰지 않아요.
3. 글자는 **스타일을 붙여요.** 크기·행간·굵기 변수를 글자에 따로 연결하지 않아요.
4. 필요한 토큰이 없으면 **새로 만들지 말고 먼저 알려요.** 반복되는 값이면 Primitive를 먼저 추가하고 Semantic을 만들어요.
5. **예외(직접 넣어도 되는 값):** 고정 크기(화면 402×874, 안전 영역 59·34, 아이콘 16·20·24), 최소·최대 크기, 선 굵기(1·2·4), 불투명도(Switch 비활성 40%, StepIndicator 남은 칸 10%, loading 내용 0%). 색 예외: 소셜 로그인 브랜드 색, Callout Message 글자색(#111111 · 80%, 규칙 70%의 임시 예외).

### 2.6 토큰 정상 사용 vs 반례

| | 정상 | 반례 (시스템 우회) |
| --- | --- | --- |
| 색 | 주요 버튼 배경 = `bg/brand/solid/enabled` | 배경에 `#FFED76` 직접 입력, 또는 `palette/yellow/400` 직접 연결 |
| 상태 | 눌림 = `bg/brand/solid/pressed` | 눌림을 불투명도 80%로 흉내 |
| 다크 | 사진 위 글자 = `fg/static-white/default/enabled` | 사진 위 글자에 `fg/neutral/default` → 다크에서 반전돼 사라짐 |
| 간격 | 화면 좌우 = `spacing/x/global-gutter` | 좌우 여백 18을 숫자로 입력 |
| 글자 | 제목에 `text-style/title/md` | 24 Bold를 직접 지정 (스타일 없음) |
| 새 값 | 없는 값은 담당자에게 알림 → `dimension/x14_5` 추가 후 연결 | 58을 숫자로 넣고 넘어감 |

---

## 3. 컴포넌트 계약

### 3.1 공통 규칙

- **인스턴스로만 써요.** Detach하거나 비슷한 걸 새로 그리지 않아요. 이미 있는 컴포넌트를 다시 만들면 반례예요.
- **속성은 정해진 값만 넣어요.** 아래 표에 없는 값(예: ActionButton Size=xlarge)은 없어요.
- **State로 상태를 보여줘요.** 비활성·오류·로딩·눌림·포커스는 해당 State 변형을 골라요. 불투명도나 색을 직접 바꿔 흉내 내지 않아요.
- **짝으로 움직이는 속성이 있어요.** `Show X` Boolean과 `X`(글자·아이콘)는 한 쌍이에요. 보이게 했으면 내용을 꼭 채우고, 숨겼으면 내용은 신경 쓰지 않아요.
- **슬롯(Slot)** 에는 레이어·인스턴스를 바로 넣어요. 슬롯이 아닌 곳에 레이어를 끼워 넣지 않아요.
- **눌리는 영역은 최소 44×44예요.** 보이는 크기가 작으면 눌리는 영역만 넓혀요(6장).
- **테두리는 레이아웃에서 빼요.** 선택해도 내용이 흔들리지 않아요.
- 아이콘 자리 기본값 `dashed-line-02`(점선 네모)는 **더미**예요. 실제 화면에 남기면 반례예요.
- **Figma 컴포넌트 설명은 세 줄이에요.** 언제 쓰나 / 속성(바꿀 수 있는 값) / 주의(하면 안 되는 것, 대신 쓸 것). 토큰 이름·여백 같은 내부 수치는 설명에 쓰지 않고 이 문서에 둬요.

### 3.2 컴포넌트 목록 (섹션 순서)

| 섹션 | 컴포넌트 |
| --- | --- |
| 01 Actions · 버튼 | ActionButton, BottomActionBar |
| 02 Selection · 고르기 | Checkbox, Radio, Switch, Chip, WeekdayToggle, SelectBox, SelectBoxGroup, RadioBox |
| 03 Input · 입력 | TextField, HeroTextField, QuantityPicker, Slider |
| 04 Navigation · 이동 | StepIndicator, StepNavigation, TopNavigation, BottomNavigationItem, BottomNavigation |
| 05 Layout · 목록·구분 | Divider, ListHeader, ListRow, ListGroup, MemberSelectRow, MenuRow, MenuList, UserRow |
| 06 Presentation · 떠 있는 판 | Grabber, BottomSheet, AlertDialog, Dialog |
| 07 Communication · 알림·안내 | NotificationBadge, Toast, Snackbar, Banner, Callout, Tooltip, HelpBubble |
| 08 Status · 진행·로딩 | Loader, ProgressBar, Skeleton |
| 09 Content · 표시 | Avatar, ScreenTitle, Character |
| 10 Kkokkio · 꼬끼오 전용 | InviteButton, MemberCard, CameraShutter, CameraIconButton, CameraFrame, PhotoThumbnail |
| 11 Icons · 아이콘 | Icon/Alarm · Icon/Record · Icon/Settings (브랜드), apple · kakao (SNS) |

각 컴포넌트는 같은 형식으로 적었어요: **언제 쓰나 · 속성과 값 · 확인 · 정상 · 반례.** 속성 표의 굵은 값이 기본값이에요.

---

### 01 Actions · 버튼

#### ActionButton

**언제 쓰나:** 명확한 행동을 실행할 때(다음, 허용, 사진 올리기). 화면 하단 CTA는 large. 선택을 표시하는 데는 쓰지 않아요(→ Chip, SelectBox).

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Variant | Variant | **brandSolid** (주요) · neutralSolid (검정) · neutralWeak (회색, 보조) · criticalSolid (삭제·위험) · brandOutline · neutralOutline · ghost (글자만, fg/neutral/subtle) · whiteSolid (색 배경 위 흰 버튼, `bg/static-white/strong` + `fg/static-black`, 다크에서도 같음) |
| Size | Variant | **large** 58 (x14_5) · medium 50 (x12_5) · small 36 (x9) · xsmall 32 (x8) |
| Layout | Variant | **withText** · iconOnly |
| State | Variant | **enabled** · pressed · disabled · loading (내용 숨김 + 가운데 Loader) |
| Show Prefix Icon | Boolean | **false** · true (withText에서만) |
| Icon | Instance swap | 아이콘 팩 아이콘 (기본 더미) |
| Label | Text | 글자 (기본 "버튼") |

- 폭: large 366 · medium 314 고정 → 화면에서 FILL. small·xsmall은 글자 길이만큼.
- 라벨: large `label/lg`, 나머지 `t3-bold`. ghost는 한 단계 가볍게(`label/md` · `label/sm`).
- whiteSolid: 빨간 배너·사진처럼 색 배경 위에서만 써요(예: 홈 인증 시간 미션 배너의 "미션하기"). 눌림 `bg/static-white/strong/pressed`, 비활성은 다른 Variant와 같은 `bg/neutral/weak/disabled`. 세트에서는 각 크기 묶음의 ghost 다음 줄이에요.
- 아이콘: 선 굵기 2. ghost는 아이콘도 글자와 같은 색(`fg/neutral/subtle`, 비활성은 `fg/neutral/default/disabled`).
- **확인:** 한 화면에 brandSolid는 하나. iconOnly에는 무슨 일을 하는지 이름이 있음(6.1). 작은 버튼의 눌리는 영역 44.
- **정상:** 하단 "다음" = BottomActionBar 안의 brandSolid large. 보조 "요일 반복 건너뛰기" = ghost small.
- **반례:** 글자 버튼을 텍스트 레이어로 흉내 냄 · 버튼 높이를 54로 늘림 · 한 화면에 노란 버튼 2개 · 로딩을 Loader 인스턴스를 버튼 위에 얹어 표현.

#### BottomActionBar

**언제 쓰나:** 화면 맨 아래 고정 버튼 영역. 폭 402, 위아래 20, 좌우 global-gutter.

| 속성 | 값 |
| --- | --- |
| Layout | **single** (버튼 1개) · double (회색 + 노랑, 같은 폭) |
| 안쪽 ActionButton | 노출됨 — Label·State를 밖에서 바꿈 |

- **정상:** 확인 시트 "아니에요 / 맞아요" = double.
- **반례:** 버튼 3개 이상, 세로로 쌓기, 버튼 위 글자 버튼을 바에 끼워 넣기(→ 바 위에 ghost ActionButton을 따로 놓음).

---

### 02 Selection · 고르기

#### Checkbox

**언제 쓰나:** 여러 개를 고를 때(약관 동의). 하나만 고를 때는 Radio. 예외로 MemberSelectRow 안에서는 한 명만 고르고 나머지를 잠그는 데 써요(고른 줄을 다시 누르면 풀려요). 테두리: Checkbox box 선택 안 됨: enabled `stroke/neutral/muted` · pressed `stroke/neutral/weak` · disabled `stroke/neutral/default/disabled`(2026-12-06, 활성보다 진하게 보이던 `fg/neutral/default/disabled`에서 바꿈).

| 속성 | 값 |
| --- | --- |
| Shape | **box** (둥근 네모 24, radius/r2) · line (체크만, 목록 오른쪽용) |
| Checked | **false** · true |
| State | **enabled** · pressed · disabled |

- **반례:** 체크 아이콘을 직접 그림 · 일부 선택(indeterminate) 흉내.

#### Radio

**언제 쓰나:** 여러 개 중 하나만 고를 때. 원 24 + 가운데 점 10. 선택 안 됨 테두리는 `stroke/neutral/weak`(enabled·pressed).

| 속성 | 값 |
| --- | --- |
| Checked | **false** · true |
| State | **enabled** · pressed · disabled |

#### Switch

**언제 쓰나:** 바로 적용되는 켜기·끄기(알람 켜기). 저장 버튼이 필요한 선택에는 Checkbox. 51×31.

| 속성 | 값 |
| --- | --- |
| Checked | **false** · true |
| State | **enabled** · disabled (투명도 40%) |

#### Chip

**언제 쓰나:** 값이나 조건을 고르는 작은 선택(평일·주말). 행동 실행에는 ActionButton.

| 속성 | 값 |
| --- | --- |
| Variant | **solid** · outlineStrong · outlineWeak |
| Size | small 32 · **medium** 36 · large 40 |
| Selected | **false** · true |
| State | **enabled** · pressed |
| Show Prefix Icon | false · **true** |
| Prefix Icon | 아이콘 (선택 표시는 tick-02) |
| Label | Text |

- 칩은 medium 버튼(50)보다 작게 써요. 칩 사이는 `spacing/x/between-chips`.
- **반례:** 칩을 ActionButton 모양으로 만들어 선택 표시 · disabled 칩(없는 상태).

#### WeekdayToggle

**언제 쓰나:** 요일 하나를 고르는 칸(44×44). 7개를 가로로 놓아 반복 요일을 정함.

| 속성 | 값 |
| --- | --- |
| Selected | **false** · true |
| State | **enabled** · pressed (선택된 칸의 눌림은 없음) |
| Label | 월~일 한 글자 |

#### SelectBox

**언제 쓰나:** 옵션 목록에서 하나를 고를 때. md는 화면의 큰 목록(방 이름 후보, 미션), sm은 바텀시트 안 짧은 목록(신고 이유). 폭 FILL. md 목록은 화면에서 자동 레이아웃으로 쌓아요(간격 16), sm 목록은 SelectBoxGroup을 써요.

| 속성 | 값 |
| --- | --- |
| Size | **md** (최소 366×72, 안쪽 위아래 16·좌우 28, 글자 `text-style/body/lg`, 선택 시 `t6-semibold`) · sm (최소 334×52 `dimension/x13`, 안쪽 위아래 14·좌우 16, 글자 `text-style/body/sm`, 선택 시 `t4-semibold`, 선택 안 됨 테두리 `stroke/neutral/subtle`) |
| Selected | **false** · true (선택 시 체크, 바탕 `bg/brand/weak/selected` + 테두리 `stroke/brand/weak/selected` 2) |
| State | **enabled** · pressed |
| Label | Text (길면 줄바꿈) |

- 모서리 `radius/r3`. 테두리는 레이아웃에서 빠져서 선택해도 글자가 움직이지 않아요.
- sm은 2026-12-10 따로 만든 세트를 원래 SelectBox 세트에 Size로 합쳤어요. 합칠 때 화면 인스턴스 16개의 글자는 그대로 남겼어요.
- **반례:** "직접 입력하기"를 SelectBox 안에 입력칸으로 바꿈 → TextField를 따로 씀 · 시트 안에 md를 씀(→ sm).

#### SelectBoxGroup

**언제 쓰나:** 바텀시트 안에서 짧은 이유 하나를 고를 때(첫 사용처는 신고 이유). SelectBox sm을 세로로 쌓은 묶음. 폭 334, 화면에서는 FILL. 고르면 바로 다음 단계로 넘어가요.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Show Item 3 · 4 · 5 | Boolean | **true** |
| Show Item 6 | Boolean | **false** |
| 안쪽 SelectBox | 노출됨 | Label · Selected · State |

- 항목은 최소 2개, 최대 6개(1·2번은 항상 보여요). 항목 사이 10(`dimension/x2_5`).
- **반례:** 7개 이상 이유를 넣으려고 묶음을 복제함(→ 7장) · 화면의 큰 목록에 씀(→ SelectBox md).

#### RadioBox

**언제 쓰나:** 화면에서 갈 길처럼 큰 선택지 중 하나를 고를 때(분기점: 방 만들기 / 초대 링크로 참여하기). 제목 + 설명 + 오른쪽 라디오. 폭 FILL. 업계에서는 Radio Card, SEED에서는 Radio Select Box라고 불러요. 짧은 옵션 목록은 SelectBox.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Title | Text | 선택지 이름 |
| Description | Text | 한두 줄 설명, 길면 줄바꿈 |
| Show Description | Boolean | **true** |
| Selected | Variant | **false** · true (안의 Radio가 Checked=true) |
| State | Variant | **enabled** · pressed |

- 선택 안 됨: 바탕 `bg/layer/default`(눌림 `bg/layer/default/pressed`), 테두리 없음. 선택됨: 바탕 `bg/brand/weak/selected` + 테두리 1 `stroke/brand/weak/selected`, 눌림은 `bg/transparent/default/pressed` 덧칠.
- 여백 좌우 `dimension/x5`(20)·위아래 `dimension/x8`(32), 제목–설명 `dimension/x1_5`, 글자–라디오 `dimension/x3`, 둥글기 `radius/r5`. 제목 `label/lg`, 설명 `caption/md`.
- 카드 사이는 `spacing/y/between-list`. 06 분기점은 고르면 바로 다음 화면으로 넘어가서 Selected=false로 시작해요.
- 선택됨의 테두리는 레이아웃에서 빼요(`strokesIncludedInLayout` 끔). 선택해도 높이와 글자 위치가 움직이지 않아요(4개 변형 모두 높이 113).
- SelectBox와 합치지 않아요. 짧은 옵션 목록은 SelectBox, 화면의 갈림길처럼 큰 선택지는 RadioBox로 나눠 써요.

---

### 03 Input · 입력

#### TextField

**언제 쓰나:** 글자를 입력하는 일반 입력칸(닉네임, 초대 링크). 글자 쓰기가 화면의 주요 행동이면 HeroTextField를 써요. 입력칸 높이 58(ActionButton large와 같음), 흰 판 + 테두리, 폭 FILL.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Filled | Variant | **false** (Placeholder 보임) · true (Value 보임) |
| State | Variant | **enabled** · focused (노란 테두리 2) · error (빨간 테두리 + 빨간 도움말) · disabled |
| Label · Value · Placeholder · Helper · Count | Text | 글자. Count는 "0/10" 형식 |
| Show Label · Show Helper · Show Count | Boolean | **true** |
| Show Prefix Icon · Show Clear · Show Button | Boolean | **false** |
| Prefix Icon | Instance swap | 아이콘 |

- **확인:** error일 때 Helper가 오류 문장으로 바뀌고 보임. 글자 수 제한이 있으면 Count를 씀(방 이름 10자).
- **정상:** 닉네임 2자 미만 → State=error, Helper "2자 이상 입력해주세요".
- **반례:** 오류를 Callout으로 따로 표시 · 회색 판 입력칸을 직접 그림 · 테두리 색을 바꿔 error 흉내.

#### HeroTextField

**언제 쓰나:** 한 화면에서 글자 쓰기가 주요 행동일 때 쓰는 큰 입력칸이에요(예: 방 이름). 테두리 없이 가운데 큰 글자(`t13-medium` 42)로 입력하고 아래에 글자 수를 보여줘요. 다른 입력이나 선택과 함께 있는 화면에서는 TextField를 써요.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Filled | Variant | **false** (Placeholder, `fg/neutral/muted`) · true (Value, `fg/neutral/default`) |
| State | Variant | **enabled** · focused (글자 끝 커서 2×44, `fg/brand/default`) · error (도움말·글자 수 `fg/critical`) · disabled |
| Value · Placeholder · Helper · Count | Text | 방 이름 최대 10자, Count "4/10" |
| Show Helper | Boolean | **false** (error일 때 켜고 이유를 적어요) |
| Show Count | Boolean | **true** |

- 글자가 340을 넘으면 줄바꿈돼요. 위 ScreenTitle과 간격은 `spacing/y/title-to-content`(58).
- **반례:** 다른 입력·선택과 함께 있는 화면에 씀(→ TextField) · 오류를 Callout이나 Toast로 알림.



**언제 쓰나:** 숫자를 한 단계씩 늘리고 줄일 때(인원 2~8명). 값 글자 `t13-bold`.

| 속성 | 값 |
| --- | --- |
| Limit | **none** · min (− 비활성) · max (+ 비활성) |
| Value | Text ("4명") |

#### Slider

**언제 쓰나:** 범위 안에서 값을 끌어 정할 때(알림음 크기). 막대 6, 손잡이 24.

| 속성 | 값 |
| --- | --- |
| State | **enabled** · pressed (손잡이 28) · disabled |
| Show Icons | **true** (volume-low · volume-high) · false |

- 값 말풍선이 필요하면 Tooltip을 위에 얹어요.

---

### 04 Navigation · 이동

#### StepIndicator

**언제 쓰나:** 방 만들기 같은 여러 단계 흐름에서 지금 단계. 5칸 고정, 폭 366.

| 속성 | 값 |
| --- | --- |
| Current | **1** · 2 · 3 · 4 · 5 |

- **반례:** 단계 수가 다른 흐름(2단계 온보딩)에 5칸을 써서 남은 단계가 있는 것처럼 보이게 함 → 7장 한계 참고.

#### StepNavigation

**언제 쓰나:** 방 만들기처럼 단계가 있는 흐름의 화면 상단(뒤로 가기 + 진행 단계) 전용. 폭 402. (2026-11-10에 TopNavigation에서 이름을 바꿨어요)

| 속성 | 값 |
| --- | --- |
| Show Back | **true** · false |
| Show Step Indicator | **true** · false |
| Icon | 뒤로 가기 아이콘 (arrow-left-01-round) |
| 안쪽 StepIndicator | 노출됨 — Current를 밖에서 바꿈 |

#### TopNavigation

**언제 쓰나:** 단계 표시가 없는 화면 상단. 뒤로 가기 + 화면 이름 + 닫기. 폭 402, 높이 60. 진행 단계가 필요하면 StepNavigation.

| 속성 | 값 |
| --- | --- |
| Title | Text (화면 이름, 짧게) |
| Show Title | **true** · false (끄면 뒤로 가기·닫기만) |
| Show Back | **true** · false |
| Show Close | **true** · false |

- 뒤로 가기 `arrow-left-01-round`, 닫기 `cancel-01`, 아이콘 24 · 선 굵기 2 · `fg/neutral/default`. 누르는 영역 44(`dimension/x11`). 안쪽 여백 `dimension/x2`, 화면 이름 `text-style/label/md`.
- 처음 쓴 곳: 하네스 테스트 V0.1 · 리디자인 › 06 분기점. 뒤로 가기·닫기를 누르면 어디로 가는지는 개발과 함께 정해요.

#### BottomNavigationItem · BottomNavigation

**언제 쓰나:** 홈의 하단 탭 바(알람·기록·설정). 폭 282, 화면 아래 가운데에 띄움. BottomNavigationItem은 BottomNavigation 안에서만 써요.

| 컴포넌트 | 속성 | 값 |
| --- | --- | --- |
| BottomNavigation | Selected | **alarm** · record · settings |
| BottomNavigationItem | Selected | **false** · true |
| | Label | Text |
| | Icon | Icon/Alarm · Icon/Record · Icon/Settings |
| | Show Badge | **false** · true (점, 아이콘을 가리지 않음) |

- **반례:** 탭 4~5개, 탭 바를 화면 폭으로 늘림.

---

### 05 Layout · 목록·구분

#### Divider

| 속성 | 값 |
| --- | --- |
| Type | **full** (폭 꽉 채움) · inset (왼쪽 16) · section (회색 띠 8, 큰 구역 사이) · subtle (카드 안 얇은 선 0.5, `stroke/neutral/subtle`) |

- subtle은 ListGroup 아코디언에서만 써요. 스위치를 켜면 펼쳐지는 줄 위에 한 줄이에요.

#### ListHeader

**언제 쓰나:** 목록 위 제목. 폭 402, 좌우 18.

| 속성 | 값 |
| --- | --- |
| Size | **small** (label/md, 묶음 제목) · large (title/sm, 탭 첫 화면 제목) |
| Title | Text |
| Show Action | **false** · true (ghost xsmall 노출) |

- large는 TopNavigation과 같은 높이 60이에요. 위아래 `dimension/x2`, 제목은 44(`dimension/x11`) 칸의 가운데라서 화면을 넘겨도 제목 높이가 같아요. 좌우는 `spacing/x/global-gutter`.

#### ListRow

**언제 쓰나:** 설정 같은 목록 한 줄. ListGroup 카드의 Content에 넣어요. 기본 폭 366, 화면에서는 FILL. 좌우 16(`dimension/x4`), 위아래 14(`dimension/x3_5`), 글자 `text-style/body/sm`. Leading 칸은 22(`dimension/x5_5`)로 고정, 높이 50.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Trailing | Variant | **none** · chevron (다음 화면) · switch · checkbox · radio · value (값 + 화살표) |
| State | Variant | **enabled** · pressed · disabled |
| Leading | Instance swap | **Checkbox** (box · 선택 안 됨). 아이콘 팩 아이콘(22로 줄어듦, 선 굵기 2, 제목 글자와 같은 `fg/neutral/default`)이나 Avatar small로 바꿔요. 칸이 22로 고정이라 큰 컴포넌트를 넣어도 22로 줄어요 |
| Show Leading | Boolean | **true** |
| Title · Description · Value | Text | Value는 Trailing=value에서만 보임 |
| Show Description | Boolean | **false** |

- ListGroup 안에서는 줄 사이에 Divider를 넣지 않아요. 간격으로만 나눠요.
- 설정 프로필 줄처럼 Avatar 52가 필요한 줄은 ListRow로 만들 수 없어서, ListRow와 같은 여백 토큰으로 직접 그린 줄(Avatar large + 이름 `label/lg` + 화살표 24, 설명 없음)을 예외로 써요(7장).
- **반례:** 항목–값 줄("기상시간 · 오전 7:00")에 Trailing=value를 써서 화살표가 생김 → 7장 한계 참고 · ListGroup 안에 Divider inset을 끼움.

#### ListGroup

**언제 쓰나:** 설정처럼 여러 줄을 한 묶음으로 보여줄 때 쓰는 흰 카드(inset grouped list). 2026-11-10 설정 레퍼런스를 보고 추가했어요.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Show Header | Boolean | **true** · false (프로필처럼 한 줄짜리 묶음은 끔) |
| Header | Text | 묶음 이름 (`text-style/label/sm`, 좌우 16) |
| Content | Slot | ListRow를 넣어요. 최소 높이 없음 |

- 판 `bg/layer/default`, 모서리 `radius/r4`, 위아래 여백 `dimension/x2`, 기본 폭 366.
- 화면에서: 폭 FILL, 좌우 `spacing/x/global-gutter`, 카드 사이 `dimension/x3_5`, 화면 배경 `bg/layer/basement`. 카드 아래 안내 글은 카드 밖에 caption + `fg/neutral/muted`로 두고, 왼쪽을 카드 안 글자에 맞춰 16 들여요(카드와 안내 글 사이 `dimension/x2`).
- 탭 첫 화면(설정 메인)의 제목은 TopNavigation 대신 ListHeader large를 상단에 둬요.
- **아코디언:** 스위치 줄(예: 친구 알람음 받기)을 켜면 같은 카드 안에 딸린 줄이 펼쳐지고, 끄면 접혀요. 펼친 줄 위에만 Divider subtle을 넣어요(카드 안 무구분선 규칙의 유일한 예외).
- 여러 카드로 나눠도 하나만 고르는 Radio는 화면 전체에서 하나만 선택돼요(예: 알람음 목록의 내 녹음 / 시스템 알람음).
- **반례:** 카드 안에 Divider를 넣음 · ListHeader small을 카드 밖 제목으로 다시 씀 · 카드를 직접 그림.

#### MemberSelectRow

**언제 쓰나:** 바텀시트에서 멤버 한 명을 고르는 줄(2026-12-06 추가, 첫 사용처는 방장 넘기기). 줄 전체를 눌러요. 기본 폭 334, 화면에서는 FILL, 높이 52.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| State | Variant | **enabled** · pressed (줄 바탕 `bg/transparent/default/pressed`) · selected (Checkbox 체크됨) · disabled (다른 사람을 골라 잠김) |
| Name | Text | 멤버 이름 (`text-style/label/lg`, `fg/neutral/default` · disabled는 `fg/neutral/default/disabled`) |

- 구성: Avatar large 52(placeholder) + 이름 + Checkbox box 24. 프로필–이름 사이 `dimension/x3`, 안쪽 여백 0(시트 안쪽 여백을 그대로 써요). Checkbox는 State가 정해서 밖에 노출하지 않아요.
- 화면에서: BottomSheet Content 안에 `Member List` 프레임(세로, 줄 사이 `spacing/y/between-list`, 좌우 `dimension/x0_5`로 시트 제목 글자와 왼쪽 끝을 맞춤)을 두고 줄을 쌓아요. 줄 사이 간격은 컴포넌트가 아니라 목록 프레임에서 줘요.
- 동작: 한 명을 고르면 나머지 줄은 disabled. 고른 줄을 다시 누르면 선택이 풀리고 모두 enabled로 돌아와요.
- disabled 아바타는 Avatar에 비활성 변형이 없어 이 컴포넌트 안에서만 덮어써요: 바탕 `bg/neutral/weak/disabled` + 실루엣 그림 불투명도 40%(토큰 없는 값, 7장).
- 사진 아바타(Type=image)는 아직 없어요. 안쪽 Avatar를 노출하면 disabled 덮어쓰기가 풀릴 수 있어 정책이 정해지면 추가해요.
- **반례:** 여러 명을 고르는 목록에 씀(→ ListRow + checkbox) · 다음 화면으로 넘어가는 줄에 씀(→ ListRow chevron) · ListGroup 카드 안에 넣음.

#### MenuRow

**언제 쓰나:** 바텀시트 안 행동 메뉴 한 줄(신고하기, 차단, 사진 삭제). 누르면 바로 그 행동의 다음 단계로 가요. 기본 338×50, 화면에서는 FILL. 보통 MenuList로 묶어 써요.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Tone | Variant | **default** (`fg/neutral/default`) · critical (`fg/critical/default`, 차단·삭제처럼 되돌리기 어려운 행동) |
| State | Variant | **enabled** · pressed (바탕 `bg/transparent/default/pressed`, `radius/r2`) |
| Title | Text | 행동 이름 (`text-style/body/sm`) |
| Leading | Instance swap | 아이콘 팩 아이콘 22(`dimension/x5_5`), 선 굵기 2, 색은 Title과 같은 토큰 |

- 아이콘–글자 사이 `dimension/x3`. enabled는 안쪽 위아래 14·좌우 0이라 글자가 시트 제목과 왼쪽 끝을 맞추고, pressed는 좌우 16을 넣어 눌린 바탕이 글자 바깥으로 보여요.
- **반례:** 설정 목록에 씀(→ ListRow + ListGroup) · 다음 화면으로 넘어가는 화살표를 붙임.

#### MenuList

**언제 쓰나:** MenuRow 2~3줄을 묶은 시트 메뉴(남의 사진: 신고하기 · 차단, 내 사진: 사진 삭제). 기본 338×100, 줄 사이 간격 없음.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Show Row 2 | Boolean | **true** (기본 Tone=critical) |
| Show Row 3 | Boolean | **false** |
| 안쪽 MenuRow | 노출됨 | Title · Tone · Leading |

- 설정 화면 목록은 ListGroup을 써요. 4줄 이상이 필요하면 먼저 물어봐요(7장).
- **반례:** 줄 사이에 Divider를 넣음 · MenuList를 두 개 겹쳐 4줄 이상을 만듦.

#### UserRow

**언제 쓰나:** 사람 한 명 + 오른쪽 작은 버튼 줄(첫 사용처는 차단한 사용자 목록의 해제). 기본 366×60, 화면에서는 FILL.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Name | Text | 이름 (`text-style/body/sm`) |
| Show Action | Boolean | **true** |
| State | Variant | **enabled** · pressed (바탕 `bg/transparent/default/pressed`) |
| 안쪽 ActionButton | 노출됨 | 라벨(예: 해제). 높이 32(`dimension/x8`), 바탕 `bg/neutral/weak`, 글자 `t3-bold` `fg/neutral/muted` |

- 구성: Profile(Avatar 24, `radius/full`, 바탕 `bg/neutral/muted`) + 이름 + 버튼. 안쪽 위아래 14·좌우 16, 사이 12.
- **반례:** 멤버 한 명 고르기에 씀(→ MemberSelectRow) · 다음 화면으로 넘어가는 줄에 씀(→ ListRow chevron).

--- | --- | --- |
| Trailing | Variant | **none** · chevron (다음 화면) · switch · checkbox · radio · value (값 + 화살표) |
| State | Variant | **enabled** · pressed · disabled |
| Leading | Instance swap | **Checkbox** (box · 선택 안 됨). 바꾸기 목록에 Checkbox가 있어요. 아이콘으로도 바꿀 수 있어요. 안의 Checkbox는 노출돼 있어 Checked를 밖에서 바꿔요 |
| Show Leading | Boolean | **true** |
| Title · Description · Value | Text | Value는 Trailing=value에서만 보임 |
| Show Description | Boolean | **false** |

- **반례:** 항목–값 줄("기상시간 · 오전 7:00")에 Trailing=value를 써서 화살표가 생김 → 7장 한계 참고.

---

### 06 Presentation · 떠 있는 판

#### Grabber

바텀시트 손잡이 36×5. BottomSheet 안에서만 써요.

#### BottomSheet

**언제 쓰나:** 화면 아래에서 올라와 확인·선택을 받을 때(입력 정보 확인). 폭 386(화면 − 16), 안쪽 좌우 28, radius/r6. 뒤 딤은 화면에서 깔아요.

| 속성 | 값 |
| --- | --- |
| Show Grabber | **true** · false (시트 맨 위 가운데, 위에서 8. 레이아웃에 들어가지 않아 켜고 꺼도 내용이 움직이지 않아요) |
| Show Character | **false** · true (제목 위 왼쪽에 캐릭터, 캐릭터–제목 `dimension/x3`) |
| Character | Instance swap (기본: Character 닭 마스코트 · 목록: Character) |
| Title · Description | Text |
| Show Description | **true** · false (끄면 제목만) |
| Content | Slot (최소 높이 없음, 넣은 내용 높이에 맞춰 늘고 줄어요) |
| 안쪽 BottomActionBar | 노출됨 — Layout(single·double)과 버튼 글자 |

#### AlertDialog

**언제 쓰나:** 꼭 확인이 필요한 짧은 질문(권한 안내, 삭제 확인). 폭 362, 제목 `title/sm`, 가운데 정렬, 버튼 large.

| 속성 | 값 |
| --- | --- |
| Actions | **double** · single |
| Title · Description | Text |
| Show Description | **true** · false (끄면 제목만) |
| Show Icon | **false** · true (제목 위 가운데 아이콘 48 `dimension/x12`, `fg/critical/default`) |
| Icon | Instance swap (기본: `exclamation-fill`) |
| 안쪽 ActionButton | 노출됨 |

- 아이콘은 계정 정지처럼 사용자가 꼭 알아야 하는 경고에만 켜요.
- 확인 필요: double 변형의 Icon 인스턴스가 비어 있어요(single은 정상). 고치기 전까지 아이콘이 필요하면 single을 써요(7장).

#### Dialog

**언제 쓰나:** 이미지 같은 내용이 함께 있는 대화상자(미션 성공). 폭 362, 제목 `title/md`, 왼쪽 정렬.

| 속성 | 값 |
| --- | --- |
| Actions | **single** · double |
| Title · Description | Text |
| Show Description | **true** · false (끄면 제목만) |
| Content | Slot (최소 높이 없음, 내용 높이에 맞춰요) |

- **시각 보정:** BottomSheet·AlertDialog·Dialog의 캐릭터·제목·설명·내용 슬롯은 버튼보다 좌우 2(`dimension/x0_5`) 안쪽에 둬요. 버튼은 판 안쪽 여백(24) 끝까지, 글자는 26부터예요. 버튼 모서리가 둥글어 글자가 바깥으로 나와 보이는 것을 맞춰요.
- **공통 반례:** 딤을 컴포넌트 안에 넣음 · 그림자 추가 · 버튼을 직접 그림 · AlertDialog에 이미지를 넣음(→ Dialog).

---

### 07 Communication · 알림·안내

| 컴포넌트 | 언제 쓰나 | 사라짐 | 위치 |
| --- | --- | --- | --- |
| NotificationBadge | 새 알림이 있다는 점 (숫자 없음) | 확인하면 | 아이콘 오른쪽 위 |
| Toast | 짧은 결과 알림, 버튼 없음 | 3초 | 화면 아래, BottomActionBar 위 12 |
| Snackbar | 결과 + 되돌리기 같은 실행 버튼 1개 | 5초 또는 버튼 | Toast와 같음 |
| Banner | 해결할 때까지 남는 화면 위 안내 | 해결·닫기 | 상단 바(StepNavigation·TopNavigation) 아래, 폭 402 |
| Callout | 본문 안 안내 상자 | 안 사라짐 | 본문 폭 366 |
| Tooltip | 짧은 한 줄 말풍선 | 닫기·다른 곳 누름 | 대상 위·아래 |
| HelpBubble | 처음 쓰는 기능 안내 (제목 + 설명) | 닫기 | 대상 위·아래, 폭 260 |

| 컴포넌트 | 속성 | 값 |
| --- | --- | --- |
| Toast | Message · Show Icon (**true**) · Icon | |
| Snackbar | Tone | **default** · positive · critical (앞 아이콘 색) |
| | Message · Show Action (**true**) · Show Close (**false**) · Show Icon (**true**) · Icon | 실행 버튼은 ghost 노출 |
| Banner · Callout | Tone | **neutral** · brand · critical · warning · positive · informative |
| Banner | Title · Description · Show Icon (**true**) · Show Description (**true**) · Show Action (**true**) · Show Close (**false**) · Icon | |
| Callout | Title · Message · Link · Show Icon (**true**) · Show Title (**true**) · Show Link (**false**) | 링크는 한 줄, **공백 포함 20자 이내**. 테두리 1과 아이콘은 Tone 색(critical은 `stroke/critical/default`, 나머지는 `fg/{tone}/default`). **아이콘은 바꾸는 속성이 없고 Tone마다 정해져 있어요**(24): neutral·brand·informative `info-fill`, critical·warning `exclamation-fill`, positive `check-fill`. Message 글자색만 예외로 토큰이 아닌 #111111 불투명도 80%예요(규칙 70%의 임시 예외, 다크 모드에서 바뀌지 않아요) |
| Tooltip · HelpBubble | Placement | **top** · bottom |
| | Arrow | **start** · center · end |
| Tooltip | Message · Show Close (**false**) | |
| HelpBubble | Title · Description · Show Close (**true**) | |

- **반례:** 버튼이 있는 Toast(→ Snackbar) · 오류 입력을 Banner로 알림(→ TextField error) · 상태색 배경을 직접 칠한 안내 상자(→ Callout) · Tooltip에 두 줄 넘는 설명(→ HelpBubble).

---

### 08 Status · 진행·로딩

| 컴포넌트 | 언제 쓰나 | 속성 · 값 |
| --- | --- | --- |
| Loader | 끝을 모르는 짧은 기다림 | Size **small** 16 · medium 24 · large 40 / Tone **neutral** · brand · onSolid (노란 버튼 위) |
| ProgressBar | 진행 정도·남은 시간 | Orientation **horizontal** · vertical / Size **regular** 6 (하나뿐) / Tone **brand** · neutral · critical (남은 시간 3분 이하) / Align **start** · center (가로형) · end (세로형) / Show Timer **false** / Show Message **true** (가로형만) / Time · Message |
| Skeleton | 내용 자리를 미리 보여줄 때 | Shape **rect** · circle · text |

- Figma에는 멈춘 모양만 있어요. 회전이나 막대가 줄어드는 움직임은 그리지 않아요.
- **세로형 ProgressBar:** 카메라 미리보기 오른쪽에 세로로 놓아요(Orientation=vertical, Size=regular 두께 6, Align=end). 시간 배지의 글자 폭은 118로 고정("00:00:00" 기준, 가운데 정렬)이라 시간이 바뀌어도 배지 크기(55×158)와 위치가 움직이지 않아요. 높이는 미리보기 높이에 맞춰 FILL. 막대는 아래에서부터 남은 만큼 채워져요. 남은 양은 Track의 위쪽 여백으로 조절해요(위쪽 여백 = 전체 높이 × 지난 비율, 예: 3:00이면 높이 660 × 0.7 = 462). Show Timer를 켜면 시간 배지(`title/lg`, 세로로 회전, 알약 모양)가 막대 아래쪽 옆에 붙어요.
- **카메라 인증 시간:** 10분이에요. 촬영 화면에서 업로드 확인 화면까지 같은 10분이 계속 흘러요(업로드 확인 화면은 가로형 ProgressBar). 남은 시간이 **3분 이하**가 되면 Tone=critical로 바꿔요: 막대와 시간 배지 배경이 빨강(`bg/critical/solid`), 배지 글자는 `fg/on-critical`, 가로형 시간 글자는 `fg/critical`.
- **반례:** 버튼 로딩에 Loader를 따로 얹음(→ ActionButton State=loading) · 반짝이는 Skeleton 추가.

---

### 09 Content · 표시

| 컴포넌트 | 언제 쓰나 | 속성 · 값 |
| --- | --- | --- |
| Avatar | 사람 표시 | Type **placeholder** · image (둘 다 bg/neutral/muted 바탕) / Size **small** 20 · large 52 (`dimension/x13`, 설정 프로필 줄) |
| Character | 시트·안내 맨 위의 작은 캐릭터 (48×48 `dimension/x12`) | 속성 없음. BottomSheet의 Character 스왑 기본값. 다른 캐릭터는 같은 크기의 컴포넌트로 추가해요 |
| ScreenTitle | 질문형 화면 제목 블록 | Size **regular** (마스코트 88×110) · small (마스코트 60×60 정사각형, 제목 묶음 높이에 맞춤) / Show Mascot **true** / Mascot (Slot, regular 4:5, 움직이는 캐릭터 첫 장면) / Title (`title/md`) / Description (`body/sm`) / Show Description **true** (끄면 제목만) |

- **반례:** 제목을 텍스트 레이어로 따로 쌓음 · 마스코트를 슬롯 밖에 겹쳐 놓음.

---

### 10 Kkokkio · 꼬끼오 전용

#### MemberCard

**언제 쓰나:** 홈 그리드의 멤버 한 명.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Status | Variant | **waiting** (눈 뜬 얼굴) · done (인증 사진) · missed (놀라 넘어진 얼굴) · off (자는 얼굴) · empty (빈자리, + 눌러 초대) · disabled (차단한 멤버: empty 무늬를 흑백으로 + 바탕 `bg/neutral/weak/disabled` + 이름, + 버튼 없음) · deleted (인증은 했지만 사진을 지운 멤버: 일러스트 + 이름 + 시각) |
| Size | Variant | **regular** (2~4명) · compact (5~8명, 187×138.5, 일러스트 2배 확대) |
| Name | Text | 1줄, 길면 줄임표 |
| Time | Text | done · deleted에서, "07:05" |
| Photo | Slot | done에서만, 꽉 채워 자름 |
| Invite Label | Text | empty에서만 |

**홈 그리드 규칙(확정):** 2명 1열×2 (382×285) · 3명 1열×3 (382×187.3) · 4명 1열×4 (382×138.5) · 5·6명 2열×3 · 7·8명 2열×4 (187×138.5). 그리드 좌우 여백은 예외로 10(`dimension/x2_5`), 위 문구는 `spacing/x/global-gutter`(18). 카드 사이·줄 사이 8. 한 화면의 카드는 모두 같은 크기, 화면 높이 874 고정, 스크롤 없음, 홀수면 마지막 카드는 왼쪽 칸.

- **내 카드:** 다른 멤버 카드와 똑같이 보여요. 테두리·강조 없음(2026-11-23 Mine 속성 삭제).
- **이전 버전:** Components 페이지의 `MemberCard (이전 · Mine 있음)`은 v.03 이전 페이지(v.01 · v.02 · test)의 내 카드를 그대로 보여주려고 남긴 복사본이에요. 새 화면에는 쓰지 않아요.
- **반례:** 같은 화면에 크기가 다른 카드 · 5명 이상 화면에 regular · 상태를 글자 배지로 표시 · 내 카드에 테두리.

#### InviteButton

빈자리 카드의 "+" (44, 흰 원 + shadow/s1). State **enabled** · pressed. 누르면 바로 공유 시트를 열어요.

#### GroupTitle · Alarm Time and Days (홈 헤더)

**언제 쓰나:** 홈 맨 위 왼쪽 알람 정보 묶음(`Alarm Info`, 왼쪽 여백 `spacing/x/global-gutter`). 위에 GroupTitle, 아래에 Alarm Time and Days(간격 `dimension/x0_5`).

| 컴포넌트 | 속성 · 값 | 메모 |
| --- | --- | --- |
| GroupTitle | Alarm **on** · off (종 / 꺼진 종 아이콘 18) / State **enabled** · pressed / Title (기본 "갓생살기") | 글자 `font-family/point` + `font-size/t7`(22). pressed는 내용이 약 90%로 작아짐(아이콘 16, `t6` 20) + 배경 `bg/layer/default/pressed`, 좌우 `dimension/x1`로 폭 보정. 프로토타입: 누르는 동안 → pressed, Smart animate 150ms ease-out. 보이는 높이 37, 누르는 영역은 위아래로 넓혀 44 이상으로 개발 |
| Alarm Time and Days | state **on** · off (off는 시각·요일이 회색) | 시각 "오전 7:00" + 요일 7개(주말 `fg/neutral/subtle`) |

- 알람이 꺼진 홈은 GroupTitle Alarm=off, Alarm Time and Days state=off, 배경 `gradient/glow/off`.

#### MascotBubble

**언제 쓰나:** 홈에서 캐릭터가 말할 때만. 다른 안내는 Tooltip · HelpBubble.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Text | Text | 기본 "다음 알람까지 / **23시간** 남았다구!" |

- 구조: 세로 오토 레이아웃(Hug, 오른쪽 정렬) › Body(흰 판 `bg/layer/default`, `radius/full`, 위아래 `x2` · 좌우 `x5`, 글자 오른쪽 정렬) + Tail Row(오른쪽 여백 `x8`, 꼬리 10×8 고정). 글자 길이·줄 수가 바뀌어도 꼬리가 판 오른쪽 아래를 따라가요.
- 글자: `text-style/t2-regular`, 강조는 `t2-bold`, 경고성 강조는 `fg/critical`. Text 속성으로 문구를 바꾸면 강조가 풀려서, 강조는 인스턴스에서 글자를 골라 직접 바꿔요. 줄바꿈도 직접 넣어요.
- 화면에서는 말풍선 오른쪽 끝을 캐릭터 쪽 같은 자리(오른쪽 끝 x 291, y 76)에 맞춰요. 캐릭터·말풍선은 global-gutter 예외예요.

#### Mission Card · Speech Bubble

- Mission Card: 미션 선택 캐러셀 카드. mission(양치하기 · 이불개기 · 물 마시기 · 세수하기) × size **big** 320×400(가운데 선택) · small 288×360(양옆, big의 90%). 제목은 `font-family/point`.
- Speech Bubble: 손글씨 폰트의 다른 말풍선. 사진·화면 위에 짧은 문구를 띄울 때 써요. 홈 캐릭터 말풍선은 MascotBubble을 써요.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Tail | Variant | **left** (꼬리가 왼쪽에서 34 안쪽) · center (가운데) · right (오른쪽에서 34 안쪽, 꼬리 좌우 반전) · none (꼬리 없음, 높이 8 줄어듦) |
| Text | Text | 1줄, 기본 "방학이라 오후에 일어났어" |

  - 꼬리 방향은 말풍선이 가리키는 대상 쪽으로 맞춰요. 기존 화면의 인스턴스는 모두 left예요.

#### CameraShutter · CameraIconButton · CameraFrame · PhotoThumbnail

| 컴포넌트 | 속성 · 값 |
| --- | --- |
| CameraShutter (88) | State **enabled** · pressed · captured (찍은 뒤 회색) · disabled |
| CameraIconButton (원 48 + 라벨) | Tone **neutral** · brand (올리기) / State **enabled** · pressed · disabled / Label · Show Label (**true**) · Icon (선 굵기 2) |
| CameraFrame (402×509, 사진 382×509 = 4:3, r6) | 촬영 미리보기 틀. Photo Slot(카메라 화면) + 오른쪽 세로 ProgressBar(노출: Tone · Show Timer · Time, 남은 양은 Track 위쪽 여백). 3·4명 방 카드 가이드는 **포함하지 않고** 인스턴스의 Photo 슬롯 안, 사진 위에 얹어요 |
| PhotoThumbnail (366×275, 4:3, r6) | 업로드 확인 화면의 찍은 사진. Photo Slot + 노란 테두리 1(`stroke/brand/weak/selected`). 폭 FILL, 비율 4:3 유지. **(검토 중)** 3·4명 방은 홈 카드 비율 썸네일(366×179.5 · 366×132.7) 시안이 있어요(개발 확인 전, 카메라 섹션 "검토필요" 화면) |

- **반례:** 카메라 화면을 고정 검정 토큰으로 만듦(카메라 화면은 밝은 화면이라 일반 테마 토큰을 써요) · 셔터를 ActionButton으로 대체.

---

### 11 Icons · 아이콘

섹션 배경이 흰색이에요. 일반 아이콘은 이 섹션이 아니라 아이콘 팩(4,000+ Free Icons)에서 가져와요.

| 컴포넌트 | 언제 쓰나 | 속성 · 값 | 색 |
| --- | --- | --- | --- |
| Icon/Alarm · Icon/Record · Icon/Settings | 하단 탭 바 브랜드 아이콘 | Size **24** · 20 · 16 | fg 토큰을 따라요 |
| apple | Apple 로그인 버튼의 심볼 | size sm 16 · md 24 · lg 32 | 버튼 안에서는 흰색 `fg/on-neutral/solid` (컴포넌트 원본은 #000000) |
| kakao | 카카오 로그인 버튼의 심볼 | Size sm 16 · md 24 · lg 32 | 심볼 `kakao/logo` #000000, 버튼 바탕 #FEE500 (세트 배경에 표시) |
| exclamation-fill · info-fill · check-fill | Callout 상태 아이콘(꽉 찬 손그림 판 + 글리프 구멍). 오류·주의 / 안내 / 성공 | 24 하나 | 원본은 `fg/neutral/default`, 놓이는 곳(Callout Tone)에서 `fg/{tone}/default`로 바꿔 칠해요 (07 Communication 섹션에 있어요) |

**SNS 브랜드 색은 토큰이 아니에요.** Apple·카카오 색은 각 회사의 브랜드 가이드가 정한 고정색이라 꼬끼오 토큰으로 만들지 않아요. **이 섹션의 `apple`·`kakao` 컴포넌트에서 가져와요.**

- 카카오 로그인 버튼: ActionButton(Show Prefix Icon으로 `kakao` 심볼) 인스턴스의 바탕을 #FEE500, 글자를 #000000으로 **직접 칠해요**(브랜드 색 예외, 레이어 이름에 "브랜드 색 예외"를 붙여요). 심볼 색은 `kakao/logo` 변수. disabled·loading 상태에서는 칠하지 않고 컴포넌트 색을 그대로 써요
- Apple 로그인 버튼: ActionButton `neutralSolid`(우리 검정 `bg/neutral/solid`) + Show Prefix Icon으로 `apple` 심볼, 심볼과 글자는 흰색 `fg/on-neutral/solid`. **토큰을 따라가요**(브랜드 색 예외 아님)
- 카카오 노랑(#FEE500)은 `kakao` 컴포넌트 세트의 배경에 표시돼 있어서 **인스턴스에는 따라오지 않아요.** 버튼 바탕을 칠할 때 세트에서 값을 확인해요.
- 꼬끼오 노랑(`bg/brand/solid` #FFED76)으로 카카오 버튼을 칠하지 않아요. 반대로 카카오 노랑을 꼬끼오 버튼에 쓰지도 않아요.
- 시안의 소셜 로그인 버튼 모양은 임시예요. 실제 앱은 Apple·카카오 공식 버튼을 써요(4장).

- **반례:** 카카오 버튼을 `brandSolid` 노랑으로 칠함 · SNS 색을 토큰으로 새로 만듦 · 카카오 노랑을 꼬끼오 화면 강조색으로 씀 · 아이콘 팩의 비슷한 아이콘으로 SNS 심볼을 대신함.


---

## 4. 개발자에게 전할 디자인 규칙

디자인에서 확정해서 개발에도 그대로 지켜야 하는 규칙이에요. 화면을 만들 때도 이 규칙대로 그려요.

| 규칙 | 내용 | 자세히 |
| --- | --- | --- |
| 사라지는 시간 | Toast 3초, Snackbar 5초(버튼을 누르면 바로 닫힘). 하단 버튼이 있으면 그 위로 12 | 3장 07 |
| 글자 수 | 방 이름 최대 10자, 닉네임 2~8자, Callout 링크 공백 포함 20자 이내 | 3장, 6.3 |
| 홈 그리드 | 2명 1열×2 (382×285) · 3명 1열×3 (382×187.3) · 4명 1열×4 (382×138.5) · 5·6명 2열×3 · 7·8명 2열×4 (187×138.5). 그리드 좌우 여백은 예외로 10(`dimension/x2_5`), 위 문구는 `spacing/x/global-gutter`(18). 카드 사이·줄 사이 8. 5명 이상이면 MemberCard compact. 한 화면의 카드는 모두 같은 크기, 화면 높이 874 고정, 스크롤 없음, 홀수면 마지막 카드는 왼쪽 칸 | 3장 10 |
| 눌리는 영역 | 모든 누를 수 있는 요소는 최소 44×44. 보이는 크기가 작으면 영역만 넓혀요 | 6.1 |
| 카메라 화면 | 밝은 화면이라 일반 테마 토큰을 써요(어두운 고정 색 아님) | 3장 10 |
| 카메라 촬영 프레임 | 미리보기는 4:3(화면 기준 폭 382 × 높이 509, 화면을 눕혀 쓰므로 사진은 가로 4:3). 3명 방(카드 2.04:1)은 가운데 65%, 4명 방(2.76:1)은 가운데 48%만 카드에 보여서 미리보기에 카드 가이드(바깥은 딤, 경계는 점선)를 보여줘요. 2명·5~8명 방은 거의 전부(99%) 보여서 가이드가 없어요. 화면에서는 세로 띠로 보여요(3명 249.6×509, 좌우 66.2 딤 · 4명 184.5×509, 좌우 98.7 딤). 시안은 카메라 섹션 `HOME-03-001-촬영(3명 그리드)(검토필요)` · `(4명 그리드)(검토필요)`이고 아직 개발 확인 전이에요 | 3장 10 |
| 카메라 인증 시간 | 10분. 촬영 화면에서 업로드 확인 화면까지 같은 시간이 계속 흘러요. 남은 시간 3분 이하면 막대와 시간 배경이 빨강(ProgressBar Tone=critical) | 3장 08 |
| 다크 모드 | Semantic 색은 Light/Dark 값이 따로 있고, `[고정]` 색은 다크에서도 그대로예요 | 2.2 |
| 소셜 로그인 | Apple = ActionButton neutralSolid + 흰 `apple` 심볼(토큰). 카카오 = ActionButton + `kakao` 심볼 + 바탕 #FEE500·글자 #000000 직접(브랜드 예외). 실제 앱은 각 사 공식 버튼 기준을 따라요 | 3장 11 |
| 시간 휠 피커 | 디자인 시스템에 컴포넌트가 없어요. 시안의 휠 피커는 컴포넌트가 아니에요 | 7장 |
| 약관 동의 (예외) | 약관 동의 화면은 하나라서 ListRow 대신 직접 그린 줄을 예외로 써요: 전체 동의는 회색 판(`bg/neutral/weak`, `r4`) + 체크 아이콘, 약관 항목은 Checkbox + "[필수]/[선택]" + 화살표. 제목–목록 간격도 40(`dimension/x10`)으로 예외. 비슷한 화면이 더 생기면 컴포넌트로 만들지 검토해요 | 리디자인 › 04 |
| 프로필 사진 (예외) | 원 127 · 가운데 아이콘 없음(숫자 예외). 오른쪽 아래에 편집 배지: 36(`dimension/x9`) 흰 원 `bg/layer/default` + `shadow/s1` + `pencil-edit-02` 20 · 선 굵기 2 · `fg/neutral/default`. 누르는 영역은 44. 컴포넌트 아님 | 리디자인 › 05 |
| 탭 첫 화면 상단 | 하단 탭으로 들어오는 첫 화면(설정)은 TopNavigation 대신 ListHeader large(높이 60)를 둬요. 하위 화면과 제목 높이가 같아요 | 3장 05 |
| 위험한 행동 | 방 나가기, 회원탈퇴처럼 되돌릴 수 없는 행동은 ActionButton criticalSolid. 확인 AlertDialog의 실행 버튼도 criticalSolid | 3장 01 |
| 친구 알람음 | 설정 › 알람음. '친구 알람음 받기' 스위치를 켜면 '알람음 설정 · 받을 수 있는 친구'가 펼쳐지고 내 알람음(진동·기본음)은 비활성, 끄면 접히고 내 알람음만 고를 수 있어요. 켠 친구끼리만 서로의 목소리가 랜덤으로 울리고, 누구에게 울릴지는 고를 수 없어요. 스위치 옆 ⓘ를 누르면 HelpBubble로 설명해요 | 5.2 |
| 분기점 | 방 만들기 / 초대 링크로 참여하기는 RadioBox 2개로 같은 무게로 보여줘요. Selected=false로 시작하고, 고르면 바로 다음 화면으로 넘어가요. 상단은 TopNavigation(뒤로 가기 · 화면 이름 · 닫기) | 3장 02, 04 |
| iOS 시스템 화면 | 공유 시트, 권한 창, 잠금화면은 iOS 키트 그림으로만 둬요. 컴포넌트로 만들지 않아요. 권한 창 앞에는 꼬끼오 안내(AlertDialog)를 먼저 보여줘요 | 5.2 |
| 화면 구조 | 화면 프레임(402×874)은 오토 레이아웃을 쓰지 않아요. Status Bar·상단 바(StepNavigation/TopNavigation)·BottomActionBar·Home Indicator는 프레임에 직접 놓고, 가운데 내용만 오토 레이아웃 컨테이너로 묶어 역할 이름(Content, Brand, Footer, Heading 등)을 붙여요. "Frame 1" 같은 이름은 남기지 않아요 | 5.2 |
| 입력 + 오류 문구 시트 | 같은 시트가 오류 문구 있음·없음 상태를 오갈 때, 오류가 없는 상태도 TextField Show Helper를 켜고 Helper를 공백 한 칸으로 둬서 높이를 같게 맞춰요(07 링크 붙여넣기) | 5.2 |
| 화면 배경 | 방 만들기 질문·홈 알람 대기·촬영·약관 동의·프로필 설정·분기점 = `bg/layer/basement`. 로그인 = `gradient/screen/yellow`. 과업을 끝낸 화면(방 생성 완료, 업로드 확인)과 권한 시작·알림 = `gradient/screen/yellow`. 카메라 권한 = `gradient/screen/sky`. 홈 미션 인증 후·미션 시작 안내 = `gradient/screen/sky-cream`. 잠금화면은 iOS 그림 | 5.2 |

---

## 5. 제대로 썼는지 확인하는 법

### 5.1 Figma — 넘기기 전 점검표

| # | 점검 | 확인하는 법 | 통과 기준 |
| --- | --- | --- | --- |
| 1 | 컴포넌트를 인스턴스로 썼나 | 레이어 패널 아이콘(◇) · Assets에 있는 이름 | Detach 0개. 같은 모양을 직접 그린 프레임 0개 |
| 2 | 색이 토큰에 연결됐나 | 채우기·선 옆 변수 아이콘. 선택 영역 색 목록에 HEX가 보이면 실패 | 화면 위 레이어의 색은 모두 `bg/` `fg/` `stroke/` |
| 3 | 팔레트를 직접 쓰지 않았나 | 연결된 변수 이름이 `palette/`로 시작하면 실패 | 0개 |
| 4 | 간격·둥글기 | 오토 레이아웃 간격·여백, 모서리 옆 변수 아이콘 | 예외(2.5) 말고는 모두 토큰 |
| 5 | 글자 스타일 | 글자 선택 시 스타일 이름이 보이나 | 스타일 없는 글자 0개 |
| 6 | 더미 아이콘 | `dashed-line-02` 검색 | 화면에 0개 |
| 7 | 상태 | 비활성·오류·로딩 화면을 State로 만들었나 | 불투명도로 흉내 낸 곳 0개 |
| 8 | 긴 글자 | 이름·라벨에 긴 글자를 넣어 봄(6.3) | 넘치거나 잘리는 곳이 규칙대로 |

AI·플러그인으로 확인할 때는 아래 기준으로 화면 프레임을 훑어요(Plugin API).

```js
// 인스턴스 밖에서 토큰에 연결되지 않은 색·간격·글자를 찾아요
const bad = [];
for (const n of frame.findAll(() => true)) {
  if (n.type === 'INSTANCE') continue;                       // 컴포넌트 내부는 컴포넌트가 책임
  for (const p of n.fills ?? []) if (p.type === 'SOLID' && !p.boundVariables?.color) bad.push([n.name, 'fill']);
  for (const p of n.strokes ?? []) if (p.type === 'SOLID' && !p.boundVariables?.color) bad.push([n.name, 'stroke']);
  if (n.type === 'TEXT' && !n.textStyleId) bad.push([n.name, 'text style']);
  if (n.layoutMode && n.layoutMode !== 'NONE')
    for (const k of ['itemSpacing','paddingTop','paddingRight','paddingBottom','paddingLeft'])
      if (n[k] > 0 && !n.boundVariables?.[k]) bad.push([n.name, k]);
}
```

### 5.2 정상 사용 예시 (화면 단위)

Figma test 페이지 › **디자인 시스템 변경\_v.05** 화면이 정상 사용 예시예요. 화면 이름은 `번호 흐름 · 화면` 형식이에요(예: `04 방 만들기 · 인원`).

**공통 뼈대**

| 영역 | 위치·크기 | 규칙 |
| --- | --- | --- |
| 화면 프레임 | 402×874 | 배경은 아래 화면 유형별 표 |
| Status Bar | y 0~59 | iOS 키트 `Status Bar / iPhone 17` |
| StepNavigation | y 59, 높이 74 | 방 만들기 01~05만. 홈·카메라에는 없음. 단계가 없는 화면은 TopNavigation(높이 60) |
| 본문 | y 149 (StepNavigation 아래 16) | 세로 오토 레이아웃, 제목–본문 `spacing/y/title-to-content`(58). 03 반복 요일(150)·04 인원(176)은 의도된 위치라 예외 |
| 보조 글자 버튼 | y 700 | ghost ActionButton small을 BottomActionBar 위에 따로 둬요 |
| BottomActionBar | y 742, 높이 98 | |
| Home Indicator | y 840, 높이 34 | iOS 키트 |
| 떠 있는 판 | — | 시트·대화상자는 판만 단독 프레임으로 그려요(06, 08, 21) |

**방 만들기 · 인원 (04)**

```
04 방 만들기 · 인원  402×874 · 채우기 bg/layer/basement/enabled
├─ Status Bar / iPhone 17 (iOS 키트, 위 59)
├─ StepNavigation · Show Back=true · Show Step Indicator=true · StepIndicator Current=4
├─ Content (오토 레이아웃 세로, y 149)
│  ├─ ScreenTitle · Show Mascot=true · Title "몇 명이서 함께할까요?"
│  └─ QuantityPicker · Limit=max · Value "8명"
├─ BottomActionBar · Layout=single · ActionButton Label "다음"
└─ Home Indicator (iOS 키트, 아래 34)
```

**홈 · 알람 대기 (14)**

```
14 홈 · 알람 대기  402×874 · 채우기 bg/layer/basement/enabled
├─ Status Bar / iPhone 17
├─ Background Glow (흐린 원, gradient/glow/{상태}) · Mascot(이미지) · MascotBubble (global-gutter 예외)
├─ Alarm Info (왼쪽 여백 spacing/x/global-gutter) · GroupTitle + Alarm Time and Days
├─ Member Grid (x 0, 폭 402, 좌우 여백 dimension/x2_5 = 10, y 184, 높이 578)
│  └─ MemberCard × 8 · Size=compact · 187×138.5 · 빈자리는 Status=empty
├─ BottomNavigation · Selected=alarm (y 774, 가운데)
└─ Home Indicator
```

**화면 유형별 구성과 배경**

| 화면 | v.05 | 구성 | 배경 |
| --- | --- | --- | --- |
| 방 만들기 질문 | 01~05 | StepNavigation + ScreenTitle + 입력(HeroTextField · 휠 그림 · WeekdayToggle · QuantityPicker · SelectBox) + BottomActionBar | bg/layer/basement |
| 입력 정보 확인 | 06 | BottomSheet (항목–값 줄은 텍스트) | — (판만) |
| 방 생성 완료 | 07 | 완료 그림·요약 + BottomActionBar + ghost 버튼 | gradient/screen/yellow |
| 초대 공유 | 08 | iOS 공유 시트 그림 | — (판만) |
| 권한 시작·알림 | 09~11 | 안내 글 + AlertDialog double (+ iOS 권한 창 그림) | gradient/screen/yellow |
| 권한 카메라 | 12~13 | 안내 글 + AlertDialog double (+ iOS 권한 창 그림) | gradient/screen/sky |
| 홈 · 알람 대기 | 14 | 위 트리 | bg/layer/basement |
| 잠금화면 | 15 | iOS 그림 | iOS 그림 |
| 미션 시작 안내 | 16 | 안내 글 + 그림 | gradient/screen/sky-cream |
| 촬영 | 17~19 | CameraFrame + CameraShutter + CameraIconButton × 2 | bg/layer/basement |
| 약관 상세 | AUTH-04-002-약관 상세 | TopNavigation(약관 이름) + Scroll Area › Content(문서 제목 title/md · 약관 이름·시행일 caption/md muted · 제N조 label/sm + 본문 caption/md) + BottomActionBar "동의하기". 약관 동의 줄의 화살표로 들어오고 뒤로·닫기는 이전 화면으로 | bg/layer/basement |
| 내 그룹 · 인원 수 | SET-04-005-인원 수(BottomSheet) | BottomSheet 제목 "인원 수" + Content 슬롯에 QuantityPicker(Limit=none) + 확인 | — |
| 홈 · 알림 권한 꺼짐 | HOME-01-001(알림 권한 꺼짐) | 홈(꺼진 종·회색 시각) + MascotBubble "**알림이 꺼져** 있어서 알람이 안 울려!" + 딤 + AlertDialog double "알림을 켜야 알람이 울려요" (나중에 · 설정으로 이동 brandSolid). 홈에는 Banner를 넣지 않아요 | bg/layer/basement + gradient/glow/off |
| 알람음 녹음 · 마이크 권한 요청 | SET-03-002(마이크 권한 요청) | 녹음 화면 그대로 + 딤 + AlertDialog double "마이크를 켜야 녹음할 수 있어요" (나중에 · 설정으로 이동 brandSolid). 알림 권한 꺼짐 홈과 같은 방식 | 녹음 화면 배경 그대로 |
| 촬영 · 카메라 권한 없음 | HOME-03-001(카메라 권한 없음) | 촬영 화면(미리보기 비움, 회색 `bg/neutral/weak`) + 딤 + AlertDialog double "카메라 권한이 필요해요" (취소 · 설정으로 이동 brandSolid). 이미 거절한 뒤라 앱에서 다시 묻지 않고 설정으로 보내요 | bg/layer/basement |
| 업로드 확인 | 20 | 가로 ProgressBar + PhotoThumbnail + BottomActionBar double | gradient/screen/yellow |
| 미션 성공 | 21 | Dialog single + 사진 | — (판만) |
| 홈 · 미션 인증 후 | 22 | 14와 같음 | gradient/screen/sky-cream |

**가입·시작 흐름 (하네스 테스트 V0.1 · 리디자인, 2026-11-10)** — 01 스플래시·02 온보딩은 수정 중이라 아직 넣지 않아요.

| 화면 | 리디자인 | 구성 | 배경 |
| --- | --- | --- | --- |
| 로그인 (기본·로딩·오류) | 03 | Brand(워드마크 + 소개 글) + Footer(Apple·카카오 ActionButton + 안내 글). 로딩은 누른 버튼 loading·다른 버튼 disabled, 오류는 버튼 위 Callout critical(제목 숨김, `exclamation-fill`) | gradient/screen/yellow |
| 약관 동의 | 04 | TopNavigation(약관 동의) + ScreenTitle + 전체 동의 회색 판 + 약관 줄(예외, 4장) + BottomActionBar | bg/layer/basement |
| 프로필 설정 (비어 있음·입력 완료·오류) | 05 | TopNavigation(프로필 설정) + ScreenTitle + 사진 원 127 + 편집 배지(예외, 4장) + TextField 닉네임 + BottomActionBar | bg/layer/basement |
| 분기점 | 06 | TopNavigation(시작하기) + ScreenTitle(마스코트) + RadioBox 2개. 고르면 바로 다음 화면 | bg/layer/basement |
| 링크 붙여넣기 (기본·로딩·오류) | 07 | 06 화면(초대 링크로 참여하기 선택됨) 위 딤 + BottomSheet(캐릭터·그래버·제목·설명 + TextField + double 버튼). 세 상태의 시트 높이가 같아요 | — (06 위 판) |

**설정 흐름 (design system test › 설정 섹션, 2026-11-11)** — 배경은 모두 `bg/layer/basement`, 묶음은 ListGroup 카드예요.

| 화면 | 번호 | 구성 |
| --- | --- | --- |
| 설정 메인 | 01 | ListHeader large(설정) + 프로필 카드(직접 그린 줄, Avatar 52) + 알람(알람음 · 방) · 권한(알람 · 카메라, Trailing=value) · 계정(로그아웃 · 회원탈퇴) 카드 + BottomNavigation(settings) |
| 프로필 | 02 | TopNavigation(프로필) + 사진 원 127(편집 배지 없음, 사진 변경 미정) + TextField 닉네임 + BottomActionBar(저장, 바꾸기 전 disabled) |
| 방 | 04 | TopNavigation(방) + 방 정보 카드(항목–값 줄, 직접 그림) + 멤버 카드(Avatar small) + 초대 카드(link-01) + 방 나가기 criticalSolid |
| 회원탈퇴 | 05 | TopNavigation(회원탈퇴) + 탈퇴하면 이렇게 돼요 카드(번호 줄, 직접 그림) + BottomActionBar criticalSolid |
| 확인 창 | 06~08 | 화면 위 딤 + AlertDialog double(로그아웃 · 방 나가기 · 회원탈퇴). 나가기·탈퇴 실행 버튼은 criticalSolid |
| 방장 넘기기 · 회원탈퇴 (2026-12-06) | SET-05-003-1 · 003-2 | 방장이 삭제 안내 화면에서 탈퇴하기를 누르면 바로 BottomSheet(제목 "탈퇴하려면 방장을 넘겨주세요", MemberSelectRow 목록, double 취소 / 다음). 고르기 전 다음 disabled, 고르면 나머지 줄 disabled. 다음 → AlertDialog double("정말 탈퇴할까요?", 새 방장 이름 안내, 탈퇴하기 criticalSolid). 고르기 전·후 시트 높이가 같아요 |
| 방장 넘기기 · 그룹 나가기 (2026-12-06) | SET-04-005-1 · 005-2 | 방장이 그룹 나가기를 누르면 같은 시트(제목 "나가려면 방장을 넘겨주세요"). 다음 → 기존 그룹 나가기 확인 Dialog(그림 포함)에 새 방장 이름 안내 |
| 본인 확인 | 09 | 05 위 딤 + BottomSheet(그래버 · 캐릭터, Content 숨김) + double(취소 / Apple로 로그인 neutralSolid + apple) |

- 방장 넘기기 규칙: 권한은 탈퇴·나가기가 끝날 때 넘어가요(중간에 취소하면 아무것도 바뀌지 않아요). 방장 혼자 남은 그룹은 시트 없이 바로 확인 창으로 가요. 한 사람은 그룹 하나의 방장이라고 봐요.

**신고 · 차단 · 사진 삭제 흐름 (Design v.06 › 신고 플로우 섹션, 2026-12-14)** — 시트는 뒤 화면 위에 그렸어요.

| 화면 | 번호 | 구성 |
| --- | --- | --- |
| 인증 사진 메뉴 | HOME-06-001~003 | 인증 사진 full 상단 ⋯(또는 길게 누르기) → 남의 사진은 MenuList(신고하기 · 차단 critical) 시트, 내 사진은 MenuList(사진 삭제 critical) 시트. 시트 머리에 사진 주인 이름. 길게 누르기만으로는 심사에서 거절될 수 있어 ⋯ 진입점을 함께 둬요 |
| 신고 | RPT-01-001~006 | BottomSheet(제목 "이 사용자를 신고할까요?") + SelectBoxGroup(욕설이나 괴롭힘 · 성적인 내용 · 듣기 힘든 녹음 · 동의 없는 촬영·녹음 · 기타). 고르면 바로 확인 단계로. 기타는 입력(선택 사항, 글자 수 제한 ○○자 미정) |
| 차단 | BLK-01 | 차단 확인 → 홈. 차단한 멤버 카드는 MemberCard Status=disabled |
| 차단한 사용자 | BLK-02-001~005 | UserRow 목록(버튼 해제) → AlertDialog("차단을 해제할까요?", 해제) → Toast("차단을 해제했어요"). 하단 안내 "차단을 해제하면 그 사람의…". 아무도 없으면 기록 화면의 빈 화면과 같은 Empty State(제목 "차단한 사용자가 없어요"만) |
| 계정 정지 | RPT-02 | AlertDialog Show Icon=true(`exclamation-fill`) |
| 사진 삭제 | DEL-01 | 삭제 확인 → 홈. 지운 사람 카드는 MemberCard Status=deleted(시각은 남음) |

- 메뉴에서 시작한 행동이 끝나면 홈으로 돌아와 Toast로 알려요.

**알람음 흐름 (design system test › 알림녹음 섹션, 2026-11-11 리디자인)** — 새로 그린 요소는 아직 컴포넌트가 아니에요(DESIGN.md › 컴포넌트가 없는 요소).

| 화면 | 번호 | 구성 |
| --- | --- | --- |
| 알람음 (켬 · 끔) | 03 | 친구 알람음 아코디언 카드(스위치 줄 + ⓘ, 켜면 Divider subtle 아래 '알람음 설정 · 받을 수 있는 친구') + 내 알람음 카드(진동 Switch + 기본음 Radio, 켜면 비활성) |
| 녹음 전 · 녹음 중 · 녹음 완료 | 03-2 · 03-3 | TopNavigation(알람음 설정) + Segmented(녹음하기 · 목록) + 녹음 이름 + Recording Scrubber + 시간(`t13-bold`, 최대 0:○○) + Record Controls. 녹음 전·중은 노란 원 72 + stop 아이콘(글자 녹음 · 녹음 멈추기), 완료는 다시 녹음하기 · 재생 · 등록하기 |
| 녹음 등록 | 03-4 | 03-3 위 딤 + BottomSheet(등록할까요?) + 받을 친구 아바타 줄 + double(취소 · 등록하기) |
| 목록 | 03-5 | Segmented(목록) + 내 녹음 ○/○개 카드 + 시스템 알람음 카드. Radio는 두 카드 합쳐 하나 |
| 받을 수 있는 친구 | 03-6 | 03 위 딤 + BottomSheet(친구 목록, ListRow + Avatar small) + single(확인) |

과업을 끝낸 화면(방 생성 완료, 업로드 확인처럼 사용자가 무언가를 해낸 화면)은 `gradient/screen/yellow`를 써요.

- 색·간격은 모두 토큰, 글자는 모두 스타일, 컴포넌트는 모두 인스턴스예요.
- 인원이 2명이면 QuantityPicker를 Limit=min으로, 8명이면 Limit=max로 바꿔요.

### 5.3 반례 (시스템 우회) 모음

| 반례 | 왜 문제인가 | 이렇게 고쳐요 |
| --- | --- | --- |
| 노란 사각형 + 글자로 버튼을 그림 | 눌림·비활성·로딩·다크가 빠져요 | ActionButton Variant=brandSolid |
| 카메라 전용 CameraIconButton을 녹음 화면 버튼으로 씀 | 카메라 밖에서는 흰 원이 잘 안 보이고 의미가 섞여요 | 녹음 화면의 Record Controls(시안) |
| ListGroup 안 줄 사이마다 Divider를 넣음 | 카드 묶음 패턴이 깨지고 무거워 보여요 | 구분선 없이 간격으로. 아코디언 펼침 위만 Divider subtle |
| 비활성 버튼을 불투명도 40%로 표현 | 대비가 틀리고 상태가 전달되지 않아요 | State=disabled |
| 로딩 중 버튼 글자를 "로딩 중…"으로 바꿈 | 버튼 폭이 흔들리고 상태가 일관되지 않아요 | State=loading |
| Detach 후 색만 바꿈 | 컴포넌트를 고쳐도 반영되지 않아요 | 필요한 변형을 요청 |
| 2단계 온보딩에 StepIndicator 5칸 | 남은 단계가 3개 있는 것처럼 보여요 | 7장 한계, 단계 수 변형 요청 |
| 항목–값 줄을 ListRow value로 만들어 화살표가 생김 | 누를 수 없는데 누를 수 있어 보여요 | 7장 한계, 텍스트 + 토큰으로 두거나 변형 요청 |
| 오류를 Toast로 알림 | 3초 뒤 사라져 무엇이 틀렸는지 잊어요 | TextField State=error 또는 Banner |
| 탭 바에 탭 4개 | 폭 282 고정이라 깨져요 | 디자인 검토 |
| 사진 위 글자에 `fg/neutral/default` | 다크에서 흰 글자가 돼요(사진은 그대로) | `fg/static-white/default` |
| 칩 라벨에 `label/md` 직접 지정 | 크기 규칙이 깨져요 | Chip의 Size 선택 |
| 카카오 버튼을 꼬끼오 노랑으로 칠함 | 브랜드 가이드 위반이에요 | `11 Icons`의 `kakao` 색(#FEE500) |

---

## 6. 접근성 요구사항

기준: WCAG 2.2 AA(대비), Apple HIG. 시안에서 지켜야 하는 것만 적었어요.

### 6.1 공통

| 항목 | 요구사항 |
| --- | --- |
| 눌리는 영역 | 모든 누를 수 있는 요소는 최소 44×44. 보이는 크기가 작은 것(xsmall·small 버튼, 칩, 체크박스 24, 라디오 24)은 모양은 두고 눌리는 영역만 넓혀요. 작은 요소끼리 나란히 둘 때는 넓힌 영역이 겹치지 않게 간격을 둬요 |
| 이름 | 글자 없이 아이콘만 있는 요소는 무슨 일을 하는지 이름이 있어야 해요. 레이어 이름이나 주석에 적어요. 예: iconOnly 버튼, CameraIconButton(Show Label 끔), InviteButton "친구 초대하기", 뒤로 가기 "뒤로" |
| 대비 | 글자 4.5:1, 큰 글자(18 Bold·24 이상)·아이콘·테두리 3:1. 비활성은 예외. Radio 선택 안 됨 테두리(`stroke/neutral/weak`, 흰 바탕 약 1.7:1)와 Checkbox 선택 안 됨 테두리(`stroke/neutral/muted`, 약 1.4:1)도 결정에 따른 예외예요. Semantic 색 조합을 그대로 쓰면 통과해요(예: ghost 글자 `fg/neutral/subtle` 흰 배경 5.3:1) |
| 색만으로 알리지 않기 | 오류는 빨간 테두리 + 문장, 선택은 색 + 체크 아이콘, MemberCard 상태는 색이 아니라 그림으로 구분해요 |
| 장식 | 마스코트·배경 일러스트·Grabber·Divider는 장식이에요. 정보를 담지 않아요 |

### 6.2 포커스

| 항목 | 요구사항 |
| --- | --- |
| 보이는 포커스 | 입력 중인 칸은 TextField State=focused(노란 테두리 2, `stroke/brand/solid`)로 보여줘요 |
| 오류 | 오류가 난 칸은 State=error로 바꾸고 Helper에 무엇이 틀렸는지 문장으로 적어요 |
| 대화상자·시트 | 떠 있는 판이 있으면 뒤 화면은 딤(`bg/overlay/default`)으로 덮어요. 판 안에서 할 일이 끝나요 |
| 로딩 | 버튼 로딩은 State=loading. 로딩 중에는 같은 화면의 다른 주요 버튼을 State=disabled로 둬요 |

### 6.3 긴 텍스트

| 컴포넌트 · 글자 | 기본 | 글자가 길 때 |
| --- | --- | --- |
| ActionButton 라벨 | 1줄 | large·medium은 화면 폭(FILL)에 맞춰요. small·xsmall은 폭이 늘어나요. 짧게 써요 |
| Chip · WeekdayToggle | 1줄 | Chip은 폭이 늘어나요. 칩이 많으면 다음 줄로 넘겨 배치해요. 요일은 한 글자 |
| SelectBox · ListRow · Banner · Callout 설명 · AlertDialog·Dialog·BottomSheet 설명 | 줄바꿈 | 높이가 늘어나요 |
| TextField 입력 글자 | 1줄 | 도움말은 줄바꿈 |
| 방 이름 | 최대 10자 | Count에 "0/10"으로 표시 |
| 닉네임 | 2~8자 | 2자 미만이면 State=error |
| Callout 링크 | 1줄 | 공백 포함 20자 이내(글자 영역 302에서 한글 최대 약 24자, 넘으면 잘려요) |
| Tooltip | 1줄, 최대 폭 없음 | 짧은 한 문장만. 화면 폭 402를 넘을 글자면 HelpBubble을 써요 |
| HelpBubble | 폭 260, 줄바꿈 | 높이가 늘어나요 |
| BottomNavigationItem 라벨 | 탭 폭 86 | 짧은 이름만(지금 2글자). 86을 넘으면 탭 밖으로 나가요 |
| MemberCard 이름 | 1줄 | 길면 줄임표 |
| MemberCard 초대 안내 | compact 9자 이내 · regular 25자 이내 | 그 이상이면 잘려요. 문구는 "친구 초대하기" |
| ScreenTitle | 줄바꿈 | 아래로 늘어나요. 마스코트는 크기 고정 |

---

## 7. 알려진 한계

지금 시스템으로 해결되지 않아 화면에서 우회하게 되는 곳이에요. 고치기 전까지는 표의 방법을 써요.

| 한계 | 지금 할 일 | 고칠 방향 (제안) |
| --- | --- | --- |
| StepIndicator가 5칸 고정 | 5단계 흐름에만 써요 | 칸 수 변형 |
| 항목–값 줄(확인 시트) 컴포넌트 없음 | 텍스트 + 글자 스타일 + 토큰으로 그려요 | ListRow Trailing에 화살표 없는 `text` 추가 |
| TextField Count가 도움말 줄 안에 있음 | 도움말을 숨기면 글자 수도 숨겨져요 | Count를 Label 줄로 옮기거나 별도 Boolean |
| Callout 아이콘을 바꿀 수 없음 | 2026-11-19에 Icon 교체 속성을 지웠어요. Tone마다 꽉 찬 아이콘이 정해져 있어요(Icon 속성은 모든 Tone이 함께 쓰는 값이라 Tone별 아이콘과 같이 둘 수 없었어요) | 다른 아이콘이 필요해지면 Tone별 아이콘 세트 검토 |
| Callout Message 색이 토큰이 아님 | 예외로 #111111 · 80%(규칙 70%의 임시 예외). 다크 모드에서 바뀌지 않아요 | 다크 모드를 쓰기 전에 토큰 연결 검토, 70/80 중 확정 |
| CameraIconButton 흰 원 | 흰 배경 위에서 잘 안 보여요 | 카메라 화면 밖에서는 쓰지 않아요 |
| 시간 휠 피커 없음 | 시안에서는 기존 휠 그림을 그대로 둬요 | 필요해지면 제작 |
| 로고·일러스트 자산 없음 | 글자 워드마크, 빈 자리 | 브랜드 자산 등록 |
| `stroke/neutral/weak` 이름 순서 | `weak`(gray/500)가 `muted`(gray/400)보다 진해서, 다른 토큰의 단계 이름 순서(muted → weak로 옅어짐)와 반대예요. 지금은 Radio·Checkbox 눌림에만 써요 | 테두리 토큰 정리 때 이름 재검토 |
| 카카오 노랑이 인스턴스에 없음 | `kakao` 세트 배경(#FEE500)에서 값을 확인해 버튼 바탕에 써요 | 카카오 버튼 컴포넌트 또는 색을 포함한 변형 |
| TopNavigation에서 Show Back을 끄면 제목이 왼쪽 8에 붙음 | 녹음 화면은 Show Title을 끄고 ScreenTitle·본문으로 안내해요. 탭 첫 화면은 ListHeader large | Show Back=false일 때 제목 왼쪽을 global-gutter로 |
| ListRow 제목 옆에 도움말 버튼 자리가 없음 | 알람음 스위치 줄은 같은 토큰으로 직접 그렸어요(Receive Switch Row) | ListRow에 Show Help(help-circle 18 + 누르는 영역 44) |
| 녹음·오디오·탭 전환 컴포넌트 없음 | Segmented Control, Recording Scrubber, Record Controls, Friend Avatars를 시안으로 그려 써요(등록 대기) | 정책(길이·개수·형식)이 정해지면 컴포넌트로 |
| PhotoThumbnail 4:3 고정 | 3·4명 방은 홈 카드에서 사진 위아래가 많이 잘리는데 업로드 확인 썸네일은 4:3이라 잘림을 미리 볼 수 없어요. 카드 비율 썸네일 시안은 검토 중(개발 확인 필요) | 확정되면 PhotoThumbnail에 그리드 비율 변형 추가 |
| ListRow Leading 22 고정 | 아이콘은 22로 맞지만 Avatar 52 같은 큰 요소는 넣을 수 없어요. 설정 프로필 줄은 같은 토큰으로 직접 그린 줄(예외). 멤버 한 명 고르기는 MemberSelectRow | Leading 크기 변형(icon 22 · avatar 52) 또는 Leading을 Slot으로 |
| Avatar 비활성 변형 없음 | MemberSelectRow disabled 안에서만 바탕 `bg/neutral/weak/disabled` + 실루엣 불투명도 40%로 덮어써요(40%는 토큰 없는 값) | Avatar에 State=disabled 추가, 흐림 정도 토큰 검토 |
| SelectBoxGroup 최대 6개 · MenuList 최대 3줄 | 신고 이유는 5개, 사진 메뉴는 2줄로 맞아요. 더 필요하면 먼저 물어봐요 | 항목 수 Boolean 추가 또는 Slot |
| AlertDialog double의 Icon 인스턴스가 비어 있음 | 아이콘이 필요한 확인 창은 single로 그려요 | double 변형의 Icon 다시 연결 |
| 인증 사진 full 상단(⋯ · 닫기) 컴포넌트 없음 | 아이콘 팩 아이콘 + 44 영역으로 직접 그렸어요 | 사진 보기 상단 바 컴포넌트 |

출처: Figma Kkokkio\_01\_Exploration › Components 페이지(섹션 01~11) 변수·스타일·컴포넌트 속성, test 페이지 디자인 시스템 변경\_v.05(2026-11-10 다시 읽음), [design-tokens.md](design-tokens.md), [naming-rules.md](naming-rules.md), Apple HIG, WCAG 2.2.
