# 꼬끼오 토큰 이름 규칙

> 이름 규칙과 사용 규칙: 토큰 이름 읽는 법, 고르는 법, 지금 있는 토큰 목록
>
> 기준 Figma 파일: [Kkokkio_01_Exploration](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration) · 2026-11-09 기준

꼬끼오 디자인 시스템의 층 구조와 이름 짓는 법을 한 곳에 모았어요. 정리안 문서의 결정을 기준으로 했고, 값의 자세한 근거는 토큰 정리안에 있어요. 새 토큰을 만들거나 AI에게 화면을 맡길 때 이 페이지를 기준으로 보면 돼요.

## 층 구조

1층 **Primitive**

값 목록이에요. 값에 번호만 붙이고, 어디에 쓰는지는 담지 않아요.

palette/yellow/400 = #FFED76
dimension/x4 = 16

→

2층 **Semantic**

쓰임 이름이에요. Primitive를 가리켜요. 값을 바꿀 때는 이 층만 고쳐요.

bg/brand/solid/enabled → yellow/400
spacing/x/global-gutter → x4\_5

→

토큰 아님 **컴포넌트 규칙**

모달 폭, 시트 여백처럼 컴포넌트 하나에만 쓰는 값이에요. 토큰을 조합해서 정해요.

모달 폭 = 화면의 90%

층 이름(Primitive, Semantic)은 토큰 경로에 넣지 않아요. 경로만 봐도 어느 층인지 구분되게 형식을 나눴어요.

| 종류 | 층 | Primitive 형식 | Semantic 형식 | 화면에서 쓰는 것 |
| --- | --- | --- | --- | --- |
| **색** | 2층 | palette/{계열}/{단계} | {속성}/{역할}/{변형}/{상태} | **Semantic만** |
| **그라디언트** | 1층 | 팔레트 색을 씀 | gradient/{쓰임}/{변형} | Semantic |
| **글자 스타일** | 2층 | text-style/{t단계}-{굵기} | text-style/{역할}/{변형} | Semantic 우선, 없으면 Primitive |
| **글자 크기·행간·굵기** | 재료 | font-size/{t} · line-height/{t} · font-weight/{굵기} | — | 직접 쓰지 않고 글자 스타일로 묶어 씀 |
| **간격** | 2층 | dimension/{x단계} | spacing/{x\|y}/{관계} | Semantic 우선, 없으면 Primitive |
| **Radius** | 1층 | radius/{r1–r6 · full} | 없음 (SEED와 같음) | Primitive |
| **그림자** | 1층 | shadow/{s1–s3} | 없음 (SEED와 같음) | Primitive |

## 공통 표기

### 글자

- 영문 소문자만 써요.
- 단어 사이는 하이픈: `global-gutter`, `on-brand`
- 칸 사이는 슬래시 `/`예요. Figma 변수 그룹과 그대로 맞아요.

### 숫자

- 색 단계는 00·100–900, 작을수록 밝아요.
- 투명도는 `a` + 퍼센트: `a60` = α0.6
- 간격 단계는 4px 배수: `x4` = 16. 반 단계는 `_5`: `x4_5` = 18

### 이름에 넣지 않는 것

- 층 이름: primitive/, semantic/
- 화면 이름: home-, onboarding-
- Semantic 색·간격의 컴포넌트 이름: bg/button/…, spacing/modal-…
- 값 자체: gray-6B6B6B

## 색

### Primitive · 팔레트

palette/{계열}/{단계}

- **계열 (adaptive):** `gray` · `yellow` · `red` · `orange` · `green` · `sky` · `cream`. 나중에 다크 모드를 넣으면 값이 바뀌는 색이에요.
- **계열 (고정):** `static-white` · `static-black` · `static-dim`. 테마와 상관없이 항상 같은 색이에요. 단계 자리에 `default` 또는 투명도(`a60`)를 써요.
- 예: `palette/gray/700`, `palette/yellow/100`, `palette/static-white/a80`

### Semantic · 네 칸

{속성}/{역할}/{변형}/{상태}

예: `bg/brand/solid/pressed` → 배경 · 브랜드 · 진한 면 · 눌렸을 때 = 노란 버튼을 누른 순간의 배경

① 속성 무엇을 칠하나

- **fg** 글자·아이콘
- **bg** 배경
- **stroke** 테두리

② 역할 무슨 뜻인가

- **layer** 밑에 깔리는 면
- **neutral** 일반 요소
- **brand** 브랜드·주요 행동
- **on-brand · on-neutral · on-critical** 진한 브랜드·검정·빨강 면 위 글자
- **critical** 오류
- **warning** 주의
- **positive** 성공
- **informative** 안내
- **overlay** 딤
- **transparent** 판 위에 겹치는 눌림 덧칠
- **static-white** 항상 흰색 (사진·색 배경 위 글자, 반투명 흰 면)

③ 변형 얼마나 진한가

- 글자: **default** → **muted** → **subtle**
- 채움: **solid** 진한 면 · **muted** 중간 면 · **weak** 옅은 면
- layer: **basement** 바닥 · **default** 기본 · **floating** 떠 있는 면
- **default**는 어느 역할에서든 "따로 정하지 않으면 쓰는 기본값"이에요 (SEED와 같음)

④ 상태 언제인가 (항상 채움)

- **enabled** 기본
- **pressed** 눌림
- **selected** 선택
- **disabled** 비활성

### bg를 고르는 순서

1. **이 위에 다른 요소를 올리나?** 예 → `bg/layer/…` (화면 배경 basement, 기본 판 default, 시트·모달 floating, 반투명 탭 바 glass)
2. **아니면 요소를 칠하는 것** → 뜻에 맞는 역할을 골라요. 주요 행동은 `brand`, 일반 요소는 `neutral`, 상태 알림은 `critical` 등이에요.
3. **진하기를 골라요** → 진한 면 `solid`, 옅은 면 `weak`
4. **상태를 붙여요** → 평소 `enabled`, 누를 때 `pressed` …

예: 회색 버튼 = `bg/neutral/weak/enabled`, 그 위 글자 = `fg/neutral/muted/enabled`

| 지금 있는 색 Semantic | Light | Dark | 쓰는 곳 |
| --- | --- | --- | --- |
| fg · 글자와 아이콘 | | | |
| fg/neutral/default/enabled | gray/900 | gray/00 | 제목, 본문, 설명 |
| fg/neutral/muted/enabled | gray/700 | gray/100 | 회색 버튼 글자 |
| fg/neutral/subtle/enabled | gray/700 | gray/500 | 보조 글자, 비선택 글자 |
| fg/neutral/default/disabled | gray/600 | gray/600 | 비활성 글자 |
| fg/brand/default/selected | yellow/900 | yellow/400 | 선택된 옵션·요일·칩 글자 |
| fg/on-brand/solid/enabled | yellow/900 | yellow/900 | 노란 버튼 라벨 |
| fg/static-white/default/enabled | static-white/default | static-white/default | 사진 위 글자 |
| fg/critical/default/enabled | red/700 | red/300 | 오류 안내 |
| fg/warning/default/enabled | orange/700 | orange/300 | 주의 안내 |
| fg/positive/default/enabled | green/700 | green/300 | 성공 안내 |
| fg/informative/default/enabled | sky/700 | sky/400 | 정보 안내 |
| fg/brand/default/enabled | yellow/900 | yellow/400 | 노란 강조 글자·아이콘, Loader brand |
| fg/on-neutral/solid/enabled | gray/00 | gray/900 | 진한 판 위 글자 (Toast, Tooltip, HelpBubble, 검정 버튼) |
| fg/on-critical/solid/enabled | static-white/default | static-white/default | 빨간 버튼 라벨 |
| bg · 면 (layer) | | | |
| bg/layer/basement/enabled | gray/100 | gray/900 | 화면 배경 |
| bg/layer/default/enabled | gray/00 | gray/850 | 옵션 항목, 요일 버튼, 칩, 홈 카드 |
| bg/layer/default/pressed | gray/300 | gray/800 | 흰 표면 눌림 |
| bg/layer/floating/enabled | gray/00 | gray/800 | 바텀시트, 모달 |
| bg/layer/glass/enabled | static-white/a60 | gray-alpha/800-a80 | 하단 탭 바 (반투명) |
| bg · 채움 | | | |
| bg/neutral/weak/enabled | gray/250 | gray/700 | 회색 버튼, 홈 빈 카드, 정지 버튼 |
| bg/neutral/weak/pressed | gray/300 | gray/650 | 회색 버튼 눌림 |
| bg/neutral/weak/selected | gray/250 | gray/700 | 하단 탭 선택 표시 |
| bg/neutral/weak/disabled | gray/250 | gray/700 | 비활성 버튼 |
| bg/brand/solid/enabled | yellow/400 | yellow/400 | 주요 버튼 |
| bg/brand/solid/pressed | yellow/500 | yellow/500 | 노란 버튼 눌림 |
| bg/brand/solid/selected | yellow/400 | yellow/400 | 칩 선택, 토글 켜짐 |
| bg/brand/weak/selected | yellow/100 | yellow/900 | 요일 버튼·옵션 항목 선택 |
| bg/neutral/solid/enabled | gray/900 | gray/00 | 검정 버튼, Toast·Tooltip 판, 셔터 안쪽 |
| bg/neutral/solid/pressed | gray/800 | gray/300 | 검정 버튼 눌림, 셔터 눌림 |
| bg/neutral/muted/enabled | gray/400 | gray/650 | 토글 꺼짐, Avatar 바탕, 촬영 후 셔터 |
| bg/brand/weak/enabled | yellow/100 | yellow/900 | Banner·Callout brand 배경 |
| bg/critical/solid/enabled | red/700 | red/700 | 빨간 버튼, 알림 점 |
| bg/critical/solid/pressed | red/800 | red/800 | 빨간 버튼 눌림 |
| bg/critical/weak/enabled | red/100 | red/900 | Banner·Callout critical 배경 |
| bg/warning/weak/enabled | orange/100 | orange/900 | Banner·Callout warning 배경 |
| bg/positive/weak/enabled | green/100 | green/900 | Banner·Callout positive 배경 |
| bg/informative/weak/enabled | sky/100 | sky/900 | Banner·Callout informative 배경 |
| bg/transparent/default/pressed | static-black/a05 | static-white/a10 | 판 위 눌림 덧칠 (ListRow 눌림, 칩·옵션 선택+눌림) |
| bg/static-white/solid/enabled | static-white/a80 | static-white/a80 | 잠금화면 슬라이더·캡슐 |
| bg/static-white/weak/enabled | static-white/a60 | static-white/a60 | 하늘색 화면 빈 카드, 빈 카드 "+" 원 |
| bg/overlay/default/enabled | static-dim/a65 | static-dim/a65 | 모달·바텀시트 뒤 딤 |
| stroke · 테두리 | | | |
| stroke/brand/weak/selected | yellow/400 | yellow/400 | 선택 테두리, 카메라 프리뷰 |
| stroke/brand/solid/enabled | yellow/500 | yellow/500 | 홈 본인 카드 강조 |
| stroke/critical/default/enabled | red/700 | red/300 | 입력창 오류 테두리 (TextField error) |
| stroke/neutral/default/enabled | gray/600 | gray/500 | outlineStrong 버튼·칩 |
| stroke/neutral/default/disabled | gray/300 | gray/800 | 비활성 테두리 (TextField·Checkbox·Radio) |
| stroke/neutral/muted/enabled | gray/400 | gray/700 | 구분선, outlineWeak 칩, 촬영 후 셔터 고리 |
| stroke/neutral/weak/enabled | gray/500 | gray/650 | Radio 선택 안 됨 테두리, Checkbox 선택 안 됨 눌림 |
| stroke/neutral/subtle/enabled | gray/300 | gray/800 | 카드 안 얇은 구분선 |

## 그라디언트

gradient/{쓰임}/{변형}

- **쓰임:** `screen` 화면 배경 · `photo` 사진 위
- **변형:** 색 이름이나 방향. `yellow`, `sky`, `sky-cream`, `red-cream`, `bottom-fade`
- 정지점은 팔레트 색을 가리키고, 각도는 값에 함께 적어요. 지금은 모두 180°예요.

gradient/screen/yellow · gradient/screen/sky · gradient/screen/sky-cream · gradient/screen/red-cream · gradient/photo/bottom-fade

## 글자

### 재료 · 크기와 행간과 굵기

font-size/t{1–14} · line-height/t{1–14} · font-weight/{굵기}

- 크기와 행간은 **같은 단계끼리 짝**이에요: `font-size/t5` 18 ↔ `line-height/t5` 24
- 굵기는 4가지예요: `regular` 400 · `medium` 500 · `semibold` 600 · `bold` 700

t1 11/15 · t2 12/16 · t3 14/19 · t4 16/22 · t5 18/24 · t6 20/27 · t7 22/30 · t8 24/32 · t9 26/35 · t10 28/38 · t11 30/40 · t12 36/47 · t13 42/54 · t14 48/60

### Primitive 글자 스타일

text-style/{t단계}-{굵기}

크기·행간·굵기를 묶은 것이에요. 예: `text-style/t5-bold` = 18 / 24 / Bold. 한 화면에서만 쓰는 글자는 이걸 바로 써요.

### Semantic 글자 스타일

text-style/{역할}/{변형}

- **역할:** `title` 제목 · `label` 버튼·라벨 · `body` 본문 · `caption` 작은 글자
- **변형:** 모두 크기 이름이에요. `lg` · `md` · `sm` (라벨만 `xs`까지). 같은 역할 안에서 lg가 가장 커요. 쓰임이 바뀌어도 이름은 그대로예요.
- **버튼 라벨은 크기만 정해요.** 색은 버튼 종류가 정해요. 그래서 버튼 컴포넌트가 늘어도 라벨 스타일은 그대로예요.

| 지금 있는 글자 Semantic | Primitive | 쓰는 곳 |
| --- | --- | --- |
| 제목 | | |
| text-style/title/lg | t9-bold · 26/35 | 화면 안내 제목 |
| text-style/title/md | t8-bold · 24/32 | 질문 제목, 시트 제목, Dialog 제목 |
| text-style/title/sm | t7-bold · 22/30 | AlertDialog 제목 |
| 라벨 (크기별) | | |
| text-style/label/lg | t5-bold · 18/24 | 큰 버튼 (large 58) |
| text-style/label/md | t5-semibold · 18/24 | 중간 버튼 (44) |
| text-style/label/sm | t3-semibold · 14/19 | 칩, 카드 이름 |
| text-style/label/xs | t1-semibold · 11/15 | 하단 탭 라벨 선택 |
| 본문 · 작은 글자 | | |
| text-style/body/lg | t6-regular · 20/27 | 옵션 리스트 항목 |
| text-style/body/md | t5-regular · 18/24 | 모달 설명, 요일 비선택 |
| text-style/body/sm | t4-regular · 16/22 | 질문·시트 설명 |
| text-style/caption/md | t3-regular · 14/19 | 카드 시각, 카메라 안내 |
| text-style/caption/sm | t2-regular · 12/16 | 홈 요일 |

### 글자 스타일 고르는 법

**한 줄 기준:** 이름 붙일 수 있는 역할이면 Semantic, 이 화면에만 있는 글자면 Primitive.

1. **이 글자가 하는 일을 한 단어로 말할 수 있나?**
   - 화면·시트·모달 맨 위 제목 → `title` (화면 안내 lg, 질문·시트·Dialog md, AlertDialog sm)
   - 누르는 것 안의 글자(버튼·칩·탭) → `label` (누르는 것의 크기로: 큰 버튼 58 lg, 중간 버튼 50 md, 칩·카드 이름 sm, 탭 xs)
   - 읽는 설명·항목 → `body` (옵션 항목 lg, 모달 설명·요일 비선택 md, 질문·시트 설명 sm)
   - 작은 보조 정보 → `caption` (카드 시각·카메라 안내 md, 홈 요일 sm)말할 수 있으면 Semantic을 써요.
2. **이 역할의 크기를 바꾸면 다른 화면의 같은 글자도 같이 바뀌어야 하나?** 예 → Semantic. 아니요(홈 알람 시각 "7:00"처럼 한 곳에만 있음) → Primitive (`t12-bold`).
3. **Semantic과 크기는 같고 굵기만 다른가?** 선택 상태처럼 굵기만 바뀌면 같은 크기의 Primitive를 써요. 예: 옵션 항목 평소 `body/lg`, 선택 시 `t6-semibold`.

애매하면 억지로 비슷한 Semantic을 고르지 말고 Primitive를 쓰고 표시해 두세요. 같은 글자가 두 화면 이상에서 반복되면 그때 Semantic으로 올려요. 글자에 변수를 직접 연결하지 않고, 항상 스타일을 붙여요.

## 간격

### Primitive · dimension

dimension/x{배수}

`x1` = 4px. 반 단계는 `_5`예요. 간격과 크기가 같은 단계를 같이 써요.

x0\_5 2 · x1 4 · x1\_5 6 · x2 8 · x2\_5 10 · x3 12 · x3\_5 14 · x4 16 · x4\_5 18 · x5 20 · x5\_5 22 · x6 24 · x7 28 · x8 32 · x9 36 · x10 40 · x11 44 · x12 48 · x12\_5 50 · x13 52 · x14\_5 58 · x16 64 · x18 72

### Semantic · 간격

spacing/{x|y}/{관계}

- `x`는 가로, `y`는 세로예요.
- **관계**는 "무엇과 무엇 사이"로 지어요: `global-gutter`(화면 끝–내용), `between-list`(목록 항목 사이), `title-to-content`(제목 영역–본문)
- 여러 화면에서 반복되는 관계에만 만들어요. 나머지는 `dimension`을 바로 써요.
- Figma에서는 모드가 하나인 `Spacing` 컬렉션에 있어요. 색처럼 Light/Dark로 나누지 않아요.

| 지금 있는 간격 Semantic | 값 | 쓰는 곳 |
| --- | --- | --- |
| spacing/x/global-gutter | x4\_5 · 18 | 화면 좌우 여백 |
| spacing/x/between-chips | x3\_5 · 14 | 칩 사이 |
| spacing/y/between-list | x4 · 16 | 목록 항목 사이, 시트 내용–버튼 |
| spacing/y/title-to-content | x14\_5 · 58 | 화면 제목 영역–본문 |

크기 Semantic은 두지 않아요. SEED처럼 버튼 높이 같은 크기는 컴포넌트를 만들 때 컴포넌트 안에서 `dimension`을 가리켜 정해요.

## Radius · 그림자

radius/{r1–r6 · full} · shadow/{s1–s3}

SEED처럼 한 층만 있어요. 숫자가 클수록 둥글고, 그림자는 숫자가 클수록 높이 떠 있어요. 층의 높낮이는 그림자보다 `bg/layer/*`와 `bg/overlay`로 먼저 나타내요.

| 이름 | 값 | 쓰는 곳 |
| --- | --- | --- |
| Radius | | |
| radius/r1 | 6 | 작은 표시 |
| radius/r2 | 10 | 요일 버튼 |
| radius/r3 | 14 | 옵션 항목, 입력창 |
| radius/r4 | 16 | 버튼 |
| radius/r5 | 20 | 카드, 모달·팝업 |
| radius/r6 | 28 | 바텀시트 |
| radius/full | 9999 | 칩, 탭 바, 토글, 원형 |
| 그림자 | | |
| shadow/s1 | 0 1 4 0 · black α0.13 | 떠 있는 버튼, Slider 손잡이, 카메라 원형 버튼, 초대 + 버튼 |
| shadow/s2 | 0 4 10 3 · black α0.05 | 하단 탭 바, Toast, Snackbar |
| shadow/s3 | 0 4 16 0 · black α0.13 | 예비 |

## 컴포넌트 규칙 (토큰 아님)

한 컴포넌트에만 쓰는 값은 토큰으로 만들지 않고, 컴포넌트 규칙으로 적어요. 규칙은 토큰을 조합해서 써요.

| 컴포넌트 | 규칙 | 쓰는 토큰 |
| --- | --- | --- |
| 모달·팝업 (SEED 방식) | 폰: 화면 폭의 90%. 태블릿: 폭 480, 화면 끝과 최소 20. 안쪽 24, 설명–버튼 32. 최대 높이 화면의 80%. AlertDialog: 제목 title/sm, 제목–설명 10, 가운데 정렬. Dialog: 제목 title/md, 제목–설명 6, 왼쪽 정렬, 내용 슬롯은 내용 높이에 맞춤. 버튼 large(58), 2개면 간격 8. 뒤에 딤, 그림자 없음. **시각 보정:** 제목·설명·내용 슬롯은 버튼보다 좌우 2 안쪽(dimension/x0_5) | radius/r5, text-style/title/sm · title/md, text-style/body/md, dimension/x14_5 (large 버튼 높이) · x2_5 · x1_5, bg/layer/floating, bg/overlay/default |
| 바텀시트 | 바깥 좌우 8, 안쪽 좌우 28, 폭 = 화면 − 16. 뒤에 딤, 그림자 없음. 시각 보정: 제목·설명·내용 슬롯은 좌우 2 안쪽(dimension/x0_5) | dimension/x2 · x7, radius/r6, bg/layer/floating, bg/overlay/default |
| 홈 카드 (멤버 그리드) | 인원별 배치 확정: 2명 1열×2 (382×285) · 3명 1열×3 (382×187.3) · 4명 1열×4 (382×138.5) · 5·6명 2열×3 (187×138.5) · 7·8명 2열×4 (187×138.5). 그리드 좌우 여백은 예외로 10(dimension/x2_5), 위 문구는 global-gutter 18. 5~8명은 MemberCard `Size=compact`. 한 화면 안의 카드는 모두 같은 크기. 화면 높이 874 고정, 한 화면에 모든 카드가 보여야 함. 2~4명·7~8명은 마지막 줄 아래 ~ 하단 탭 위 8, 5·6명은 7·8명과 같은 카드라 아래가 남음(그리드는 헤더 바로 아래). 홀수면 마지막 카드는 왼쪽 칸. 사진은 세로로 찍고 카드에는 꽉 채워 잘라 보여줌 | dimension/x2 (카드 사이·줄 사이), dimension/x2_5 (그리드 좌우), spacing/x/global-gutter (위 문구 좌우), radius/r5 |
| 홈 카드 배경 일러스트 | 캔버스 **1440 × 1120 (9:7)**, 중심 (720, 560). 카드를 꽉 채우고(FILL) 가운데 기준으로 잘림. 보이는 세로 범위: 2명·5~8명 거의 전체, 3명 y 207~913, 4명 y 299~821. **잘리지 않는 영역**(필수) 가로 전체 × y 299~821. **얼굴 안전영역**(권장) 가로 전체 × y 445~675 → 마스코트 얼굴은 중심에 지름 230 이하. 위 y 299~445·아래 y 675~821은 배지·이름 글자 자리(4명 카드 기준). empty 카드에는 얼굴 그림을 쓰지 않음. **크기별 확대**: 이미지는 1장, MemberCard `Size=regular`(2~4명, 1배)와 `Size=compact`(5~8명, 187×138.5, 같은 이미지를 가운데 기준 **2배 확대**). 2배일 때 보이는 범위 x 360~1080 · y 293~827, 얼굴(지름 230)은 약 60px로 2~4명 카드(약 61px)와 거의 같은 크기이고 위·아래 글자 자리와 겹치지 않음. 바깥 장식은 잘려도 됨. 카드 글자 자리가 바뀌면 다시 계산 | Figma: Components › Illustration Guide · MemberCard 배경 (9:7) |
| 옵션 목록 항목 | 높이 72 (74에서 4의 배수로 맞춤) | dimension/x18, radius/r3, text-style/body/lg |
| ActionButton 높이 | xsmall 32 · small 36 · medium 50 · large 58 | dimension/x8 · x9 · x12_5 · x14_5 |
| Chip 높이 | small 32 · medium 36 · large 40. 칩은 medium 버튼(44)보다 작게 써요 | dimension/x8 · x9 · x10 |
| ActionButton ghost | 글자색은 fg/neutral/subtle (default에서 두 단계 약하게), 굵기는 한 단계 낮춰 large text-style/label/md · 나머지 text-style/label/sm (SemiBold). disabled 글자색은 fg/neutral/default/disabled | fg/neutral/subtle |
| ActionButton loading | 크기·색은 enabled와 같고, 아이콘·라벨은 숨기고 가운데 Loader(xsmall·small 16, medium·large 24)를 라벨 색으로 보여줘요. 누를 수 없어요 | Loader |
| Toast | 버튼 없음, 3초 뒤 사라짐. 화면 아래쪽, BottomActionBar가 있으면 그 위로 12. 폭은 좌우 18을 뺀 FILL | bg/neutral/solid, fg/on-neutral/solid, text-style/body/sm, radius/r3, shadow/s2 |
| Snackbar | 실행 버튼 1개(ActionButton ghost). 5초 뒤 사라지고 버튼을 누르면 바로 닫혀요. 위치는 Toast와 같아요. Tone은 앞 아이콘 색만 바꿔요 | bg/layer/floating, text-style/body/sm, radius/r3, shadow/s2 |
| Tooltip · HelpBubble | Tooltip: 짧은 한 줄, 글자 길이만큼 늘어나요. HelpBubble: 폭 260, 설명은 줄바꿈, 닫기를 누를 때까지 남아요. Placement top·bottom × Arrow start·center·end | bg/neutral/solid, fg/on-neutral/solid, radius/r2 · r3, text-style/caption/md · label/sm |
| Banner | 화면 위쪽(상단 바 StepNavigation·TopNavigation 아래), 폭 402 꽉 참, 둥글기 없음. 해결하거나 닫을 때까지 남아요. Tone 6가지 | bg/{tone}/weak/enabled, fg/{tone}/default/enabled, spacing/x/global-gutter |
| Callout | 본문 폭 366(FILL) 둥근 판, 닫기 없음. **링크 글자는 한 줄이라 줄바꿈되지 않아요. 공백 포함 20자 이내**로 써요(글자 영역 302 기준 한글 최대 약 24자, 넘으면 잘려요). 테두리 1과 아이콘은 Tone 색. Message 글자색만 예외로 토큰이 아닌 #111111 불투명도 70%예요(다크 모드에서 바뀌지 않아요) | bg/{tone}/weak/enabled, stroke/critical/default · fg/{tone}/default (테두리·아이콘), radius/r3, text-style/label/sm · caption/md |
| TextField | 높이 58(ActionButton large와 같음). 입력 칸은 흰 판 + 테두리(enabled stroke/neutral/muted 1, disabled stroke/neutral/default/disabled 1)이고 입력 전후 모양이 같아요. 방 이름은 10자 제한이라 Count에 "0/10"처럼 보여줘요. focused 노란 테두리 2, error 빨간 테두리 + 빨간 도움말 | dimension/x14_5, radius/r3, stroke/brand/solid · stroke/critical · stroke/neutral/default/disabled · stroke/neutral/muted, bg/layer/default, text-style/body/sm |
| HeroTextField | 한 화면에서 글자 쓰기가 주요 행동일 때(예: 방 이름). 테두리 없이 가운데 큰 글자(t13-medium 42) + 아래 글자 수. Filled × State(enabled·focused·error·disabled)는 TextField와 같고, focused는 커서 2×44, error는 도움말·글자 수 빨강 | text-style/t13-medium · caption/md, fg/neutral/default · muted · subtle, fg/critical, fg/brand/default, dimension/x5 · x2 · x0_5 · x11 |
| ListRow · ListGroup · ListHeader | ListRow 폭 366(화면에서 FILL), 좌우 16·위아래 14, 글자 body/sm. ListGroup 흰 카드 r4, 위아래 8, 화면 좌우 18, 카드 사이 14, 카드 안 구분선 없음. 묶음 제목은 카드 안 label/sm. ListHeader large는 탭 첫 화면 제목(TopNavigation과 같은 높이 60, 위아래 8, 제목 칸 44 가운데) | spacing/x/global-gutter, dimension/x2 · x3_5 · x4, radius/r4, bg/layer/default, bg/transparent/default/pressed, text-style/body/sm · label/sm · title/sm |
| Checkbox · Radio | 24, 눌리는 영역은 44×44로 넓혀요. Checkbox box는 radius/r2, line은 체크만 | bg/brand/solid, fg/on-brand/solid, Radio stroke/neutral/weak · Checkbox stroke/neutral/muted (선택 안 됨) · 비활성 fg/neutral/default/disabled (Checkbox box 선택 안 됨 비활성 테두리는 stroke/neutral/default/disabled) |
| MemberSelectRow | 바텀시트에서 멤버 한 명 고르기. 높이 52, Avatar 52 + 이름 + Checkbox, 사이 12. 줄 사이 16은 목록 프레임에서. disabled는 이름 비활성 글자색 + 아바타 바탕 비활성 · 실루엣 40%(토큰 없음) | dimension/x3, spacing/y/between-list, text-style/label/lg, fg/neutral/default · fg/neutral/default/disabled, bg/transparent/default/pressed, bg/neutral/weak/disabled |
| SelectBox sm · SelectBoxGroup | SelectBox Size=sm은 시트 안 목록 항목: 최소 334×52, 안쪽 위아래 14·좌우 16, 글자 body/sm(선택 t4-semibold), 선택 안 됨 테두리 subtle. SelectBoxGroup은 sm 2~6개를 사이 10으로 쌓은 묶음(폭 334) | dimension/x13 · x3_5 · x4 · x2_5, radius/r3, stroke/neutral/subtle, bg/brand/weak/selected, stroke/brand/weak/selected, text-style/body/sm · t4-semibold |
| MenuRow · MenuList | 시트 안 행동 메뉴. MenuRow 338×50, 아이콘 22 + 글자 body/sm, 사이 12. enabled 안쪽 위아래 14·좌우 0, pressed 좌우 16 + 바탕 pressed r2. Tone critical은 글자·아이콘 모두 critical. MenuList는 2~3줄, 줄 사이 없음 | dimension/x5_5 · x3 · x3_5 · x4, radius/r2, bg/transparent/default/pressed, fg/neutral/default · fg/critical/default, text-style/body/sm |
| UserRow | 사람 + 작은 버튼 줄(차단한 사용자 목록). 366×60, 안쪽 위아래 14·좌우 16, 사이 12. Avatar 24 원 + 이름 body/sm + 버튼 높이 32(바탕 neutral/weak, 글자 t3-bold muted) | dimension/x3_5 · x4 · x3 · x8, radius/full, bg/neutral/muted · bg/neutral/weak, fg/neutral/muted, bg/transparent/default/pressed, text-style/body/sm · t3-bold |
| Loader · Skeleton | Loader small 16 · medium 24 · large 40, Figma에는 멈춘 모양만(1바퀴 약 0.8초). Skeleton은 회색 판 하나, 반짝임 없음 | fg/neutral/subtle · fg/brand/default · fg/on-brand, bg/neutral/weak |
| ProgressBar · Slider | ProgressBar 두께는 regular 6 하나, Tone은 brand·neutral·critical. 가로형과 세로형(카메라 미리보기 오른쪽, 아래에서부터 채움, 시간 배지는 세로 회전 title/lg)이 있어요. Fill로 남은 양을 표시. 카메라 인증 시간은 10분이고 촬영→업로드 확인까지 계속 흘러요. 남은 시간 3분 이하면 Tone=critical(막대·시간 배경 빨강). Slider 막대 6, 손잡이 24(누르면 28), 값 말풍선은 Tooltip | dimension/x1_5, text-style/t13-bold · title/lg · caption/md, bg/brand/solid, bg/critical/solid, fg/on-critical, bg/neutral/weak, shadow/s1 |
| 카메라 화면 | CameraShutter 88(고정 크기), CameraIconButton 원 48 + 라벨(아이콘 선 굵기 2), CameraFrame(미리보기 4:3, 382×509, radius/r6, 세로 ProgressBar 포함), PhotoThumbnail(찍은 사진 4:3, 366×275, radius/r6, 노란 테두리 1). 밝은 화면이라 일반 테마 토큰을 써요 | dimension/x12, radius/r6, stroke/brand/weak/selected |
| MemberCard 상태 | Status waiting·done·missed·off·empty·disabled·deleted, Size regular·compact. 내 카드도 다른 카드와 같아요(테두리 없음). done은 사진 + 하단 페이드 + 이름·시각. empty는 InviteButton(44)을 누르면 바로 초대 공유. disabled(차단한 멤버)는 empty 무늬 흑백 + 비활성 바탕 + 이름, + 없음. deleted(사진을 지운 멤버)는 일러스트 + 이름·시각 | gradient/photo/bottom-fade, text-style/label/sm, bg/neutral/weak/disabled |

### 터치 영역

- 눌리는 영역은 모든 버튼·칩에서 **최소 44×44**예요.
- 보이는 높이가 44보다 작은 것(ActionButton xsmall·small, 모든 Chip)은 모양은 그대로 두고 **눌리는 영역만** 위아래·좌우로 넓혀 44를 채워요. iOS는 `contentShape` 또는 `frame(minWidth: 44, minHeight: 44)`로 구현해요.
- 넓힌 눌리는 영역끼리 겹치면 안 돼요. 작은 버튼을 나란히 둘 때는 그만큼 간격을 확보해요.
- 아이콘만 있는 작은 버튼(iconOnly xsmall·small)은 반드시 지켜요.
- Figma에서는 눌리는 영역을 그릴 수 없어서 컴포넌트 설명에 이 규칙을 적어 둬요.

## 새 토큰을 만들 때

1. **이미 있는 토큰으로 되나요?** 값이 같거나 비슷하면 새로 만들지 않아요.
2. **여러 화면에서 반복되나요?** 한 곳뿐이면 Semantic 대신 Primitive를 바로 쓰거나 컴포넌트 규칙으로 적어요. 색은 예외라 항상 Semantic을 만들어요.
3. **값부터 Primitive에 있나요?** 없으면 팔레트나 단계에 먼저 추가해요. 빈 단계가 있으면 그 자리를 써요.
4. **이름 형식을 지켰나요?** 위 형식표대로, 영문 소문자·하이픈·슬래시를 써요. 화면·컴포넌트 이름은 넣지 않아요.
5. **글자색이면 대비를 확인했나요?** 배경과 4.5:1 이상이어야 해요. 비활성 글자도 포함이에요.
6. **테마와 상관없이 고정돼야 하나요?** 사진 위 글자, 딤 같은 색이면 `static-` 팔레트를 가리켜요.

기준: 꼬끼오 토큰 정리안 (SEED Design System 구조 참고). Figma 변수 컬렉션: Primitive(색, 숨김) · Semantic(색, Light·Dark) · Spacing · Dimension · Radius · Typography. 색 말고는 모두 모드가 하나예요.
