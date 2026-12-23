# MChome (merecinema.net) — 진행 현황

> 작업이 끊기거나 새 대화를 시작하면 **이 파일부터** 읽는다. 세부 근거는 `docs/specs/`. 빌드·점검 명령은 `README.md`.
> 마지막 갱신: 2026-12-02 (films 개편 공개 — A안, 팝업 자동 재생 Chrome 확인)

## 1. 지금 단계

| 작업 | 단계 | 문서 |
|---|---|---|
| mcglobal.html 전면 개편 | 기획 → 구조 → 디자인 → 구현완료 → **공개됨(main 0429e6d, 12-01 확인)** → Designy 검수 | `docs/specs/2026-11-30-mcglobal-redesign.md`. 시안 `docs/mockup/`은 참고용 고정. **이전 디자인 백업: git 태그 `mcglobal-legacy-2026-11-30` + `docs/backup/mcglobal-legacy-2026-11-30/`** |
| films.html 전면 개편(맑은시네마) | A안(Programme) 채택 → films.html 반영 → **공개(12-02, main 푸시)** → 남은 확인(아래 4·5번) | 기획서 7-0·구현 기록, 시안 명세 `docs/specs/2026-12-02-films-design-options.md`, C안 백업 `docs/backup/films-option-c-2026-12-02/` |

- films 개편은 `films-redesign` 브랜치에서 작업 후 main에 합쳐 공개(12-02). 이전 디자인 백업: 태그 `films-legacy-2026-12-01` + `docs/backup/films-legacy-2026-12-01/`. mcglobal 팝업은 아직 mcglobal.js 전용(공용 player.js 전환은 다음 할 일).
- 배포 = **Cloudflare Pages**(프로젝트 `mchome`, `main` 푸시 → 저장소 루트 그대로 공개). `.htaccess`는 쓰이지 않음.
- 구조 전환 완료(공개 화면 불변 — 캡처 1440·390 5페이지 픽셀 동일): 작품 원본 `data/works.json` → `tools/build.py`, 공통 `partials/head.html`·`copyright.html`, 점검 `tools/check.py`, 배포 제외 `functions/_middleware.js` + `_routes.json`.
- 11-30 작품 ID 교체(사용자 업로드): Samsung Members `uS5Sgbis560`, Ultra Unfolds `Qn8l7pon2gg`·`7MuGucq3U4g`·`rXKxNJEAdjI` — 모두 @Logosha_Seoul 확인.

## 2. 확정된 결정

| 결정 | 누가 |
|---|---|
| 메뉴 단순 유지 — Work · Contact 2개 | 사용자 |
| 메인 로고 `images/mc_logo_white.png` = 사용자가 올린 `mc_logo_white.jpeg`(남색 바탕)에서 바탕을 빼 투명 PNG로 교체, 1200×285 (12-07). SCENAVERSE 마지막 장 로고도 같은 파일에서 만듦 | 사용자 |
| 첫 화면 = `images/chanel-kv-2026.jpg`(구 `Chanel KV 2026.jpg`) + 회사 소개 한 문장(이미지 밖 검정 여백), 버튼·자동 재생 없음 | 사용자 |
| 작품 영역 = **A안 썸네일 그리드**, 클릭 → 팝업 재생(Chanel은 이미지 확대 팝업) | 사용자 |
| 영상은 전부 YouTube(@Logosha_Seoul 채널 ID만), 자체 mp4 없음. 작품 추가 = 채널 업로드 → `data/works.json`에 한 건 | 사용자 |
| 작품 썸네일 = YouTube, Chanel만 KV 직접 지정 / 채널 전체 보기 링크 안 둠 | 사용자 |
| 영상·썸네일 위에 작품 글자 겹치지 않기, 작품 데이터 단일 소스 | 사용자 |
| 서비스 3개·분류: Seoul 11 · Worldwide 23 · Casting 2 | 사용자 |
| 영어만 / 연락처 그대로 / 브랜드는 이름 글자만 / 작품 순서 현재 그대로 | 사용자 |
| 셀럽 이름 별도 노출 안 함 — 셀럽 띠·팝업 Talent 줄 없음(마케티 검토: 과시·오인·퍼블리시티권 위험). 작품 제목 속 공식 캠페인명은 유지 (11-30) | 사용자 |
| 작품 데이터 → build가 정적 HTML 생성, 팝업 = `<dialog>` + 클릭 시 `youtube-nocookie` iframe, 필터 = `aria-pressed` 버튼 | Programmy(P1·P3) |
| 공통 부분 단일 소스: head·© 문구(5페이지 전환 완료). © = "© 2026 MereCinema, Inc. All rights reserved."(scenaverse ", Inc." 추가) | Programmy(P2) |
| films 헤더 로고 = 슬로건 뺀 워드마크 `images/mc_wordmark_white.png`(480×85, `tools/build.py --wordmark`로 메인 로고에서 잘라냄), 폭 160/132/120px. 첫 화면 제목 `clamp(30px,5vw,72px)`. 슬로건은 큰 제목으로 한 번만 (12-23, 명세 `docs/specs/2026-12-23-films-header-logo.md`, 28f1477 운영 반영 확인) | 사용자 요청 · Designy 추천 |
| CSS·JS `?v=` = 파일 내용 해시 자동, `css/logosha.css` → `css/mcglobal.css` | Programmy(P8·캐시) |
| 영상 파일 추가 금지(check.py 오류) | Programmy(P5) |

## 3. 오픈 전 필수

- [x] 배포 제외 확인: `/docs/…` 등 404 확인 완료(11-30)
- [x] 표기 통일(Galaxy S25 Ultra·Wonyoung) 반영(11-30)

## 4. 답변 대기 (사용자)

1. `videos/Nature_Water_2K.mp4`(15MB, index·films 배경) — 그대로(권장) / 재압축 / YouTube 이동 — films 개편에서는 **유지** 확정(12-01), 재압축 여부만 남음
2. 저장소 옛 mp4 이력(`.git` 592MB) 정리 여부 — 강제 푸시 필요, 권장: 그대로
3. 없는 주소가 200 + 홈 화면 → `404.html` 만들지
4. films — 사용자 제공 대기: ① 크레딧 없는 5편(Metaverse·A Day, Seoul·Bekdu·L'Enfant·T.A.N.K 2) 영상자료 → 엔딩 크레딧 추출
5. films — **사후 검토**: 기획서 7-0 'Claude 임의 결정' 표(직함 (Korea) 표기, 영화제 5개 선정·수상자 이름 괄호, 주연 영문, T.A.N.K 2 영화제 추가 등). 그 밖에 남은 것: 주요 스태프 ★ 37줄(romanization 1-3, 추천안 적용 상태), iOS Safari 실기기 확인, 김정팔 영문 본인 표기, Bekdu 추가 출연진·L'Enfant 출연자 한글

- 사용자 할 일: **채널 업로드 대기 1편** — Galaxy S24 One UI 6(`v2KVHkaKhfE`, Samsung UK). 올리면 ID 교체 + `pending` 삭제.

## 5. 다음 할 일

0. **films**: 사용자 사후 검토(7-0 'Claude 임의 결정' 표 + 로컬 화면) → 수정 → 커밋(`films-redesign`) → main 합치기·푸시. 미확인: APSA 회차, L'Enfant 출연 3명 성·이름 구분, 수상명 공식 영문(Maverick Award 등)·FILMeX 공동 수상, iOS Safari 고정 플레이어, 휴대폰 정보 줄 꺾임 시 '·'로 시작·첫 화면 A안 3줄(Designy 확인)

1. (완료) mcglobal 개편 공개. 12-01: `data/works.json` TUCSON 크레딧을 공개본과 맞춤 → main 1c7abc6 커밋·푸시(공개 화면 변화 없음)
2. Designy 검수(1440·1024·768·390 + 팝업 가로·세로)
3. (나중) mcglobal 팝업을 공용 `js/player.js`로 전환 — films가 먼저 공용 팝업을 쓰고, 그동안 팝업 로직이 두 곳에 있음(사용자 12-01 결정)
- 시안 기본안 적용: 휴대폰 첫 화면 가운데 컷, 쇼츠 같은 16:9 칸(맨 뒤), 브랜드 띠 제목 표시. 쓰지 않던 Office04·favicon_HA 삭제(11-30)
