# 개발자 저장소용 AGENTS.md 초안

> **디자이너가 개발자께 전달하는 초안이에요.**
> - 개발자 저장소(`leejss/kkokkio-ios`)에는 넣지 않았어요. 넣을지, 무엇을 고칠지는 개발자가 정해요.
> - 쓰는 법: 아래 줄 밑의 내용을 개발자 저장소 맨 위에 `AGENTS.md`로 저장해요. Claude Code도 쓴다면 `CLAUDE.md`에 `@AGENTS.md` 한 줄을 넣어요.
> - "(개발자가 채움)"이라고 적힌 곳은 빌드·테스트처럼 개발자가 더 잘 아는 내용이에요.
> - 개발자 저장소에 들어가면 이 초안 파일은 지워요.

---

# AGENTS.md

AI(Claude, Codex 등)가 이 저장소에서 일할 때 가장 먼저 읽는 파일이에요.

## 프로젝트

- **꼬끼오**: 친구들과 같은 시간에 일어나 미션 사진으로 기상을 인증하는 iOS 그룹 알람 앱. 디자이너 1명 + 개발자 1명.
- **이 저장소**: iOS 앱 코드(SwiftUI)와 기능 명세. (개발자가 채움: 백엔드·초대 웹 등 다른 저장소와의 관계)

## 원본 위치

| 정보 | 원본 |
|---|---|
| 기능 동작·화면 규칙 | 이 저장소 `docs/spec.md` |
| 정책 | 이 저장소 `docs/policy.md` |
| 서버·환경 설정 | 이 저장소 `docs/infrastructure.md` (비밀번호·키는 적지 않아요) |
| 어떤 정보가 어디에 있는지 전체 | [원본 지도](https://github.com/backtoooth/Kkokkio_design_system/blob/main/docs/source-map.md) |
| 정해진 결정과 바뀐 결정 | [결정 로그](https://github.com/backtoooth/Kkokkio_design_system/blob/main/docs/decision-log.md) |
| 화면 문구에 쓰는 말 | [용어집](https://github.com/backtoooth/Kkokkio_design_system/blob/main/docs/glossary.md) |
| 디자인 토큰·컴포넌트 규칙 | [DESIGN.md](https://github.com/backtoooth/Kkokkio_design_system/blob/main/DESIGN.md) |
| 화면 디자인 | [Figma Kkokkio_01_Exploration](https://www.figma.com/design/9kwpeurG8JcSC8bsRQrHOp/Kkokkio_01_Exploration) (최신 페이지는 원본 지도 B 표) |
| 모션 | [모션 저장소](https://github.com/backtoooth/kkokkio_motion) (값과 코드로 설명, 영상은 참고용) |
| 캐릭터 Rive 파일 | [구글 드라이브](https://drive.google.com/drive/folders/1uHt8ekh3S8qHEOxNDe168Myn2qtPHL0Z) (입력값·상태는 riv 파일 안이 기준) |

## 디자인을 코드로 옮길 때

- 색·글자·간격은 값을 짐작하지 말고 DESIGN.md의 토큰을 써요.
- 화면 문구는 용어집의 '쓰는 말'을 써요. 예: 함께하는 사람은 '친구'('멤버', '메이트' ✗), 모임은 '그룹'('방' ✗), 캐릭터는 '꼬끼'.
- 결정 로그에서 '대체됨'인 결정은 따르지 않아요. 예: 홈 꼬끼는 v03 파일 5개가 아니라 `kk_kkokki_v04.riv` 한 파일이에요.
- 디자인과 명세가 다르면 짐작해서 고치지 말고 "확인 필요"로 표시해 디자이너에게 물어봐요.
- 화면 번호는 `영역-화면-상태`(예: `HOME-02-001`), QA 이슈는 `DQA-번호`로 불러요.

## 꼭 지킬 규칙

- 커밋·푸시는 사용자가 요청할 때만 해요.
- 비밀번호·API 키는 코드와 문서에 적지 않아요.
- 디자인 쪽 저장소(`backtoooth/...`)는 읽기만 해요. 고칠 게 있으면 디자이너에게 알려요.
- (개발자가 채움: 브랜치·커밋 메시지 규칙)

## 빌드·테스트

(개발자가 채움: 빌드 방법, 테스트 실행 방법, 코드 스타일)

## 작업 끝날 때 점검

- 동작이 바뀌었다면 `docs/spec.md`를 고쳤나요?
- 결정이 있었다면 디자이너에게 알려 결정 로그에 적었나요?
- (개발자가 채움)
