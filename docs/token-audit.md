# 꼬끼오 변수·스타일 검사

> Figma 변수·스타일 검사 결과: 변수 132개, 스타일 76개
>
> 기준 Figma 파일: [Kkokkio_01_Exploration](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration) · 2026-11-06 기준

Figma에 등록한 변수 132개와 스타일 76개를 모두 읽어서 검사했어요. 검사 뒤 1번(t1 연결)과 2번(이름)을 고쳤고, 3번은 그대로 두기로 했어요.

Primitive 40 Semantic 30 (Light·Dark) Spacing 4 Dimension 18 Radius 7 Typography 33 글자 스타일 67 그림자 3 그라디언트 6

## 검사 결과

[문제 없음]

### 이름의 뜻과 Type이 맞지 않는 변수

없어요. 색 이름은 모두 COLOR, 크기·간격·모서리·글자 크기·행간·굵기는 FLOAT, 글꼴 이름은 STRING이에요. 굵기(`font-weight/bold`)는 이름은 글자지만 값은 숫자(700)인데, Figma에서 굵기 변수는 숫자여야 해서 맞게 되어 있어요.

Type 문제는 아니지만 이름 규칙에서 벗어난 것이 하나 있어요. 아래 "그 밖에 발견한 것" 2번을 봐 주세요.

[문제 없음]

### Scope가 너무 넓거나 잘못 지정된 변수

- **palette 40개:** Scope를 비우고 숨겨서 어디서도 고를 수 없어요. 계획대로예요.
- **fg 11개:** 도형·글자·선 색. 아이콘 선 때문에 선 색을 더했어요.
- **bg 16개:** 프레임·도형 칠. **stroke 3개:** 선 색만.
- **Dimension:** 크기·간격. **Radius:** 모서리만. **Spacing:** 간격만. **Typography:** 각각 크기·행간·굵기·글꼴만.

가장 넓은 건 Dimension(크기와 간격 둘 다)이에요. 화면에서 바로 쓰기로 정한 값이라 의도한 범위예요. 크기 목록에 2·4 같은 작은 값도 같이 보이는 정도의 영향만 있어요.

[문제 없음]

### Atomic을 참조하지 않고 값을 직접 가진 Semantic

없어요. Semantic 30개 × 모드 2개 = 60칸이 모두 palette를 가리켜요. Spacing 4개도 모두 Dimension을 가리켜요.

[문제 없음]

### Mode별 값이 비어 있는 변수

없어요. Semantic은 Light·Dark 둘 다 채워져 있고, 나머지 컬렉션은 모드가 하나라 모두 값이 있어요. 지워진 변수를 가리키는 연결도 없어요.

[고침]

### 그 밖에 발견한 것 1 · t1 글자 스타일 5개의 연결이 끊겼어요

`t1-regular`, `t1-medium`, `t1-semibold`, `t1-bold`, `label/xs`의 크기·행간이 변수에 연결되어 있지 않고 숫자 11 / 15만 들어 있어요. 글꼴과 굵기는 연결되어 있어요.

원인은 제 작업이에요. 지난번 t1을 11px로 바꾼 뒤, 스타일에 표시되는 값을 맞추려고 숫자를 다시 넣었는데 그때 연결이 풀렸어요.

**영향:** 지금 값은 맞지만, 나중에 `font-size/t1`이나 `line-height/t1`을 바꾸면 이 5개(탭 라벨 포함)는 따라 바뀌지 않아요.

**결과:** 5개 스타일의 크기·행간을 `font-size/t1`, `line-height/t1`에 다시 연결했어요. 4개 변수가 모두 연결돼 있고 값은 11 / 15 그대로예요.

[고침]

### 그 밖에 발견한 것 2 · 이름 규칙에서 벗어난 Primitive

`palette/gray-alpha/800-a80`(다크 탭 바용 반투명 회색)은 계열 안의 단계 이름에 투명도를 붙인 유일한 변수예요. 다른 반투명 색은 `static-white/a60`처럼 투명도 전용 계열에 있어요.

**결과:** `palette/gray-alpha/800-a80`으로 이름을 바꿨어요. `bg/layer/glass` Dark가 계속 이 색을 가리켜요.

[그대로 둠]

### 그 밖에 발견한 것 3 · 아무 데서도 참조하지 않는 Primitive 5개

`gray/400`, `yellow/300`, `yellow/600`, `yellow/700`, `yellow/800`는 어떤 Semantic이나 스타일도 가리키지 않아요. palette는 숨겨져 있어서 지금은 화면에서 쓸 방법도 없어요.

**수정안:** 단계를 고르게 채우려고 정한 값(gray/400은 구분선 예비, yellow 600–800은 단계 채움)이라 **그대로 두기**를 추천해요. 쓸 계획이 없으면 지워도 돼요.

[참고]

### 그 밖에 발견한 것 4 · 값이 같은 Semantic

`fg/neutral/muted`와 `fg/neutral/subtle`은 Light에서 둘 다 gray/700이지만 Dark에서는 gray/100과 gray/500으로 달라서 둘 다 필요해요. `bg/neutral/weak`의 enabled·selected·disabled도 값이 같지만 상태 이름으로 나눠 둔 것이라 문제는 아니에요. 고칠 것 없어요.

## 변수 전체 · 132개

"Alias"는 다른 변수를 가리키는지예요. Primitive·Dimension·Radius·Typography는 원본 값을 가진 층이라 가리키지 않는 게 맞아요.

| 이름 | Type | 값 | Scope | Mode | Alias |
| --- | --- | --- | --- | --- | --- |
| Primitive · 색 (palette) — 40개, 모드 Value, 모두 숨김 | | | | | |
| palette/gray/00 | COLOR | gray/00 #FFFFFF | [] (숨김) | Value | — (원본 값) |
| palette/gray/100 | COLOR | gray/100 #F5F5F5 | [] (숨김) | Value | — (원본 값) |
| palette/gray/200 | COLOR | gray/200 #F1F1F1 | [] (숨김) | Value | — (원본 값) |
| palette/gray/300 | COLOR | gray/300 #E8E8E8 | [] (숨김) | Value | — (원본 값) |
| palette/gray/400 [참조 없음] | COLOR | gray/400 #DDDDDD | [] (숨김) | Value | — (원본 값) |
| palette/gray/500 | COLOR | gray/500 #C4C4C4 | [] (숨김) | Value | — (원본 값) |
| palette/gray/600 | COLOR | gray/600 #949494 | [] (숨김) | Value | — (원본 값) |
| palette/gray/650 | COLOR | gray/650 #7E7E7E | [] (숨김) | Value | — (원본 값) |
| palette/gray/700 | COLOR | gray/700 #6B6B6B | [] (숨김) | Value | — (원본 값) |
| palette/gray/800 | COLOR | gray/800 #3F3F3F | [] (숨김) | Value | — (원본 값) |
| palette/gray-alpha/800-a80 [이름 규칙] | COLOR | gray-alpha/800-a80 #3F3F3F α0.8 | [] (숨김) | Value | — (원본 값) |
| palette/gray/850 | COLOR | gray/850 #2A2A2A | [] (숨김) | Value | — (원본 값) |
| palette/gray/900 | COLOR | gray/900 #111111 | [] (숨김) | Value | — (원본 값) |
| palette/yellow/100 | COLOR | yellow/100 #FFFBE4 | [] (숨김) | Value | — (원본 값) |
| palette/yellow/200 | COLOR | yellow/200 #FEF2A5 | [] (숨김) | Value | — (원본 값) |
| palette/yellow/300 [참조 없음] | COLOR | yellow/300 #FFF08D | [] (숨김) | Value | — (원본 값) |
| palette/yellow/400 | COLOR | yellow/400 #FFED76 | [] (숨김) | Value | — (원본 값) |
| palette/yellow/500 | COLOR | yellow/500 #F5E054 | [] (숨김) | Value | — (원본 값) |
| palette/yellow/600 [참조 없음] | COLOR | yellow/600 #A6941B | [] (숨김) | Value | — (원본 값) |
| palette/yellow/700 [참조 없음] | COLOR | yellow/700 #847616 | [] (숨김) | Value | — (원본 값) |
| palette/yellow/800 [참조 없음] | COLOR | yellow/800 #6C6112 | [] (숨김) | Value | — (원본 값) |
| palette/yellow/900 | COLOR | yellow/900 #554C0E | [] (숨김) | Value | — (원본 값) |
| palette/red/300 | COLOR | red/300 #FF8A8A | [] (숨김) | Value | — (원본 값) |
| palette/red/500 | COLOR | red/500 #F84E4F | [] (숨김) | Value | — (원본 값) |
| palette/red/700 | COLOR | red/700 #CC3334 | [] (숨김) | Value | — (원본 값) |
| palette/orange/300 | COLOR | orange/300 #F5A35C | [] (숨김) | Value | — (원본 값) |
| palette/orange/700 | COLOR | orange/700 #A8550A | [] (숨김) | Value | — (원본 값) |
| palette/green/300 | COLOR | green/300 #4CC98F | [] (숨김) | Value | — (원본 값) |
| palette/green/700 | COLOR | green/700 #1A7F52 | [] (숨김) | Value | — (원본 값) |
| palette/sky/300 | COLOR | sky/300 #A0D6FC | [] (숨김) | Value | — (원본 값) |
| palette/sky/400 | COLOR | sky/400 #66B5F2 | [] (숨김) | Value | — (원본 값) |
| palette/sky/700 | COLOR | sky/700 #1F6FB5 | [] (숨김) | Value | — (원본 값) |
| palette/cream/200 | COLOR | cream/200 #FEEABA | [] (숨김) | Value | — (원본 값) |
| palette/static-white/default | COLOR | static-white/default #FFFFFF | [] (숨김) | Value | — (원본 값) |
| palette/static-white/a80 | COLOR | static-white/a80 #FFFFFF α0.8 | [] (숨김) | Value | — (원본 값) |
| palette/static-white/a60 | COLOR | static-white/a60 #FFFFFF α0.6 | [] (숨김) | Value | — (원본 값) |
| palette/static-black/a50 | COLOR | static-black/a50 #000000 α0.5 | [] (숨김) | Value | — (원본 값) |
| palette/static-black/a13 | COLOR | static-black/a13 #000000 α0.13 | [] (숨김) | Value | — (원본 값) |
| palette/static-black/a05 | COLOR | static-black/a05 #000000 α0.05 | [] (숨김) | Value | — (원본 값) |
| palette/static-dim/a65 | COLOR | static-dim/a65 #282828 α0.65 | [] (숨김) | Value | — (원본 값) |
| Semantic · 색 — 30개, 모드 Light · Dark | | | | | |
| fg/neutral/default/enabled | COLOR | Light gray/900 #111111 Dark gray/00 #FFFFFF | SHAPE\_FILL · TEXT\_FILL · STROKE\_COLOR | Light · Dark | 예 (2/2) |
| fg/neutral/muted/enabled | COLOR | Light gray/700 #6B6B6B Dark gray/100 #F5F5F5 | SHAPE\_FILL · TEXT\_FILL · STROKE\_COLOR | Light · Dark | 예 (2/2) |
| fg/neutral/subtle/enabled | COLOR | Light gray/700 #6B6B6B Dark gray/500 #C4C4C4 | SHAPE\_FILL · TEXT\_FILL · STROKE\_COLOR | Light · Dark | 예 (2/2) |
| fg/neutral/default/disabled | COLOR | Light gray/600 #949494 Dark gray/700 #6B6B6B | SHAPE\_FILL · TEXT\_FILL · STROKE\_COLOR | Light · Dark | 예 (2/2) |
| fg/brand/default/selected | COLOR | Light yellow/900 #554C0E Dark yellow/400 #FFED76 | SHAPE\_FILL · TEXT\_FILL · STROKE\_COLOR | Light · Dark | 예 (2/2) |
| fg/on-brand/solid/enabled | COLOR | Light yellow/900 #554C0E Dark yellow/900 #554C0E | SHAPE\_FILL · TEXT\_FILL · STROKE\_COLOR | Light · Dark | 예 (2/2) |
| fg/static-white/default/enabled | COLOR | Light static-white/default #FFFFFF Dark static-white/default #FFFFFF | SHAPE\_FILL · TEXT\_FILL · STROKE\_COLOR | Light · Dark | 예 (2/2) |
| fg/critical/default/enabled | COLOR | Light red/700 #CC3334 Dark red/300 #FF8A8A | SHAPE\_FILL · TEXT\_FILL · STROKE\_COLOR | Light · Dark | 예 (2/2) |
| fg/warning/default/enabled | COLOR | Light orange/700 #A8550A Dark orange/300 #F5A35C | SHAPE\_FILL · TEXT\_FILL · STROKE\_COLOR | Light · Dark | 예 (2/2) |
| fg/positive/default/enabled | COLOR | Light green/700 #1A7F52 Dark green/300 #4CC98F | SHAPE\_FILL · TEXT\_FILL · STROKE\_COLOR | Light · Dark | 예 (2/2) |
| fg/informative/default/enabled | COLOR | Light sky/700 #1F6FB5 Dark sky/400 #66B5F2 | SHAPE\_FILL · TEXT\_FILL · STROKE\_COLOR | Light · Dark | 예 (2/2) |
| bg/layer/basement/enabled | COLOR | Light gray/100 #F5F5F5 Dark gray/900 #111111 | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/layer/default/enabled | COLOR | Light gray/00 #FFFFFF Dark gray/850 #2A2A2A | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/layer/default/pressed | COLOR | Light gray/300 #E8E8E8 Dark gray/800 #3F3F3F | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/layer/floating/enabled | COLOR | Light gray/00 #FFFFFF Dark gray/800 #3F3F3F | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/layer/glass/enabled | COLOR | Light static-white/a60 #FFFFFF α0.6 Dark gray-alpha/800-a80 #3F3F3F α0.8 | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/neutral/weak/enabled | COLOR | Light gray/200 #F1F1F1 Dark gray/700 #6B6B6B | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/neutral/weak/pressed | COLOR | Light gray/300 #E8E8E8 Dark gray/650 #7E7E7E | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/neutral/weak/selected | COLOR | Light gray/200 #F1F1F1 Dark gray/700 #6B6B6B | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/neutral/weak/disabled | COLOR | Light gray/200 #F1F1F1 Dark gray/700 #6B6B6B | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/brand/solid/enabled | COLOR | Light yellow/400 #FFED76 Dark yellow/400 #FFED76 | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/brand/solid/pressed | COLOR | Light yellow/500 #F5E054 Dark yellow/500 #F5E054 | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/brand/solid/selected | COLOR | Light yellow/400 #FFED76 Dark yellow/400 #FFED76 | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/brand/weak/selected | COLOR | Light yellow/100 #FFFBE4 Dark yellow/900 #554C0E | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/static-white/solid/enabled | COLOR | Light static-white/a80 #FFFFFF α0.8 Dark static-white/a80 #FFFFFF α0.8 | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/static-white/weak/enabled | COLOR | Light static-white/a60 #FFFFFF α0.6 Dark static-white/a60 #FFFFFF α0.6 | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| bg/overlay/default/enabled | COLOR | Light static-dim/a65 #282828 α0.65 Dark static-dim/a65 #282828 α0.65 | FRAME\_FILL · SHAPE\_FILL | Light · Dark | 예 (2/2) |
| stroke/brand/weak/selected | COLOR | Light yellow/400 #FFED76 Dark yellow/400 #FFED76 | STROKE\_COLOR | Light · Dark | 예 (2/2) |
| stroke/brand/solid/enabled | COLOR | Light yellow/500 #F5E054 Dark yellow/500 #F5E054 | STROKE\_COLOR | Light · Dark | 예 (2/2) |
| stroke/critical/default/enabled | COLOR | Light red/700 #CC3334 Dark red/300 #FF8A8A | STROKE\_COLOR | Light · Dark | 예 (2/2) |
| Spacing — 4개, 모드 Value | | | | | |
| spacing/x/global-gutter | FLOAT | → dimension/x4\_5 (18) | GAP | Value | 예 |
| spacing/x/between-chips | FLOAT | → dimension/x3\_5 (14) | GAP | Value | 예 |
| spacing/y/between-list | FLOAT | → dimension/x4 (16) | GAP | Value | 예 |
| spacing/y/title-to-content | FLOAT | → dimension/x14\_5 (58) | GAP | Value | 예 |
| Dimension — 18개, 모드 Value | | | | | |
| dimension/x0\_5 | FLOAT | 2 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x1 | FLOAT | 4 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x1\_5 | FLOAT | 6 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x2 | FLOAT | 8 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x2\_5 | FLOAT | 10 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x3 | FLOAT | 12 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x3\_5 | FLOAT | 14 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x4 | FLOAT | 16 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x4\_5 | FLOAT | 18 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x5 | FLOAT | 20 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x5\_5 | FLOAT | 22 | WIDTH\_HEIGHT · GAP | Value | — (2026-11-10 추가, ListRow Leading) |
| dimension/x6 | FLOAT | 24 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x7 | FLOAT | 28 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x8 | FLOAT | 32 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x9 | FLOAT | 36 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x12 | FLOAT | 48 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x13 | FLOAT | 52 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x16 | FLOAT | 64 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| dimension/x18 | FLOAT | 72 | WIDTH\_HEIGHT · GAP | Value | — (원본 값) |
| Radius — 7개, 모드 Value | | | | | |
| radius/r1 | FLOAT | 6 | CORNER\_RADIUS | Value | — (원본 값) |
| radius/r2 | FLOAT | 10 | CORNER\_RADIUS | Value | — (원본 값) |
| radius/r3 | FLOAT | 14 | CORNER\_RADIUS | Value | — (원본 값) |
| radius/r4 | FLOAT | 16 | CORNER\_RADIUS | Value | — (원본 값) |
| radius/r5 | FLOAT | 20 | CORNER\_RADIUS | Value | — (원본 값) |
| radius/r6 | FLOAT | 28 | CORNER\_RADIUS | Value | — (원본 값) |
| radius/full | FLOAT | 9999 | CORNER\_RADIUS | Value | — (원본 값) |
| Typography — 33개, 모드 Value | | | | | |
| font-size/t1 | FLOAT | 11 | FONT\_SIZE | Value | — (원본 값) |
| font-size/t2 | FLOAT | 12 | FONT\_SIZE | Value | — (원본 값) |
| font-size/t3 | FLOAT | 14 | FONT\_SIZE | Value | — (원본 값) |
| font-size/t4 | FLOAT | 16 | FONT\_SIZE | Value | — (원본 값) |
| font-size/t5 | FLOAT | 18 | FONT\_SIZE | Value | — (원본 값) |
| font-size/t6 | FLOAT | 20 | FONT\_SIZE | Value | — (원본 값) |
| font-size/t7 | FLOAT | 22 | FONT\_SIZE | Value | — (원본 값) |
| font-size/t8 | FLOAT | 24 | FONT\_SIZE | Value | — (원본 값) |
| font-size/t9 | FLOAT | 26 | FONT\_SIZE | Value | — (원본 값) |
| font-size/t10 | FLOAT | 28 | FONT\_SIZE | Value | — (원본 값) |
| font-size/t11 | FLOAT | 30 | FONT\_SIZE | Value | — (원본 값) |
| font-size/t12 | FLOAT | 36 | FONT\_SIZE | Value | — (원본 값) |
| font-size/t13 | FLOAT | 42 | FONT\_SIZE | Value | — (원본 값) |
| font-size/t14 | FLOAT | 48 | FONT\_SIZE | Value | — (원본 값) |
| line-height/t1 | FLOAT | 15 | LINE\_HEIGHT | Value | — (원본 값) |
| line-height/t2 | FLOAT | 16 | LINE\_HEIGHT | Value | — (원본 값) |
| line-height/t3 | FLOAT | 19 | LINE\_HEIGHT | Value | — (원본 값) |
| line-height/t4 | FLOAT | 22 | LINE\_HEIGHT | Value | — (원본 값) |
| line-height/t5 | FLOAT | 24 | LINE\_HEIGHT | Value | — (원본 값) |
| line-height/t6 | FLOAT | 27 | LINE\_HEIGHT | Value | — (원본 값) |
| line-height/t7 | FLOAT | 30 | LINE\_HEIGHT | Value | — (원본 값) |
| line-height/t8 | FLOAT | 32 | LINE\_HEIGHT | Value | — (원본 값) |
| line-height/t9 | FLOAT | 35 | LINE\_HEIGHT | Value | — (원본 값) |
| line-height/t10 | FLOAT | 38 | LINE\_HEIGHT | Value | — (원본 값) |
| line-height/t11 | FLOAT | 40 | LINE\_HEIGHT | Value | — (원본 값) |
| line-height/t12 | FLOAT | 47 | LINE\_HEIGHT | Value | — (원본 값) |
| line-height/t13 | FLOAT | 54 | LINE\_HEIGHT | Value | — (원본 값) |
| line-height/t14 | FLOAT | 60 | LINE\_HEIGHT | Value | — (원본 값) |
| font-weight/regular | FLOAT | 400 | FONT\_WEIGHT | Value | — (원본 값) |
| font-weight/medium | FLOAT | 500 | FONT\_WEIGHT | Value | — (원본 값) |
| font-weight/semibold | FLOAT | 600 | FONT\_WEIGHT | Value | — (원본 값) |
| font-weight/bold | FLOAT | 700 | FONT\_WEIGHT | Value | — (원본 값) |
| font-family/primary | STRING | Pretendard | FONT\_FAMILY | Value | — (원본 값) |

## 스타일 전체 · 76개

| 이름 | 값 | 연결한 변수 | 연결 상태 |
| --- | --- | --- | --- |
| 글자 · Semantic 11개 | | | |
| text-style/title/lg | 26 / 35 · Bold | font-size/t9 · line-height/t9 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/title/md | 24 / 32 · Bold | font-size/t8 · line-height/t8 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/title/sm | 22 / 30 · Bold | font-size/t7 · line-height/t7 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/label/lg | 18 / 24 · Bold | font-size/t5 · line-height/t5 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/label/md | 18 / 24 · SemiBold | font-size/t5 · line-height/t5 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/label/sm | 14 / 19 · SemiBold | font-size/t3 · line-height/t3 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/label/xs | 11 / 15 · SemiBold | font-size/t1 · line-height/t1 · font-weight/semibold · font-family/primary | 4개 모두 연결 (다시 연결함) |
| text-style/body/lg | 20 / 27 · Regular | font-size/t6 · line-height/t6 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/body/md | 18 / 24 · Regular | font-size/t5 · line-height/t5 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/body/sm | 16 / 22 · Regular | font-size/t4 · line-height/t4 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/caption/md | 14 / 19 · Regular | font-size/t3 · line-height/t3 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/caption/sm | 12 / 16 · Regular | font-size/t2 · line-height/t2 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| 글자 · Primitive 56개 (t1~t14 × 굵기 4) | | | |
| text-style/t1-regular | 11 / 15 · Regular | font-size/t1 · line-height/t1 · font-weight/regular · font-family/primary | 4개 모두 연결 (다시 연결함) |
| text-style/t1-medium | 11 / 15 · Medium | font-size/t1 · line-height/t1 · font-weight/medium · font-family/primary | 4개 모두 연결 (다시 연결함) |
| text-style/t1-semibold | 11 / 15 · SemiBold | font-size/t1 · line-height/t1 · font-weight/semibold · font-family/primary | 4개 모두 연결 (다시 연결함) |
| text-style/t1-bold | 11 / 15 · Bold | font-size/t1 · line-height/t1 · font-weight/bold · font-family/primary | 4개 모두 연결 (다시 연결함) |
| text-style/t2-regular | 12 / 16 · Regular | font-size/t2 · line-height/t2 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/t2-medium | 12 / 16 · Medium | font-size/t2 · line-height/t2 · font-weight/medium · font-family/primary | 4개 모두 연결 |
| text-style/t2-semibold | 12 / 16 · SemiBold | font-size/t2 · line-height/t2 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/t2-bold | 12 / 16 · Bold | font-size/t2 · line-height/t2 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/t3-regular | 14 / 19 · Regular | font-size/t3 · line-height/t3 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/t3-medium | 14 / 19 · Medium | font-size/t3 · line-height/t3 · font-weight/medium · font-family/primary | 4개 모두 연결 |
| text-style/t3-semibold | 14 / 19 · SemiBold | font-size/t3 · line-height/t3 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/t3-bold | 14 / 19 · Bold | font-size/t3 · line-height/t3 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/t4-regular | 16 / 22 · Regular | font-size/t4 · line-height/t4 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/t4-medium | 16 / 22 · Medium | font-size/t4 · line-height/t4 · font-weight/medium · font-family/primary | 4개 모두 연결 |
| text-style/t4-semibold | 16 / 22 · SemiBold | font-size/t4 · line-height/t4 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/t4-bold | 16 / 22 · Bold | font-size/t4 · line-height/t4 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/t5-regular | 18 / 24 · Regular | font-size/t5 · line-height/t5 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/t5-medium | 18 / 24 · Medium | font-size/t5 · line-height/t5 · font-weight/medium · font-family/primary | 4개 모두 연결 |
| text-style/t5-semibold | 18 / 24 · SemiBold | font-size/t5 · line-height/t5 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/t5-bold | 18 / 24 · Bold | font-size/t5 · line-height/t5 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/t6-regular | 20 / 27 · Regular | font-size/t6 · line-height/t6 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/t6-medium | 20 / 27 · Medium | font-size/t6 · line-height/t6 · font-weight/medium · font-family/primary | 4개 모두 연결 |
| text-style/t6-semibold | 20 / 27 · SemiBold | font-size/t6 · line-height/t6 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/t6-bold | 20 / 27 · Bold | font-size/t6 · line-height/t6 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/t7-regular | 22 / 30 · Regular | font-size/t7 · line-height/t7 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/t7-medium | 22 / 30 · Medium | font-size/t7 · line-height/t7 · font-weight/medium · font-family/primary | 4개 모두 연결 |
| text-style/t7-semibold | 22 / 30 · SemiBold | font-size/t7 · line-height/t7 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/t7-bold | 22 / 30 · Bold | font-size/t7 · line-height/t7 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/t8-regular | 24 / 32 · Regular | font-size/t8 · line-height/t8 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/t8-medium | 24 / 32 · Medium | font-size/t8 · line-height/t8 · font-weight/medium · font-family/primary | 4개 모두 연결 |
| text-style/t8-semibold | 24 / 32 · SemiBold | font-size/t8 · line-height/t8 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/t8-bold | 24 / 32 · Bold | font-size/t8 · line-height/t8 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/t9-regular | 26 / 35 · Regular | font-size/t9 · line-height/t9 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/t9-medium | 26 / 35 · Medium | font-size/t9 · line-height/t9 · font-weight/medium · font-family/primary | 4개 모두 연결 |
| text-style/t9-semibold | 26 / 35 · SemiBold | font-size/t9 · line-height/t9 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/t9-bold | 26 / 35 · Bold | font-size/t9 · line-height/t9 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/t10-regular | 28 / 38 · Regular | font-size/t10 · line-height/t10 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/t10-medium | 28 / 38 · Medium | font-size/t10 · line-height/t10 · font-weight/medium · font-family/primary | 4개 모두 연결 |
| text-style/t10-semibold | 28 / 38 · SemiBold | font-size/t10 · line-height/t10 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/t10-bold | 28 / 38 · Bold | font-size/t10 · line-height/t10 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/t11-regular | 30 / 40 · Regular | font-size/t11 · line-height/t11 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/t11-medium | 30 / 40 · Medium | font-size/t11 · line-height/t11 · font-weight/medium · font-family/primary | 4개 모두 연결 |
| text-style/t11-semibold | 30 / 40 · SemiBold | font-size/t11 · line-height/t11 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/t11-bold | 30 / 40 · Bold | font-size/t11 · line-height/t11 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/t12-regular | 36 / 47 · Regular | font-size/t12 · line-height/t12 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/t12-medium | 36 / 47 · Medium | font-size/t12 · line-height/t12 · font-weight/medium · font-family/primary | 4개 모두 연결 |
| text-style/t12-semibold | 36 / 47 · SemiBold | font-size/t12 · line-height/t12 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/t12-bold | 36 / 47 · Bold | font-size/t12 · line-height/t12 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/t13-regular | 42 / 54 · Regular | font-size/t13 · line-height/t13 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/t13-medium | 42 / 54 · Medium | font-size/t13 · line-height/t13 · font-weight/medium · font-family/primary | 4개 모두 연결 |
| text-style/t13-semibold | 42 / 54 · SemiBold | font-size/t13 · line-height/t13 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/t13-bold | 42 / 54 · Bold | font-size/t13 · line-height/t13 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| text-style/t14-regular | 48 / 60 · Regular | font-size/t14 · line-height/t14 · font-weight/regular · font-family/primary | 4개 모두 연결 |
| text-style/t14-medium | 48 / 60 · Medium | font-size/t14 · line-height/t14 · font-weight/medium · font-family/primary | 4개 모두 연결 |
| text-style/t14-semibold | 48 / 60 · SemiBold | font-size/t14 · line-height/t14 · font-weight/semibold · font-family/primary | 4개 모두 연결 |
| text-style/t14-bold | 48 / 60 · Bold | font-size/t14 · line-height/t14 · font-weight/bold · font-family/primary | 4개 모두 연결 |
| 그림자 · Effect 3개 | | | |
| shadow/s1 | 0 1 4 0 | 색 → palette/static-black/a13 | 색 연결 · 위치·번짐은 숫자 |
| shadow/s2 | 0 4 10 3 | 색 → palette/static-black/a05 | 색 연결 · 위치·번짐은 숫자 |
| shadow/s3 | 0 4 16 0 | 색 → palette/static-black/a13 | 색 연결 · 위치·번짐은 숫자 |
| 그라디언트 · Paint 6개 | | | |
| gradient/screen/yellow | 180° | yellow/200 → gray/100 | 모든 정지점 연결 |
| gradient/screen/sky | 180° | sky/300 → gray/100 | 모든 정지점 연결 |
| gradient/screen/sky-cream | 180° | sky/300 → sky/300 → cream/200 | 모든 정지점 연결 |
| gradient/screen/red-cream | 180° | red/500 → cream/200 | 모든 정지점 연결 |
| gradient/screen/dark | 180° | gray/650 → gray/900 | 모든 정지점 연결 |
| gradient/photo/bottom-fade | 180° | 투명 → static-black/a50 | 연결 · 투명 시작점만 연결 안 함 (의도) |

검사 기준: Figma Kkokkio\_01\_Exploration의 로컬 변수 컬렉션 6개와 로컬 스타일. 코드에서 쓸 이름(code syntax)은 개발자 요청으로 이번 검사에서 뺐어요.
