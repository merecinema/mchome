# films 시안 C — Index (아카이브·필모그래피 목록) 보관본

2026-12-02 사용자가 A안(Programme)을 채택해 films.html이 되었고, C안은 나중에 다시 쓸 수 있게 여기 보관한다.
명세: `docs/specs/2026-12-02-films-design-options.md` **5장 C안**(구획은 사용자 정정 12-02에 따라 형식 Features → Shorts → Series, 역할 색 점은 목록 줄 역할 칸에만).
구현 기록: `docs/specs/2026-12-01-films-redesign.md` "시안 3개"·"A안 채택" 단락.

## 들어 있는 것
| 파일 | 원래 위치 | 내용 |
|---|---|---|
| `films-c.src.html` | `docs/mockup/src/films-c.html` | 원본 페이지(경로 = 사이트 루트 기준, 표시 주석이 채워진 상태 — 다시 build하면 지금 데이터로 바뀜) |
| `films-c.css` | `docs/mockup/css/films-c.css` | 페이지 CSS(토큰 `--x-*`) |
| `films-c.js` | `docs/mockup/js/films-c.js` | 오른쪽 고정 액자: 줄을 올리거나 Tab으로 가면 포스터 교체 |
| `films-c.view.html` | `docs/mockup/films-c.html` | build가 만든 보기 파일 스냅숏(경로가 `../../docs/mockup/…`라 여기서는 열리지 않음 — 참고용) |
| `shots/` | — | 2026-12-02 캡처(1440×900·390×844 첫 화면·작품 구획·팝업, 1440 전체 길이 축소본) |

## 되살리는 법

### 시안으로 다시 보기(docs/mockup)
1. 파일을 원래 자리로 옮긴다:
   `films-c.src.html` → `docs/mockup/src/films-c.html`, `films-c.css` → `docs/mockup/css/films-c.css`, `films-c.js` → `docs/mockup/js/films-c.js`
2. `tools/build.py`에서 켠다:
   ```python
   MOCKUP_PAGES = {"docs/mockup/src/films-c.html": ["head", "films-menu", "films-intro", "copyright", "films", "company", "office", "player-controls"]}
   MOCKUP_LABELS = {"films-c": "C · Index"}
   ```
3. `python3 tools/build.py && python3 tools/check.py` → 로컬 서버(MChome 루트)에서 `/docs/mockup/films-c.html`.
   (비교 띠의 "지금 films" 링크가 A안 films.html로 간다.)

### films.html로 쓰기
1. `films-c.src.html`을 `films.html`로, `films-c.css`를 `css/films.css`로, `films-c.js`를 `js/films-c.js`(또는 원하는 이름)로 옮기고
   페이지 안 `docs/mockup/css/films-c.css`·`docs/mockup/js/films-c.js` 경로를 바꾼다. 팝업 링크(`css/player.css`·`css/film-popup.css`·`js/player.js`·`js/films.js`)는 그대로.
2. 회사 소개 단락은 C안 "회사 정보 표" 그대로라 A안 채택 때 사용자가 정한 새 문구(We make films, …)와 다르다 — 필요하면 옮겨 적는다.
   차기작 라벨은 build가 만들어 자동으로 "Ongoing Project". 영화제 목록(표의 Screened at)은 손으로 고친다.
3. `python3 tools/build.py && python3 tools/check.py`(미사용 CSS·깨진 링크 0 확인).

## build·check 의존
- build 템플릿(남겨 둠): `<!-- @films sections-c -->`(목록 줄 = `film_row`), `<!-- @films next-c -->`(NEXT 줄), `<!-- @films frame -->`(고정 액자), `<!-- @films count -->`.
  `tools/build.py`의 `render_films_sections("c")`·`film_row`·`render_films_frame`·`NEXT_SIZES["c"]`·`BLANK_GIF`·`FRAME_SIZES`.
- `js/films.js`(공용): `data-film-list` 목록 = 팝업 ‹ › 범위, `<html data-root>`(보기 파일 이미지 경로).
- check: 보관 폴더는 점검 대상이 아니다(build에 등록하지 않으면 무시). 되살려 등록하면 시안 CSS는 1px 한쪽 선도 오류(12번).

## 의존하는 데이터 필드(`data/films.json`)
- `sections`(form·title·films 순서), 작품 `form`, `mc_roles`(역할 칸 — 역할마다 색 점 + 글자), `role_labels`
- `title`·`title_ko`·`year`·`director`(en·ko — 감독 칸), `video`(팝업), `poster_ratio`(가로 포스터면 액자·작은 칸 16:9 — T.A.N.K 2)
- 포스터 `images/films/<id>.jpg`·`-800`·`-400`(액자 800·1000w, 휴대폰 작은 칸 400w), 차기작 `next[]`
