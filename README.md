# revealjs-auto-animate

reveal.js 5.1.0 + Auto-Animate로 발표 자료(HTML 슬라이드 덱)를 만들고 고칠 때 쓰는 에이전트 스킬입니다.
코드 블록이나 카드가 슬라이드를 넘길 때 미끄러지듯 바뀌도록 만드는 방법, 프래그먼트(클릭마다 나오는 요소) 효과 선택,
모바일 시청을 위한 전환 규칙, 긴 덱을 장면 파일로 나눠 빌드하는 방법, 그리고 렌더 기반 검증 스크립트를 담고 있습니다.

## 예시

같은 `data-id`를 가진 요소가 다음 슬라이드에서 위치, 크기, 색을 바꾸며 이어지는 전환입니다.

<table>
  <tr>
    <td align="center"><img src="docs/card-morph.gif" width="300" alt="카드 3장이 격자로 재배치되고 한 장으로 커지는 전환"><br>카드 재배치 → 한 장으로 확대</td>
    <td align="center"><img src="docs/orbit-morph.gif" width="300" alt="원형 오브가 크기와 모양을 바꾸며 이동하는 전환"><br>오브 크기·모양 모핑</td>
    <td align="center"><img src="docs/bar-morph.gif" width="300" alt="막대 6개의 높이가 오름차순, 내림차순, 무작위로 바뀌는 전환"><br>막대 차트 재배열</td>
  </tr>
</table>

## 구성

| 경로 | 내용 |
|---|---|
| `SKILL.md` | 스킬 본문: 규칙 요약과 검증 절차 (에이전트가 가장 먼저 읽는 파일) |
| `references/revealjs-auto-animate-howto.md` | 단일 파일 덱 골격, CDN 줄, Auto-Animate 속성 목록 |
| `references/transitions.md` | 쌍 만들기, 차분한 전환, 모바일 시청 규칙, 전환 검증 방법 |
| `references/large-decks.md` | 큰 덱을 장면 파일로 나눠 편집하고 한 파일로 빌드하는 절차 |
| `scripts/deck_split.py` | 한 파일짜리 덱을 장면 파일 묶음으로 나눔 (왕복 검사 포함) |
| `scripts/deck_build.py` | 장면 파일을 한 파일 덱으로 합치고 `slides/summary.md` 생성 |
| `scripts/aa-probe.js` | 슬라이드 쌍마다 Auto-Animate가 실행되고 `data-id`가 짝지어졌는지 확인 (Playwright 필요) |
| `scripts/aa-frames.js` | 프래그먼트를 한 번씩 넘기며 전환 중간 프레임을 캡처 (Playwright 필요) |
| `docs/*.gif` | 위 예시 전환 애니메이션 |

## 사용 방법

1. 에이전트 스킬 폴더(예: `~/.claude/skills/revealjs-auto-animate/`)에 이 저장소를 복사하거나 클론합니다.
2. 덱을 만들거나 고칠 때 `SKILL.md`의 규칙을 따르고, 필요하면 `references/`를 참고합니다.
3. 검증 스크립트는 Node.js와 Playwright가 설치된 환경에서 실행합니다.

```bash
PW=$(npm root -g)/playwright node scripts/aa-probe.js deck.html 1,2 2,3
PW=$(npm root -g)/playwright node scripts/aa-frames.js C:/path/deck.html out 4 150,350,550,800,1200
python -s -B scripts/deck_split.py deck.html src --names 00-cover 10-intro
python -s -B src/build.py src deck.html
```

`aa-probe.js`와 `aa-frames.js`의 인자는 경로(슬라이드 파일은 슬래시 경로) 형식입니다. 자세한 사용법은 각 스크립트 머리말 주석에 있습니다.

## 참고

- `SKILL.md`는 다음 두 스킬을 함께 참조합니다. 없어도 이 스킬의 핵심 기능은 동작하지만, 해당 역할은 직접 맡아야 합니다.
  - `html-artifact-verify`: 렌더 확인 절차 (스킬 검증 단계에서 언급)
  - `course-material-authoring`: 교육 콘텐츠 작성 규칙 (코드 정답, 대본 등)
- 모든 CDN 주소는 reveal.js 5.1.0으로 고정되어 있습니다.

## 라이선스

MIT. `LICENSE` 참고.
