# 심사 통과 후 할 일

App Store 심사를 통과할 때까지는 지금 문서를 그대로 보존해요. 아래는 그 뒤에 정리하거나 논의할 것을 모은 메모예요.

- 처음 기록: 2026-12-08 (노션 「지속 문서관리」에서 2026-12-09에 옮겨 옴)
- 끝난 일은 `[x]`로 바꾸고, 다 끝나면 이 파일을 지워요.

## 1. 결정 로그에 추가할 결정

아직 [결정 로그](decision-log.md)에 넣지 않았어요. 정리할 때 '유효'로 추가해요.

| # | 결정 | 이유 |
|---|---|---|
| 1 | QA 등은 구글 시트로 관리 | 개발자 AI가 노션 전체를 읽지 못함 |
| 2 | 모션은 AI가 읽을 수 있게 값과 코드로 설명하고, 영상은 참고용으로만 둠 | 모션은 AI가 보고 구현함 |
| 3 | 캐릭터(Rive) 입력값과 상태는 문서에 따로 적지 않음 | riv 파일 안이 원본 |

## 2. 나중에 논의할 것

자세한 내용은 [용어집 5. 확인 필요](glossary.md#5-확인-필요)에 있어요.

- [ ] 닉네임 입력창 예시 "예) 꼬꼬": 캐릭터 이름 '꼬끼'와 헷갈릴 수 있어 다른 예시로 바꿀지
- [ ] 방장 호칭: '방'은 안 쓰기로 했는데 '방장'이 쓰임. 방장 / 그룹장 중 정하기 (결정 로그 D-13)

## 3. 정리할 것

### 노션

- [ ] 「지속 문서관리」의 결정 로그 DB 지우기 (GitHub [결정 로그](decision-log.md)로 옮김, 지금은 멈춤)
- [ ] 「원본 지도」 페이지 지우기 (지금은 GitHub 링크만 있음)
- [ ] QA를 구글 시트로 옮긴 뒤 노션 QA DB 2개를 멈춤으로 표시하고 [원본 지도](source-map.md) A 표 고치기
- [ ] 노션 「환경」 페이지의 비밀값을 비밀번호 관리 도구로 옮기고 지우기

### GitHub

- [ ] 디자인 시스템 저장소 브랜치 지우기: `claude/modest-mendel-sauk57`(일출 애니메이션, 바로 지워도 됨)
- [ ] 디자인 시스템 저장소의 main에 합쳐진 브랜치 지우기: `design_system_v.01`, `design_system_v.02`, `design_system_v.03`, `claude/gifted-ritchie-vbpfae`, `claude/confident-allen-osrubl`, `claude/jolly-darwin-mvtlbf`
- [ ] `claude/gracious-mccarthy-m8rvlt`(마스코트 걷기 실험) 지울지 정하기
- [ ] 모션 저장소의 main에 합쳐진 브랜치 지우기: `claude/zealous-gates-9p788l`, `claude/jolly-goldberg-46eq8o`
- [ ] 처음 저장소 `backtoooth/Kkokkio` 보관(Archive) 처리 (Settings 맨 아래)
- [ ] 개발자가 AGENTS.md를 넣으면 [초안 파일](drafts/ios-AGENTS.md) 지우기
