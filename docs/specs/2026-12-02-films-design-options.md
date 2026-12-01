# films.html 디자인 3방향 시안 명세 (맑은시네마)

> **정정 (2026-12-02, 사용자):** 작품 구획은 역할이 아니라 형식별 **Features → Shorts → Series**로 나눈다. 역할은 카드·팝업 설명 줄에 표시. 이 문서의 '역할 3구획' 서술은 새 구획 3개에 그대로 대응시켜 읽는다(기획서 7-0 '구획 재정정' 줄 참고). Short Film·Series 라벨은 팝업 정보 줄에만.


상태: **디자인 시안 명세 완료(Designy 12-02)** → Programmy 시안 페이지 3개 → 사용자 브라우저 비교·선택 → 고른 안으로 본 명세 갱신
대상: MChome/films.html (브랜치 `films-redesign`)
기준 문서: `docs/specs/2026-12-01-films-redesign.md` 7-0(확정 사항, "디자인 재검토 (12-02)" 줄). 같은 문서 "디자인 명세 (Designy, 2026-12-01)"는 **팝업(5장)만 유효**하고, 나머지(톤·그리드·차기작 띠·ABOUT·CONTACT·페이지 글꼴 Inter)는 이 문서가 대체한다.
참고: 현재 구현본 캡처 `scratchpad/review-2026-12-01-v2/page/films-1440.png`·`films-390.png`(사용자가 싫어한 것), 팝업 캡처 `…/popup/`(유지), 옛 문구 `docs/backup/films-legacy-2026-12-01/films.html`, 현재 `css/films.css`·`css/player.css`·`js/films.js`·`films.html`.
작성: Designy, 2026-12-02

변경 이력
- 2026-12-02 (1차): 3방향(A Programme · B Screen · C Index) 작성.
- 2026-12-02 (사용자 확정 반영): 작품 영역을 **역할 3구획**으로 나눔. 필터·All 버튼 없음. 두 역할 작품은 두 구획에 모두 나옴. 팝업 ‹ ›는 누른 포스터가 속한 구획 안에서만 이동. A Day, Seoul 역할 = Production만, Short Film 표시 3편(2-7).
- 2026-12-02 (사용자 정정): 구획 순서 = **Production → Production Service → Distribution**. Production 구획 안 순서 = Return to Seoul → Archaeology of Love → A Living Being → **A Day, Seoul** → Metaverse – VR → L'Enfant et le Poulpe → Bekdu.

---

## 0. 사용자 지시 요약 (12-02)

| # | 지시 | 이 문서에서 |
|---|---|---|
| 1 | **팝업은 지금 그대로.** `js/player.js`·`css/player.css`·films 팝업 부분. 세 시안 모두 같은 팝업 | 2-1. 레이아웃·모양 변경 0. 바뀌는 것은 사용자 결정에 따른 내용 2가지뿐(‹ › 범위·"n / N" = 구획 안, 정보 줄에 Short Film) |
| 2 | **첫 화면 = 물결 영상 + 옛 소개 문구 전부**(슬로건 + 4문단 글자 그대로). 슬로건은 "CINÉMATOGRAPHE". Marketty A안 한 문장은 첫 화면에서 안 씀 | 2-2. 원문을 그대로 옮겨 둠 |
| 3 | **처음 열면 물결과 소개 문구만.** 첫 화면은 화면 높이 100%, 포스터가 걸쳐 보이지 않음. 스크롤하면 포스터. 휴대폰도 같음. 4문단이 휴대폰 한 화면에 안 들어갈 때 처리 | 2-2 "높이·넘침 규칙" |
| 4 | 확정 사항 유지: 포스터 1000:1360·역할 3종·영문/한글 병기·차기작 Housewife Mr. YANG·메뉴 FILMS · CONTACT · WATCH MC FILMS ↗·로고 = 맨 위. **그 밖의 기존 디자인 명세는 전부 바꿔도 됨** | 2-3 |
| 5 | 소개 4문단이 첫 화면으로 가므로 ABOUT은 시안마다 없앨지/역할을 바꿀지 정함. Marketty가 다시 쓴 ABOUT 문구 처리 포함 | 각 안 "ABOUT" 절, 비교표 |
| 6 | **작품은 역할 3구획으로 처음부터 나눠 보여 줌**(Production → Production Service → Distribution, 구획마다 제목). 필터·All 버튼 없음. 두 역할 작품은 두 구획 모두. 팝업 ‹ ›는 그 구획 안에서만. 구획 구성·순서 확정, Short Film 표시 3편 | 2-7(공통 구조), 각 안 "작품" 절(구획 제목·간격·구획 사이 모양) |

---

## 1. 3안 비교표

| | **A안 — Programme**(에디토리얼·영화제 카탈로그) | **B안 — Screen**(포스터 몰입·상영관) | **C안 — Index**(아카이브·필모그래피 목록) |
|---|---|---|---|
| 한 줄 | 따뜻한 종이 지면 위에 세리프 큰 제목과 번호, 구획마다 큰 포스터 1장 + 작은 포스터들을 비대칭으로 싣는 영화제 카탈로그 | 완전한 검정 위에 화면 높이의 62%짜리 포스터를 구획마다 가로 한 줄로 넘기는 극장 로비 | 연도·제목·역할·감독이 한 줄씩 정렬된 목록, 포스터는 올린 줄만 옆 고정 액자에 뜨는 아카이브 대장 |
| 바탕 | 종이색 `#EFEBE3`(첫 화면만 영상) | 검정 `#000` | 흑연색 `#111110` |
| 글꼴 | Newsreader(세리프) + Noto Serif KR + Inter(작은 라벨) | Archivo(좁은 폭 산세리프) + Noto Sans KR | IBM Plex Sans · Plex Mono · Plex Sans KR |
| 포인트 색 | 짙은 적갈색 `#8A2A1E` 1색 | 호박색 `#E3A948` 1색 | 없음. 역할 3종을 **색 점** 3개로 |
| 첫 화면 | 슬로건 왼쪽 정렬(큰 세리프 대문자), 4문단은 오른쪽 아래 단 | 가운데 극장 타이틀 카드: 아주 크고 좁은 대문자 슬로건 + 4문단, 아래는 검정으로 사라짐 | 왼쪽 작은 고정폭 대문자 슬로건 / 오른쪽 큰 본문 4문단(글이 주인공) |
| 차기작 | 종이 한 단계 진한 블록, 이미지 480px + 큰 세리프 제목 | 얇은 한 줄 띠(작은 이미지 + 호박색 COMING SOON) | 목록 맨 위 "NEXT" 줄(작은 16:9 이미지) |
| 구획 제목 | 적갈색 로마 숫자 Ⅰ·Ⅱ·Ⅲ + 세리프 44px 제목 + 편수 | 좁은 대문자 40px 제목 + 호박색 편수 + ‹ › 버튼 | 색 점 + 가는 산세리프 28px 제목 + 고정폭 편수 |
| 구획 사이 구분 | 넓은 여백 160px(선 없음) | **구획마다 바탕 띠** 검정 / `#0B0B0B` / 검정 번갈아 | 여백 56px + 구획 제목 줄(목록 머리 라벨은 맨 위 한 번) |
| 구획 안 배치 | 첫 작품 큰 칸(5칸) + 나머지 작은 칸(3칸), 구획마다 큰 칸 좌우 번갈아 | 구획마다 가로 레일 1줄, 포스터 410×558(1440) | 목록 줄 + 오른쪽 고정 액자 1개(세 구획 공통) |
| Short Film·Series 표시 | 카드 정보 줄 끝에 한 항목(`2022 · Production · Short Film`) | 정보 줄 아래 1px 사방 테두리 작은 꼬리표 `SHORT FILM` | 한글 제목 뒤 고정폭 작은 라벨 `· SHORT FILM` |
| 1440 작품 영역 길이 | 약 5,000px(약 5.5화면) — 가장 긺 | 약 2,650px(구획 3줄, 각 줄 가로 넘김) | 약 1,730px(약 2화면) |
| 휴대폰 작품 영역 | 구획마다 2열, 오른쪽 열 48px 내려 엇갈림 — 약 3,300px | 구획마다 손가락으로 밀기(포스터 281×382) — 약 1,950px | 줄마다 작은 포스터 88×120 + 글 — 약 2,600px |
| ABOUT | **회사 개요 한 단락**으로 바꿈 — Marketty 1·2문단 | **없앰** — Marketty 문구는 페이지에 안 씀 | **회사 정보 표**로 바꿈 — Marketty 1·2문단의 사실만 |
| CONTACT | 종이 지면, 세리프 값, 사무실 사진 크기·높이 엇갈림, 흑백 지도 | 엔드 크레딧처럼 가운데 정렬, 사진 3장 틈 없이 한 띠, 어두운 지도 | 목록과 같은 "라벨 + 값" 줄, 사진 3장 한 줄, 흑백 지도 |
| 팝업(검정·Inter)과의 관계 | 종이 → 검정 팝업 = 상영관 암전. 대비가 가장 큼(의도) | 가장 자연스러움(둘 다 검정) | 자연스러움(흑연 → 검정) |
| 장점 | 지금 구현과 가장 멀다. 영화사의 "작가성"·인쇄물 느낌. 구획마다 대표작(Return to Seoul·배니싱·사랑의 고고학)이 크게 | 포스터가 가장 큼, 극장 느낌이 가장 강함, 휴대폰에서 넘기기 자연스러움, 구획이 "상영관 3개"처럼 또렷 | 연도·역할·감독을 가장 빨리 읽음(해외 프로그래머·세일즈). 가장 가볍고 단정함 |
| 단점·위험 | 페이지가 김. 밝은 바탕이라 어두운/밝은 포스터 인상 차가 큼 | 마우스 사용자는 가로 이동이 번거로움(버튼 필요), 구획마다 한 번에 3~4편만 보임 | PC에서 포스터가 한 번에 1장만 크게 → "포스터 위주"와 거리가 가장 멂 |
| 구현 부담(Programmy) | 중 — 칸 배치 규칙, 헤더 색 전환 | 중상 — 레일 3개의 버튼 스크립트, 키보드·주소 이동 확인 | 중 — 미리보기 스크립트, build가 감독·역할을 칸별로 출력 |

Designy 의견(참고): 사용자가 "다 마음에 안 든다"고 한 현재 구현(검정·Inter 가는 글씨·균일 그리드)과 가장 먼 것은 **A**, 영화사 첫인상이 가장 강한 것은 **B**, 해외 관계자의 실제 사용(어떤 역할로 무엇을 했는지 확인)에 가장 맞는 것은 **C**입니다. 세 안 모두 같은 데이터·같은 구획·같은 팝업이라 고른 뒤 다른 안의 부분(예: C의 역할 색 점을 A에)을 가져올 수 있습니다.

---

## 2. 세 안 공통 규칙 (Programmy 필독)

### 2-1. 팝업 고정 — 세 시안에서 화면이 지금과 똑같아야 함

- 대상: `css/player.css` 전체, `css/films.css` 160~258줄("팝업 — films 전용 문서형" 절), `js/player.js`, `partials/player-controls.html`, build가 만드는 `<dialog class="player film-player">` 안 마크업. **레이아웃·크기·색·글꼴 변경 0.**
- 사용자 결정으로 바뀌는 **내용** 2가지(모양은 그대로):
  1. ‹ › 이동 범위와 "n / N" = **누른 포스터가 속한 구획 안**(2-7). 예: Distribution 구획(맨 아래)에서 사랑의 고고학을 열면 "1 / 4", ›는 천화 → Warm After All → Han River에서 멈춤(지금처럼 끝에서 멈추는지/처음으로 도는지는 `player.js` 지금 동작 그대로). 같은 작품을 Production 구획에서 열면 "2 / 7". 같은 글자 크기·같은 자리.
  2. 정보 한 줄에 `Short Film` 항목 추가(2-7). T.A.N.K 2의 `Series`와 같은 방식 — 지금 `.fact` 항목 하나로, 구분 `·`도 같음. 위치는 러닝타임 뒤(`2022 · 25 min · South Korea · Short Film`). 세 시안 모두 같음.
- 문제: 팝업은 지금 페이지에서 물려받는 값이 있다. 시안마다 페이지 글꼴·색·포커스 링이 달라지면 팝업도 따라 바뀐다. 물려받는 것 목록(현재 `css/films.css` 기준):
  - `body`의 `font-family`(Inter 스택), `line-height: 1.6`, `-webkit-font-smoothing: antialiased`, `color`
  - 리셋 `* { margin:0; padding:0; box-sizing:border-box }`, `a { color: inherit; text-decoration: none }`, `img { display:block; max-width:100% }`
  - `:focus-visible { outline: 2px solid #fff; outline-offset: 3px }` — **A안은 페이지 포커스 링이 먹색이라 그대로 두면 팝업에서 검정 위 검정 링이 됨**
  - `.vh`(숨은 글자) 클래스
  - 토큰 `--c-text`·`--c-text-80`·`--c-text-60`·`--c-text-50`·`--c-line`·`--c-hairline`·`--c-backdrop`·`--player-max`·`--pad`·`--i-down`
- 요구: 위 값들을 팝업 쪽에 현재 값으로 고정해, 페이지 토큰이 무엇이든 팝업 계산값이 지금과 같게 한다. 방법(팝업 CSS 별도 파일 분리, `.film-player`에 토큰·글꼴 다시 선언 등)은 Programmy 참고. 페이지 시안 토큰은 `--c-*`와 **다른 접두어**(A `--a-*`, B `--b-*`, C `--x-*`)를 써서 충돌을 원천적으로 막는다.
- 글꼴: 팝업이 Inter 200·300·400·500·600을 쓰므로 **세 시안 모두 Inter 200;300;400;500;600을 계속 불러온다**(A는 작은 라벨에도 씀, B·C는 팝업 전용).
- `color-scheme`은 세 안 모두 지정하지 않는다(지금도 기본값 — 지정하면 팝업 스크롤바 모양이 바뀜).
- 참고: B·C가 한글 웹폰트(Noto Sans KR·Plex Sans KR)를 불러오면 Windows에서 팝업 한글이 Malgun Gothic 대신 웹폰트로 보일 수 있음(팝업 글꼴 스택에 'Noto Sans KR'이 있음). Mac·iPhone은 Apple SD Gothic Neo가 앞이라 변화 없음. 허용.
- **팝업 연결 약속(Programmy 참고)**: 지금 `js/films.js`는 `#grid` 하나 안의 `a.film[data-film][data-yt][data-kind]` 전체를 ‹ › 목록으로 쓰고, 제목은 링크 안 `.film-title` 글자를 읽는다. 구획이 3개가 되므로 **목록 = 누른 링크가 들어 있는 구획의 링크들**로 바꿔야 한다(방법 Programmy). 세 시안 모두 작품 칸이 `a.film`과 data 속성·안의 `.film-title`을 유지하면 팝업 내용(`fp-<id>` article)은 그대로 쓴다. "n / N"은 지금 build가 article마다 고정 글자로 넣고 있어, 구획에 따라 숫자가 달라지는 지금은 여는 순간 정해야 함(방법 Programmy).
- **선택 제안(시안에는 적용하지 않음)**: 사용자가 안을 고른 뒤 팝업 큰 제목만 그 안의 글꼴로 맞출 수 있다 — A: `.fp-title`를 Newsreader 300, B: Archivo 폭 75 굵기 500 대문자, C: 필요 없음. 색·레이아웃은 어느 안도 바꾸지 않는다. 사용자 지시 1번에 따라 시안 비교 단계에서는 팝업 모양을 손대지 않는다(Q2).

### 2-2. 첫 화면 공통 (`#intro`)

**문구 — 옛 films.html 원문 그대로(슬로건 철자만 수정).** 마크업 글자도 아래 그대로(대문자 슬로건을 CSS 변환에 맡기지 않음). 쉼표·마침표·"blockchain" 등 한 글자도 바꾸지 않는다. Marketty가 지적한 영어 표현 문제(`2026-12-01-films-copy-review.md` 2-6)는 알고 있으나 사용자 지시가 우선이다(Q5).

```
h1 (2줄):
CINÉMATOGRAPHE,
INNER VITAL MOVEMENT

p1: MereCinema has been making good films across the continents as an inner vital movement since 2014.
p2: MereCinema is going through with integrity, excellence, and love in all filmmaking.
p3: MereCinema continually tries to understand the essence of the cinematographic image and the top new technology trends, such as blockchain and AI, to make a valuable film.
p4: MereCinema hopes to share with our spectators and partners the sublime value of our life through cinematic images dressed with the various affections of human beings.
```

- 현재 첫 화면 문장(Marketty A안 "MereCinema is a Seoul-based film company — …")은 **세 안 모두 첫 화면에 없음.** meta description·og는 지금 그대로.

**배경 영상**: 지금 파일·지금 동작 그대로 — `videos/Nature_Water_2K.mp4`, 정지 이미지 `images/films/intro-still.jpg`(`poster`), PC + 움직임 줄이기 꺼짐일 때만 재생, 휴대폰(≤768)·움직임 줄이기 = 정지 이미지. `object-fit: cover`, 첫 화면 전체를 덮음(첫 화면이 길어지면 영상도 같이 길어짐 — `position:absolute; inset:0`). 덮개 값은 안마다 다름. 휴대폰에서 움직임이 필요한지는 Q1.

**높이·넘침 규칙 (세 안 같음)**
- 첫 화면 높이 `min-height: 100vh; min-height: 100svh`. **`height`로 고정하지 않는다.** 헤더(투명)는 첫 화면 위에 겹치고, 내용은 헤더 높이만큼 위 여백을 둔다.
- 첫 화면 바로 다음 요소(차기작)는 첫 화면이 끝난 뒤에 시작 → 처음 열었을 때 화면에는 물결과 소개 문구만 있다. 포스터·차기작이 아래에 걸쳐 보이게 하는 계산은 하지 않는다.
- `svh`를 쓰는 이유: 휴대폰 브라우저 주소창이 보이는 상태(처음 열었을 때)의 높이 = 화면에 실제로 보이는 높이. `100vh`만 쓰면 iPhone에서 첫 화면이 주소창 뒤로 더 길어져 문단 아래쪽이 가려진 채 시작된다.
- **4문단이 휴대폰 한 화면에 안 들어갈 때:** 글자를 자르거나, 접거나("더 보기"), 첫 화면 안에서 따로 스크롤하는 상자를 만들지 **않는다.** 첫 화면이 내용만큼 **아래로 길어지고**(물결 배경도 같이 길어짐), 사용자는 평소처럼 스크롤해 나머지 문단을 읽는다. 마지막 문단과 첫 화면 아래 여백이 지나야 차기작·포스터가 나온다. 즉 "물결 + 소개 → 스크롤 → 포스터" 순서는 화면 크기와 상관없이 지켜진다.
  - 각 안의 휴대폰 글자 크기는 **390×844(iPhone, 주소창이 보이면 실제 약 390×660)에서 4문단이 한 화면에 들어가도록** 정했다(각 안 계산 참고). 375×667(iPhone SE 등)에서는 조금 넘칠 수 있고 위 규칙대로 첫 화면이 길어진다.
  - 넘칠 때 "아래에 글이 더 있다"는 것은 문단이 화면 아래 끝에서 잘려 보이는 것으로 알 수 있다. 별도 표시 없음.
- 휴대폰 첫 화면 내용은 세로 가운데가 아니라 **위에서부터** 쌓는다(넘칠 때 위쪽이 잘리지 않게).
- **스크롤 안내**: 각 안 첫 화면 맨 아래(내용 흐름 안, 겹쳐 놓지 않음)에 `#films`로 가는 작은 글자 링크 1개(안마다 글자·모양 다름). 높이 44px 이상. 막대 애니메이션·깜박임 없음.
- 영상 위 글자 대비: 작은 글자(문단)도 4.5:1 이상 — 각 안 덮개 값으로 확보, 검수 때 가장 밝은 프레임으로 확인.

### 2-3. 확정 사항 (세 안 같음, 바꾸지 않음)
- 작품 13편(구획 3개에 카드 15개 — 2-7), 포스터 칸 비율 1000:1360(`--poster-ratio`), 포스터 위 글자·배지·아이콘 없음, 포스터 색 원본 그대로(필터 없음 — B안 호버 때 "다른 포스터 어둡게"만 상태 표시 예외).
- 역할 3종(Production / Distribution / Production Service), 영문 제목 Title Case + 한글 제목 병기.
- 차기작: Housewife Mr. YANG / 전업주부 양과장 / 이미지 `images/films/housewife-teaser-*.jpg`(16:9) / 팝업 대상 아님 / 어느 구획에도 넣지 않음(구획 위에 따로).
- 헤더: 로고(`white_logo_transparent_background_withoutslogan.png`, 높이 35px·휴대폰 28px) → `#top`. 메뉴 FILMS(#films) · CONTACT(#contact) · WATCH MC FILMS ↗(comemc.net 새 탭, 숨은 글자 "(opens in a new tab)"). 휴대폰에서도 메뉴 3개 모두 보임(☰ 없음). 메뉴 각 링크 높이 44px. 구획은 메뉴에 넣지 않음.
- 연락처 내용(`@company contact` — Address / Contact / US Office), 사무실 사진(`@partial office` 3장), 지도, ©(`@partial copyright`) 글자 그대로. 모양만 안마다 다름.
- 헤더 바탕 전환: 첫 화면 위에서는 투명. **첫 화면 아래 끝이 헤더 아래로 지나가면** 안마다 정한 바탕으로(지금의 "50px 스크롤" 기준은 A안에서 물결 위에 종이색 띠가 생기므로 바꿈 — 판단 방법 Programmy 참고). 전환 .3s ease, 움직임 줄이기면 즉시.

### 2-4. 금지 스타일 (다시 적음 — 검수 때 가장 먼저 확인)
- 박스·카드·안내·인용·표 행·메뉴 활성 상태·**목록 줄·구획 제목** 어디에도 강조선(엣지) 금지 — **위·아래·왼쪽·오른쪽 모든 방향.** `border-top/bottom/left/right`·`border-inline-*`·`border-block-*`, `box-shadow: inset` 한쪽 선 모두 금지. **이 세 시안에서는 1px이라도 한쪽 선은 쓰지 않는다**(목록 줄 구분선·구획 사이 구분선·섹션 구분선·제목 밑 막대 포함). `tools/check.py` 12번이 2px 이상을 잡지만 기준은 이 문장.
- 허용되는 선: 사방 같은 1px(각 안에 명시한 것만 — 포스터 둘레, B안 Short Film 꼬리표), 키보드 포커스 링 `outline: 2px` 사방, 글자 밑줄(`text-decoration`, 링크 표시).
- 강조·구분은 배경색, 굵은 제목, 색 점, 간격으로. **구획 사이 구분도 선이 아니라 여백(A·C) 또는 바탕 띠(B).**
- 팝업은 12-01 검수에서 금지 스타일 통과 — 모양을 손대지 않으므로 그대로.

### 2-5. 시안 공통 구조 (Programmy에게 요청)
- 시안 3개는 **같은 데이터(`data/films.json`·`company.json`), 같은 팝업(한 벌), 같은 partials(head·office·copyright·player-controls)**를 쓴다. 헤더 메뉴 마크업도 한 곳에서. 시안마다 다른 것은 페이지 CSS와 작품 칸 마크업 템플릿(각 안 "Programmy 참고")뿐.
- 파일 위치·이름·build 분기 방식은 Programmy가 정한다(배포 대상 밖). 시안을 하나 고르면 그 시안이 그대로 films.html이 되도록.
- 다른 시안으로 가는 비교용 링크는 시안 파일에만 두고 본 페이지에는 넣지 않음.

### 2-6. 접근성 공통
- 포스터 `alt=""`(같은 링크 안 제목 글자로 이름이 정해짐). C안 미리보기 액자 포스터도 `alt=""` + `aria-hidden`. 차기작 이미지 alt "Coming soon: Housewife Mr. YANG — teaser artwork"(지금 그대로).
- 구획 = `<section aria-labelledby>` + 구획 제목 `h3`(작품 영역 제목 Films가 `h2`). 화면 읽기에서 구획 이름과 편수가 들리게: 편수 숫자는 제목 안 글자(예: "Production" + 숨은 글자 ", 7 films" 또는 보이는 숫자 그대로 — Programmy).
- 대비 4.5:1 이상(각 안 표에 값). 포커스 링 2px 사방, 각 안 바탕에 맞는 색.
- 터치 44px 이상, `<html lang="en">`, 한글 `lang="ko"` 그대로.
- 움직임 줄이기(`prefers-reduced-motion: reduce`): 영상 정지 이미지, 크기·위치 변화 없음, 부드러운 스크롤 끔.
- 한글에 기울임(italic) 금지: 기울임 글꼴 안에 한글이 섞이면 `[lang="ko"] { font-style: normal; font-synthesis: none }`.

### 2-7. 작품 구획 (사용자 확정 12-02 — 세 안 같은 구조, 모양만 다름)

**구획과 순서** — 처음부터 3구획으로 나눠 보여 줌. 필터 버튼·All 버튼·접기 없음. 구획 순서 고정(위 → 아래): **Production → Production Service → Distribution**(사용자 정정 12-02).

| # | 구획 | 작품(이 순서) | 카드 수 |
|---|---|---|---|
| 1 | **Production** | Return to Seoul → Archaeology of Love → A Living Being(천화) → A Day, Seoul → Metaverse – VR → L'Enfant et le Poulpe → Bekdu: Under the Water | 7 |
| 2 | **Production Service** | Vanishing → #jesuislà – #iamhere → T.A.N.K 2 → Cities of Last Things | 4 |
| 3 | **Distribution** | Archaeology of Love → A Living Being → Warm After All → Han River | 4 |

- 사랑의 고고학·천화는 **두 구획에 모두**(Production과 Distribution, 카드 2개씩). 13편, 카드 15개.
- **A Day, Seoul 역할 = Production 하나로 변경**(사용자 12-02) — 카드·팝업 역할 줄 모두 "Production". 데이터 수정은 Programmy.
- Production 구획 순서는 전체 데이터 순서와 다름(A Day, Seoul이 천화 바로 다음, L'Enfant이 Bekdu 앞) → 구획별 순서를 데이터에 따로 두어야 함(방법 Programmy).
- 구획 제목 글자: `Production` · `Production Service` · `Distribution`(역할 표기와 같음). 각 안에서 대문자 여부는 CSS로만 바꿈. 편수(7·4·4) 표시. 작품 영역 전체 제목 `Films`(h2)는 유지(메뉴 FILMS의 도착점).
- **팝업**: 카드를 누르면 그 카드가 속한 구획의 카드들만 ‹ › 대상, "n / N"도 그 구획 기준(2-1).
- **작품 앵커(공유 주소)**: 같은 작품 카드가 둘이면 **먼저 나오는 카드(Production 구획)만** `id`를 가진다(아이디 중복 금지). `#archaeology-of-love`로 들어오면 Production 구획의 카드로 이동.
- **Short Film / Series 표시**: Metaverse – VR, L'Enfant et le Poulpe, Bekdu: Under the Water = `Short Film`. T.A.N.K 2 = `Series`(지금 팝업 정보 줄에 있는 값). 카드에서의 모양은 안마다 다름(각 안 "카드" 항목). 팝업은 세 안 같음(2-1 — 정보 줄의 한 항목). 장편은 아무 표시 없음("Feature" 표시 안 함).
- 공유 이미지(og)·구조화 데이터는 이번 시안 범위 밖(Programmy 판단 — 지금 그대로 둬도 됨).

---

## 3. A안 — Programme (에디토리얼·영화제 카탈로그형)

**콘셉트**: 영화제 카탈로그·영화 잡지의 지면. 물결 첫 화면을 지나면 따뜻한 종이색 지면이 펼쳐지고, 적갈색 로마 숫자 Ⅰ·Ⅱ·Ⅲ으로 나뉜 구획마다 대표 포스터 한 장이 크게, 나머지가 작게 비대칭으로 실린다. 포스터를 누르면 검정 팝업으로 "상영관 암전".

### 3-1. 토큰

**색**
| 토큰 | 값 | 쓰임 | 대비(종이 `#EFEBE3` 위) |
|---|---|---|---|
| `--a-paper` | `#EFEBE3` | 첫 화면 아래 페이지 바탕 | — |
| `--a-paper-2` | `#E6E1D6` | 차기작 블록 바탕, 포스터 로딩 칸 | — |
| `--a-ink` | `#141311` | 제목·본문·값 | 약 17:1 |
| `--a-ink-70` | `#4A4740` | 한글 제목, 보조 문단, `--a-paper-2` 위 라벨 | 약 8:1 |
| `--a-ink-55` | `#6B675E` | 라벨·연도·역할·© — **글자 최저 밝기**(종이 위에서만. `--a-paper-2` 위에서는 4.3:1이라 쓰지 않음) | 4.7:1 |
| `--a-accent` | `#8A2A1E` | 구획 번호 Ⅰ·Ⅱ·Ⅲ, 카드 번호, 편수, COMING SOON 라벨, 링크 호버 — 이 5곳만 | 7.3:1 |
| `--a-frame` | `rgba(20,19,17,.12)` | 포스터·차기작 이미지 둘레 1px 사방(흰 바탕 Metaverse·L'Enfant이 종이에 묻히지 않게) | — |
| 첫 화면 글자 | `#fff` / 문단 `rgba(255,255,255,.9)` | 영상 위 | 덮개 `rgba(10,9,8,.45)` |

**글꼴** — Google Fonts 한 줄:
`https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300..600;1,6..72,300..500&family=Noto+Serif+KR:wght@300;400;600&family=Inter:wght@200;300;400;500;600&display=swap`
- 세리프 스택 `--a-serif: 'Newsreader', 'Noto Serif KR', 'Apple SD Gothic Neo', serif` — 한글은 자동으로 Noto Serif KR.
- 라벨 스택 `--a-sans: 'Inter', -apple-system, 'Apple SD Gothic Neo', 'Noto Sans KR', sans-serif`.
- Newsreader는 크기별 광학 보정(opsz)이 있어 큰 제목은 날렵하게, 본문은 읽기 쉽게 자동 조정(`font-optical-sizing: auto`, 기본값).

| 쓰임 | 글꼴·굵기 | 1440 | 768 | 390 | 행간 | 자간 | 기타 |
|---|---|---|---|---|---|---|---|
| 메뉴 | Inter 500 | 12px | 12px | 11px | 1 | .14em | 대문자 |
| 슬로건 h1 | Newsreader 300 | `clamp(30px, 6vw, 88px)` → 86px | 46px | 31px | 1.0 | -.005em | 원문 대문자 |
| 첫 화면 문단 | Newsreader 400 | 18px | 16px | 15px | 1.55 | 0 | 문단 사이 14px(390 12px) |
| 스크롤 안내 "Films ↓" | Inter 500 | 11px | 11px | 11px | 1 | .16em | 대문자, 흰색 .8 |
| 작품 영역 제목 Films (h2)·Contact | Newsreader 300 **기울임** | `clamp(56px, 7vw, 112px)` → 101px | 56px | 44px | .95 | -.02em | 원문 |
| 전체 편수 "13" | Inter 500 | 12px | 12px | 11px | 1 | .08em | `--a-accent`, 제목 오른쪽 위(위첨자 자리) |
| 구획 번호 Ⅰ·Ⅱ·Ⅲ | Newsreader 400 기울임 | 22px | 20px | 18px | 1 | 0 | `--a-accent`, 장식(`aria-hidden`) |
| 구획 제목 (h3) | Newsreader 300 | `clamp(32px, 3.2vw, 46px)` → 46px | 36px | 30px | 1.05 | -.015em | 원문 |
| 구획 편수 "7" | Inter 500 | 12px | 12px | 11px | 1 | .08em | `--a-accent`, 구획 제목 오른쪽 위 |
| 카드 번호 01~ | Newsreader 400 기울임 | 18px | 16px | 14px | 1 | 0 | `--a-accent`, **구획마다 01부터**(CSS 카운터 `decimal-leading-zero`, 구획에서 다시 시작) |
| 카드 영문 제목 — 큰 칸 | Newsreader 400 | 30px | 22px | 17px | 1.12 | -.01em | 최대 2줄 |
| 카드 영문 제목 — 작은 칸 | Newsreader 400 | 22px | 22px | 17px | 1.15 | -.005em | 최대 2줄 |
| 카드 한글 제목 | Noto Serif KR 400 | 15px | 14px | 13px | 1.45 | 0 | `--a-ink-70`, 1줄(…) |
| 카드 정보 줄 | Inter 500 | 11px | 11px | 10px | 1.5 | .12em | 대문자, `--a-ink-55`, 줄바꿈 허용 |
| COMING SOON | Inter 500 | 11px | 11px | 10px | 1.4 | .16em | 대문자, `--a-accent` |
| 차기작 영문 제목 | Newsreader 300 | 48px | 40px | 30px | 1.05 | -.015em | |
| 차기작 한글 제목 | Noto Serif KR 400 | 18px | 17px | 15px | 1.5 | 0 | `--a-ink-70` |
| 회사 개요 첫 단락 | Newsreader 300 | `clamp(22px, 2.6vw, 38px)` → 37px | 28px | 22px | 1.3 | -.01em | `--a-ink` |
| 회사 개요 둘째 단락 | Newsreader 400 기울임 | 19px | 18px | 16px | 1.55 | 0 | `--a-ink-70` |
| 연락처 라벨 | Inter 500 | 11px | 11px | 10px | 1.4 | .14em | 대문자 `--a-ink-55` |
| 연락처 값 | Newsreader 400 | 20px | 19px | 17px | 1.5 | 0 | |
| © | Inter 400 | 12px | 12px | 12px | 1.6 | 0 | `--a-ink-55` |

**간격·격자**
| 토큰 | >1024 | 769~1024 | 600~768 | ≤599 |
|---|---|---|---|---|
| `--a-container` | 1400px | 1400px | — | — |
| `--a-pad` | 40px | 32px | 24px | 16px |
| 격자 | 12칸, 사이 24px | 12칸, 사이 20px | 2열, 사이 24px | 2열, 사이 12px |
| `--a-section-y`(큰 섹션 위아래) | 128px | 112px | 88px | 72px |
| 구획 사이 | 160px | 144px | 112px | 88px |
| 구획 제목 아래 | 48px | 40px | 32px | 28px |
| 카드 줄 사이(세로) | 64px | 56px | 40px | 32px |
| `--a-nav-h` | 80px | 80px | 64px | 64px |

1440 계산: 내용 폭 1320, 1칸 88px. 5칸 = 536px(포스터 536×729), 3칸 = 312px(312×424).
모서리 0, 그림자 없음.

### 3-2. 섹션별 레이아웃

**화면 그림 — 1440×900**
```
┌──────────────────────────────────────────────────────────────────────┐
│ [MC]                                    FILMS   CONTACT   WATCH MC FILMS ↗│ 투명(물결 위)
│                                                                      │
│ CINÉMATOGRAPHE,                                                       │ Newsreader 300 86px
│ INNER VITAL MOVEMENT                                                  │ 왼쪽 정렬
│                                                                      │
│                                         MereCinema has been making … │ 7~11칸, 18px
│ FILMS ↓                                 MereCinema is going through …│ 4문단
│                                         MereCinema continually …     │
│                                         MereCinema hopes to share …  │ 아래 64px
└──────────────────────────────────────────────────────────────────────┘ ← 100svh
┌ 종이 #E6E1D6 ─────────────────────────────────────────────────────────┐
│ [차기작 이미지 480×270]     COMING SOON                                  │ 위아래 48px
│                           Housewife Mr. YANG   (Newsreader 48)        │
│                           전업주부 양과장                                │
└──────────────────────────────────────────────────────────────────────┘
┌ 종이 #EFEBE3 ─────────────────────────────────────────────────────────┐
│ Films¹³                                                               │ 기울임 101px
│                                                                      │
│ Ⅰ  Production⁷                                                        │ 구획 제목 46px
│ ┌─────────────┐      ┌──────┐   ┌──────┐                              │
│ │             │      │ 02   │   │      │ ← 오른쪽 열 64px 아래             │
│ │ 01 큰 칸     │      └──────┘   │ 03   │                              │
│ │ 536×729     │      ┌──────┐   └──────┘                              │
│ │ Return to   │      │ 04   │   ┌──────┐                              │
│ │ Seoul       │      └──────┘   │ 05   │                              │
│ └─────────────┘                 └──────┘                              │
│ ┌──────┐ ┌──────┐                                                     │ 6·7번 다음 줄
│ │ 06   │ │ 07   │                                                     │
│ └──────┘ └──────┘                                                     │
│                         (여백 160px, 선 없음)                             │
│ Ⅱ  Production Service⁴                                                │
│ ┌──────┐ ┌──────┐            ┌─────────────┐                          │ 큰 칸 오른쪽
│ │ 02   │ │ 03   │            │ 01 큰 칸     │                          │
│ └──────┘ └──────┘            │ Vanishing   │                          │
│ ┌──────┐                     │             │                          │
│ │ 04   │                     └─────────────┘                          │
│ └──────┘                                                              │
│ Ⅲ  Distribution⁴   (큰 칸 왼쪽 — Archaeology of Love)                    │
├──────────────────────────────────────────────────────────────────────┤
│ MERECINEMA (라벨)                                                      │ 회사 개요
│        MereCinema (맑은시네마) is a film company based in Seoul. …      │ 3~10칸, 37px
│        Films we have worked on have screened at Cannes, …             │ 기울임 19px
├──────────────────────────────────────────────────────────────────────┤
│ Contact                                                               │
│ ADDRESS              CONTACT              US OFFICE                   │
│ 288 Digital-ro …     +82 70 4177 0224     372 Bellver …               │ Newsreader 20
│ ┌──────────────────┐ ┌───────┐                                        │ 사진 엇갈림
│ │ 사무실 1 (6칸)     │ │ 2(3칸) │ ┌───────┐                              │
│ └──────────────────┘ └───────┘ │ 3(3칸) │                              │
│                                └───────┘                              │
│ [ 흑백 지도 전체 폭 420px ]                                               │
│ © 2026 MereCinema, Inc. All rights reserved.                          │
└──────────────────────────────────────────────────────────────────────┘
```

**화면 그림 — 390×844**
```
┌──────────────────────────┐
│[MC]  FILMS CONTACT WATCH…↗│ 64px
│ CINÉMATOGRAPHE,          │ 31px, 3줄로 꺾일 수 있음
│ INNER VITAL              │
│ MOVEMENT                 │
│ MereCinema has been …    │ 15px / 1.55, 왼쪽 정렬
│ … 4문단 …                 │
│ FILMS ↓                  │
└──────────────────────────┘ ← 100svh(넘치면 길어짐)
│ [차기작 358×201]          │ 종이-2
│ COMING SOON              │
│ Housewife Mr. YANG       │
│ 전업주부 양과장            │
│ Films¹³                  │
│ Ⅰ Production⁷            │
│ ┌─────┐                  │ 2열, 오른쪽 열 48px 아래
│ │ 01  │ ┌─────┐          │
│ └─────┘ │ 02  │          │
│ 01 Return└─────┘          │
│ …                        │
│ Ⅱ Production Service⁴    │
│ … Ⅲ Distribution⁴        │
```

**첫 화면 (`#intro`)**
- >1024: 12칸 격자, 내용은 화면 **아래쪽에 붙임**(`align-content: end`, 아래 여백 64px). 슬로건 1~12칸(1440에서 "INNER VITAL MOVEMENT" 약 1,170px로 한 줄), 슬로건 아래 56px 뒤 다음 줄: 왼쪽 1~4칸에 스크롤 안내 "Films ↓"(문단 마지막 줄과 아래선 맞춤), 오른쪽 **7~11칸**(약 560px, 한 줄 약 70자)에 4문단.
- 769~1024: 같은 배치, 문단 6~12칸.
- ≤768: 한 단, 위에서부터: `nav-h + 32px` → 슬로건 → 32px → 문단 → 32px → 안내.
- 390 계산: 슬로건 3줄 약 95px + 32 + 문단 약 13줄 × 23px + 문단 사이 36 = 약 335 + 32 + 안내 44 + 위 96 + 아래 24 = **약 658px** → 390×660에 들어감. 넘치면 2-2 규칙.
- 덮개 `rgba(10,9,8,.45)`.

**차기작 (`#next`)**
- 바탕 `--a-paper-2`, 위아래 48px(≤768 40px). >768: 이미지 폭 480px 고정(1~5칸 안, 남는 폭은 여백), 글자 7~12칸 세로 가운데. 라벨 → 8px → 영문 → 8px → 한글.
- ≤768: 이미지 전체 폭(16:9) → 20px → 글자. 1440 블록 높이 약 366px → 한 화면 스크롤하면 Films 제목과 Production 구획 제목, 첫 포스터 위쪽이 보임.
- 이미지 둘레 `--a-frame` 1px 사방.

**작품 (`#films`) — 구획 3개**
- 위 `--a-section-y`, Films 제목 아래 64px(≤768 40px) → 첫 구획.
- **구획 머리**: 한 줄에 `Ⅰ`(구획 번호) + 16px + 구획 제목 + 편수(위첨자 자리). 아래 `구획 제목 아래` 간격. 구획 사이는 `구획 사이` 여백만 — **선·배경 변화 없음**(종이 한 장이 이어지는 지면).
- **구획 안 배치 >768** — 첫 작품이 큰 칸, 나머지 작은 칸. 큰 칸 위치가 구획마다 좌우 번갈아(Production 왼쪽 · Production Service 오른쪽 · Distribution 왼쪽):

  | 구획 안 순서 | 큰 칸 왼쪽 구획 | 큰 칸 오른쪽 구획 |
  |---|---|---|
  | 1번 | 큰 칸 1/span 5, 행 1/span 2 | 큰 칸 8/span 5, 행 1/span 2 |
  | 2·4번 | 작은 칸 7/span 3 | 작은 칸 1/span 3 |
  | 3·5번 | 작은 칸 10/span 3, **위 여백 64px**(엇갈림) | 작은 칸 4/span 3, 위 여백 64px |
  | 6번 이후 | 작은 칸 4개씩 한 줄: 1·4·7·10/span 3 | 같음 |

  - 결과: Production(7) = 왼쪽 큰 칸 + 오른쪽 작은 칸 2×2 + 다음 줄 작은 칸 2개(왼쪽부터 — 6·7번 = L'Enfant et le Poulpe·Bekdu). Production Service(4) = 오른쪽 큰 칸 + 왼쪽 작은 칸 2 + 1. Distribution(4) = 왼쪽 큰 칸 + 오른쪽 작은 칸 2 + 1.
  - 큰 칸 = Return to Seoul · Vanishing · Archaeology of Love(각 구획 첫 작품). 사랑의 고고학은 Production에서 작은 칸(2번), Distribution에서 큰 칸 — 같은 포스터가 두 크기로 나와 반복이 덜 눈에 띔.
  - 769~1024: 같은 규칙, 엇갈림 48px.
- **600~768**: 2열 같은 크기, 구획 첫 작품만 2열 전체(큰 칸), 이후 짝수 번째 위 여백 48px. **≤599**: 큰 칸 없이 2열, **오른쪽 열 칸 위 여백 48px**(지그재그), 줄 사이 32px.
- **카드**: 포스터(1000:1360, 둘레 `--a-frame` 1px 사방) → 16px(≤768 10px) → 한 줄에 `번호` + 12px + `영문 제목` → 4px → 한글 제목 → 8px → 정보 줄.
  - 정보 줄 = `연도 · 역할`(build의 지금 `.film-meta` 문자열 그대로 — 두 역할 작품은 두 구획 모두 "Production, Distribution") + **Short Film·Series는 끝에 한 항목**: `2022 · Production · Short Film`, `2017 · Production Service · Series`. 같은 글자 모양(대문자 Inter 500), 같은 구분 `·`. 잡지 데이터 줄처럼 표시 — 별도 배지 없음.
- T.A.N.K 2 포스터 대체 칸: 바탕 `--a-paper-2`, 가운데 영문 Newsreader 300 기울임 28px `--a-ink` + 한글 Noto Serif KR 13px `--a-ink-70`.
- 1440 길이: Production 약 1,760 + Production Service 약 1,180 + Distribution 약 1,180 + 구획 머리 3 × 약 100 + 구획 사이 2 × 160 + Films 제목 약 165 ≈ **5,000px**.

**ABOUT → 회사 개요 (`#about` 유지, 메뉴에는 없음)**
- 옛 4문단은 첫 화면에 있으므로, 여기에는 **Marketty ABOUT 1·2문단**(사실 정보)만 둔다:
  - 1: "MereCinema (맑은시네마) is a film company based in Seoul. Since 2014 we have produced and distributed feature and short films in Korea and with partners abroad, and provided production services for international productions."
  - 2: "Films we have worked on have screened at Cannes, Toronto, Busan, Jeonju and Göteborg."
  - Marketty 3문단(For us, cinema is an inner vital movement …)은 첫 화면 원문과 뜻이 겹쳐 **쓰지 않음.**
- 배치: 라벨 "MereCinema"(Inter 11px 대문자 `--a-ink-55`, 1~2칸) / 1문단 3~10칸 큰 세리프 / 24px 뒤 2문단 3~9칸 기울임. ≤768 한 단.
- 2문단 영화제 이름은 Marketty 메모대로 영화제 범위 확정 후 다시 확인(Q4).

**CONTACT (`#contact`) + 푸터**
- 제목 "Contact"(Films 제목 모양) 아래 56px. 연락처 3칸: 1~4 / 5~8 / 9~12칸, 라벨 → 8px → 값.
- 전화·이메일 링크: **항상 밑줄 1px**(`text-underline-offset: 4px`), 호버 글자 `--a-accent`. ≤768 터치 영역은 지금처럼 위아래 투명 확장.
- 사무실 사진(공용 partial 마크업 그대로, 스타일만): >768 1번 1/span 6(위 여백 0), 2번 7/span 3(위 96px), 3번 10/span 3(위 192px), 모두 4:3. 600~768 1번 전체 폭 + 2·3번 2열. ≤599 1열. 연락처 아래 64px.
- 지도: 사진 아래 64px, 전체 폭, 높이 420px(≤768 300px), `filter: grayscale(1) contrast(.95)`.
- ©: 지도 아래 72px(≤768 48px), 아래 여백 48px.

**헤더**
- 첫 화면 위: 투명, 로고·메뉴 흰색.
- 첫 화면을 지난 뒤: 바탕 `rgba(239,235,227,.94)` + `backdrop-filter: blur(8px)`, 메뉴 `--a-ink`, 로고 이미지 `filter: invert(1)`(흰 로고 → 검정. 로고 파일이 흰색 하나뿐이라 — 검정 로고 파일이 생기면 교체). 선 없음.
- 메뉴 호버: 글자 `--a-accent`. 메뉴 사이 40px(≤768 16px, ≤360 12px).

### 3-3. 포스터 호버·포커스·누름
| 상태 | 모양 | 속도 | 움직임 줄이기 |
|---|---|---|---|
| 호버(`hover: hover`만) | 포스터 `translateY(-6px)`(그림자 없음) + 영문 제목 밑줄 1px(offset 4px) | .35s `cubic-bezier(.2,.6,.2,1)` | 위치 변화 없음, 밑줄만 |
| 포커스 | 카드 전체(포스터 + 글) `outline: 2px solid #141311; outline-offset: 6px` | — | 같음 |
| 누름 | 포스터 `opacity: .85` | 즉시 | 같음 |
| 포스터 로딩 | 칸 바탕 `--a-paper-2` | — | — |

### 3-4. 팝업과의 연결
- 카드 클릭 → 지금 팝업 그대로(검정 전체 화면, 2-1). ‹ ›는 그 구획 안(예: Distribution에서 연 천화 → 2 / 4). 종이 → 검정 전환이 "상영관 암전"처럼 보이는 것이 이 안의 의도.
- 팝업 안 포커스 링이 먹색으로 바뀌지 않도록 2-1의 고정이 특히 중요(A안만 페이지 포커스 링이 어두움).

### 3-5. 에셋
- 포스터 `sizes`: 큰 칸 `(max-width: 599px) calc(50vw - 22px), (max-width: 768px) calc(100vw - 48px), (max-width: 1024px) 40vw, 536px` / 작은 칸 `(max-width: 599px) calc(50vw - 22px), (max-width: 768px) calc(50vw - 36px), (max-width: 1024px) 24vw, 312px`. 파일은 지금 400·800·1000w. **모두 `loading="lazy"`**(첫 화면에 포스터 없음). 두 구획에 나오는 포스터는 같은 파일이라 한 번만 받음.
- 차기작 `sizes="(max-width: 768px) calc(100vw - 32px), 480px"`(640·1280w).
- 새 파일 없음.

### 3-6. A안 금지 사항
- 한쪽 선(구획 사이 가로줄·제목 밑 막대·목록 줄 선) — 잡지 느낌을 위해 넣고 싶어지는 1px 가로줄 포함 금지. 구획 구분은 여백과 로마 숫자로.
- 순백 `#fff` 페이지 바탕(종이색만), 포인트 색 2개 이상, 포스터 기울이기·회전·겹치기, 포스터 위 글자·배지, 장식용 큰 첫 글자(드롭캡), 패럴랙스, 스크롤 등장 애니메이션.
- 한글 기울임(2-6), 첫 화면 문구 변경.

---

## 4. B안 — Screen (포스터 몰입형·상영관)

**콘셉트**: 극장 로비와 상영관. 첫 화면은 극장 타이틀 카드처럼 아주 크고 좁은 대문자, 아래는 검정으로 사라진다. 작품은 구획마다 하나씩, 화면 높이 62%짜리 포스터가 가로로 이어지는 레일 3줄 — "상영관 세 개". 구획은 바탕 띠가 번갈아 바뀌어 나뉜다. 글자는 작고 좁은 산세리프(극장 간판·포스터 빌링 블록), 포스터가 화면의 주인공.

### 4-1. 토큰

**색**
| 토큰 | 값 | 쓰임 | 대비(검정 위) |
|---|---|---|---|
| `--b-bg` | `#000` | 페이지 바탕, Production·Distribution 구획 띠 | — |
| `--b-surface` | `#0B0B0B` | 차기작 띠, **Production Service 구획 띠**(가운데 구획) | — |
| `--b-text` | `#F4F1EA` | 제목·본문(필름 프린트의 따뜻한 흰색) | 약 19:1 |
| `--b-text-70` | `rgba(244,241,234,.7)` | 한글 제목, 문단 보조 | 약 9.6:1 |
| `--b-text-50` | `rgba(244,241,234,.5)` | 라벨·연도·역할·© — 최저 | 약 4.9:1(`#0B0B0B` 위 4.6:1) |
| `--b-accent` | `#E3A948` | COMING SOON 라벨, 구획 편수 숫자 — 이 2곳만(극장 비상등·간판 전구 색) | 약 10:1 |
| `--b-frame` | `rgba(255,255,255,.08)` | 포스터 둘레 1px 사방(어두운 포스터 윤곽) | — |
| `--b-tag` | `rgba(244,241,234,.35)` | Short Film·Series 꼬리표 1px 사방 테두리 | — |
| `--b-btn` / 호버 | `rgba(255,255,255,.08)` / `.16` | 레일 ‹ › 원 버튼 바탕(팝업 버튼과 같은 말투) | — |
| 첫 화면 덮개 | `rgba(0,0,0,.5)` + 아래 25% 구간 `linear-gradient(to bottom, transparent, #000)` | 물결이 아래에서 검정으로 사라짐(선 아님) | — |

**글꼴** — Google Fonts 한 줄:
`https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..700&family=Noto+Sans+KR:wght@300;400;500&family=Inter:wght@200;300;400;500;600&display=swap`
- `--b-sans: 'Archivo', 'Noto Sans KR', 'Apple SD Gothic Neo', sans-serif`. 폭은 `font-stretch`로: 62.5%(아주 좁게) / 75%(좁게) / 100%(보통).

| 쓰임 | 글꼴·폭·굵기 | 1440 | 768 | 390 | 행간 | 자간 | 기타 |
|---|---|---|---|---|---|---|---|
| 메뉴 | Archivo 100% 500 | 12px | 12px | 11px | 1 | .2em | 대문자 |
| 슬로건 h1 | Archivo **62.5%** 500 | `clamp(44px, 9vw, 140px)` → 130px | 69px | 47px | .92 | .005em | 가운데(≤599 왼쪽) |
| 첫 화면 문단 | Archivo 100% 300 | 17px | 16px | 15px | 1.65(390 1.55) | 0 | `rgba(244,241,234,.86)`, 최대 58ch, 가운데(≤599 왼쪽) |
| 스크롤 안내 "SCROLL" | Archivo 100% 500 | 11px | 11px | 11px | 1 | .3em | `--b-text-70` |
| 작품 영역 제목 FILMS (h2) | Archivo 100% 500 | 12px | 12px | 11px | 1 | .3em | 대문자 `--b-text-50` — **작은 라벨**(큰 제목은 구획 제목이 맡음) |
| 구획 제목 (h3) | Archivo 62.5% 600 | `clamp(32px, 3vw, 44px)` → 43px | 36px | 32px | 1 | .01em | 대문자 |
| 구획 편수 "07" | Archivo 75% 600 | 같은 크기의 절반(22px) | 18px | 16px | 1 | .04em | `--b-accent`, 두 자리(07·04·04), 제목 오른쪽 12px |
| 섹션 제목 CONTACT | Archivo 62.5% 600 | 56px | 40px | 36px | 1 | .01em | 대문자 |
| 카드 영문 제목 | Archivo **75%** 600 | 20px | 18px | 16px | 1.1 | .01em | 대문자(CSS), 최대 2줄 |
| 카드 한글 제목 | Noto Sans KR 400 | 14px | 13px | 13px | 1.45 | 0 | `--b-text-70`, 1줄(…) |
| 카드 연도 · 역할 | Archivo 100% 500 | 11px | 11px | 10px | 1.5 | .16em | 대문자 `--b-text-50` |
| Short Film·Series 꼬리표 | Archivo 100% 600 | 9px | 9px | 9px | 1 | .2em | 대문자 `--b-text-70` |
| COMING SOON | Archivo 100% 600 | 11px | 11px | 10px | 1.4 | .22em | `--b-accent` |
| 차기작 영문 | Archivo 75% 600 | 26px | 22px | 18px | 1.1 | .01em | 대문자 |
| 차기작 한글 | Noto Sans KR 400 | 15px | 14px | 13px | 1.4 | 0 | `--b-text-70` |
| 연락처 라벨 | Archivo 100% 500 | 11px | 11px | 10px | 1.4 | .22em | 대문자 `--b-text-50` |
| 연락처 값 | Archivo 100% 300 | 20px | 18px | 17px | 1.55 | 0 | |
| © | Archivo 100% 400 | 12px | 12px | 12px | 1.6 | .04em | `--b-text-50` |

**간격**
| 토큰 | >1024 | 769~1024 | 600~768 | ≤599 |
|---|---|---|---|---|
| `--b-pad`(레일 시작선 = 제목 왼쪽 선) | 48px | 32px | 24px | 16px |
| `--b-section-y`(차기작·Contact 등) | 112px | 96px | 80px | 72px |
| 구획 띠 안 위아래 | 72px | 64px | 56px | 48px |
| 구획 제목 줄 아래 | 28px | 24px | 20px | 16px |
| `--b-poster-h`(레일 포스터 높이) | `clamp(360px, 62svh, 600px)` → 1440×900에서 558px(폭 410) | 같음 → 1024×768에서 476px(폭 350) | 폭 기준 `44vw`(768 → 338×460) | 폭 기준 `72vw`(390 → 281×382) |
| 레일 칸 사이 | 24px | 20px | 16px | 12px |
| `--b-nav-h` | 80px | 80px | 64px | 64px |

레일과 구획 띠 바탕만 화면 양끝까지(풀블리드). 나머지 내용은 최대 폭 1440 안, 좌우 `--b-pad`. 모서리 0(레일 버튼·스크롤 막대만 원형).

### 4-2. 섹션별 레이아웃

**화면 그림 — 1440×900**
```
┌──────────────────────────────────────────────────────────────────────┐
│ [MC]                                    FILMS   CONTACT   WATCH MC FILMS ↗│
│                  CINÉMATOGRAPHE,                                      │ Archivo 62.5% 130px
│              INNER VITAL MOVEMENT                                     │ 가운데
│        MereCinema has been making good films across the continents … │ 17px 가운데 58ch
│        … 4문단 …                                                       │
│                              SCROLL                                  │
│▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒ 물결이 검정으로 사라짐 ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒│
└──────────────────────────────────────────────────────────────────────┘ ← 100svh
│ [▭ 144×81]  COMING SOON   HOUSEWIFE MR. YANG   전업주부 양과장           │ 띠 #0B0B0B 약 129
├ #000 ────────────────────────────────────────────────────────────────┤
│ FILMS (작은 라벨)                                                       │
│ PRODUCTION 07                                               (‹) (›)   │ 구획 제목 43px
│ ┌────────┐ ┌────────┐ ┌────────┐ ┌────│                               │
│ │ 410×558│ │        │ │        │ │    │ → 화면 끝까지, 가로로 넘김          │
│ └────────┘ └────────┘ └────────┘ └────│                               │
│ RETURN TO   ARCHAEOLOGY  A LIVING   META…                             │
│ SEOUL       OF LOVE      BEING                                        │
│ 리턴 투 서울  사랑의 고고학  천화(遷化)                                      │
│ 2022 · PRODUCTION …                     2022 · PRODUCTION             │
│                                         [SHORT FILM] ← 1px 사방 꼬리표   │
│ ═══ 스크롤 막대 ═══                                                     │
├ #0B0B0B ─────────────────────────────────────────────────────────────┤ 바탕 띠만 바뀜(선 아님)
│ PRODUCTION SERVICE 04                                       (‹) (›)   │
│ [Vanishing][#jesuislà][T.A.N.K 2][Cities o│                            │
├ #000 ────────────────────────────────────────────────────────────────┤
│ DISTRIBUTION 04                                             (‹) (›)   │
│ [사랑의 고고학][천화][Warm After All][Han Ri│                            │
├──────────────────────────────────────────────────────────────────────┤
│                              CONTACT                                  │ 엔드 크레딧처럼 가운데
│                     ADDRESS / CONTACT / US OFFICE (세로)                │
│ [사무실1][사무실2][사무실3]  ← 틈 없이 화면 끝까지                             │
│ [ 어두운 지도 전체 폭 400px ]                                              │
│                  © 2026 MereCinema, Inc. …                            │
└──────────────────────────────────────────────────────────────────────┘
```

**화면 그림 — 390×844**
```
┌──────────────────────────┐
│[MC]  FILMS CONTACT WATCH…↗│
│ CINÉMATOGRAPHE,          │ 47px 좁은 대문자, 왼쪽
│ INNER VITAL              │
│ MOVEMENT                 │
│ MereCinema has been …    │ 15px 왼쪽
│ … 4문단 … / SCROLL        │
└──────────────────────────┘
│[▭] COMING SOON           │ 띠
│    HOUSEWIFE MR. YANG    │
│ FILMS                    │
│ PRODUCTION 07            │
│ ┌──────────┐ ┌──         │ 281×382 + 다음 칸 약 4분의 1
│ └──────────┘ └──         │ 손가락으로 밀기
│ RETURN TO SEOUL          │
│▓ PRODUCTION SERVICE 04 ▓▓│ #0B0B0B 띠
│ …                        │
```

**첫 화면 (`#intro`)**
- >599: 내용 가로·세로 가운데(`place-content: center`), 위 여백 `nav-h`. 슬로건 → 40px(≤768 24px) → 문단(최대 58ch, 가운데 정렬, 문단 사이 12px) → 40px → SCROLL.
- ≤599: 위에서부터(`nav-h + 24px`), 모두 **왼쪽 정렬**(가운데 정렬 긴 문단은 휴대폰에서 읽기 어려움).
- 390 계산: 슬로건 3줄 약 130px + 24 + 문단 약 13줄 × 23px + 36 = 약 335 + 24 + 안내 44 + 위 88 + 아래 24 = **약 669px** → 390×660에서 SCROLL 안내 일부가 걸칠 수 있음. 넘치면 2-2 규칙(문단은 모두 화면 안). Programmy 캡처로 확인해 SCROLL까지 들어가지 않으면 ≤599 슬로건을 `clamp(40px, 11vw, 47px)`로 한 단계 줄임.
- 아래 25% 구간은 검정 그라데이션 → 차기작 띠와 이어짐.

**차기작 (`#next`)** — 얇은 한 줄 띠
- 바탕 `--b-surface`, 위아래 24px. 한 줄 가로 배치(세로 가운데): 이미지 144×81 → 24px → COMING SOON → 24px → 영문 → 16px → 한글. ≤768: 이미지 112×63, 오른쪽에 라벨 / 영문 / 한글 3줄.
- 띠 높이 1440 약 129px → 한 화면 스크롤하면 Production 구획 제목과 포스터 대부분이 보임.

**작품 (`#films`) — 구획마다 가로 레일**
- `#films` 안에 구획 3개를 띠로 쌓음. 바탕(위 → 아래): Production `--b-bg` · Production Service `--b-surface` · Distribution `--b-bg`. 띠 사이 선 없음, 바탕만 바뀜. 작품 영역 제목 FILMS는 Production 띠 맨 위 작은 라벨(아래 16px).
- **구획 제목 줄**: 왼쪽 구획 제목 + 12px + 편수(호박색 두 자리), 오른쪽 ‹ › 버튼(48px 원, 사이 8px). 아래 `구획 제목 줄 아래` 간격.
- **레일** = 구획마다 `ul` 하나: 가로 한 줄(`display:flex`), `overflow-x: auto`, `scroll-snap-type: x proximity`, 각 칸 `scroll-snap-align: start`. 왼쪽·오른쪽 안쪽 여백 = `--b-pad`(첫 포스터가 구획 제목과 같은 선), `scroll-padding-inline: var(--b-pad)`. 위 4px·아래 24px 안쪽 여백(포커스 링이 잘리지 않게).
- **칸**: >768 포스터 높이 `--b-poster-h`, 폭 = 높이 × 1000/1360. ≤768 폭 고정(44vw / 72vw). 포스터 → 14px → 영문 → 6px → 한글 → 6px → 연도 · 역할 → (해당 작품만) 8px → 꼬리표. 글자 폭 = 포스터 폭.
- **Short Film·Series 꼬리표**: 정보 줄 아래 한 줄, `display:inline-block`, 높이 20px, 좌우 6px, `border: 1px solid var(--b-tag)`(사방 같음), 모서리 0, 글자 `SHORT FILM` / `SERIES`. 극장 상영 등급 표시 같은 작은 사각 꼬리표. 포스터 위에는 두지 않음.
- 스크롤 막대: 보이게 둠(`scrollbar-width: thin; scrollbar-color: rgba(244,241,234,.3) transparent`) — 마우스 사용자에게 "옆으로 더 있음"을 알림.
- ‹ › 버튼(>768만): 누르면 그 레일을 "보이는 칸 수 − 1"칸만큼 부드럽게 이동(움직임 줄이기면 즉시). 처음이면 ‹ 흐리게(opacity .3, `disabled`), 끝이면 ›. 레일이 넘치지 않으면(넓은 화면의 4편 구획 등) 두 버튼 모두 숨김. `aria-controls`=그 레일, 이름 "Previous films — Production" 식. ≤768은 버튼 숨김(손가락으로 밀기).
- 1440에서 한 번에 약 3.4편 보임(4번째가 잘려 옆에 더 있음을 알림). 4편 구획도 1440에서는 조금 넘침(4 × 410 + 72 = 1,712px).
- 키보드: Tab으로 다음 칸에 초점이 가면 브라우저가 레일을 자동으로 옮김. 공유 주소 `#vanishing`으로 들어오면 그 구획까지 내려오고 레일도 그 칸까지 옮겨져야 함 — 브라우저 기본 동작으로 안 되면 Programmy 참고.
- T.A.N.K 2 포스터 대체 칸: 같은 크기, 바탕 `#161616`, 가운데 영문 Archivo 62.5% 600 대문자 32px + 한글 13px `--b-text-70`. (Production Service 띠가 `#0B0B0B`라 그보다 한 단계 밝게 — 칸 모양이 보이게.)
- 세로 높이(1440): 구획 하나 = 위 72 + 제목 43 + 28 + 포스터 558 + 글 약 90(꼬리표 있으면 +28) + 막대 24 + 아래 72 ≈ 890px → 3구획 약 **2,650px**.

**ABOUT — 없앰**
- `#about` 섹션을 두지 않는다. 회사 소개는 첫 화면 원문 4문단이 전부.
- Marketty ABOUT 제안문 1~3문단은 **이 안의 페이지에 쓰지 않는다**(문서에는 남음, meta description·og는 지금 그대로라 사실 정보는 검색·공유 미리보기에 이미 있음).
- 이유: 포스터 → 연락처로 바로 이어지는 극장형 흐름. 글 섹션이 끼면 몰입이 끊김.

**CONTACT (`#contact`) + 푸터 — 엔드 크레딧**
- 위 `--b-section-y`, 모두 가운데 정렬. 제목 CONTACT → 48px → 연락처 3묶음을 **세로로**(라벨 → 8px → 값, 묶음 사이 32px). 값의 줄바꿈은 데이터 그대로.
- 링크: 밑줄 없음, 호버 밑줄 1px(offset 4px). ≤768 터치 확장 지금과 같음.
- 사무실 사진: 연락처 아래 80px, **화면 전체 폭 한 띠에 3장 틈 없이**(각 1/3, 4:3, 1440에서 480×360). ≤599 1열 세로로 틈 없이.
- 지도: 사진 바로 아래(틈 0), 전체 폭, 높이 400px(≤768 280px), 어둡게 `filter: grayscale(1) invert(.92) contrast(.9)`.
- ©: 지도 아래 56px, 가운데, 아래 48px.

**헤더**
- 첫 화면 위 투명 → 지난 뒤 `rgba(0,0,0,.85)` + `blur(12px)`. 메뉴 `--b-text`, 호버 `--b-accent`. 선 없음.

### 4-3. 포스터 호버·포커스·누름 — "스포트라이트"
| 상태 | 모양 | 속도 | 움직임 줄이기 |
|---|---|---|---|
| 호버(`hover: hover`만) | 올린 칸은 그대로, **같은 레일의 다른 포스터는 `brightness(.4)`** + 올린 칸 영문 제목 밑줄 1px. 크기 변화 없음. 다른 구획 레일은 영향 없음 | .35s ease | 즉시(밝기만) |
| 포커스(키보드) | 같은 스포트라이트(`:focus-visible` 기준) + 카드 전체 `outline: 2px solid #F4F1EA; outline-offset: 4px` | — | 같음 |
| 누름 | 포스터 `brightness(.8)` | 즉시 | 같음 |
| 포스터 로딩 | 칸 바탕 `#111` | — | — |
- 방법 참고: `ul:has(a.film:hover) a.film:not(:hover) img { filter: brightness(.4) }` 식(Programmy 판단). 레일 밖으로 마우스가 나가면 모두 원래 밝기.

### 4-4. 팝업과의 연결
- 카드 클릭 → 지금 팝업 그대로. ‹ ›는 그 레일(구획) 안. 페이지와 팝업이 모두 검정이라 가장 자연스럽게 이어짐.
- 팝업에서 ‹ ›로 다른 작품으로 옮긴 뒤 닫으면 초점은 `player.js` 지금 동작대로. 레일 위치가 그 작품과 다를 수 있음 — 그대로 허용(레일 자동 이동 없음).

### 4-5. 에셋
- 포스터 `sizes="(max-width: 599px) 72vw, (max-width: 768px) 44vw, 410px"` — 1440 2배 화면에서 820px 필요 → 지금 1000w 파일로 충분. 새 파일 없음.
- **모두 lazy**(첫 화면에 없음). 가로 레일 안 지연 로딩은 브라우저가 처리.
- 차기작 `sizes="(max-width: 768px) 112px, 144px"`(640w).

### 4-6. B안 금지 사항
- **세로 스크롤을 가로 이동으로 바꾸는 장치(스크롤 하이재킹)**, 레일 자동 넘김, 3D 회전·커버플로, 무한 반복 레일.
- 구획 사이 선(띠 경계에 1px 줄 포함) — 바탕 띠 색만으로 나눔.
- 호버 때 예고편 미리 재생, 포스터 위 글자·재생 아이콘·꼬리표.
- 스크롤 막대 숨김 + 버튼 없음 조합(마우스 사용자가 옆으로 못 감).
- 호박색 3곳 이상, 굵은 그림자·빛 번짐 효과, 한쪽 선.

---

## 5. C안 — Index (아카이브·필모그래피 목록형)

**콘셉트**: 영화 아카이브의 필모그래피 대장. 첫 화면은 슬로건을 작은 고정폭 글씨로, 4문단을 크게 — 글이 주인공. 작품은 역할 색 점이 붙은 구획 제목 아래 번호·연도·제목·역할·감독이 한 줄씩 정렬된 목록이고, 줄에 마우스를 올리거나 Tab으로 가면 오른쪽 고정 액자에 그 작품 포스터가 뜬다.

### 5-1. 토큰

**색**
| 토큰 | 값 | 쓰임 | 대비(`#111110` 위) |
|---|---|---|---|
| `--x-bg` | `#111110` | 페이지 바탕(흑연) | — |
| `--x-surface` | `#1A1A18` | 호버·액자에 보이는 줄 바탕, 차기작 줄 바탕 | — |
| `--x-press` | `#222220` | 누름 | — |
| `--x-text` | `#ECEAE4` | 제목·값 | 약 15.5:1 |
| `--x-text-70` | `rgba(236,234,228,.7)` | 한글 제목, 역할 글자 | 약 8:1 |
| `--x-text-52` | `rgba(236,234,228,.52)` | 번호·라벨·©·감독 한글·Short Film 라벨 — 최저 | 약 5.0:1(`--x-surface` 위 4.6:1) |
| `--x-frame` | `rgba(236,234,228,.12)` | 포스터(액자·작은 포스터) 둘레 1px 사방 | — |
| 역할 색 점 | Production `#D8C39A`(모래) · Distribution `#93B4C8`(강철 파랑) · Production Service `#A9BB8F`(세이지) | 8px 원(구획 제목 앞은 10px). 역할 글자와 함께 — 색만으로 구분하지 않음 | 점은 장식 |
| 첫 화면 덮개 | `rgba(17,17,16,.55)` | 영상 위 | — |

**글꼴** — Google Fonts 한 줄:
`https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500&family=IBM+Plex+Sans+KR:wght@300;400&family=IBM+Plex+Mono:wght@400;500&family=Inter:wght@200;300;400;500;600&display=swap`
- `--x-sans: 'IBM Plex Sans', 'IBM Plex Sans KR', 'Apple SD Gothic Neo', sans-serif` / `--x-mono: 'IBM Plex Mono', 'IBM Plex Sans KR', monospace`. 한 가족(영문·한글·고정폭)이라 섞여도 결이 같음.
- 숫자(번호·연도)는 고정폭이라 세로로 자동 정렬.

| 쓰임 | 글꼴·굵기 | 1440 | 768 | 390 | 행간 | 자간 | 기타 |
|---|---|---|---|---|---|---|---|
| 메뉴 | Mono 500 | 12px | 12px | 11px | 1 | .08em | 대문자 |
| 슬로건 h1 | Mono 500 | `clamp(15px, 1.6vw, 22px)` → 22px | 17px | 15px | 1.5 | .08em | 원문 대문자 |
| 첫 화면 문단 | Plex Sans 300 | `clamp(17px, 1.75vw, 26px)` → 25px | 20px | 16px | 1.45(390 1.5) | -.005em | 문단 사이 18px(390 12px) |
| 스크롤 안내 "FILMS ↓" | Mono 500 | 12px | 12px | 11px | 1 | .08em | `--x-text-70` |
| 작품 영역 제목 Films (h2)·Contact | Plex Sans 300 | `clamp(32px, 3.2vw, 48px)` → 46px | 36px | 32px | 1.1 | -.01em | 원문, 뒤에 Mono 14px `(13)` `--x-text-52` |
| 구획 제목 (h3) | Plex Sans 300 | 28px | 24px | 22px | 1.2 | -.005em | 원문, 앞에 역할 색 점 10px + 12px, 뒤에 Mono 13px `(07)` `--x-text-52` |
| 목록 머리 라벨 | Mono 500 | 11px | 11px | — | 1 | .1em | 대문자 `--x-text-52`, `aria-hidden` |
| 번호 01~ | Mono 400 | 13px | 13px | 11px(메타 줄 안) | 1.6 | 0 | `--x-text-52`, **구획마다 01부터**(CSS 카운터) |
| 연도 | Mono 400 | 14px | 14px | 11px(메타 줄 안) | 1.6 | 0 | `--x-text` |
| 영문 제목 | Plex Sans 400 | 22px | 19px | 17px | 1.25 | -.01em | 줄바꿈 허용(자르지 않음) |
| 한글 제목 | Plex Sans KR 300 | 14px | 14px | 13px | 1.45 | 0 | `--x-text-70`, 영문 아래 |
| Short Film·Series 라벨 | Mono 400 | 11px | 11px | 10px | 1.45 | .08em | 대문자 `--x-text-52`, 한글 제목 같은 줄 뒤 ` · SHORT FILM` |
| 역할 | Mono 400 | 12px | 12px | 11px | 1.6 | .06em | 대문자 `--x-text-70`, 앞에 색 점 8px |
| 감독 영문 / 한글 | Plex Sans 400 14px / Plex Sans KR 300 12px | 같음 | (숨김) | (숨김) | 1.45 | 0 | 한글 `--x-text-52`, 영문 아래 |
| 차기작 라벨 | Mono 500 | 11px | 11px | 10px | 1.4 | .1em | 대문자 `--x-text-52` |
| 회사 정보 표 라벨 / 값 | Mono 500 11px / Plex Sans 300 20px | — / 18px | — / 17px | | 1.5 | .1em / 0 | 라벨 대문자 `--x-text-52` |
| 연락처 라벨 / 값 | Mono 500 11px / Plex Sans 300 18px | — / 17px | — / 16px | | 1.6 | .1em / 0 | |
| © | Mono 400 | 11px | 11px | 11px | 1.6 | .04em | `--x-text-52` |

**간격**
| 토큰 | >1024 | 769~1024 | 600~768 | ≤599 |
|---|---|---|---|---|
| `--x-container` | 1400px | 1400px | — | — |
| `--x-pad` | 32px | 32px | 24px | 16px |
| 격자 | 12칸, 사이 24px | 12칸, 사이 20px | 한 단 | 한 단 |
| `--x-section-y` | 96px | 96px | 72px | 64px |
| 구획 사이(앞 구획 마지막 줄 → 다음 구획 제목) | 56px | 56px | 48px | 40px |
| 구획 제목 아래 | 12px | 12px | 12px | 8px |
| 목록 줄 안쪽 여백(위아래 / 좌우) | 18px / 12px | 16px / 12px | 14px / 0 | 12px / 0 |
| `--x-nav-h` | 80px | 80px | 64px | 64px |

모서리 0(색 점만 원). 그림자 없음.

### 5-2. 섹션별 레이아웃

**화면 그림 — 1440×900**
```
┌──────────────────────────────────────────────────────────────────────┐
│ [MC]                                    FILMS   CONTACT   WATCH MC FILMS ↗│ Mono 12px
│                                                                      │
│ CINÉMATOGRAPHE,        MereCinema has been making good films across  │ 왼쪽 1~3칸 Mono 22px
│ INNER VITAL MOVEMENT   the continents as an inner vital movement …  │ 오른쪽 5~12칸 Plex 300 25px
│                        MereCinema is going through with integrity, …│
│                        MereCinema continually tries to understand … │
│                        MereCinema hopes to share with our …         │
│ FILMS ↓                                                              │ 아래 64px
└──────────────────────────────────────────────────────────────────────┘ ← 100svh
┌ #111110 ─────────────────────────────────────────────────────────────┐
│ Films (13)                                                            │
│ ┌ #1A1A18 ─────────────────────────────────────────┐                  │
│ │ NEXT  Housewife Mr. YANG / 전업주부 양과장  COMING SOON [▭160×90]│ ┌──────────┐   │
│ └──────────────────────────────────────────────────┘ │           │   │
│  NO.  YEAR  TITLE                    ROLE            DIRECTOR │ 포스터     │   │ 9~12칸
│ ● Production (07)                                             │ 432×588  │   │ 고정 액자
│  01   2022  Return to Seoul          ● PRODUCTION    Davy CHOU│ (올린 줄)  │   │ 세 구획 공통
│             리턴 투 서울                                        │          │   │
│ ▒02   2022  Archaeology of Love      ● PRODUCTION    LEE Wanmin└──────────┘   │
│ ▒           사랑의 고고학              ● DISTRIBUTION  이완민                     │ ← 올린 줄 바탕
│  04   2015  A Day, Seoul             ● PRODUCTION    MAENG Juhyun            │
│  05   2022  Metaverse – VR           ● PRODUCTION    HA Minho                │
│             메타버스 · SHORT FILM                                              │
│  … 07 Bekdu: Under the Water                                          │
│                          (여백 56px, 선 없음)                            │
│ ● Production Service (04)                                             │
│  03   2017  T.A.N.K 2 / 탱크2 · SERIES …                               │
│ ● Distribution (04)                                                   │
│  01   2022  Archaeology of Love …                                     │
├──────────────────────────────────────────────────────────────────────┤
│ MereCinema                                                            │ 회사 정보 표
│ COMPANY      MereCinema, Inc. (맑은시네마)                               │
│ BASED IN     Seoul / SINCE 2014 / WORK … / SCREENED AT …              │
├──────────────────────────────────────────────────────────────────────┤
│ Contact                                                               │
│ ADDRESS     288 Digital-ro, #1701, Daeryung Post Tower 1 …            │ 라벨 + 값 줄
│ CONTACT     +82 70 4177 0224 · oui@merecinema.net                     │
│ US OFFICE   372 Bellver, Lake Forest, CA 92630                        │
│ [사무실1][사무실2][사무실3]  사이 8px / [ 흑백 지도 360px ] / ©              │
└──────────────────────────────────────────────────────────────────────┘
```

**화면 그림 — 390×844**
```
┌──────────────────────────┐
│[MC]  FILMS CONTACT WATCH…↗│
│ CINÉMATOGRAPHE,          │ Mono 15px
│ INNER VITAL MOVEMENT     │
│ MereCinema has been      │ Plex 300 16px
│ … 4문단 …                 │
│ FILMS ↓                  │
└──────────────────────────┘
│ Films (13)               │
│ [▭120×68] NEXT           │ 차기작 줄
│           Housewife Mr. YANG│
│ ● Production (07)        │
│ ┌────┐ Return to Seoul   │ 작은 포스터 88×120
│ │    │ 리턴 투 서울        │
│ │    │ 01 · 2022         │ Mono 11px
│ └────┘ ● PRODUCTION      │
│ ┌────┐ Metaverse – VR    │
│ │    │ 메타버스 · SHORT FILM│
│ …                        │
│ ● Production Service (04)│
│ … ● Distribution (04)    │
```

**첫 화면 (`#intro`)**
- >1024: 12칸, 내용은 화면 아래쪽에 붙임(아래 여백 64px). 슬로건 1~3칸(문단 첫 줄과 윗선 맞춤 — 22px Mono로 "INNER VITAL MOVEMENT" 약 290px 한 줄), 문단 5~12칸(최대 폭 760px, 한 줄 약 60자). 스크롤 안내는 1~3칸 아래쪽(문단 마지막 줄과 아래선 맞춤).
- 769~1024: 슬로건 1~4칸 / 문단 5~12칸, 문단 22px.
- ≤768: 한 단, 위에서부터: `nav-h + 32px` → 슬로건 → 28px → 문단 → 32px → 안내.
- 390 계산: 슬로건 2줄 약 45px + 28 + 문단 약 14줄 × 24px + 36 = 약 372 + 32 + 안내 44 + 위 96 + 아래 24 = **약 641px** → 390×660에 들어감.
- 1440 계산: 문단 약 10줄 × 36px + 54 = 약 414px — 화면 아래 절반을 글이 채움(이 안의 의도).

**차기작 — 목록 맨 위 "NEXT" 줄 (`#next`는 이 줄에)**
- Films 제목 아래 32px, 목록과 같은 폭(1~8칸), 바탕 `--x-surface`, 안쪽 16px. 한 줄: `NEXT`(라벨) | 영문 Plex Sans 400 22px + 한글 14px 아래 | `COMING SOON`(라벨) | 이미지 160×90(오른쪽 끝). 링크 아님, 액자와 연동 없음.
- ≤768: [이미지 120×68] + 오른쪽에 라벨·영문·한글 3줄.
- 목록 머리 줄(NO. YEAR TITLE ROLE DIRECTOR)은 이 줄 아래 24px, **한 번만**(구획마다 반복하지 않음).

**작품 (`#films`) — 구획 3개 목록 + 고정 액자 하나**
- **>768**: 12칸. 왼쪽 1~8칸에 [목록 머리 → Production 구획 → Production Service 구획 → Distribution 구획]을 차례로, 오른쪽 9~12칸에 **액자 하나**(`position: sticky; top: calc(var(--x-nav-h) + 32px)`, 목록 머리 줄과 윗선 맞춤, 세 구획 내내 따라옴). 769~1024는 같은 배치(액자 폭 약 296).
- **구획 머리**: 역할 색 점(10px) + 12px + 구획 제목 + 8px + `(07)`. 위 `구획 사이` 여백, 아래 12px 뒤 첫 줄. 구획 머리에 바탕·선 없음(제목 글자와 색 점만).
- 줄 = 구획 `ul` 안 `li > a.film` 하나. 링크 안은 5칸 격자: `번호 4ch | 연도 5ch | 제목 1fr | 역할 13em | 감독 11em`, 칸 사이 24px, 위 맞춤. 769~1024는 감독 칸 숨김.
  - 제목 칸: 영문(`.film-title`) → 2px → 한글 + (해당 작품만) ` · SHORT FILM` / ` · SERIES` 라벨(같은 줄, Mono 11px `--x-text-52`).
  - 역할 칸: 그 작품의 **역할 전부**를 한 줄씩(색 점 + 대문자 글자). 사랑의 고고학·천화는 두 구획 어디서나 "● PRODUCTION / ● DISTRIBUTION" 두 줄 — 다른 구획에도 나온다는 것을 알려 줌.
  - 감독 칸: 영문 → 한글. 여러 명이면 쉼표.
- 줄 사이: **선 없음.** 줄 위아래 여백(18px)으로 나눔. 1440 줄 높이 약 80px(역할 2줄인 줄 약 90px).
- **액자**: 포스터 1장(1000:1360, 둘레 `--x-frame` 1px 사방). 처음 = Production 1번(Return to Seoul). 어느 구획이든 줄에 마우스를 올리거나 키보드 초점이 오면 그 작품 포스터로 **즉시** 바뀜(페이드 없음), 그 줄은 바탕 `--x-surface`("지금 액자에 보이는 줄"). 마우스가 목록을 떠나도 마지막 포스터·줄 표시 유지. 액자 아래 글자 없음. 같은 작품이 두 구획에 있으면 실제로 올린 줄만 바탕이 바뀜.
  - T.A.N.K 2: 액자에 대체 칸(바탕 `--x-surface`, 가운데 영문 Plex Sans 300 28px + 한글 13px).
  - JS가 없으면 액자는 Return to Seoul 고정.
- **≤768**: 액자 없음. 줄 = 2칸 격자 `작은 포스터 | 글`, 사이 16px. 작은 포스터 폭 96px(≤599 88px), 1000:1360, 둘레 `--x-frame`. 글: 영문 → 2px → 한글(+ Short Film 라벨) → 8px → `01 · 2022`(Mono 11px, 번호 `--x-text-52`) → 4px → 역할(색 점, 역할 전부). 감독 없음(팝업에 있음). 줄 위아래 12px. 목록 머리 라벨 줄 숨김.
- 길이: 1440 = 차기작 줄 약 122 + 머리 40 + 줄 15개 약 1,250 + 구획 머리 3 × 약 70 + 구획 사이 2 × 56 ≈ **1,730px**. 390 = 15 × 약 144 + 구획 머리·사이 약 300 + 차기작 약 100 ≈ **2,600px**.

**ABOUT → 회사 정보 표 (`#about` 유지, 메뉴에는 없음)**
- Marketty ABOUT 1·2문단의 **사실만** "라벨 + 값" 표로(`<dl>`). 새 주장 없음:
  | 라벨 | 값 | 근거 |
  |---|---|---|
  | Company | MereCinema, Inc. (맑은시네마) | © 문구·Marketty 1문단 |
  | Based in | Seoul | Marketty 1문단 |
  | Since | 2014 | Marketty 1문단 |
  | Work | Production · Production Service · Distribution | 역할 3종(7-0 U8)·구획 순서 |
  | Screened at | Cannes, Toronto, Busan, Jeonju, Göteborg | Marketty 2문단(영화제 범위 확정 후 재확인) |
- 라벨 영문은 Marketty 확인 필요(Q4). Marketty 3문단은 첫 화면과 겹쳐 쓰지 않음.
- 배치: 위 "MereCinema"(Plex Sans 300 24px) → 24px → 표 1~8칸, 라벨 칸 10em + 값, 줄 사이 10px, **선 없음.** ≤599: 라벨 위 / 값 아래.

**CONTACT (`#contact`) + 푸터**
- 제목 Contact → 32px → 지금 `@company contact` 마크업(`.contact-col` 3개 — h3 라벨 + p 값)을 **회사 정보 표와 같은 "라벨 10em + 값" 줄 모양**으로(마크업·글자 변경 없음, CSS만). 줄 사이 16px. ≤599 라벨 위 / 값 아래.
- 링크: 밑줄 1px 항상(offset 4px), 호버 글자 `--x-text-70`.
- 사무실 사진: 연락처 아래 48px, 3장 한 줄, 사이 8px, 4:3. ≤599 1열.
- 지도: 사진 아래 8px, 전체 폭, 높이 360px(≤768 280px), `filter: grayscale(1) brightness(.8)`.
- ©: 지도 아래 56px(≤768 40px), 왼쪽, 아래 48px.

**헤더**
- 첫 화면 위 투명 → 지난 뒤 `rgba(17,17,16,.94)`(흐림 없음). 메뉴 `--x-text`, 호버 밑줄 1px(offset 4px). 선 없음.

### 5-3. 목록 줄 호버·포커스·누름
| 상태 | 모양 | 속도 | 움직임 줄이기 |
|---|---|---|---|
| 호버(`hover: hover`만) | 줄 바탕 `--x-surface` + 액자 포스터 교체 | 바탕 .15s, 포스터 즉시 | 바탕 즉시 |
| 포커스(키보드) | 같은 바탕·액자 교체 + 줄 전체 `outline: 2px solid #ECEAE4; outline-offset: -2px`(줄 안쪽, 사방) | — | 같음 |
| 누름 | 줄 바탕 `--x-press` | 즉시 | 같음 |
- "지금 액자에 보이는 줄" 표시 = 바탕색뿐(한쪽 선·화살표·굵은 글씨 없음).

### 5-4. 팝업과의 연결
- 줄 클릭 → 지금 팝업 그대로. ‹ ›는 그 구획 목록 안. 흑연 → 검정이라 자연스럽게 이어짐.
- 팝업을 닫으면 초점이 그 줄로 돌아오고(지금 동작), 줄 포커스로 액자도 그 작품 포스터가 됨 — 추가 코드 없이 포커스 규칙으로.

### 5-5. 에셋
- 액자 포스터: 800w·1000w, `sizes="(max-width: 1024px) 296px, 432px"`. ≤768에서는 액자를 만들지 않음(파일 안 받음).
- 작은 포스터(≤768): 400w, `sizes="96px"`, lazy. >768에서는 작은 포스터를 숨기고 받지 않게(Programmy 참고 — `<picture>`의 `media` 등).
- 차기작 `sizes="(max-width: 768px) 120px, 160px"`(640w).
- 새 파일 없음.

### 5-6. C안 금지 사항
- **목록 줄 구분선·구획 사이 구분선(어떤 굵기든)**, 표 테두리, 줄 왼쪽 색 막대·현재 줄 표시선 — 구분은 간격, 현재 줄은 바탕색.
- 마우스 커서를 따라다니는 포스터(글을 가리고 키보드로 못 씀) — 액자는 고정 위치만.
- 정렬·필터 버튼, 역할 글자 자르기(…), 색 점만 있고 글자 없는 역할 표시, 구획마다 목록 머리 반복.
- 액자 포스터 페이드·확대 애니메이션, 한쪽 선.

### 5-7. Programmy 참고 (C안만 build가 따로 만들어야 할 것)
- 목록 줄에 **감독**(영문·한글)과 **역할을 하나씩**(역할별 클래스, 예: `role-production`) 따로 출력. 지금 카드 정보 줄은 `2022 · Production, Distribution` 한 문자열이라 C안 템플릿만 다르게(데이터는 `data/films.json` 그대로).
- 번호는 CSS 카운터(A안과 같음, 구획마다 다시 시작) — 글자로 넣지 않음.

---

## 6. 사용자 확인 필요 (시안 비교 때 함께 물어볼 것 — 답이 없으면 왼쪽 기본안으로 시안 제작)

| # | 질문 | 시안 기본안 | Designy 의견 |
|---|---|---|---|
| Q1 | 휴대폰 첫 화면에서도 물결이 **움직여야** 하나? | 지금처럼 휴대폰은 정지 이미지(15MB 영상을 휴대폰 데이터로 받지 않음) | 움직임을 원하면 휴대폰용 가벼운 영상(약 1~2MB)을 따로 만드는 것을 권장 — STATUS 답변 대기 1번(재압축)과 함께 결정 |
| Q2 | 고른 안의 글꼴로 **팝업 큰 제목만** 맞출지(2-1 선택 제안) | 팝업 모양 그대로 | A를 고르면 맞추는 것을 권장(종이·세리프 → 팝업 제목만 Inter 200이면 다른 회사처럼 보일 수 있음). B·C는 그대로도 무방 |
| Q3 | A안 길이(1440 작품 영역 약 5,000px)·B안 가로 넘김(구획마다 한 번에 3~4편)이 괜찮은지 | 명세대로 | 각 안의 성격이라 줄이면 다른 안과 비슷해짐. 고른 뒤 조정 가능 |
| Q4 | A·C안에 쓰는 Marketty ABOUT 1·2문단(C는 표 라벨 영문 포함), 특히 영화제 이름 목록 | 시안에는 제안문 그대로 | 고른 안이 A·C이면 Marketty 확인 후 확정 |
| Q5 | 첫 화면 원문 영어(blockchain 등)를 그대로 둘지 — Marketty는 수정을 권했음 | **원문 그대로(사용자 지시)** | 시안 단계에서는 지시대로. 공개 전 한 번 더 확인 권장 |
| Q6 | 팝업 "n / N"이 구획 기준(예: Distribution에서 연 사랑의 고고학 = 1 / 4)인 것이 맞는지 | 구획 기준(‹ › 범위와 같게) | 범위와 숫자가 다르면 혼란 — 구획 기준 권장 |

---

## 7. 검수 기준 (Programmy 시안 완성 후 Designy가 볼 것)

1. **금지 스타일**: 세 시안 CSS에 한쪽 선 0건(1px 포함), 구획 사이·목록 줄 포함(2-4).
2. **팝업 동일**: 세 시안 각각 팝업 캡처(Return to Seoul·A Day, Seoul, 1440×900·390×844, Full credits 펼침)가 현재 구현 캡처 `review-2026-12-01-v2/popup/`과 같음(YouTube 영역 제외). 다른 점은 "n / N" 숫자, A Day, Seoul 역할 줄(Production), Short Film 3편 정보 줄의 한 항목뿐. 특히 A안의 글꼴·포커스 링.
3. **구획**: 세 시안 모두 Production(7) → Production Service(4) → Distribution(4), 구획 안 순서가 2-7 표와 같음(Production 4번 = A Day, Seoul), 사랑의 고고학·천화가 두 구획에, A Day, Seoul은 Production에만. 필터·All 버튼 없음. 팝업 ‹ ›가 구획 밖으로 나가지 않음(Distribution 4번 Han River에서 ›, Production 1번에서 ‹). `#archaeology-of-love` 주소가 Production 카드로, 아이디 중복 0.
4. **첫 화면**: 1440×900·1024×768·768×1024·390×844·375×667에서 처음 화면에 물결 + 슬로건 + 4문단만(차기작·포스터 0px). 문구 원문과 글자 비교(슬로건 철자 CINÉMATOGRAPHE). 375×667에서 넘칠 때 자르기·내부 스크롤 없이 첫 화면이 길어지는지.
5. **스크롤 한 번**: 1440×900·390×844에서 한 화면(뷰포트 높이) 내렸을 때 포스터(A·B) 또는 목록·작은 포스터(C)가 보이기 시작.
6. 각 안 토큰·크기·브레이크포인트(1440·1024·768·390, 360 가로 넘침 0), 대비(A 종이 위 `--a-ink-55`, 첫 화면 가장 밝은 프레임), Short Film·Series 표시 4편.
7. B안: 레일 3개 각각 버튼·Tab 이동·`#작품id` 주소로 들어올 때 해당 포스터가 보이는지. C안: 키보드 Tab으로 액자가 세 구획 내내 바뀌는지, JS 끔 상태.
