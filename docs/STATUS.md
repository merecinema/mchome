# MChome (merecinema.net) — 진행 현황

> 작업이 끊기거나 새 대화를 시작하면 **이 파일부터** 읽는다. 세부 근거는 `docs/specs/`. 빌드·점검 명령은 `README.md`.
> 마지막 갱신: 2026-11-30 (개편 디자인 구현 — mcglobal.html·css/mcglobal.css·js/mcglobal.js, build grid·brands 템플릿)

## 1. 지금 단계

| 작업 | 단계 | 문서 |
|---|---|---|
| mcglobal.html 전면 개편 | 기획 → 구조 → 디자인 → **구현완료(11-30, 로컬)** → 푸시 대기 → Designy 검수 | `docs/specs/2026-11-30-mcglobal-redesign.md`. 시안 `docs/mockup/`은 참고용 고정. **이전 디자인 백업: git 태그 `mcglobal-legacy-2026-11-30` + `docs/backup/mcglobal-legacy-2026-11-30/`** |

- 배포 = **Cloudflare Pages**(프로젝트 `mchome`, `main` 푸시 → 저장소 루트 그대로 공개). `.htaccess`는 쓰이지 않음.
- 구조 전환 완료(공개 화면 불변 — 캡처 1440·390 5페이지 픽셀 동일): 작품 원본 `data/works.json` → `tools/build.py`, 공통 `partials/head.html`·`copyright.html`, 점검 `tools/check.py`, 배포 제외 `functions/_middleware.js` + `_routes.json`.
- 11-30 작품 ID 교체(사용자 업로드): Samsung Members `uS5Sgbis560`, Ultra Unfolds `Qn8l7pon2gg`·`7MuGucq3U4g`·`rXKxNJEAdjI` — 모두 @Logosha_Seoul 확인.

## 2. 확정된 결정

| 결정 | 누가 |
|---|---|
| 메뉴 단순 유지 — Work · Contact 2개 | 사용자 |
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
| CSS·JS `?v=` = 파일 내용 해시 자동, `css/logosha.css` → `css/mcglobal.css` | Programmy(P8·캐시) |
| 영상 파일 추가 금지(check.py 오류) | Programmy(P5) |

## 3. 오픈 전 필수

- [x] 배포 제외 확인: `/docs/…` 등 404 확인 완료(11-30)
- [x] 표기 통일(Galaxy S25 Ultra·Wonyoung) 반영(11-30)

## 4. 답변 대기 (사용자)

1. `videos/Nature_Water_2K.mp4`(15MB, index·films 배경) — 그대로(권장) / 재압축 / YouTube 이동
2. 저장소 옛 mp4 이력(`.git` 592MB) 정리 여부 — 강제 푸시 필요, 권장: 그대로
3. 없는 주소가 200 + 홈 화면 → `404.html` 만들지

- 사용자 할 일: **채널 업로드 대기 1편** — Galaxy S24 One UI 6(`v2KVHkaKhfE`, Samsung UK). 올리면 ID 교체 + `pending` 삭제.

## 5. 다음 할 일

1. 사용자 OK → 개편 커밋·푸시 → 공개 주소 확인
2. Designy 검수(1440·1024·768·390 + 팝업 가로·세로)
- 시안 기본안 적용: 휴대폰 첫 화면 가운데 컷, 쇼츠 같은 16:9 칸(맨 뒤), 브랜드 띠 제목 표시. 쓰지 않던 Office04·favicon_HA 삭제(11-30)
