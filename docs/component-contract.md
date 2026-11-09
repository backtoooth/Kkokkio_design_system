# 꼬끼오 디자인 시스템 계약

> 토큰 이름 규칙, 컴포넌트를 쓰는 맥락, Figma 속성과 코드 Prop의 대응, 검증 방법, 접근성 요구사항
>
> 기준 Figma 파일: [Kkokkio_01_Exploration](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration) · Components 페이지 · 2026-11-09 Figma에서 다시 읽은 값

이 문서는 디자이너, 개발자, AI가 꼬끼오 화면을 만들 때 지켜야 하는 약속이에요. 여기에 없는 값이나 컴포넌트를 쓰면 시스템을 우회한 거예요. 필요한 게 없으면 새로 만들지 말고 먼저 디자인 시스템 담당자에게 알려요.

- 토큰 값의 근거와 검토 기록 → [design-tokens.md](design-tokens.md)
- 토큰 이름 읽는 법 자세히 → [naming-rules.md](naming-rules.md)
- 이 문서 → 무엇을 어디서 가져와 어떻게 쓰고, 어떻게 확인하는지

## 목차

1. [어디에서 가져오나요](#1-어디에서-가져오나요)
2. [토큰 계약](#2-토큰-계약)
3. [컴포넌트 계약](#3-컴포넌트-계약)
4. [Figma 속성 ↔ 코드 Prop 대응표](#4-figma-속성--코드-prop-대응표)
5. [제대로 썼는지 확인하는 법](#5-제대로-썼는지-확인하는-법)
6. [접근성 요구사항](#6-접근성-요구사항)
7. [알려진 한계](#7-알려진-한계)

---

## 1. 어디에서 가져오나요

### 1.1 Figma

| 무엇 | 위치 | 가져오는 법 |
| --- | --- | --- |
| 색 · 간격 · 크기 · 둥글기 · 글자 재료 | Figma 변수. 컬렉션 6개: `Primitive`(숨김) · `Semantic`(Light/Dark) · `Spacing` · `Dimension` · `Radius` · `Typography` | 라이브러리를 켜고 속성 패널에서 변수를 고름. **Primitive 색은 직접 고르지 않아요** |
| 글자 스타일 | 로컬 Text Style `text-style/…` | 글자에 스타일을 붙임. 크기·굵기를 직접 바꾸지 않음 |
| 그림자 | Effect Style `shadow/s1`–`s3` | 레이어에 스타일을 붙임 |
| 그라디언트 | Paint Style `gradient/…` | 채우기에 스타일을 붙임 |
| 컴포넌트 40개 | Components 페이지, 섹션 `01 Actions` ~ `10 Kkokkio` | Assets 패널에서 인스턴스로 놓음. **Detach 금지** |
| 아이콘 | 커뮤니티 라이브러리 "4,000+ Free Icons" (Hugeicons, MIT). 브랜드 아이콘 3개(`Icon/Alarm` · `Icon/Record` · `Icon/Settings`)만 로컬 컴포넌트 | 컴포넌트의 아이콘 속성(Instance swap)으로 바꿈. 아이콘 구조는 `elements` › `Vector`라 바꿔도 색이 따라감 |

다른 라이브러리(iOS UI Kit 등)는 시스템 바·홈 표시줄·공유 시트처럼 **OS가 그리는 화면을 시안에 보여줄 때만** 써요. 꼬끼오 UI에는 쓰지 않아요.

### 1.2 코드 (iOS · SwiftUI)

저장소에는 아직 코드가 없어요. 아래 이름은 **코드가 따라야 하는 계약**이에요. 구현할 때 이 이름을 그대로 써요.

| 무엇 | 코드 위치 (계약) | 예 |
| --- | --- | --- |
| 모듈 | `KkokkioDS` (Swift Package) | `import KkokkioDS` |
| 색 | `KKColor` — Semantic 토큰만 공개. Light/Dark는 Asset Catalog로 자동 전환 | `KKColor.bgBrandSolidEnabled` |
| Primitive 색 | `KKPalette` — `internal`(모듈 밖에서 못 씀) | `KKPalette.gray900` |
| 간격 | `KKSpacing`(Semantic), `KKDimension`(Primitive) | `KKSpacing.xGlobalGutter`, `KKDimension.x4` |
| 둥글기 | `KKRadius` | `KKRadius.r4`, `KKRadius.full` |
| 글자 | `KKTextStyle` + `.kkTextStyle(_:)` 수정자 | `.kkTextStyle(.labelLg)` |
| 그림자 | `.kkShadow(.s1)` | |
| 그라디언트 | `KKGradient` | `KKGradient.photoBottomFade` |
| 컴포넌트 | 같은 이름의 SwiftUI `View` | `ActionButton`, `MemberCard` |
| 아이콘 | `KKIcon` (Hugeicons 이름을 camelCase로) | `KKIcon.arrowLeft01Round` |

이름 변환 규칙: Figma 경로의 `/`와 `-`를 지우고 camelCase로 붙여요. `bg/brand/solid/pressed` → `bgBrandSolidPressed`, `dimension/x4_5` → `x4_5`, `text-style/label/lg` → `.labelLg`.

---

## 2. 토큰 계약

### 2.1 층과 이름 형식

| 종류 | 층 | Primitive 형식 | Semantic 형식 | 화면에서 쓰는 것 |
| --- | --- | --- | --- | --- |
| 색 | 2층 | `palette/{계열}/{단계}` | `{속성}/{역할}/{변형}/{상태}` | **Semantic만** |
| 그라디언트 | 1층 | 팔레트 색을 씀 | `gradient/{쓰임}/{변형}` | 스타일 |
| 글자 스타일 | 2층 | `text-style/{t단계}-{굵기}` | `text-style/{역할}/{크기}` | Semantic 우선, 없으면 Primitive |
| 글자 재료 | 재료 | `font-size/t{n}` · `line-height/t{n}` · `font-weight/{굵기}` · `font-family/primary` | — | 직접 쓰지 않음 (스타일 안에만) |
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

### 2.2 색 Semantic (47개, 넣을 수 있는 값 전부)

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
| fg/critical/default/enabled | red/700 | red/300 | 오류 글자 | |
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
| bg/critical/solid/enabled | red/700 | red/700 | 빨간 버튼, 알림 점 | |
| bg/critical/solid/pressed | red/800 | red/800 | 빨간 버튼 눌림 | |
| bg/critical/weak/enabled | red/100 | red/900 | Banner·Callout critical | |
| bg/warning/weak/enabled | orange/100 | orange/900 | Banner·Callout warning | |
| bg/positive/weak/enabled | green/100 | green/900 | Banner·Callout positive | |
| bg/informative/weak/enabled | sky/100 | sky/900 | Banner·Callout informative | |
| bg/transparent/default/pressed | static-black/a05 | static-white/a10 | 판 위 눌림 덧칠 (ListRow, 선택+눌림) | |
| bg/static-white/solid/enabled [고정] | static-white/a80 | static-white/a80 | 사진·색 배경 위 반투명 흰 면 | |
| bg/static-white/weak/enabled [고정] | static-white/a60 | static-white/a60 | 색 배경 위 옅은 흰 면 | |
| bg/overlay/default/enabled [고정] | static-dim/a65 | static-dim/a65 | 대화상자·시트 뒤 딤 | |
| **stroke · 테두리** | | | | 선 색 |
| stroke/neutral/default/enabled | gray/600 | gray/500 | outlineStrong, 체크박스 테두리 | |
| stroke/neutral/default/disabled | gray/300 | gray/800 | 비활성 테두리 | |
| stroke/neutral/muted/enabled | gray/400 | gray/700 | 구분선, outlineWeak, 입력칸 테두리 | |
| stroke/brand/solid/enabled | yellow/500 | yellow/500 | 포커스, 내 카드, 찍은 사진 | |
| stroke/brand/weak/selected | yellow/400 | yellow/400 | 요일·옵션 선택 테두리 | |
| stroke/critical/default/enabled | red/700 | red/300 | 입력 오류 테두리 | |

Primitive 팔레트(52개)는 [design-tokens.md › 색 · Primitive](design-tokens.md#색--primitive)에 있어요. 화면에서는 쓰지 않아요.

### 2.3 크기 · 간격 · 둥글기

| 토큰 | 값 | 범위 |
| --- | --- | --- |
| dimension/x0_5 · x1 · x1_5 · x2 · x2_5 · x3 · x3_5 · x4 · x4_5 · x5 · x6 · x7 · x8 · x9 · x10 · x11 · x12 · x12_5 · x13 · x14_5 · x16 · x18 | 2 · 4 · 6 · 8 · 10 · 12 · 14 · 16 · 18 · 20 · 24 · 28 · 32 · 36 · 40 · 44 · 48 · 50 · 52 · 58 · 64 · 72 | 크기·간격 |
| spacing/x/global-gutter | x4_5 = 18 | 화면 좌우 여백 |
| spacing/x/between-chips | x3_5 = 14 | 칩 사이 |
| spacing/y/between-list | x4 = 16 | 목록 항목 사이, 시트 내용–버튼 |
| spacing/y/title-to-content | x12 = 48 | 화면 제목 영역–본문 |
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

그라디언트: `gradient/screen/yellow` · `screen/sky` · `screen/sky-cream` · `screen/red-cream` · `screen/dark`(다크 화면 배경) · `photo/bottom-fade`(사진 하단).

### 2.5 토큰 사용 규칙

1. 색·간격·둥글기는 **토큰에 연결**해요. 숫자나 HEX를 직접 넣지 않아요.
2. 색은 **Semantic만** 써요. 팔레트(`palette/…`)를 화면에서 직접 쓰지 않아요.
3. 글자는 **스타일을 붙여요.** 크기·행간·굵기 변수를 글자에 따로 연결하지 않아요.
4. 필요한 토큰이 없으면 **새로 만들지 말고 먼저 알려요.** 반복되는 값이면 Primitive를 먼저 추가하고 Semantic을 만들어요.
5. **예외(직접 넣어도 되는 값):** 고정 크기(화면 402×874, 안전 영역 54·34, 아이콘 16·20·24), 최소·최대 크기, 선 굵기(1·2·4), 불투명도(Switch 비활성 40%, StepIndicator 남은 칸 10%, loading 내용 0%).

### 2.6 토큰 정상 사용 vs 반례

| | 정상 | 반례 (시스템 우회) |
| --- | --- | --- |
| 색 | 주요 버튼 배경 = `bg/brand/solid/enabled` | 배경에 `#FFED76` 직접 입력, 또는 `palette/yellow/400` 직접 연결 |
| 상태 | 눌림 = `bg/brand/solid/pressed` | 눌림을 불투명도 80%로 흉내 |
| 다크 | 사진 위 글자 = `fg/static-white/default/enabled` | 사진 위 글자에 `fg/neutral/default` → 다크에서 반전돼 사라짐 |
| 간격 | 화면 좌우 = `spacing/x/global-gutter` | 좌우 여백 18을 숫자로 입력 |
| 글자 | 제목에 `text-style/title/md` | 24 Bold를 직접 지정 (스타일 없음) |
| 새 값 | 없는 값은 담당자에게 알림 → `dimension/x14_5` 추가 후 연결 | 58을 숫자로 넣고 넘어감 |

```swift
// 정상
Text("몇 시에 일어날 건가요?")
    .kkTextStyle(.titleMd)
    .foregroundStyle(KKColor.fgNeutralDefaultEnabled)
    .padding(.horizontal, KKSpacing.xGlobalGutter)

// 반례
Text("몇 시에 일어날 건가요?")
    .font(.system(size: 24, weight: .bold))          // 스타일 우회
    .foregroundColor(Color(hex: "#111111"))           // HEX 직접
    .padding(.horizontal, 18)                          // 숫자 직접
```

---

## 3. 컴포넌트 계약

### 3.1 공통 규칙

- **인스턴스로만 써요.** Detach하거나 비슷한 걸 새로 그리지 않아요. 이미 있는 컴포넌트를 다시 만들면 반례예요.
- **속성은 정해진 값만 넣어요.** 아래 표에 없는 값(예: ActionButton Size=xlarge)은 없어요.
- **State는 디자인용이에요.** `pressed`·`focused`·`loading`은 시안에서 상태를 보여줄 때 고르고, 코드에서는 사용자 동작이나 데이터로 정해져요(4장).
- **슬롯(Slot)** 에는 레이어·인스턴스를 바로 넣어요. 슬롯이 아닌 곳에 레이어를 끼워 넣지 않아요.
- **눌리는 영역은 최소 44×44예요.** 보이는 크기가 작으면 눌리는 영역만 넓혀요(6장).
- **테두리는 레이아웃에서 빼요.** 선택해도 내용이 흔들리지 않아요.
- 아이콘 자리 기본값 `dashed-line-02`(점선 네모)는 **더미**예요. 실제 화면에 남기면 반례예요.

### 3.2 컴포넌트 목록 (섹션 순서)

| 섹션 | 컴포넌트 |
| --- | --- |
| 01 Actions · 버튼 | ActionButton, BottomActionBar |
| 02 Selection · 고르기 | Checkbox, Radio, Switch, Chip, WeekdayToggle, SelectBox |
| 03 Input · 입력 | TextField, QuantityPicker, Slider |
| 04 Navigation · 이동 | StepIndicator, TopNavigation, BottomNavigationItem, BottomNavigation |
| 05 Layout · 목록·구분 | Divider, ListHeader, ListRow |
| 06 Presentation · 떠 있는 판 | Grabber, BottomSheet, AlertDialog, Dialog |
| 07 Communication · 알림·안내 | NotificationBadge, Toast, Snackbar, Banner, Callout, Tooltip, HelpBubble |
| 08 Status · 진행·로딩 | Loader, ProgressBar, Skeleton |
| 09 Content · 표시 | Icon/Alarm · Record · Settings, Avatar, ScreenTitle |
| 10 Kkokkio · 꼬끼오 전용 | InviteButton, MemberCard, CameraShutter, CameraIconButton, PhotoFrame |

각 컴포넌트는 같은 형식으로 적었어요: **언제 쓰나 · 속성과 값 · 확인 · 정상 · 반례.** 속성 표의 굵은 값이 기본값이에요.

---

### 01 Actions · 버튼

#### ActionButton

**언제 쓰나:** 명확한 행동을 실행할 때(다음, 허용, 사진 올리기). 화면 하단 CTA는 large. 선택을 표시하는 데는 쓰지 않아요(→ Chip, SelectBox).

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Variant | Variant | **brandSolid** (주요) · neutralSolid (검정) · neutralWeak (회색, 보조) · criticalSolid (삭제·위험) · brandOutline · neutralOutline · ghost (글자만, fg/neutral/subtle) |
| Size | Variant | **large** 58 (x14_5) · medium 50 (x12_5) · small 36 (x9) · xsmall 32 (x8) |
| Layout | Variant | **withText** · iconOnly |
| State | Variant | **enabled** · pressed · disabled · loading (내용 숨김 + 가운데 Loader) |
| Show Prefix Icon | Boolean | **false** · true (withText에서만) |
| Icon | Instance swap | 아이콘 팩 아이콘 (기본 더미) |
| Label | Text | 글자 (기본 "버튼") |

- 폭: large 366 · medium 314 고정 → 화면에서 FILL. small·xsmall은 글자 길이만큼.
- 라벨: large `label/lg`, 나머지 `t3-bold`. ghost는 한 단계 가볍게(`label/md` · `label/sm`).
- **확인:** 한 화면에 brandSolid는 하나. iconOnly에는 접근성 이름이 있음. 작은 버튼의 눌리는 영역 44.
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

**언제 쓰나:** 여러 개를 고를 때(약관 동의). 하나만 고를 때는 Radio.

| 속성 | 값 |
| --- | --- |
| Shape | **box** (둥근 네모 24, radius/r2) · line (체크만, 목록 오른쪽용) |
| Checked | **false** · true |
| State | **enabled** · pressed · disabled |

- **반례:** 체크 아이콘을 직접 그림 · 일부 선택(indeterminate) 흉내.

#### Radio

**언제 쓰나:** 여러 개 중 하나만 고를 때. 원 24 + 가운데 점 10.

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
| Size | small 32 · medium 36 · **large** 40 (Figma 기본 변형) |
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

**언제 쓰나:** 큰 옵션 목록에서 하나를 고를 때(방 이름 후보, 미션). 최소 높이 72, 폭 FILL. 목록은 화면에서 자동 레이아웃으로 쌓아요(간격 16).

| 속성 | 값 |
| --- | --- |
| Selected | **false** · true (선택 시 체크) |
| State | **enabled** · pressed |
| Label | Text (길면 줄바꿈) |

- **반례:** "직접 입력하기"를 SelectBox 안에 입력칸으로 바꿈 → TextField를 따로 씀.

---

### 03 Input · 입력

#### TextField

**언제 쓰나:** 글자를 입력할 때(방 이름, 닉네임, 초대 링크). 입력칸 높이 58(ActionButton large와 같음), 흰 판 + 테두리, 폭 FILL.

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

#### QuantityPicker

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

#### TopNavigation

**언제 쓰나:** 온보딩·방 만들기 화면 상단(뒤로 가기 + 진행 단계). 폭 402.

| 속성 | 값 |
| --- | --- |
| Show Back | **true** · false |
| Show Step Indicator | **true** · false |
| Icon | 뒤로 가기 아이콘 (arrow-left-01-round) |
| 안쪽 StepIndicator | 노출됨 — Current를 밖에서 바꿈 |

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
| Type | **full** (폭 꽉 채움) · inset (왼쪽 16) · section (회색 띠 8, 큰 구역 사이) |

#### ListHeader

**언제 쓰나:** 목록 위 제목. 폭 402, 좌우 18.

| 속성 | 값 |
| --- | --- |
| Size | **small** (label/md, 묶음 제목) · large (title/sm, 구역 제목) |
| Title | Text |
| Show Action | **false** · true (ghost xsmall 노출) |

#### ListRow

**언제 쓰나:** 설정 같은 목록 한 줄. 폭 402, 위아래 16. 줄 구분은 Divider inset.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Trailing | Variant | **none** · chevron (다음 화면) · switch · checkbox · radio · value (값 + 화살표) |
| State | Variant | **enabled** · pressed · disabled |
| Leading | Slot | 아이콘, Avatar, Checkbox |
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
| Show Grabber | **false** · true |
| Title · Description | Text |
| Content | Slot (최소 높이 120, 길면 늘어남) |
| 안쪽 BottomActionBar | 노출됨 — Layout(single·double)과 버튼 글자 |

#### AlertDialog

**언제 쓰나:** 꼭 확인이 필요한 짧은 질문(권한 안내, 삭제 확인). 폭 362, 제목 `title/sm`, 가운데 정렬, 버튼 large.

| 속성 | 값 |
| --- | --- |
| Actions | **double** · single |
| Title · Description | Text |
| 안쪽 ActionButton | 노출됨 |

#### Dialog

**언제 쓰나:** 이미지 같은 내용이 함께 있는 대화상자(미션 성공). 폭 362, 제목 `title/md`, 왼쪽 정렬.

| 속성 | 값 |
| --- | --- |
| Actions | **single** · double |
| Title · Description | Text |
| Content | Slot (최소 높이 120) |

- **공통 반례:** 딤을 컴포넌트 안에 넣음 · 그림자 추가 · 버튼을 직접 그림 · AlertDialog에 이미지를 넣음(→ Dialog).

---

### 07 Communication · 알림·안내

| 컴포넌트 | 언제 쓰나 | 사라짐 | 위치 |
| --- | --- | --- | --- |
| NotificationBadge | 새 알림이 있다는 점 (숫자 없음) | 확인하면 | 아이콘 오른쪽 위 |
| Toast | 짧은 결과 알림, 버튼 없음 | 3초 | 화면 아래, BottomActionBar 위 12 |
| Snackbar | 결과 + 되돌리기 같은 실행 버튼 1개 | 5초 또는 버튼 | Toast와 같음 |
| Banner | 해결할 때까지 남는 화면 위 안내 | 해결·닫기 | TopNavigation 아래, 폭 402 |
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
| Callout | Title · Message · Link · Show Icon (**true**) · Show Title (**true**) · Show Link (**false**) · Icon | 링크는 한 줄, **공백 포함 20자 이내** |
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
| ProgressBar | 진행 정도·남은 시간 | Size **thin** 4 · regular 6 / Tone **brand** · neutral / Align **start** · center / Show Timer **false** / Show Message **true** / Time · Message |
| Skeleton | 내용 자리를 미리 보여줄 때 | Shape **rect** · circle · text |

- Figma에는 멈춘 모양만 있어요. 회전·막대 줄어듦은 코드에서 처리해요.
- **반례:** 버튼 로딩에 Loader를 따로 얹음(→ ActionButton State=loading) · 반짝이는 Skeleton 추가.

---

### 09 Content · 표시

| 컴포넌트 | 언제 쓰나 | 속성 · 값 |
| --- | --- | --- |
| Icon/Alarm · Record · Settings | 하단 탭 브랜드 아이콘 | Size **24** · 20 · 16 |
| Avatar | 사람 표시 (20) | Type **placeholder** · image (둘 다 bg/neutral/muted 바탕) |
| ScreenTitle | 질문형 화면 제목 블록 | Show Mascot **true** / Mascot (Slot 88×110, 4:5, 움직이는 캐릭터 첫 장면) / Title (`title/md`) / Description (`body/sm`) |

- **반례:** 제목을 텍스트 레이어로 따로 쌓음 · 마스코트를 슬롯 밖에 겹쳐 놓음.

---

### 10 Kkokkio · 꼬끼오 전용

#### MemberCard

**언제 쓰나:** 홈 그리드의 멤버 한 명.

| 속성 | 종류 | 값 |
| --- | --- | --- |
| Status | Variant | **waiting** (눈 뜬 얼굴) · done (인증 사진) · missed (놀라 넘어진 얼굴) · off (자는 얼굴) · empty (빈자리, + 눌러 초대) |
| Size | Variant | **regular** (2~4명) · compact (5~8명, 179×138.5, 일러스트 2배 확대) |
| Mine | Boolean | **false** · true (노란 테두리 2, empty에는 없음) |
| Name | Text | 1줄, 길면 줄임표 |
| Time | Text | done에서만, "07:05" |
| Photo | Slot | done에서만, 꽉 채워 자름 |
| Invite Label | Text | empty에서만 |

**홈 그리드 규칙(확정):** 2명 1열×2 (366×285) · 3명 1열×3 (366×187.3) · 4명 1열×4 (366×138.5) · 5·6명 2열×3 · 7·8명 2열×4 (179×138.5). 한 화면의 카드는 모두 같은 크기, 화면 높이 874 고정, 스크롤 없음, 홀수면 마지막 카드는 왼쪽 칸.

- **반례:** 같은 화면에 크기가 다른 카드 · 5명 이상 화면에 regular · 상태를 글자 배지로 표시.

#### InviteButton

빈자리 카드의 "+" (44, 흰 원 + shadow/s1). State **enabled** · pressed. 누르면 바로 공유 시트를 열어요.

#### CameraShutter · CameraIconButton · PhotoFrame

| 컴포넌트 | 속성 · 값 |
| --- | --- |
| CameraShutter (72) | State **enabled** · pressed · captured (찍은 뒤 회색) · disabled |
| CameraIconButton (원 48 + 라벨) | Tone **neutral** · brand (올리기) / State **enabled** · pressed · disabled / Label · Show Label (**true**) · Icon |
| PhotoFrame (366×458, 4:5, r6) | State **preview** · captured (노란 테두리 4) / Photo Slot |

- **반례:** 카메라 화면을 고정 검정 토큰으로 만듦(카메라 화면은 밝은 화면이라 일반 테마 토큰을 써요) · 셔터를 ActionButton으로 대체.

---

## 4. Figma 속성 ↔ 코드 Prop 대응표

### 4.1 대응 원칙

| Figma | 코드 (SwiftUI) | 이유 |
| --- | --- | --- |
| Variant (모양·크기·종류) | `enum` 파라미터 | 고를 수 있는 값이 정해져 있어요 |
| Variant `State=pressed` | **Prop 없음** — `ButtonStyle`의 `configuration.isPressed` | 눌림은 사용자 손가락이 정해요. 코드에서 고를 일이 없어요 |
| Variant `State=disabled` | **Prop 없음** — `.disabled(_:)` 수정자 | SwiftUI의 비활성은 환경값으로 아래까지 전해져요. 접근성 상태도 자동으로 붙어요 |
| Variant `State=focused` | **Prop 없음** — `@FocusState` | 포커스는 시스템이 관리해요 |
| Variant `State=loading` | `isLoading: Bool` | 데이터 상태라 호출하는 쪽이 정해요. 눌림·비활성과 겹칠 수 있어서 enum이 아니라 Bool이에요 |
| Variant `Selected` · `Checked` | `Binding<Bool>` 또는 선택값 `Binding` | 사용자가 바꾸는 값이라 양방향이에요 |
| Boolean `Show X` | 옵셔널 파라미터 (`nil`이면 숨김) | 내용이 없으면 보이지 않는 게 자연스러워요. Bool과 내용을 따로 받으면 어긋날 수 있어요 |
| Text | `String` / `LocalizedStringKey` | |
| Instance swap (아이콘) | `KKIcon?` | 아이콘 팩 밖의 이미지를 넣지 못하게 막아요 |
| Slot | `@ViewBuilder` 클로저 | 어떤 뷰든 넣을 수 있는 자리예요 |
| 안쪽 인스턴스 노출 | 해당 컴포넌트의 파라미터를 그대로 받음 (`primary: ActionButton.Config`) | 중첩 구조를 외우지 않아도 되게 해요 |

### 4.2 컴포넌트별 대응표

`=`는 일대일, `≠`는 일대일이 아님. `≠`의 이유는 오른쪽 칸에 있어요.

#### ActionButton

```swift
ActionButton(_ label: LocalizedStringKey?, icon: KKIcon? = nil,
             variant: Variant = .brandSolid, size: Size = .large,
             isLoading: Bool = false, action: () -> Void)
```

| Figma | 코드 | | 이유 |
| --- | --- | --- | --- |
| Variant | `variant: .brandSolid …` | = | |
| Size | `size: .large/.medium/.small/.xsmall` | = | |
| Layout | (없음) `label == nil && icon != nil` → iconOnly | ≠ | 라벨 유무로 결정돼요. 따로 받으면 "iconOnly인데 라벨 있음" 같은 모순이 생겨요 |
| State enabled·pressed·disabled | (없음) isPressed · `.disabled()` | ≠ | 4.1 |
| State loading | `isLoading` | ≠ | 4.1 |
| Show Prefix Icon + Icon | `icon: KKIcon?` | ≠ | 두 속성이 하나로 합쳐져요(nil = 숨김) |
| Label | `label` | = | iconOnly에서는 `accessibilityLabel`로 반드시 이름을 줘요 |

#### BottomActionBar

```swift
BottomActionBar(primary: ActionButton.Config, secondary: ActionButton.Config? = nil)
```

| Figma | 코드 | | 이유 |
| --- | --- | --- | --- |
| Layout single·double | (없음) `secondary == nil` → single | ≠ | 버튼 개수로 결정돼요 |
| 안쪽 ActionButton | `primary` · `secondary` | ≠ | 노출된 중첩 속성을 설정값으로 받아요. secondary는 neutralWeak로 고정이라 variant를 받지 않아요 |

#### Checkbox · Radio · Switch

```swift
Checkbox(isOn: Binding<Bool>, shape: .box, label: LocalizedStringKey)
Radio(selection: Binding<Value>, value: Value, label: LocalizedStringKey)
Switch(isOn: Binding<Bool>, label: LocalizedStringKey)   // Toggle 래퍼
```

| Figma | 코드 | | 이유 |
| --- | --- | --- | --- |
| Checked | `isOn` / `selection == value` | ≠ | 사용자가 바꾸는 값이라 Binding. Radio는 묶음 하나의 선택값으로 정해져요 |
| Shape | `shape` | = | Checkbox만 |
| State | (없음) | ≠ | 4.1 |
| (없음) | `label` | ≠ | Figma에서는 옆 글자를 ListRow가 그리지만, 코드에서는 스크린리더 이름이 꼭 필요해요 |

#### Chip · WeekdayToggle · SelectBox

```swift
Chip(_ label:, icon: KKIcon? = .tick02, variant: .solid, size: .medium, isSelected: Binding<Bool>)
WeekdayPicker(selection: Binding<Set<Weekday>>)            // WeekdayToggle 7개
SelectBox(_ label:, isSelected: Bool, action: () -> Void)
```

| Figma | 코드 | | 이유 |
| --- | --- | --- | --- |
| Chip Selected | `isSelected` | ≠ | Binding |
| Chip Size 기본 large | `size` 기본 `.medium` | ≠ | Figma 세트의 기본 변형이 large로 잡혀 있어요. 스펙의 기본은 medium이라 코드는 스펙을 따라요 (7장) |
| Show Prefix Icon + Prefix Icon | `icon: KKIcon?` | ≠ | 합침 |
| WeekdayToggle 1개 | `WeekdayPicker` 1개 | ≠ | 요일은 항상 7개를 한 묶음으로 써요. 코드에서는 선택 집합 하나로 다뤄서 키보드 화살표 이동과 "월, 화 선택됨" 같은 읽기를 묶음 단위로 해요 |
| SelectBox Selected | `isSelected` (단방향) + `action` | ≠ | 목록 전체가 선택을 관리해요(하나만 선택) |

#### TextField

```swift
KKTextField(_ label: LocalizedStringKey?, text: Binding<String>,
            placeholder: LocalizedStringKey, helper: LocalizedStringKey? = nil,
            error: LocalizedStringKey? = nil, maxLength: Int? = nil,
            prefixIcon: KKIcon? = nil, showsClear: Bool = false,
            trailingButton: ActionButton.Config? = nil)
```

| Figma | 코드 | | 이유 |
| --- | --- | --- | --- |
| Filled | (없음) `text.isEmpty` | ≠ | 입력값으로 결정돼요 |
| State focused | (없음) `@FocusState` | ≠ | 4.1 |
| State error | `error != nil` | ≠ | 오류 문장이 있으면 error. 상태와 문장을 따로 받으면 "error인데 문장 없음"이 생겨요 |
| State disabled | `.disabled()` | ≠ | 4.1 |
| Label + Show Label | `label: …?` | ≠ | 합침 |
| Value | `text` | ≠ | Binding |
| Helper + Show Helper | `helper` · `error` | ≠ | error가 있으면 helper 대신 error를 보여줘요 |
| Count + Show Count | `maxLength` | ≠ | "3/10"은 코드가 계산해요 |
| Show Clear | `showsClear` | = | |
| Show Button | `trailingButton` | ≠ | 합침 |
| Show Prefix Icon + Prefix Icon | `prefixIcon` | ≠ | 합침 |

#### QuantityPicker · Slider

```swift
QuantityPicker(value: Binding<Int>, in range: ClosedRange<Int>, format: (Int) -> String)
KKSlider(value: Binding<Double>, in range: ClosedRange<Double>, showsIcons: Bool = true)
```

| Figma | 코드 | | 이유 |
| --- | --- | --- | --- |
| QuantityPicker Limit | (없음) `value == range.lowerBound/upperBound` | ≠ | 값과 범위로 결정돼요 |
| Value ("4명") | `value` + `format` | ≠ | 숫자와 표시 글자를 나눠요 (읽기: "4명") |
| Slider State | (없음) | ≠ | 4.1 |
| Show Icons | `showsIcons` | = | |
| (Figma에서 Active 폭 조절) | `value` | ≠ | Figma는 채움 폭을 직접 조절해요 |

#### StepIndicator · TopNavigation · BottomNavigation

```swift
StepIndicator(current: Int, total: Int = 5)
TopNavigation(step: Int? = nil, onBack: (() -> Void)? = nil)
BottomNavigation(selection: Binding<Tab>)   // .alarm .record .settings, badges: Set<Tab>
```

| Figma | 코드 | | 이유 |
| --- | --- | --- | --- |
| StepIndicator Current 1~5 | `current: Int` | ≠ | 숫자로 받아요. `total`은 코드에만 있어요(Figma 5칸 고정, 7장) |
| TopNavigation Show Back | `onBack != nil` | ≠ | 돌아갈 곳이 있으면 보여요 |
| Show Step Indicator + 안쪽 Current | `step: Int?` | ≠ | 합침 |
| Icon | (없음, `arrowLeft01Round` 고정) | ≠ | 뒤로 가기 아이콘은 바꾸지 않아요. Figma의 swap은 더미를 바꾸려고 둔 거예요 |
| BottomNavigation Selected | `selection` | ≠ | Binding |
| BottomNavigationItem | (공개 안 함) | ≠ | 탭 바 안에서만 쓰는 부품이에요 |
| Item Show Badge | `badges: Set<Tab>` | ≠ | 탭 바가 한꺼번에 받아요 |

#### Divider · ListHeader · ListRow

```swift
KKDivider(_ type: .full)
ListHeader(_ title:, size: .small, action: ActionButton.Config? = nil)
ListRow(_ title:, description: LocalizedStringKey? = nil,
        @ViewBuilder leading: () -> some View = { EmptyView() },
        trailing: Trailing = .none)  // .chevron(action) .switch(Binding) .checkbox(Binding) .radio(…) .value(String, action)
```

| Figma | 코드 | | 이유 |
| --- | --- | --- | --- |
| Divider Type | `type` | = | |
| ListHeader Size · Title | `size` · `title` | = | |
| Show Action | `action: Config?` | ≠ | 합침 |
| ListRow Trailing | `trailing: Trailing` (값을 품은 enum) | ≠ | 오른쪽 요소마다 필요한 데이터(Binding, 값 글자)가 달라서 enum에 함께 담아요 |
| Value | `.value(String, …)` 안 | ≠ | Trailing=value에서만 의미가 있어요 |
| Leading + Show Leading | `leading` 클로저 | ≠ | 슬롯. 비우면 숨김 |
| Description + Show Description | `description` | ≠ | 합침 |
| State | (없음) | ≠ | 4.1 |

#### Grabber · BottomSheet · AlertDialog · Dialog

```swift
.kkBottomSheet(isPresented:, title:, description:, showsGrabber: false,
               primary:, secondary:) { content }
.kkAlert(isPresented:, title:, message:, primary:, secondary: nil)
.kkDialog(isPresented:, title:, description:, primary:, secondary: nil) { content }
```

| Figma | 코드 | | 이유 |
| --- | --- | --- | --- |
| 컴포넌트 자체 | **View가 아니라 수정자** | ≠ | 떠 있는 판은 화면 위에 나타나고 사라지는 동작이라 `isPresented`로 다뤄요. 딤도 수정자가 그려요 |
| Grabber · Show Grabber | `showsGrabber` → `.presentationDragIndicator` | ≠ | 시스템 시트 손잡이를 써요 |
| Content | 뒤 클로저 | ≠ | 슬롯 |
| Actions single·double / 안쪽 버튼 | `primary` · `secondary?` | ≠ | 개수로 결정 |

#### NotificationBadge · Toast · Snackbar · Banner · Callout · Tooltip · HelpBubble

```swift
.kkBadge(isVisible: Bool)
.kkToast(item: Binding<ToastItem?>)                    // 3초
.kkSnackbar(item: Binding<SnackbarItem?>)              // 5초, action
Banner(tone:, title:, description:, icon:, action:, onClose:)
Callout(tone:, title:, message:, icon:, link: (String, URL)?)
.kkTooltip(isPresented:, message:, edge: .top, alignment: .leading)
.kkHelpBubble(isPresented:, title:, description:, edge: .top, alignment: .leading)
```

| Figma | 코드 | | 이유 |
| --- | --- | --- | --- |
| NotificationBadge | `.kkBadge(isVisible:)` | ≠ | 아이콘에 붙는 장식이라 수정자예요 |
| Toast · Snackbar | 수정자 + 항목 Binding | ≠ | 떴다 사라지는 동작과 시간을 코드가 관리해요 |
| Show Icon + Icon | `icon: KKIcon?` | ≠ | 합침 |
| Snackbar Show Action | `action: (label, closure)?` | ≠ | 합침 |
| Show Close | `onClose: (() -> Void)?` | ≠ | 닫기 동작이 있으면 보여요 |
| Banner·Callout Tone | `tone` | = | |
| Show Title · Show Description · Show Link | 옵셔널 파라미터 | ≠ | 합침 |
| Tooltip·HelpBubble Placement | `edge: .top/.bottom` | ≠ | 이름만 달라요. 공간이 모자라면 코드가 반대쪽으로 뒤집어요 |
| Arrow start·center·end | `alignment: .leading/.center/.trailing` | ≠ | 오른쪽에서 왼쪽으로 쓰는 언어에서 자동으로 뒤집히게 leading·trailing을 써요 |

#### Loader · ProgressBar · Skeleton

```swift
Loader(size: .small, tone: .neutral)
ProgressBar(value: Double, size: .thin, tone: .brand,
            timer: TimeInterval? = nil, message: LocalizedStringKey? = nil, alignment: .leading)
.kkSkeleton(isActive: Bool, shape: .rect)
```

| Figma | 코드 | | 이유 |
| --- | --- | --- | --- |
| Loader Size · Tone | `size` · `tone` | = | |
| ProgressBar Size · Tone | `size` · `tone` | = | |
| Align | `alignment` | ≠ | 이름만 다름 |
| Show Timer + Time | `timer: TimeInterval?` | ≠ | 남은 초를 받아 "09:40"으로 바꿔요 |
| Show Message + Message | `message?` | ≠ | 합침 |
| (Figma Fill 폭) | `value` 0…1 | ≠ | |
| Skeleton | `.kkSkeleton` 수정자 | ≠ | 실제 뷰 모양을 따라가야 해서 수정자로 씌워요. Shape는 따로 그려야 할 때만 써요 |

#### Icon · Avatar · ScreenTitle

```swift
KKIcon.alarm.image(size: 24)
Avatar(image: Image?)
ScreenTitle(_ title:, description:, @ViewBuilder mascot: () -> some View)
```

| Figma | 코드 | | 이유 |
| --- | --- | --- | --- |
| Icon Size 24·20·16 | `size` | = | |
| Avatar Type | (없음) `image == nil` → placeholder | ≠ | 데이터로 결정 |
| ScreenTitle Show Mascot + Mascot | `mascot` 클로저 (비우면 숨김) | ≠ | 슬롯. 움직이는 캐릭터(Lottie·Rive)를 넣어요 |
| Title · Description | = | = | |

#### MemberCard · InviteButton · 카메라

```swift
MemberCard(member: Member, isMine: Bool, size: .regular)   // status는 member에서
InviteButton(action:)
CameraShutter(state: Binding<CaptureState>, action:)
CameraIconButton(_ label:, icon:, tone: .neutral, showsLabel: true, action:)
PhotoFrame(image: Image?, isCaptured: Bool)
```

| Figma | 코드 | | 이유 |
| --- | --- | --- | --- |
| MemberCard Status | (없음) `member.status` | ≠ | 서버 데이터로 결정돼요 |
| Size regular·compact | `size` — 또는 그리드가 인원 수로 정함 | ≠ | 5~8명이면 compact. 그리드(`MemberGrid`)를 쓰면 자동이에요 |
| Name · Time · Photo | `member.name` · `member.verifiedAt` · `member.photo` | ≠ | 데이터에서 와요. 시각은 코드가 "07:05"로 바꿔요 |
| Mine | `isMine` | = | |
| Invite Label | (없음, 고정 문구) | ≠ | empty에서는 "친구 초대하기"로 고정. 바꾸려면 디자인 검토 |
| InviteButton State | (없음) | ≠ | 4.1 |
| CameraShutter captured·disabled | `state` | ≠ | 촬영 흐름의 상태라 enum Binding |
| CameraIconButton Tone · Show Label · Icon · Label | 각 파라미터 | = | |
| PhotoFrame State · Photo | `isCaptured` · `image` | ≠ | Bool과 데이터 |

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

### 5.2 코드 — 자동 검사

| # | 점검 | 방법 | 통과 기준 |
| --- | --- | --- | --- |
| 1 | HEX·RGB 직접 사용 | SwiftLint 커스텀 규칙 `Color\(red:`, `Color\(hex:`, `UIColor\(red:`, `#[0-9A-Fa-f]{6}` | `KKColor` 밖에서 0개 |
| 2 | 팔레트 직접 사용 | `KKPalette`는 `internal` | 모듈 밖에서 컴파일 오류 |
| 3 | 글자 직접 지정 | `\.font\(\.system\(size:` | 0개 (`.kkTextStyle` 사용) |
| 4 | 숫자 간격 | `\.padding\([^K)]*\d`, `spacing: \d` | 예외(2.5) 말고 0개 |
| 5 | 컴포넌트 재구현 | 코드 리뷰: `Button`에 노란 배경을 직접 칠한 곳 | 0개 |
| 6 | 모든 변형 | 스냅샷 테스트: 컴포넌트마다 Variant × State × Light/Dark × Dynamic Type(기본·AX3) | Figma 썸네일과 비교 |
| 7 | 접근성 | XCUITest `try app.performAccessibilityAudit()` (iOS 17+), Accessibility Inspector | 오류 0개 |
| 8 | 토큰 동기화 | Figma 변수 이름 목록과 `KKColor`·`KKDimension` 케이스 비교 | 차이 0개 |

```yaml
# .swiftlint.yml (예)
custom_rules:
  kk_no_raw_color:
    regex: '(Color|UIColor)\((red|hex|#)'
    message: "색은 KKColor 토큰만 써요"
  kk_no_system_font:
    regex: '\.font\(\.system\(size:'
    message: "글자는 .kkTextStyle(_:)로 써요"
```

### 5.3 정상 사용 예시 (화면 단위)

```swift
// 방 만들기 · 인원 화면
VStack(spacing: KKSpacing.yTitleToContent) {
    TopNavigation(step: 4, onBack: dismiss.callAsFunction)
    ScreenTitle("몇 명이서 함께할까요?", description: "최대 8명까지 가능해요!") { MascotView() }
    QuantityPicker(value: $count, in: 2...8) { "\($0)명" }
    Spacer()
}
.padding(.horizontal, KKSpacing.xGlobalGutter)
.background(KKColor.bgLayerBasementEnabled)
.safeAreaInset(edge: .bottom) {
    BottomActionBar(primary: .init("다음", isLoading: isSaving) { save() })
}
```

### 5.4 반례 (시스템 우회) 모음

| 반례 | 왜 문제인가 | 이렇게 고쳐요 |
| --- | --- | --- |
| 노란 버튼을 `Button` + `.background(Color.yellow)`로 만듦 | 눌림·비활성·로딩·다크·접근성이 빠져요 | `ActionButton(variant: .brandSolid)` |
| 비활성 버튼을 `.opacity(0.4)`로 표현 | 대비가 틀리고 스크린리더에 "흐리게 표시됨"이 안 나와요 | `.disabled(true)` |
| 로딩 중 버튼 글자를 "로딩 중…"으로 바꿈 | 버튼 폭이 흔들리고 상태가 일관되지 않아요 | `isLoading: true` |
| Figma에서 Detach 후 색만 바꿈 | 컴포넌트를 고쳐도 반영되지 않아요 | 필요한 변형을 요청 |
| 2단계 온보딩에 StepIndicator 5칸 | 남은 단계가 3개 있는 것처럼 보여요 | 7장 한계, 단계 수 변형 요청 |
| 항목–값 줄을 ListRow value로 만들어 화살표가 생김 | 누를 수 없는데 누를 수 있어 보여요 | 7장 한계, 텍스트 + 토큰으로 두거나 변형 요청 |
| 오류를 Toast로 알림 | 3초 뒤 사라져 무엇이 틀렸는지 잊어요 | TextField error 또는 Banner |
| 탭 바에 탭 4개 | 폭 282 고정이라 깨져요 | 디자인 검토 |
| 사진 위 글자에 `fg/neutral/default` | 다크에서 흰 글자가 돼요(사진은 그대로) | `fg/static-white/default` |
| 칩 라벨에 `label/md` 직접 지정 | 크기 규칙이 깨져요 | Chip의 Size 선택 |

---

## 6. 접근성 요구사항

기준: WCAG 2.2 AA, Apple HIG Accessibility. **Figma에 없는 접근성 동작도 코드에서 반드시 구현해요.**

### 6.1 공통

| 항목 | 요구사항 |
| --- | --- |
| 눌리는 영역 | 모든 누를 수 있는 요소는 최소 44×44. 보이는 크기가 작으면(xsmall·small 버튼, 칩, 체크박스 24, 라디오 24) `.contentShape(Rectangle())` + `.frame(minWidth: 44, minHeight: 44)`로 영역만 넓혀요. 넓힌 영역끼리 겹치지 않게 간격을 둬요 |
| 이름 | 모든 컨트롤에 스크린리더 이름. iconOnly 버튼, CameraIconButton(Show Label 끔), InviteButton("친구 초대하기"), 뒤로 가기("뒤로")는 `accessibilityLabel` 필수 |
| 역할·상태 | 버튼 `.isButton`, 선택 `.isSelected`, 제목 `.isHeader`. 비활성은 `.disabled()`로(“흐리게 표시됨”이 읽혀요) |
| 대비 | 글자 4.5:1, 큰 글자(18 Bold·24 이상)·아이콘·테두리 3:1. 비활성은 예외. ghost 글자 `fg/neutral/subtle`(gray/700) 흰 배경 5.3:1 통과 |
| 색만으로 전달 금지 | 오류는 빨간 테두리 + 문장, 선택은 색 + 체크 아이콘, MemberCard 상태는 그림 + 읽기 이름("서연, 인증 완료 07:05") |
| 움직임 | `Reduce Motion`이 켜지면 Loader 회전은 유지하되 Toast·시트·카드 전환 애니메이션을 페이드로 줄여요 |

### 6.2 키보드 (외부 키보드 · Full Keyboard Access)

| 컴포넌트 | 키 | 동작 |
| --- | --- | --- |
| 모든 누를 수 있는 요소 | Tab / Shift+Tab | 다음·이전 요소로 이동. 순서는 읽는 순서(위→아래, 왼→오른) |
| ActionButton · Chip · SelectBox · ListRow · InviteButton · CameraIconButton · CameraShutter | Space · Return | 실행·선택. loading·disabled 중에는 아무 일도 없음 |
| Checkbox · Switch | Space | 켜기·끄기 |
| Radio · WeekdayPicker · BottomNavigation · Chip 묶음 | ←/→ (↑/↓) | 묶음 안에서 이동. Tab은 묶음 밖으로 한 번에 나감 |
| QuantityPicker · Slider | ←/→ 또는 ↑/↓ | 한 단계 증감 (`accessibilityAdjustableAction`) |
| TextField | 글자 입력, Return | Return은 다음 입력칸 또는 주요 행동. `submitLabel`을 맞춰요 |
| AlertDialog · Dialog · BottomSheet | Esc | 닫기(취소와 같은 동작). 되돌릴 수 없는 확인 대화상자에서도 Esc는 "취소" |
| Tooltip · HelpBubble | Esc | 닫기 |
| Snackbar | Tab으로 실행 버튼에 갈 수 있어야 함 | 포커스가 버튼에 있는 동안 사라지지 않음 |

### 6.3 포커스

| 항목 | 요구사항 |
| --- | --- |
| 보이는 포커스 | 키보드 포커스가 있는 요소는 시스템 포커스 링이 보여야 해요. 커스텀 배경으로 가리지 않아요. TextField는 focused 상태(노란 테두리 2, `stroke/brand/solid`)로 보여줘요 |
| 대화상자·시트 | 열리면 포커스가 제목으로 들어가고(`.accessibilityFocused`), 안에서만 돌아요(`.accessibilityAddTraits(.isModal)`). 닫히면 연 요소로 돌아가요 |
| Toast · Snackbar | 포커스를 빼앗지 않아요. 나타날 때 `AccessibilityNotification.Announcement`로 읽어요. Snackbar는 VoiceOver가 켜져 있으면 시간을 늘리거나 자동으로 사라지지 않게 해요 |
| Banner | 화면이 열릴 때 제목 다음에 읽히도록 순서를 둬요 |
| 오류 | TextField가 error가 되면 오류 문장을 읽어 주고, 제출 버튼을 누른 경우 첫 오류 칸으로 포커스를 옮겨요 |
| 로딩 | `isLoading`이 되면 버튼 이름 뒤에 "불러오는 중"을 붙이고, 끝나면 결과를 알려요. 포커스는 버튼에 그대로 둬요 |
| 화면 이동 | 새 화면이 열리면 ScreenTitle의 Title(`.isHeader`)이 처음 읽혀요 |
| 장식 | 마스코트·배경 일러스트·Grabber·Divider는 `accessibilityHidden(true)` |

### 6.4 긴 텍스트 · 글자 크기 (Dynamic Type)

글자 스타일은 Dynamic Type에 맞춰 커져야 해요(`.kkTextStyle`은 `relativeTo:`로 스케일). 고정 크기 컴포넌트는 아래처럼 처리해요.

| 컴포넌트 · 글자 | 기본 크기 | 긴 글자 · 큰 글자일 때 |
| --- | --- | --- |
| ActionButton 라벨 | 1줄 | large·medium(폭 FILL)은 접근성 크기에서 2줄까지 허용하고 높이를 늘려요(최소 높이 유지). small·xsmall은 폭이 늘어나요. 그래도 넘치면 줄임표 + 전체 이름은 `accessibilityLabel` |
| BottomActionBar double | 1줄씩 | 접근성 크기(AX1 이상)에서는 두 버튼을 세로로 쌓아요 |
| Chip · WeekdayToggle | 1줄 | Chip은 폭이 늘어나고 줄바꿈(Flow) 배치. 요일은 한 글자라 44 안에서 커짐 |
| SelectBox · ListRow · Banner · Callout 설명 · AlertDialog·Dialog·BottomSheet 설명 | 줄바꿈 | 높이가 늘어나요. 내용이 화면 80%를 넘으면 판 안에서 스크롤 |
| TextField 입력 글자 | 1줄 | 가로 스크롤. 도움말은 줄바꿈 |
| 방 이름 | 최대 10자 | `maxLength`로 막고 Count에 표시 |
| 닉네임 | 2~8자 | |
| Callout 링크 | 1줄 | 공백 포함 20자 이내로 써요(글자 영역 302에서 한글 최대 약 24자) |
| Tooltip | 1줄, 최대 폭 없음 | 짧은 한 문장만. 화면 폭 402를 넘을 글자면 HelpBubble을 써요 |
| HelpBubble | 폭 260, 줄바꿈 | 높이가 늘어나요 |
| BottomNavigationItem 라벨 | 탭 폭 86 | 짧은 이름만(지금 2글자). 접근성 크기에서는 라벨을 숨기고 아이콘 + `accessibilityLabel`로, 길게 누르면 큰 라벨(Large Content Viewer) |
| MemberCard 이름 | 1줄 줄임표 | 전체 이름은 `accessibilityLabel` |
| MemberCard 초대 안내 | compact 약 9자 · regular 약 25자 | 그 이상이면 잘려요. 문구는 고정 |
| ScreenTitle | 줄바꿈 | 아래로 늘어나요. 마스코트는 크기 고정 |
| QuantityPicker 값 | `t13-bold` 42 | 접근성 크기에서는 더 커지지 않게 상한을 둬요(이미 큰 글자) |
| 카메라 남은 시간 | `t13-bold` 42 | 상한을 둬요. 값이 바뀌어도 매초 읽지 않고 1분마다 알려요 |

---

## 7. 알려진 한계

지금 시스템으로 해결되지 않아 화면에서 우회하게 되는 곳이에요. 고치기 전까지는 표의 방법을 써요.

| 한계 | 지금 할 일 | 고칠 방향 (제안) |
| --- | --- | --- |
| StepIndicator가 5칸 고정 | 5단계 흐름에만 써요 | 칸 수 변형 또는 코드의 `total` |
| 항목–값 줄(확인 시트) 컴포넌트 없음 | 텍스트 + 글자 스타일 + 토큰으로 그려요 | ListRow Trailing에 화살표 없는 `text` 추가 |
| TextField Count가 도움말 줄 안에 있음 | 도움말을 숨기면 글자 수도 숨겨져요 | Count를 Label 줄로 옮기거나 별도 Boolean |
| Dialog Content 슬롯 최소 높이 120 | 입력칸 하나만 넣으면 아래가 비어요 | 최소 높이 제거 |
| ScreenTitle 설명을 끌 수 없음 | 설명을 항상 써요 | Show Description 추가 |
| 강조 선택 카드 없음 | 분기점 선택을 ListRow 2개로 같은 무게로 보여줘요 | 강조 Variant |
| Callout 기본 아이콘이 더미 | 아이콘을 바꾸거나 Show Icon 끔 | Tone별 기본 아이콘 |
| CameraIconButton 흰 원 | 흰 배경 위에서 잘 안 보여요 | 카메라 화면 밖에서는 쓰지 않아요 |
| Chip 기본 변형이 large | 놓을 때 Size를 medium으로 바꿔요 | 속성 패널에서 옵션 순서 정리 |
| 시간 휠 피커 없음 | iOS 기본 `DatePicker(.wheel)`을 써요 | 필요해지면 제작 |
| 로고·일러스트 자산 없음 | 글자 워드마크, 빈 자리 | 브랜드 자산 등록 |
| 소셜 로그인 버튼 | 시안은 우리 버튼으로 대신. 개발은 Apple·카카오 공식 버튼 | 공식 가이드 따름 |

출처: Figma Kkokkio\_01\_Exploration › Components 페이지(섹션 01~10) 변수·스타일·컴포넌트 속성(2026-11-09 다시 읽음), [design-tokens.md](design-tokens.md), [naming-rules.md](naming-rules.md), Apple HIG Accessibility, WCAG 2.2.
