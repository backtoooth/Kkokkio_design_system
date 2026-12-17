---
name: kkokkio-issue
description: 꼬끼오 버그·문제를 GitHub 이슈(leejss/kkokkio-docs)로 등록할 때 쓴다. 사용자가 세션에서 "이슈 등록", "이슈 올려줘", "버그 있어", "~가 동작 안 해", "~가 안 돼"처럼 문제를 말하거나 앱·초대 웹 스크린샷과 함께 문제를 설명하면 사용한다. 템플릿에 맞춰 제목·본문·라벨·담당자를 채우고, 초안을 한 번 보여준 뒤 등록한다.
---

# 꼬끼오 이슈 등록

사용자가 말한 문제를 이슈 템플릿에 맞춰 정리하고 `leejss/kkokkio-docs`에 등록해요.

## 원본

- **등록할 곳**: [leejss/kkokkio-docs 이슈](https://github.com/leejss/kkokkio-docs/issues)
- **본문 템플릿**: [`.github/ISSUE_TEMPLATE/bug_report.md`](https://github.com/leejss/kkokkio-docs/blob/main/.github/ISSUE_TEMPLATE/bug_report.md). 템플릿 내용은 이 스킬에 옮겨 적지 않아요. 등록할 때마다 원본을 읽어요.
- **제목 규칙**: [원본 지도 C 표](../../../docs/source-map.md#c-이름표기-규칙)의 'GitHub 이슈' 줄

## 순서

### 1. 저장소 연결

`leejss/kkokkio-docs`가 세션에 없으면 `add_repo`(owner `leejss`, repo `kkokkio-docs`, access `push`)로 붙여요. 이슈만 등록할 때는 clone하지 않아도 돼요.

### 2. 템플릿 읽기

```bash
gh api repos/leejss/kkokkio-docs/contents/.github/ISSUE_TEMPLATE/bug_report.md -H "Accept: application/vnd.github.raw"
```

front matter(`---` 사이)에서 기본 라벨을 가져오고, 그 아래 제목(`##`)들을 본문 순서로 써요. 템플릿을 읽지 못하면 등록하지 말고 사용자에게 알려요.

### 3. 중복 확인

열린 이슈에서 같은 문제가 있는지 봐요. 비슷한 이슈가 있으면 새로 만들지 않고 번호와 링크를 보여주며 물어요.

```bash
gh api 'repos/leejss/kkokkio-docs/issues?state=open&per_page=100' --jq '.[] | select(.pull_request|not) | "#\(.number) \(.title)"'
```

### 4. 초안 쓰기

**제목**: `[기능 이름] 어디서 무엇이 안 되는지`

- 기능 이름은 사용자가 부르는 이름을 그대로 써요. 예: `[초대 링크]`, `[알람]`, `[미션 사진]`, `[홈]`
- 뒤에는 '어디서 · 무엇이 · 어떻게 안 되는지'를 한 문장으로. "동작 안 함"만 쓰지 않아요.
- 화면 번호(예: HOME-02-001)를 알면 본문 '환경'에 적어요. 제목에는 넣지 않아요.
- `DQA-번호`는 노션 디자인 QA용이라 붙이지 않아요.
- 예: `[초대 링크] 앱 미설치자가 초대 웹페이지에서 App Store로 이동할 수 없음`

**본문**: 템플릿 제목을 모두 채워요.

- 사용자가 말한 사실만 적어요. 짐작한 원인이나 확인하지 않은 동작은 '확인 필요'에 적어요.
- 스크린샷이 있으면 화면에 보이는 문구·버튼 이름·주소·브라우저를 읽어 본문에 적어요. 예: 카카오톡 인앱 브라우저, 페이지 문구.
- 빈 칸은 "모름"이나 "확인 필요"로 남기고, 지어서 채우지 않아요.
- 문구는 [용어집](../../../docs/glossary.md)의 쓰는 말로 써요. 말투는 '~해요'체예요.

**라벨**: 템플릿 기본값(`bug`). 기능 요청이면 `enhancement`, 질문이면 `question`. 저장소에 있는 라벨만 써요.

**담당자**

| 사람 | GitHub 계정 |
|---|---|
| 이종서 (개발자) | `leejss` |
| 디자이너 | `backtoooth` |

사용자가 담당자를 말하지 않으면 비워 둬요. 이 표에 없는 사람은 계정을 추측하지 말고 물어요.

### 5. 초안 확인

제목·본문·라벨·담당자를 한 번에 보여주고 "이대로 등록할까요?"라고 물어요. 정보가 부족해 '확인 필요'가 많으면 무엇을 더 알려주면 좋은지 같이 물어요. 사용자가 "바로 등록해" 또는 "확인 없이"라고 하면 이 단계를 건너뛰어요.

### 6. 등록

본문은 파일에 쓰고 `-F body=@파일`로 보내요. 따옴표나 줄바꿈이 깨지지 않아요. 파일은 세션 스크래치패드에 둬요.

```bash
gh api repos/leejss/kkokkio-docs/issues \
  -f title='[기능 이름] …' \
  -F body=@/스크래치패드/issue-body.md \
  -f 'labels[]=bug' \
  -f 'assignees[]=leejss' \
  --jq '{number, html_url}'
```

### 7. 알리기

- 이슈 링크를 `[leejss/kkokkio-docs#번호](URL)` 형식으로 알려요.
- 스크린샷은 API로 올릴 수 없어요. 사용자가 이미지를 줬다면 "GitHub 웹에서 이슈를 열고 스크린샷을 붙여 주세요"라고 알려요.
- 이슈에서 결정이 났다면 [결정 로그](../../../docs/decision-log.md)에 한 줄 추가할지 물어요.

## 하지 않는 것

- 사용자가 말하지 않은 이슈를 스스로 등록하지 않아요.
- 이슈에 댓글을 달거나, 이슈를 닫거나 고치는 건 사용자가 요청할 때만 해요.
- 비밀번호·API 키·개인 연락처를 이슈에 적지 않아요.
