---
version: alpha
name: Kkokkio
description: 꼬끼오 iOS 앱 디자인 시스템. Figma Kkokkio_01_Exploration에 등록된 변수·스타일 값(2026-11-10 기준). 색은 Light 값이에요. Dark 값과 Primitive는 참고용 주석과 docs/design-tokens.md에 있어요.
colors:
  # 값은 Light 모드. 주석은 연결된 Primitive(참고용, 화면에서 직접 쓰지 않음)
  # fg · 글자와 아이콘
  "fg/neutral/default/enabled": "#111111"      # palette/gray/900
  "fg/neutral/muted/enabled": "#6B6B6B"        # palette/gray/700
  "fg/neutral/subtle/enabled": "#6B6B6B"       # palette/gray/700
  "fg/neutral/default/disabled": "#949494"     # palette/gray/600
  "fg/brand/default/enabled": "#554C0E"        # palette/yellow/900
  "fg/brand/default/selected": "#554C0E"       # palette/yellow/900
  "fg/on-brand/solid/enabled": "#554C0E"       # palette/yellow/900
  "fg/on-neutral/solid/enabled": "#FFFFFF"     # palette/gray/00
  "fg/on-critical/solid/enabled": "#FFFFFF"    # palette/static-white/default
  "fg/static-white/default/enabled": "#FFFFFF" # palette/static-white/default
  "fg/static-black/default/enabled": "#111111" # palette/gray/900 (흰 버튼 글자, 다크에서도 검정)
  "fg/critical/default/enabled": "#D02223"     # palette/red/650
  "fg/warning/default/enabled": "#A8550A"      # palette/orange/700
  "fg/positive/default/enabled": "#1A7F52"     # palette/green/700
  "fg/informative/default/enabled": "#1F6FB5"  # palette/sky/700
  # bg · 면 (layer)
  "bg/layer/basement/enabled": "#F5F5F5"       # palette/gray/100
  "bg/layer/default/enabled": "#FFFFFF"        # palette/gray/00
  "bg/layer/default/pressed": "#E8E8E8"        # palette/gray/300
  "bg/layer/floating/enabled": "#FFFFFF"       # palette/gray/00
  "bg/layer/glass/enabled": "#FFFFFF99"        # palette/static-white/a60
  # bg · 채움
  "bg/neutral/solid/enabled": "#111111"        # palette/gray/900
  "bg/neutral/solid/pressed": "#3F3F3F"        # palette/gray/800
  "bg/neutral/muted/enabled": "#DDDDDD"        # palette/gray/400
  "bg/neutral/weak/enabled": "#ECECEC"         # palette/gray/250
  "bg/neutral/weak/pressed": "#E8E8E8"         # palette/gray/300
  "bg/neutral/weak/selected": "#ECECEC"        # palette/gray/250
  "bg/neutral/weak/disabled": "#ECECEC"        # palette/gray/250
  "bg/brand/solid/enabled": "#FFED76"          # palette/yellow/400
  "bg/brand/solid/pressed": "#F5E054"          # palette/yellow/500
  "bg/brand/solid/selected": "#FFED76"         # palette/yellow/400
  "bg/brand/weak/enabled": "#FFFBE4"           # palette/yellow/100
  "bg/brand/weak/selected": "#FFFBE4"          # palette/yellow/100
  "bg/critical/solid/enabled": "#E12B2C"       # palette/red/600
  "bg/critical/solid/pressed": "#BA1819"       # palette/red/700
  "bg/critical/weak/enabled": "#FDECEC"        # palette/red/100
  "bg/warning/weak/enabled": "#FFF3E6"         # palette/orange/100
  "bg/positive/weak/enabled": "#E8F6EE"        # palette/green/100
  "bg/informative/weak/enabled": "#EAF5FE"     # palette/sky/100
  "bg/transparent/default/pressed": "#0000000D" # palette/static-black/a05
  "bg/static-white/solid/enabled": "#FFFFFFCC" # palette/static-white/a80
  "bg/static-white/weak/enabled": "#FFFFFF99"  # palette/static-white/a60
  "bg/static-white/strong/enabled": "#FFFFFF"  # palette/static-white/default (색 배경 위 흰 버튼, 다크에서도 흰색)
  "bg/static-white/strong/pressed": "#E8E8E8"  # palette/gray/300
  "bg/overlay/default/enabled": "#282828A6"    # palette/static-dim/a65
  # stroke · 테두리
  "stroke/neutral/default/enabled": "#949494"  # palette/gray/600
  "stroke/neutral/default/disabled": "#E8E8E8" # palette/gray/300
  "stroke/neutral/muted/enabled": "#DDDDDD"    # palette/gray/400
  "stroke/neutral/weak/enabled": "#C4C4C4"     # palette/gray/500
  "stroke/neutral/subtle/enabled": "#E8E8E8"   # palette/gray/300
  "stroke/brand/solid/enabled": "#F5E054"      # palette/yellow/500
  "stroke/brand/weak/selected": "#FFED76"      # palette/yellow/400
  "stroke/critical/default/enabled": "#E12B2C" # palette/red/600
typography:
  # Semantic 글자 스타일. 참고용 Primitive 스타일은 아래 주석
  "text-style/title/lg":
    fontFamily: Pretendard
    fontSize: 26px
    fontWeight: 700
    lineHeight: 35px
    letterSpacing: 0em
  "text-style/title/md":
    fontFamily: Pretendard
    fontSize: 24px
    fontWeight: 700
    lineHeight: 32px
    letterSpacing: 0em
  "text-style/title/sm":
    fontFamily: Pretendard
    fontSize: 22px
    fontWeight: 700
    lineHeight: 30px
    letterSpacing: 0em
  "text-style/label/lg":
    fontFamily: Pretendard
    fontSize: 18px
    fontWeight: 700
    lineHeight: 24px
    letterSpacing: 0em
  "text-style/label/md":
    fontFamily: Pretendard
    fontSize: 18px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0em
  "text-style/label/sm":
    fontFamily: Pretendard
    fontSize: 14px
    fontWeight: 600
    lineHeight: 19px
    letterSpacing: 0em
  "text-style/label/xs":
    fontFamily: Pretendard
    fontSize: 11px
    fontWeight: 600
    lineHeight: 15px
    letterSpacing: 0em
  "text-style/body/lg":
    fontFamily: Pretendard
    fontSize: 20px
    fontWeight: 400
    lineHeight: 27px
    letterSpacing: 0em
  "text-style/body/md":
    fontFamily: Pretendard
    fontSize: 18px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0em
  "text-style/body/sm":
    fontFamily: Pretendard
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22px
    letterSpacing: 0em
  "text-style/caption/md":
    fontFamily: Pretendard
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19px
    letterSpacing: 0em
  "text-style/caption/sm":
    fontFamily: Pretendard
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: 0em
  # 참고용 Primitive: text-style/t{1-14}-{regular|medium|semibold|bold} (56개, Pretendard)
  # 컴포넌트가 쓰는 것: t1-regular 11/15 · t3-bold 14/19 · t13-medium 42/54 · t13-bold 42/54
spacing:
  "spacing/x/global-gutter": 18px    # dimension/x4_5
  "spacing/x/between-chips": 14px    # dimension/x3_5
  "spacing/y/between-list": 16px     # dimension/x4
  "spacing/y/title-to-content": 58px # dimension/x14_5
  # 참고용 Primitive dimension/x{배수} (x1 = 4):
  # x0_5 2 · x1 4 · x1_5 6 · x2 8 · x2_5 10 · x3 12 · x3_5 14 · x4 16 · x4_5 18 · x5 20 · x5_5 22 · x6 24
  # x7 28 · x8 32 · x9 36 · x10 40 · x11 44 · x12 48 · x12_5 50 · x13 52 · x14_5 58 · x16 64 · x18 72
rounded:
  # Figma 컬렉션 이름은 Radius
  "radius/r1": 6px
  "radius/r2": 10px
  "radius/r3": 14px
  "radius/r4": 16px
  "radius/r5": 20px
  "radius/r6": 28px
  "radius/full": 9999px
---

# 꼬끼오 디자인 시스템

정확한 컴포넌트 속성과 규칙은 [Component Contract](docs/component-contract.md)에 있어요. 이 문서는 언제, 왜 쓰는지를 적어요.

## Overview

꼬끼오는 친구들과 방을 만들어 같은 시간에 일어나고, 사진 미션으로 기상을 인증하는 알람 앱이에요.

화면은 **밝고 다정한 응원**처럼 느껴져야 해요. 마스코트와 노랑이 중심이에요. 아침에 일어나는 일을 혼자 버티는 게 아니라 친구들과 함께 응원받는 느낌을 줘요.

## Colors

- **Semantic만 써요.** Primitive(`palette/…`)는 화면에 직접 쓰지 않아요. 이름은 `속성/역할/변형/상태` 순서예요. 읽는 법은 [Component Contract › 2.2](docs/component-contract.md#22-색-semantic-49개-넣을-수-있는-값-전부)에 있어요.
- **노랑(brand)은 주요 행동과 선택에 써요.** 한 화면에 노란 주요 버튼(`bg/brand/solid`)은 하나예요.
- **화면 배경은 화면 유형에 따라 정해요.** 방 만들기 질문, 홈 알람 대기, 촬영, 약관 동의, 프로필 설정, 분기점, 설정·알람음 화면은 `bg/layer/basement`예요. 로그인은 `gradient/screen/yellow`예요. 과업을 끝낸 화면(방 생성 완료, 업로드 확인)과 권한 시작·알림은 `gradient/screen/yellow`예요. 카메라 권한은 `gradient/screen/sky`, 미션 시작 안내와 홈 미션 인증 후는 `gradient/screen/sky-cream`이에요. 전체 표는 [Component Contract › 5.2](docs/component-contract.md#52-정상-사용-예시-화면-단위)에 있어요.
- **상태 색은 역할대로 써요.** `critical` 오류·위험, `warning` 주의, `positive` 성공, `informative` 안내예요. 카메라 남은 시간이 3분 이하가 되면 `critical`로 바뀌어요.
- **강조 폰트:** `font-family/point`(OkDanDan)는 강조·포인트 글자에만 써요(홈 그룹 이름 GroupTitle, Mission Card 제목). 본문은 `font-family/primary`(Pretendard)예요.
- **홈 배경 번짐:** 홈은 `bg/layer/basement` 위에 흐린 원(레이어 흐림 100)을 깔고, 상태별 스타일 `gradient/glow/waiting`(대기) · `mission`(인증 시간) · `success`(성공) · `fail`(실패) · `off`(알람 꺼짐)을 써요.
- **다크 모드:** 모든 Semantic 색에 Dark 값이 있어요. 위 값은 Light예요. Dark 값은 Figma Semantic 컬렉션의 Dark 모드와 [design-tokens.md › 색 · Semantic](docs/design-tokens.md#색--semantic)에 있어요. `static-white`, `on-critical`, `overlay`처럼 이름에 고정 색이 들어간 토큰은 다크에서도 같아요. 사진 위 글자는 다크에서 반전되지 않도록 `fg/static-white`를 써요.
- **카메라 화면도 밝은 화면이라 일반 테마 토큰을 써요.**
- **소셜 로그인:** Apple 버튼은 우리 검정 버튼(ActionButton neutralSolid) 위 흰 `apple` 심볼로, 토큰을 따라가요. 카카오 버튼만 브랜드 고유 색(바탕 #FEE500, 글자 #000000)을 직접 칠하는 예외예요.
- **Callout Message 글자색은 예외예요.** 토큰이 아닌 지정 색(#111111 · 80%)이라 다크 모드에서 바뀌지 않아요. 규칙 값은 70%인데, 2026-11-19 Callout 리디자인에서 **임시 예외로 80%**를 써요. Callout 테두리와 아이콘은 Tone 색을 따라가요. 아이콘은 Tone마다 정해진 꽉 찬 아이콘이에요(바꾸는 속성 없음).
- **글자 대비:** 글자 4.5:1, 큰 글자·아이콘·테두리 3:1(비활성 제외)이에요. Radio(`stroke/neutral/weak`)와 Checkbox(`stroke/neutral/muted`)의 선택 안 됨 테두리는 결정에 따른 예외예요. Semantic 조합을 그대로 쓰면 통과해요.

## Typography

- 글꼴은 **Pretendard** 하나예요.
- 글자에는 **스타일을 붙여요.** 크기·행간·굵기를 직접 지정하지 않아요.
- **Semantic 스타일을 먼저 써요.** 역할에 맞는 Semantic이 없을 때만 Primitive 스타일을 써요. 예: 숫자 강조(QuantityPicker, 카메라 남은 시간, 큰 입력칸)의 `t13-*`, 작은 버튼 라벨 `t3-bold`, 탭 라벨 `t1-regular`.
- 역할: `title`은 화면·시트·대화상자 제목, `label`은 버튼·칩·카드 이름처럼 누르거나 고르는 글자, `body`는 설명과 입력 글자, `caption`은 도움말과 보조 글자예요.
- ghost 버튼은 글자만 있는 버튼이라 다른 버튼보다 굵기를 한 단계 낮춰요.
- 긴 글자의 처리(줄바꿈, 줄임표, 글자 수)는 [Component Contract › 6.3](docs/component-contract.md#63-긴-텍스트)에 있어요.

## Layout & Spacing

- **화면은 402×874 하나예요.** 위 Status Bar(59)와 아래 Home Indicator(34)는 iOS 키트를 써요.
- **화면 프레임에는 오토 레이아웃을 쓰지 않아요.** 상태 바·상단 바·하단 버튼 바·홈 표시줄은 프레임에 직접 놓고, 가운데 내용만 오토 레이아웃 컨테이너로 묶어 역할 이름(Content, Brand, Footer 등)을 붙여요.
- **같은 시트·화면이 상태(기본·로딩·오류)를 오가면 크기를 같게 둬요.** 오류 문구 자리는 오류가 없을 때도 비워 둬요.
- **좌우 여백은 `spacing/x/global-gutter`예요.** 예외는 홈 멤버카드 그리드 하나로, 좌우 10(`dimension/x2_5`)을 써요. 홈의 위 문구는 global-gutter를 따라요.
- **질문 제목과 본문 사이는 `spacing/y/title-to-content`예요.** 03 반복 요일과 04 인원 화면은 의도된 위치라 예외예요.
- **하단 행동은 BottomActionBar에 고정해요.** 보조 글자 버튼은 바 위에 따로 둬요. Toast·Snackbar는 BottomActionBar 위로 띄워요.
- **홈은 스크롤 없이 한 화면에 모든 멤버가 보여요.** 인원별 카드 크기와 배치는 [Component Contract › 4](docs/component-contract.md#4-개발자에게-전할-디자인-규칙)에 있어요.
- **누를 수 있는 요소는 최소 44×44예요.** 보이는 크기가 작으면 눌리는 영역만 넓혀요.
- 칩 사이는 `spacing/x/between-chips`, 목록 항목 사이와 시트 내용–버튼 사이는 `spacing/y/between-list`예요. 그 밖의 간격은 `dimension`을 써요.
- 화면 유형별 레이어 구성은 [Component Contract › 5.2](docs/component-contract.md#52-정상-사용-예시-화면-단위)에 있어요.

## Elevation & Depth

- **층은 그림자보다 배경으로 나눠요.** 바닥 `bg/layer/basement` → 기본 표면(카드, 옵션, 입력칸) `bg/layer/default` → 떠 있는 판(시트, 대화상자) `bg/layer/floating`이에요.
- **시트와 대화상자는 그림자 없이 뒤에 딤(`bg/overlay/default`)을 깔아요.** 딤은 컴포넌트 안이 아니라 화면에서 깔아요.
- **그림자는 화면 위에 떠 있는 작은 요소에만 써요.** `shadow/s1`은 떠 있는 버튼(InviteButton, CameraIconButton, Slider 손잡이), `shadow/s2`는 하단 탭 바와 Toast·Snackbar예요. `shadow/s3`는 예비예요. 값은 [design-tokens.md › 그림자 · 층](docs/design-tokens.md#그림자--층-elevation)에 있어요.
- 하단 탭 바는 반투명 `bg/layer/glass`를 써요.

## Shapes

- 모서리는 `radius` 토큰만 써요.
- 홈 카드와 대화상자는 `r5`, 설정 목록 카드(ListGroup)는 `r4`, 바텀시트·카메라 미리보기·찍은 사진은 `r6`, 입력칸·옵션 항목·Toast는 `r3`, 요일 칸은 `r2`예요.
- 칩, 탭 바, 진행 바, 토글, 아바타처럼 캡슐·원 모양은 `radius/full`이에요.
- 쓰는 곳은 [design-tokens.md › Radius](docs/design-tokens.md#radius--primitive-한-층)에 있어요.

## Components

모든 컴포넌트는 인스턴스로만 써요. 속성과 허용 값은 Component Contract의 각 섹션에 있어요. Figma 컴포넌트 설명은 언제 / 속성 / 주의 세 줄이에요.

| 섹션 | 컴포넌트 | 언제 써요 |
| --- | --- | --- |
| [01 Actions](docs/component-contract.md#01-actions--버튼) | ActionButton, BottomActionBar | 행동을 실행할 때. 화면 맨 아래 행동은 BottomActionBar |
| [02 Selection](docs/component-contract.md#02-selection--고르기) | Checkbox, Radio, Switch, Chip, WeekdayToggle, SelectBox, SelectBoxGroup, RadioBox | 고를 때. 바로 적용되는 켜기·끄기는 Switch, 옵션 목록은 SelectBox(화면 md · 시트 안 sm), 시트 안 짧은 이유 목록은 SelectBoxGroup, 화면의 갈림길처럼 큰 선택지(제목 + 설명)는 RadioBox |
| [03 Input](docs/component-contract.md#03-input--입력) | TextField, HeroTextField, QuantityPicker, Slider | 입력할 때. 글자 쓰기가 화면의 주요 행동이면 HeroTextField |
| [04 Navigation](docs/component-contract.md#04-navigation--이동) | StepIndicator, StepNavigation, TopNavigation, BottomNavigation(Item) | 단계가 있는 흐름의 상단은 StepNavigation, 단계 없는 화면의 상단(뒤로 가기·화면 이름·닫기)은 TopNavigation, 홈 하단은 BottomNavigation |
| [05 Layout](docs/component-contract.md#05-layout--목록구분) | Divider, ListHeader, ListRow, ListGroup, MemberSelectRow, MenuRow, MenuList, UserRow | 설정 같은 목록. 줄(ListRow)은 흰 카드(ListGroup)로 묶고, 카드 안에는 구분선을 넣지 않아요. 바텀시트에서 멤버 한 명 고르기는 MemberSelectRow, 시트 안 행동 메뉴(신고·차단·삭제)는 MenuList, 차단 목록처럼 사람 + 버튼 줄은 UserRow |
| [06 Presentation](docs/component-contract.md#06-presentation--떠-있는-판) | Grabber, BottomSheet, AlertDialog, Dialog | 화면 위에 떠서 확인·선택을 받을 때. 이미지가 있으면 Dialog |
| [07 Communication](docs/component-contract.md#07-communication--알림안내) | NotificationBadge, Toast, Snackbar, Banner, Callout, Tooltip, HelpBubble | 알리거나 안내할 때. 사라지는 시간과 위치로 고름 |
| [08 Status](docs/component-contract.md#08-status--진행로딩) | Loader, ProgressBar, Skeleton | 기다림과 진행·남은 시간 |
| [09 Content](docs/component-contract.md#09-content--표시) | Avatar, ScreenTitle, Character | 질문형 화면의 제목 묶음은 ScreenTitle, 시트 맨 위 작은 캐릭터는 Character |
| [10 Kkokkio](docs/component-contract.md#10-kkokkio--꼬끼오-전용) | MemberCard, InviteButton, GroupTitle, Alarm Time and Days, MascotBubble, Mission Card, Speech Bubble, CameraShutter, CameraIconButton, CameraFrame, PhotoThumbnail | 홈 헤더(그룹 이름·알람 시각)와 캐릭터 말풍선, 멤버 카드, 미션 선택, 카메라 인증 |
| [11 Icons](docs/component-contract.md#11-icons--아이콘) | Icon/Alarm · Record · Settings, apple, kakao, exclamation-fill · info-fill · check-fill | 하단 탭 아이콘, 소셜 로그인 심볼, Callout 꽉 찬 상태 아이콘. 일반 아이콘은 아이콘 팩 |

**컴포넌트가 없는 요소**

| 요소 | 처리 |
| --- | --- |
| 시간 휠 피커 | 시안의 휠 그림을 그대로 둬요 |
| 공유 시트, 권한 창, 잠금화면 | iOS 키트 그림으로만 둬요. 권한 창 앞에는 꼬끼오 안내(AlertDialog)를 먼저 보여줘요 |
| 항목–값 줄(확인 시트, 설정 방 정보) | 텍스트 + 글자 스타일 + 토큰으로 그려요 |
| 탭 전환(Segmented), 녹음 파형·재생 위치, 녹음 버튼, 받을 친구 아바타 줄 | 알람음 시안의 요소를 토큰에 연결해 그려요. 컴포넌트 등록은 대기 중이에요 |
| 제목 옆 도움말(ⓘ) 줄, 프로필 줄(Avatar 52) | ListRow와 같은 토큰으로 직접 그려요(Component Contract › 7) |
| 인증 사진 full 상단(⋯ · 닫기) | 아이콘 팩 more-horizontal · cancel-01 24, 선 굵기 2, 눌리는 영역 44. 두 버튼을 Actions 묶음으로 오른쪽에 둬요. 시안이고 컴포넌트 등록은 대기 중이에요 |

지금 시스템의 한계와 우회 방법은 [Component Contract › 7](docs/component-contract.md#7-알려진-한계)에 있어요.

## Do's and Don'ts

- Do: 색·간격·둥글기는 토큰에 연결하고, 글자는 스타일을 붙여요.
- Do: 필요한 토큰이나 컴포넌트가 없으면 새로 만들지 말고 먼저 알려요.
- Do: 비활성·오류·로딩·눌림·포커스는 State 변형으로 보여줘요.
- Do: 오류는 입력칸의 State=error와 도움말 문장으로 알려요.
- Do: `Show X`를 켰으면 X 내용을 꼭 채워요.
- Do: 글자 없이 아이콘만 있는 요소는 레이어 이름에 무슨 일을 하는지 적어요.
- Don't: 한 화면에 노란 주요 버튼을 두 개 두지 않아요.
- Don't: 컴포넌트를 Detach하거나 비슷한 모양을 새로 그리지 않아요.
- Don't: HEX나 숫자, `palette/…`를 화면에 직접 넣지 않아요. 예외는 카카오 버튼 브랜드 색과 Callout Message 글자색뿐이에요.
- Don't: 불투명도나 색을 바꿔 상태를 흉내 내지 않아요.
- Don't: 오류를 Toast로 알리지 않아요. 3초 뒤 사라져요.
- Don't: 카카오 버튼을 꼬끼오 노랑으로, 꼬끼오 버튼을 카카오 노랑으로 칠하지 않아요.
- Don't: 아이콘 자리의 더미(`dashed-line-02`)를 실제 화면에 남기지 않아요.
- 더 많은 반례는 [Component Contract › 5.3](docs/component-contract.md#53-반례-시스템-우회-모음)에 있어요.
