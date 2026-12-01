# Films(맑은시네마) 페이지 전면 개편
상태: **구현완료(로컬)**(Programmy 12-01 — 맨 아래 "구현 기록" 장, 브랜치 films-redesign·커밋 전) → Designy 검수. 이전 단계: 기획완료 + 구조 결정완료(8장) + 디자인완료(Designy 12-01)
대상 사이트/파일: MChome/films.html (공개 주소 https://merecinema.net/films.html, index.html "Film Production"에서 진입)
관련 파일: css/films.css · css/office.css(mcglobal 공용) · js/films.js · images/ · videos/Nature_Water_2K.mp4 · data/ · tools/build.py · tools/check.py · partials/
관련 사이트: comemc.net(맑은시네마 OTT, 헤더 "WATCH MC Films" 링크 대상 — 이번 작업에서 수정 없음)
작성: Planny, 2026-12-01

변경 이력
- 2026-12-01 (1차): 최초 작성 — 원뎁스(한 페이지) 구조, 포스터 그리드, 포스터 클릭 → 팝업(예고편 + 스태프 전체 크레딧). 국내외 영화사 10곳 리서치, 현재 영상 12편 업로드 채널 확인.
- 2026-12-01 (사용자 답변): U1·U2·U3·U4·U12 결정 반영 — 7-0 참고. 그리드 13편(10편 → 포스터 확인 후 13편으로 재결정).
- 2026-12-01 (Programmy): 8장 F-P1~F-P9 구조 결정 추가 — `data/films.json` 분리(`video` 선택), 크레딧 페이지 안 정적 HTML(`<details>`), 팝업·사무실 사진 mcglobal과 공용화(사용자 확인 필요), 포스터 변환 규칙(`build.py --poster`, CMYK·PDF → sRGB, 원본 저장소 밖), 그리드 칸 1000:1360 권장(최종 Designy).
- 2026-12-01 (Designy): "디자인 명세" 장 추가 — 톤(mcglobal 색·간격·팝업 뼈대 공유 + 영화사 글꼴 목소리 = 가는 200 제목), 그리드 칸 **1000:1360 확정(3-4·6장의 "2:3" 대체, 7-0 "포스터 최종 선택" 기준)**, 비율이 다른 원본(백두대간·T.A.N.K 2 웹본) 맞춤 규칙 = 위아래 자르기 우선·글자 보존·여백은 포스터 가장자리 색, 열 수 5·4·3·2, 팝업 문서형 세로 스크롤(휴대폰 세로만 플레이어 고정), 크레딧 영문·한글 병기 타이포, 사용자 확인 필요 디자인 질문 D1~D8.
- 2026-12-01 (Programmy): 구현(로컬, 커밋 전) — "구현 기록" 장 추가. data/films.json·company.json, 공용 팝업(films만), build·check 확장, 포스터 12장 변환.

---

## 한 쪽 요약 (사람용)

**무엇을 하나:** 영화사 맑은시네마의 홈페이지 역할을 하는 films.html을 다시 짭니다. 한 페이지 안에서 **작품 포스터를 한눈에** 보고, 포스터를 누르면 **팝업**에서 예고편과 스태프 전체 크레딧을 봅니다. 다른 페이지로 넘어가지 않습니다.

**왜 바꾸나**

| 지금 문제 | 개편 후 |
|---|---|
| 작품 13편이 각각 화면 하나(100vh)씩 → 연락처까지 아주 김 | 포스터 그리드로 한 화면~두 화면 안에 13편 전부 |
| 페이지를 열면 YouTube 영상 12개가 무음 자동 재생 + 배경 mp4(15MB) → 무거움 | 목록에서는 영상 0개. 포스터를 누른 작품 1편만 재생 |
| 영상 위에 작품명·감독·수상 글자를 얹음 → 예고편 속 자막·타이틀과 겹침 | 포스터 위 글자 없음, 작품 정보는 포스터 아래와 팝업 안 |
| 작품 정보가 제목·감독·역할 한 줄뿐, 출연·스태프 없음 | 팝업에 출연·주요 스태프·전체 크레딧·영화제 |
| 작품 추가 = HTML 블록 손 복사 | 작품 데이터 한 파일 → build가 페이지 생성(mcglobal과 같은 방식) |

**새 페이지 순서:** 헤더 → 첫 화면(짧게) → 차기작(Coming soon) → **작품 포스터 그리드** → 회사 소개(짧게) → Contact + 푸터. 포스터 클릭 → 팝업(예고편 → 작품 정보 → 출연·주요 스태프 → 전체 크레딧 펼치기).

**사용자가 줘야 할 것:** 작품 **포스터 13장**(저장소에 0장), 작품별 **크레딧 원본**(또는 KOBIS 등 수집 허락), 연도·러닝타임 확인. 7장 확인 필요 사항 참고.

**다음 단계 전 필수:** Programmy가 공통 구조(F-P1~F-P6: 데이터 파일 분리 여부, 긴 크레딧을 어디에 둘지, mcglobal 팝업과 공유 여부 등)를 정해야 Designy가 착수할 수 있음.

---

## 1. 목적 / 배경

- **목적:** 영화제 프로그래머·해외 공동제작사·세일즈사·국내 투자배급 관계자가 페이지 하나에서 "맑은시네마가 어떤 영화를, 어떤 역할로, 누구와 만들었는지"를 1분 안에 파악하고, 관심 작품의 예고편과 크레딧을 바로 확인한 뒤 연락하게 한다.
- **배경 (사용자 요청):**
  1. 중소규모 주요 영화사 홈페이지 리서치 후 리뉴얼.
  2. UI/UX는 **원뎁스(one-depth)** — 한 페이지 안에서 끝나는 구조.
  3. **영화 포스터 위주**의 참여작품 소개.
  4. 포스터 클릭 → **팝업**에서 **예고편 + 스태프 전체 크레딧**.
- 같은 사이트 직전 작업(mcglobal.html 개편, `docs/specs/2026-11-30-mcglobal-redesign.md`)에서 확정된 공통 구조를 따른다: 작품 데이터(JSON) → `tools/build.py` 정적 HTML 생성, 팝업 = `<dialog>` + 클릭 시 `youtube-nocookie.com` iframe, 공통 `partials/`, 점검 `tools/check.py`, 영상 파일 추가 금지.

### 1-1. 현재 페이지 파악 (2026-12-01, films.html 387줄)

| 항목 | 현재 상태 |
|---|---|
| 구조 | 헤더(로고 이미지 → merecinema.net 새 탭 / WATCH MC Films → comemc.net 새 탭 / Contact) → 첫 화면(배경 mp4 `Nature_Water_2K.mp4` + "CINÉMATOGHRAPHE, INNER VITAL MOVEMENT" + 소개 4문단 + SCROLL) → 차기작 이미지 1장(`Housewife Teasing.png`) → 작품 13편(각 섹션 전체 화면) → Contact(주소·전화·이메일·US Office + 사무실 사진 3장 + Google 지도) → © |
| 작품 섹션 | 12편은 YouTube iframe 무음·반복·컨트롤 없음 **자동 재생**(지연 로딩 없음 — 열자마자 12개 로드), 1편(A Day, Seoul)은 이미지. 영상 위에 역할·영문 제목·한글 제목·감독·수상 글자 |
| 스크롤 | `scroll-snap-type: y mandatory`(섹션 단위로 끊김) |
| CSS/JS | `css/films.css`("SpaceX Style"), `css/office.css`(mcglobal 공용), `js/films.js`(헤더·페이드인·배경 영상 패럴랙스) + 인라인 스크립트(배경 영상 재생 재시도) |
| 공통 부분 | `partials/head.html`·`partials/copyright.html` 이미 적용(표시 주석). 헤더·Contact는 페이지 전용 |
| 메타 | `lang="ko"`인데 본문은 영어(한글 제목만 병기), 제목 "Film Production - MereCinema", description·공유 이미지 없음 |
| 오타 | 첫 화면 "CINÉMATOGHRAPHE" → "CINÉMATOGRAPHE"(확인 필요 U6) |
| 포스터 | **저장소에 포스터 이미지 0장** |

### 1-2. 콘텐츠 목록화 — 현재 작품 13편 + 차기작

영상 채널: 2026-12-01 YouTube oEmbed로 12편 모두 확인 — **전부 @MereCinema_Seoul(맑은시네마 I MereCinema) 채널**, 모두 공개·삽입 가능(200). 연도는 참고값(출처 표기), 확정은 U13.

| # | 영문 제목 (현재 표기) | 한글 제목 | 감독 (현재 표기) | 맑은시네마 역할 (현재 표기) | 영화제·수상 (현재 표기) | YouTube ID | 영상 종류 (채널 영상 제목) | 연도 참고 |
|---|---|---|---|---|---|---|---|---|
| 1 | RETURN TO SEOUL | 리턴 투 서울 | Davy Chou | CO-PRODUCTION | 75th Festival de Cannes – Un Certain Regard / 95th Oscars shortlist in International Feature Film | `paCbGAwueUw` | Official Trailer (main) | 2022 (KOBIS 제작연도, 제작사 (주)맑은시네마) |
| 2 | Archaeology of love | 사랑의 고고학 | LEE Wanmin | Production, Distribution | 46th Göteborg Film Festival – Ingmar Bergman Competition / 33rd Singapore IFF – Asian Feature Film Competition | `PPZTaHH5niA` | Official Trailer (main) | 제작 2022 · 개봉 2023-04-12 · 162분 · 한국/프랑스 (KOBIS) |
| 3 | A Living Being | 천화(遷化) | MIN Byung-Kook | Production, Distribution | — | `b7mCl-kHnyc` | Official **Teaser** Trailer | KOBIS 2017 / 영상 제목·comemc 2018 — **불일치** |
| 4 | Metaverse – VR | 메타버스 | HA Minho | Production | — | `fIqdYPJwwWg` | **BTS(메이킹)** — 예고편 아님 | 미상 |
| 5 | Vanishing | 배니싱: 미제사건 | Denis Dercourt | Production Service | — | `TjC-dmcWGRU` | Official Trailer | 2021 (영상 제목) |
| 6 | #jesuislà – #iamhere | 아이엠히어 | Éric Lartigau | Production Service | — | `mFniGc1NKk4` | Official Trailer (English Subs) | 2020 (영상 제목) |
| 7 | T.A.N.K 2 | 탱크2 | Samuel Bodin | Production Service | — | `rwlGxkUMv28` | Official Trailer | 2017 (영상 제목) |
| 8 | Cities Of Last Things | 행복도시 | Wi Ding Ho | Production Service | — | `4aTyS2grIRI` | Official Trailer | 2018 (영상 제목) |
| 9 | Warm After All | 짐작보다 따뜻하게 | LEE Sang-Min | Distribution | — | `w30625CgbeE` | Official Trailer | 2016 (영상 제목·comemc) |
| 10 | Han River | 한강블루스 | LEE Moo-Young | Distribution | — | `Us7Sdu-fZgg` | Official Trailer | 2016 (영상 제목·comemc) |
| 11 | A Day, Seoul | 어떤 날, 서울 | MAENG Ju-Hyun | Production, Distribution | — | **없음**(`images/ADaySeoul.png`) | — | 미상 |
| 12 | Bekdu: Under the Water | 백두대간 | K.Jonathan PARK | Production | — | `M2WpXRSQomw` | Official Trailer (채널 제목 "백두대간 Under the Water") | 미상 |
| 13 | L'Enfant et le Poulpe | 소년과 낙지 | Nils Bouvyer | Production | — | `gAkEx7OSLRA` | **BTS(메이킹)** — 예고편 아님 | 미상 |
| 차기작 | (영문 제목 미정 — 현재 이미지 alt "Housewife") | 전업주부 양과장 | 하민호(이미지 속 표기, 각본 임나무) | (미정) | — | 없음 | `images/Housewife Teasing.png`(1920×1080, 신문 1면 형식, 이미지 안에 한글 문구 다수) | 차기작 |

참고: comemc.net에는 위 목록에 없는 **가능한 변화들(Possible Changes, 2005, 114분)**이 "MC Films 맑은시네마 제작/배급"으로 올라 있음 → 포함 여부 U1.

| 구분 | 항목 |
|---|---|
| **그대로 가져감** | 작품 13편과 역할·영문/한글 제목·감독·수상, 예고편 YouTube ID 12개(@MereCinema_Seoul), 회사 소개 문구(위치 이동·축약은 U6), Contact 정보 전부(주소·전화·이메일·US Office·사무실 사진·지도), © 문구(partials), 어두운 톤(Designy 판단) |
| **고쳐서 가져감** | 작품 글자 위치(영상 위 → 포스터 아래·팝업 안), 영상 재생(자동 12개 → 클릭 1개), 표기 통일(역할 대소문자 "CO-PRODUCTION" vs "Production", 제목 대소문자 "Archaeology of love", 감독 이름 순서 — U5), 첫 화면 오타 |
| **새로 추가** | 포스터 그리드, 작품 팝업(예고편·작품 정보·출연·주요 스태프·전체 크레딧·제작/배급 회사), 작품별 연도·러닝타임·국가, 메타(title·description·공유 이미지), 작품 앵커 |
| **넣지 않음(범위 밖)** | 작품별 상세 페이지, 뉴스·보도, 다국어 전환, 구매·스트리밍 결제, 스틸 갤러리, 필터(→ 추가 제안) |

### 1-3. 공통 요소 관리 현황 (구조 원칙 점검)

| 요소 | 현재 | 단일 소스 여부 |
|---|---|---|
| head(charset·viewport·파비콘) | `partials/head.html` | 완료 |
| © 문구 | `partials/copyright.html` | 완료 |
| 작품 데이터 | films.html 안에 손으로 작성 | **아님 — 이번에 전환 필요** |
| 팝업 플레이어(`<dialog>` + iframe) | mcglobal.js 안에만 있음 | films가 쓰면 **복사본 2개가 생길 위험** → F-P3 |
| 회사 주소·전화 | films Contact, index 푸터(형식 다름), mcglobal(담당자 연락처라 다름) | 아님 — mcglobal 기획 P2에서 `partials/company.json` 후보로 미뤄 둔 항목 → F-P6 |
| 사무실 사진 3장 | films·mcglobal 둘 다 `office.css` 공용 + 각 HTML에 `<img>` 복사 | 부분(CSS만 공용) → F-P6 |
| 헤더 | 페이지마다 다름 | mcglobal 기획 P2 결정: 공용화 안 함. films도 전용 헤더 유지(이견 있으면 F-P6에서) |
| YouTube 캐시 | `data/youtube.json`(mcglobal 작품만) | films 영상도 같은 캐시를 쓸지 → F-P1 |

---

## 2. 대상 사용자와 핵심 시나리오

| 타깃 | 근거 |
|---|---|
| 1순위: 해외 공동제작사·세일즈사·영화제 프로그래머 | Return to Seoul(칸·오스카 숏리스트), 사랑의 고고학(예테보리·싱가포르), Production Service 4편(프랑스·대만 작품). 현재 본문이 영어 |
| 2순위: 국내 투자·배급·제작 관계자 | 제작·배급 작품 다수, 한글 제목 병기 |
| 3순위: 함께 일할 스태프·배우, 기자 | 전체 크레딧(누가 참여했는지)이 신뢰 근거 |
| 4순위: 관객 | 예고편, WATCH MC Films(comemc.net) 이동 |

**시나리오**
1. 해외 프로그래머가 영화제 카탈로그의 링크로 들어옴 → 첫 화면 아래 바로 포스터 그리드 → Return to Seoul 포스터 클릭 → 팝업에서 예고편 재생, 아래로 내려 "Co-production · MereCinema", 촬영·미술 등 한국 스태프 확인 → 닫고 Contact → 이메일.
2. 국내 촬영감독이 자기 참여작 확인 → 사랑의 고고학 팝업 → "Full credits" 펼침 → 부서별 이름 확인 → 페이지 주소 공유(작품 앵커).
3. 휴대폰(데이터 사용 중) → 포스터 이미지만 받음(영상 자동 로드 없음) → 관심 작품 탭 → 전체 화면 팝업에서 예고편 → 아래로 스크롤해 크레딧 → ←/→(하단 버튼)로 다음 작품.

---

## 3. 페이지·섹션 구성 (IA)

### 3-1. 리서치 — 국내외 영화사 홈페이지 (2026-12-01 직접 확인)

확인 방법: 각 사이트 목록·상세 페이지를 받아 구조를 읽음(화면 캡처가 아니라 페이지 내용 기준 — 그리드 열 수·애니메이션처럼 CSS로만 정해지는 것은 확인 못 한 경우 "미확인"으로 적음).

| # | 회사 (국가·성격) | 확인한 URL | 작품 목록 방식 | 상세 방식 | 예고편 | 크레딧 범위 | 회사 소개·연락처 |
|---|---|---|---|---|---|---|---|
| 1 | 외유내강 Filmmaker R&K (한국 제작사 — 베테랑·밀수) | [filmrnk.com](https://filmrnk.com/) · [Cinema](https://filmrnk.com/portfolios/) · [베테랑2](https://filmrnk.com/movie/veteran2/) | **세로 포스터** 약 28편, 최신순, 장르 필터(Show all · Director RYOO · Action · Drama …). 포스터 아래 제목 | **별도 상세 페이지**: 스틸 6장 → 제목·장르 → 시놉시스 → 개봉일·러닝타임·감독·주연·등급 → 이전/다음 작품 | 홈 "Latest Trailers" 블록에만 YouTube. 베테랑2 상세엔 없음 | 감독 + 주연 5명뿐 | About us · Contact Us 별도 페이지, 4개 언어 |
| 2 | 바른손이앤에이 (한국 제작·투자 — 상장사) | [포트폴리오](https://www.barunsonena.com/contents) | **세로 포스터**(400×621) + 번호·제목·개봉일 + "자세히보기", 28개씩 페이지 나눔 | 별도 상세 페이지 | (상세 미확인) | (상세 미확인) | COMPANY·BUSINESS·IR·CAREERS 2단 메뉴, 푸터 사업자 정보·대표 전화·이메일 |
| 3 | 시네마달 (한국 독립 다큐 제작·배급) | [cinemadal.com](https://www.cinemadal.com/) · [상세 예](https://www.cinemadal.com/9rmq52j5/?idx=173693244&bmode=view) | 세로 리스트: 포스터 + 국/영 제목 + **"감독│연도│장르│러닝타임" 한 줄** + 시놉시스 발췌, 연도별 목록 | 게시판형 상세 페이지: 포스터 → 정보 한 줄 → 시놉시스 국/영 → 연출의도 → 감독 필모 → 연락처 → 스틸 | 없음(확인 작품) | 감독만 | 상영 문의·배급 문의 메뉴 분리(문의 동선 명확) |
| 4 | 명필름 (한국 제작사) | myungfilm.com | **접속 실패**(인증서 오류) — 미확인 | | | | |
| 5 | A24 (미국 독립 제작·배급) | [Films](https://a24films.com/films) · [상세 예](https://a24films.com/films/marty-supreme) | 상단 "In theaters / Watch at home" 캐러셀(포스터·예고편 썸네일) + **"All films" 텍스트 표**(연도 그룹 · Film · Directed By · Starring) | 별도 상세 페이지: 16:9 키아트 + Trailer 버튼 → 시청 링크 → Videos 그리드 → **Details(Directed By · Written By · Cast · Info)** → 관련 작품 | Trailer 버튼 + 영상 그리드 | 감독·작가·주연만(촬영·편집 등 없음) | 메뉴 Film · TV · Music · Live · Notes · Shop. 연락처 없음 |
| 6 | NEON (미국 독립 배급) | [홈](https://neonrated.com/) · [Anora](https://neonrated.com/film/anora) | 히어로 1편 + 카드 줄(In Theaters · Coming Soon · Watch Now · **Award Winners — 이 줄만 포스터**), 목록 탭 All / In Theaters / Watch Now | 별도 상세 페이지: 키아트 + **Play Trailer** → 시놉시스 → **수상 블록** → Additional Details(감독·작가·주연 5·등급) → 스틸(Expand) → 추천 | Play Trailer 버튼 | 감독·작가·주연만 | 메뉴 안 About · Contact. 굿즈 비중 큼 |
| 7 | Annapurna (미국 제작) | [Film](https://www.annapurna.com/film) · [상세 예](https://www.annapurna.com/film/the-invite) | 연도 구분선 + 가로 이미지 목록, 분야 필터(Film · Interactive · TV · Theatre · Animation) | 별도 상세 페이지: 큰 배너 + Play → 로그라인 → Directed by · Writers · Cast → Gallery | Play 버튼 | 감독·작가·주연만 | Index · About · News · Jobs. 연락처 없음 |
| 8 | Aurora Films (프랑스 제작 — **Return to Seoul 제작사**) | [홈](https://www.aurorafilms.fr/en) · [Feature films](https://www.aurorafilms.fr/en/longsmetrages) | 가로 썸네일 그리드 19편(약 277×156), **썸네일에 제목 없음** | 별도 상세 페이지 | 목록엔 없음 | 목록엔 없음 | **홈 하단에 연락처 직접**(전화·이메일·주소 2곳·문의 폼) |
| 9 | Les Films du Losange (프랑스 배급 — **Return to Seoul 프랑스 배급**) | [Retour à Séoul](https://www.filmsdulosange.com/en/film/retour-a-seoul/) | (목록 미확인) | 별도 상세 페이지: 제목 + "Un film de" → 키 이미지 → Play(Vimeo 예고편) → 시놉시스 → 출연 10명 한 줄 → **Informations: Producers · Co-producers · Screenplay · Cinematography · Sound · Editing · Sets · Costumes · Music · Sound mixing** → 기술 정보(국적·제작연도·러닝타임·화면비·사운드·개봉일) → 영화제 → 배급·세일즈 → 보도 인용 → 다운로드 | Play(Vimeo) + HD 다운로드 | **조사한 곳 중 가장 자세함** — 부서장급 10개 역할, 굵은 라벨 + 이름, **성 대문자**(Thomas FAVEL) | 문의 폼, 뉴스레터 |
| 10 | mk2 films (프랑스 세일즈 — **Return to Seoul 해외 세일즈**) | [Return to Seoul](https://www.mk2films.com/en/film/return-to-seoul/) | (목록 미확인) | 별도 상세 페이지: "A film by" → 출연 4명 → **기술 정보 한 줄(파이프 구분)** → 영화제 로고(월계관) → 보도 인용 → 프레스킷 | 없음 | "A film by Davy Chou"만 | Pro 영역(프레스킷) |

제외: Plan B — 공식 사이트를 찾지 못함(`planbent.com`은 같은 이름의 미국 공연 제작사). 영화사 집·영화사 레드피터·영화사 봄 — 검색으로 공식 홈페이지를 찾지 못함(위키·DB 페이지만).

**리서치 결론**
1. **조사한 9곳 모두 작품 상세를 별도 페이지로 둔다.** 팝업 상세는 0곳 → 원뎁스 + 팝업은 차별점이지만, 별도 페이지가 주는 "작품별 주소(공유·검색)"를 다른 방법으로 챙겨야 함(F-P5).
2. **"스태프 전체 크레딧"을 웹에 공개한 곳은 없다.** 가장 자세한 Losange도 부서장급 10개 역할, A24·NEON·Annapurna·외유내강은 감독·작가·주연만. → 팝업은 **주요 스태프를 항상 보이고, 전체 크레딧은 펼치기**로(3-5).
3. **예고편은 "Play Trailer" 버튼 → 재생.** 목록에서 영상을 자동으로 트는 곳은 없음(현재 films.html의 12개 자동 재생과 반대).
4. **세로 포스터 그리드는 한국 영화사의 표준**(외유내강·바른손·시네마달). 해외는 가로 키아트·스틸 위주이고 NEON은 수상작 줄만 포스터. 포스터 아래 최소 정보(제목·연도), 상세 정보는 다음 단계.
5. 회사 소개·연락처: 한국은 별도 메뉴(멀티뎁스), 해외 독립사는 거의 없음. Aurora Films처럼 **홈 하단에 연락처를 직접** 두는 것이 원뎁스와 맞음.

**가져올 점 / 버릴 점**

| 가져올 점 | 출처 | 버릴 점 | 출처 |
|---|---|---|---|
| 세로 포스터 그리드 + 포스터 아래 제목 | 외유내강·바른손 | 작품마다 별도 상세 페이지 | 전부 |
| "감독│연도│장르│러닝타임" 정보 한 줄 | 시네마달·mk2 | 페이지 나눔(28개씩) | 바른손 |
| 라벨 + 이름 크레딧 형식, 성 대문자 표기, 역할 순서(Producers → Screenplay → Cinematography → Sound → Editing → Sets → Costumes → Music) | Losange | 썸네일에 제목 없음(무슨 작품인지 모름) | Aurora |
| Play Trailer 버튼 하나로 예고편 진입 | NEON·A24 | 목록 영상 자동 재생 | (현재 films.html) |
| 수상·영화제 블록을 크레딧보다 위에 | NEON·mk2 | 굿즈·구매·멤버십·뉴스레터 | A24·NEON |
| 이전/다음 작품 이동 | 외유내강 | 장르 필터(13편엔 과함) | 외유내강·Annapurna |
| 홈 하단 연락처 직접 노출 | Aurora | 2단 회사 메뉴(연혁·CI·IR) | 바른손 |

> 참고(크레딧 출처 관련): Losange·mk2의 Return to Seoul 공개 크레딧에는 제작사로 Aurora Films·Vandertastic·Frakas만 있고 맑은시네마는 없음. KOBIS에는 제작사 "(주)맑은시네마"로 등록(영화코드 20225512). → 맑은시네마 역할 표기의 근거 자료를 사용자에게 확인(U12).

### 3-2. 원뎁스 정의 (이 기획에서의 뜻)

- 모든 콘텐츠가 **films.html 한 페이지 + 작품 팝업** 안에서 끝난다. 작품 상세 페이지·하위 페이지를 만들지 않는다.
- 메뉴는 같은 페이지 안 이동(앵커)만. 예외: 외부 사이트 WATCH MC Films(comemc.net, 현재 그대로).
- 팝업 안에서 다른 페이지로 이동시키지 않는다(외부 링크를 둔다면 새 탭 — 현재 범위엔 없음).
- 작품마다 페이지 안 주소(앵커)는 둔다 — 공유·검색용(F-P5).

### 3-3. 새 정보 구조 (섹션 순서)

| # | 섹션 (id 예) | 목적 | 내용 | 자산 |
|---|---|---|---|---|
| 1 | 헤더 (`#navbar`) | 정체성·이동 | 로고 · **Films · Contact** · WATCH MC Films(외부, 새 탭). 메뉴 구성은 U9 | 로고 있음 |
| 2 | 첫 화면 (`#intro`) | 3초 안에 "어떤 영화사인지" | 슬로건 "CINÉMATOGRAPHE, INNER VITAL MOVEMENT" + 한 문장. **높이를 줄여 첫 화면 아래쪽에 포스터 그리드가 보이기 시작하게**(원뎁스·포스터 위주 목적). 배경 영상 유지 여부 U6 | `videos/Nature_Water_2K.mp4`(있음, 유지 여부 U6) |
| 3 | 차기작 (`#next`) | 현재 진행 작품 알림 | 전업주부 양과장 — Coming soon. 배치 U11 | `images/Housewife Teasing.png`(있음) |
| 4 | 작품 (`#films`) | 필모그래피 전체 | **포스터 그리드**(3-4). 클릭 → 팝업(3-5) | 포스터 **0/13 — 누락** |
| 5 | 회사 소개 (`#about`) | 회사 정체성·역할 | 현재 첫 화면 소개 4문단을 이곳으로 옮김(축약 여부 U6, Marketty 검토 대상) | 문구 있음 |
| 6 | Contact (`#contact`) + 푸터 | 문의 | 현재 그대로: ADDRESS · CONTACT(전화·이메일) · US OFFICE + 사무실 사진 3장 + 지도 + © | 있음 |

**공통 요소 목록 (단일 소스로 관리해야 함)**

| 요소 | 쓰이는 곳 | 단일 소스 | 결정 |
|---|---|---|---|
| 작품 데이터(제목·연도·역할·포스터·예고편·크레딧 …) | 포스터 그리드, 팝업, (향후) 공유 이미지·메타 | **필수** — 데이터 파일 하나 → build가 HTML 생성 | 파일 위치·형식 F-P1, 크레딧 저장 방식 F-P2 |
| 팝업 플레이어(열기·닫기·iframe 생성/제거·이전/다음·초점) | films, mcglobal | **필수** — 두 페이지에 같은 코드 복사 금지 | 공유 방식 F-P3 |
| head · © | 전 페이지 | 완료(partials) | — |
| 회사 주소·전화·이메일 | films Contact, index 푸터 | 권장 | F-P6 |
| 사무실 사진 블록 | films, mcglobal | 권장 | F-P6 |
| 헤더 | films 전용 | 공용화 안 함(mcglobal 결정 따름) | 이견 시 F-P6 |

### 3-4. 포스터 그리드 규칙

| 규칙 | 내용 |
|---|---|
| 비율 | 모든 칸 **세로 2:3 고정**(포스터 원본 비율이 달라도 칸은 같게 — 자르기/여백 방식은 Designy) |
| 포스터 위 | **글자·배지 없음**(포스터 자체 글자만). 상태 표시가 필요하면 작은 아이콘 하나까지(Designy) — mcglobal "썸네일 위 글자 없음" 원칙과 같음 |
| 포스터 아래 | 3줄 이내: ① 영문 제목 ② 한글 제목 ③ 연도 · 맑은시네마 역할(예: `2023 · Production, Distribution`). 감독·수상·크레딧은 팝업에만 |
| 순서 | 기본안: **현재 페이지 순서 그대로**(mcglobal 선례). 연도 역순·역할별 묶음 등은 U7 |
| 열 수·간격 | Designy. 목표: PC 1440에서 13편이 **스크롤 2화면 이내**, 휴대폰 390에서 2열 이상 |
| 필터·더 보기 | 두지 않음(13편, 요청 범위 밖 — 역할 필터는 8장 추가 제안) |
| 포스터 없는 작품 | 오픈 전 13장 모두 받는 것이 목표. 끝내 없으면 대체 규칙(같은 2:3 칸에 스틸 자르기 또는 제목 글자 칸 — Designy), 빈 칸·깨진 이미지 금지 |
| 예고편 없는 작품 | 그리드에서는 다른 작품과 똑같이 보임(구분 표시 없음). 팝업만 다름(3-5) |
| 차기작 | U11 기본안: 그리드 **위 별도 띠**(현재 이미지가 16:9이고 이미지 안에 글자가 많아 2:3 칸에 맞지 않음). 포스터가 나오면 그리드 첫 칸 + Coming soon으로 옮길 수 있음 |
| 클릭 | 포스터와 아래 글자 전체가 링크 1개(키보드 Enter로 열림). JS가 꺼지면 예고편 YouTube 페이지로 이동(mcglobal과 같은 동작, F-P3에서 확정) |

**화면 그림 — 데스크톱 (배치 참고용, 크기·열 수는 Designy)**
```
┌──────────────────────────────────────────────────────────────────┐
│ [MC 로고]                          FILMS   CONTACT   WATCH MC Films↗│
├──────────────────────────────────────────────────────────────────┤
│   CINÉMATOGRAPHE, INNER VITAL MOVEMENT                            │ 첫 화면(낮게)
│   한 문장                                                          │
├──────────────────────────────────────────────────────────────────┤
│   COMING SOON  전업주부 양과장  [차기작 이미지 16:9]                  │ U11
├──────────────────────────────────────────────────────────────────┤
│ FILMS                                                             │
│ ┌────┐ ┌────┐ ┌────┐ ┌────┐ ┌────┐                                │
│ │포스터│ │    │ │    │ │    │ │    │  ← 2:3, 글자 없음                │
│ │ 2:3 │ │    │ │    │ │    │ │    │                                │
│ └────┘ └────┘ └────┘ └────┘ └────┘                                │
│ Return to  Archaeology A Living  Metaverse Vanishing               │
│ Seoul      of Love     Being     – VR                              │
│ 리턴 투 서울 사랑의 고고학 천화     메타버스   배니싱: 미제사건            │
│ 2022 ·     2023 ·     2017 ·    … ·       2021 ·                   │
│ Co-production Production…                 Production Service       │
│ … 13편 …                                                          │
├──────────────────────────────────────────────────────────────────┤
│ ABOUT  소개 문단                                                    │
├──────────────────────────────────────────────────────────────────┤
│ CONTACT  ADDRESS │ CONTACT │ US OFFICE  [사무실 3장] [지도]   ©        │
└──────────────────────────────────────────────────────────────────┘
```
**모바일**
```
┌────────────────────────┐
│ [로고]   FILMS CONTACT …│ ← 메뉴 처리 Designy
│ 슬로건 + 한 문장          │
│ COMING SOON [차기작]     │
│ FILMS                   │
│ ┌────┐ ┌────┐           │ ← 2열 이상
│ │2:3 │ │2:3 │           │
│ └────┘ └────┘           │
│ 제목 / 한글 / 연도·역할    │
│ …                       │
│ ABOUT / CONTACT / ©     │
└────────────────────────┘
```

### 3-5. 팝업 구성 (예고편 + 크레딧)

**내용 순서 (위 → 아래)** — 순서는 Planny 확정안, 모양은 Designy

| 순서 | 블록 | 내용 | 없을 때 |
|---|---|---|---|
| 1 | 예고편 | YouTube 플레이어(`youtube-nocookie.com`, 소리·컨트롤 있음). 영상 종류가 예고편이 아니면 작게 표시(Teaser / Behind the scenes) | 플레이어 자리에 포스터(또는 스틸)를 크게. "예고편 없음" 같은 문구는 넣지 않음 |
| 2 | 제목 | 영문 제목 · 한글 제목(원제가 다른 해외 작품은 원제 병기, 예: #jesuislà) | — |
| 3 | 정보 한 줄 | `연도 │ 러닝타임 │ 국가 │ 장르` (시네마달·mk2 형식). 장르는 선택 | 없는 값은 빼고 이어 씀 |
| 4 | 맑은시네마 역할 | 예: `MereCinema — Co-production` | — (필수) |
| 5 | 영화제·수상 | 한 줄에 하나, 최신 → 과거 | 블록 숨김 |
| 6 | 시놉시스 | 1~3문장(요청 범위 밖 — 넣을지 U3-b) | 블록 숨김 |
| 7 | Directed by | 감독 | — (필수) |
| 8 | Cast | 주연 순서대로, 배역명 선택 | 블록 숨김(다큐 등) |
| 9 | Key Crew (주요 스태프) | 4-4 표준 순서, "역할 라벨 + 이름" | 블록 숨김 |
| 10 | Companies | Production · Co-production · In association with · Distribution · International Sales | 있는 줄만 |
| 11 | **Full credits (전체 크레딧)** | 부서별 묶음, **기본 접힘**. 펼치면 부서 제목 + "역할 / 이름" 목록 | 버튼 자체를 숨김 |
| 12 | 출처 표기(선택) | 예: "Credits: end credits / KOBIS, checked 2026-12" — 표시 여부 U3 | — |
| 하단·모서리 | 닫기 ✕ · 이전 ‹ · 다음 › · "3 / 13" | mcglobal 팝업과 같은 조작 | — |

**긴 크레딧 처리**
- 주요 스태프(Key Crew)는 항상 보임 — 최대 약 15줄(4-4 표준 역할). 전체 크레딧은 "Full credits" 버튼으로 펼침(기본 닫힘, 펼친 상태는 키보드·화면 읽기 프로그램에 알림).
- 펼친 크레딧은 **팝업 안에서 세로 스크롤**(페이지 뒤는 잠금). 부서 제목(예: Camera, Lighting, Art, Sound …)으로 묶고, PC에서는 여러 단(Designy)으로 길이를 줄임.
- 이름이 수백 명인 경우도 견뎌야 함 — 팝업을 열 때만 보이게 하고, 데이터 양이 페이지 무게에 주는 영향은 F-P2에서 결정.
- 이전/다음으로 작품을 바꾸면: 크레딧 펼침 해제, 팝업 스크롤 맨 위, 이전 영상 정지·제거.
- 크레딧을 읽느라 아래로 스크롤해도 영상은 계속 재생(소리 유지). 플레이어를 위에 고정할지는 Designy(휴대폰 화면 높이 고려).
- 브라우저 찾기(Ctrl/Cmd+F)로 이름을 찾을 수 있으면 좋음(펼친 상태 기준) — 구현 방식 F-P2.
- 크레딧 데이터가 아직 없는 작품: 블록 9·11을 숨기고 감독·역할만. 빈 제목("Key Crew"만 있고 내용 없음) 금지.

**화면 그림 — 팝업 데스크톱 (참고)**
```
┌──────────────────────────────────────────────────────────────┐
│                                                          (✕) │
│ (‹)   ┌────────────────────────────────────────┐       (›)   │
│       │        YouTube 예고편 16:9               │             │
│       └────────────────────────────────────────┘             │
│       ARCHAEOLOGY OF LOVE  사랑의 고고학                3 / 13   │
│       2023 │ 162 min │ South Korea, France                   │
│       MereCinema — Production, Distribution                   │
│       46th Göteborg Film Festival – Ingmar Bergman Competition│
│       33rd Singapore IFF – Asian Feature Film Competition     │
│       Directed by   LEE Wanmin                                │
│       Cast          …                                         │
│       Screenplay    …          Director of Photography  …     │
│       Producer      …          Editor                   …     │
│       Production    MereCinema, Zzzam Films                   │
│       Distribution  MereCinema, Atnine Film                   │
│       [ Full credits ▾ ]  ← 펼치면 부서별 전체 목록, 팝업 안 스크롤  │
└──────────────────────────────────────────────────────────────┘
```
(Companies 예시 값은 KOBIS 조회 결과 — 표기·영문명은 데이터 확정 때 사용자 확인)

---

## 4. 콘텐츠 목록

### 4-1. 문구 초안 (본문 언어는 U5 — 기본안 현재처럼 영어 + 한글 제목 병기. Marketty 검토 대상)

| 위치 | 초안 |
|---|---|
| `<title>` | MereCinema (맑은시네마) — Films |
| meta description | MereCinema is a Seoul-based film company producing, co-producing and distributing independent films since 2014 — Return to Seoul, Archaeology of Love, A Living Being. |
| 첫 화면 슬로건 | CINÉMATOGRAPHE, INNER VITAL MOVEMENT (오타 수정 — U6) |
| 첫 화면 한 문장 | MereCinema has been making good films across the continents as an inner vital movement since 2014. (현재 첫 문단) |
| 차기작 라벨 | COMING SOON |
| 작품 섹션 제목 | FILMS |
| 역할 표기(통일안) | Production · Co-production · Distribution · Production Service (대소문자 통일, 여러 개는 쉼표) |
| 팝업 라벨 | Directed by · Cast · Screenplay · Producer … (4-4) · Production · Co-production · Distribution · International Sales · Festivals & Awards · Full credits · Close |
| 영상 종류 라벨 | Trailer · Teaser · Behind the scenes |
| 회사 소개 제목 | ABOUT (본문 = 현재 4문단, 축약 여부 U6) |
| Contact | 현재 그대로(ADDRESS / CONTACT / US OFFICE) |
| 푸터 | © 2026 MereCinema, Inc. All rights reserved. (partials 그대로) |

### 4-2. 작품별 필요 데이터 (데이터 1건 = 작품 1편)

| 필드 | 필수 | 설명 | 출처 | 현재 보유 |
|---|---|---|---|---|
| id | 필수 | 영문 소문자-하이픈(공유 앵커용, 바뀌지 않음) 예: `archaeology-of-love` | 새로 정함 | 없음 |
| title | 필수 | 영문 제목(표기 확정본) | 현재 페이지 | 13 |
| title_ko | 필수 | 한글 제목 | 현재 페이지 | 13 |
| title_original | 선택 | 원제(해외 작품) 예: `#jesuislà` | 사용자 | — |
| year | 필수 | 연도(기준 U13) | 사용자 / KOBIS | 일부(1-2 참고값) |
| runtime | 선택 | 분 | KOBIS / 사용자 | 1(사랑의 고고학) |
| countries | 선택 | 제작 국가 | KOBIS / 사용자 | 1 |
| genre | 선택 | | KOBIS | — |
| mc_roles | 필수 | `production` · `co-production` · `distribution` · `production-service` 중 1개 이상 | 현재 페이지(근거 U12) | 13 |
| director | 필수 | 감독(표기 규칙 U5) | 현재 페이지 | 13 |
| poster | 필수 | 포스터 이미지 경로 | **사용자 제공** | **0** |
| trailer.youtube | 선택 | YouTube ID(@MereCinema_Seoul 채널 — U4) | 현재 페이지 | 12 |
| trailer.kind | 선택 | `trailer` · `teaser` · `bts` | 채널 영상 제목 | 12(1-2 표) |
| trailer.start | 선택 | 재생 시작 초 | — | — |
| festivals | 선택 | 영화제·수상 목록(연도·영화제·부문·결과) | 현재 페이지 / 사용자 | 2 |
| synopsis | 선택 | 1~3문장(U3-b) | 사용자 | — |
| cast | 선택 | `[{name, character?}]` 주연 순 | 사용자 / KOBIS | — |
| key_crew | 선택 | `[{role, names[]}]` 4-4 순서 | 사용자 / KOBIS | — |
| companies | 선택 | production · co_production · in_association · distribution · sales 각 목록 | KOBIS / 사용자 | 1 |
| full_credits | 선택 | `[{dept, entries:[{role, names[]}]}]` 부서별 | **사용자 제공(엔딩 크레딧)** / KOBIS·KMDb | — |
| credits_source · credits_checked | 선택 | 출처·확인일 | — | — |
| coming_soon | 선택 | 차기작 표시 | — | 1 |
| still / popup_image | 선택 | 예고편 없을 때 팝업 이미지 | 사용자 | 1(`ADaySeoul.png`) |

### 4-3. 데이터 구조 제안 (예시 — 파일 위치·최종 형식은 Programmy F-P1·F-P2)

```json
{
  "id": "archaeology-of-love",
  "title": "Archaeology of Love",
  "title_ko": "사랑의 고고학",
  "year": 2023,
  "runtime": 162,
  "countries": ["South Korea", "France"],
  "mc_roles": ["production", "distribution"],
  "director": "LEE Wanmin",
  "poster": "images/films/archaeology-of-love.jpg",
  "trailer": { "youtube": "PPZTaHH5niA", "kind": "trailer" },
  "festivals": [
    { "year": 2023, "event": "46th Göteborg Film Festival", "section": "Ingmar Bergman Competition" },
    { "year": 2022, "event": "33rd Singapore International Film Festival", "section": "Asian Feature Film Competition" }
  ],
  "cast": [{ "name": "…" }],
  "key_crew": [
    { "role": "Screenplay", "names": ["…"] },
    { "role": "Director of Photography", "names": ["…"] }
  ],
  "companies": {
    "production": ["MereCinema", "Zzzam Films"],
    "distribution": ["MereCinema", "Atnine Film"],
    "sales": ["Studio Bonanza"]
  },
  "full_credits": [
    { "dept": "Camera", "entries": [{ "role": "1st AC", "names": ["…"] }] }
  ],
  "credits_source": "end credits (user)",
  "credits_checked": "2026-12-01"
}
```
- 순서 = 파일 안 순서 = 페이지 순서(mcglobal과 같은 규칙).
- 영화제 연도·회차, 회사 영문명(Zzzam Films·Atnine Film·Studio Bonanza)은 KOBIS 조회 값을 예로 넣은 것 — 확정 전 사용자 확인.

### 4-4. 크레딧 표준 역할 순서 (Key Crew)

Losange(Return to Seoul 배급사)의 역할 순서를 기준으로, 한국 엔딩 크레딧 관행 역할을 더함. 작품에 없는 역할은 건너뜀.

| 순서 | 영문 라벨 | 한국어 | 비고 |
|---|---|---|---|
| 1 | Screenplay | 각본 | 원작이 있으면 "based on …" |
| 2 | Producer | 프로듀서 | 한국 크레딧의 "제작"·"프로듀서" 구분은 U3-c |
| 3 | Executive Producer | 제작총괄·기획 | 〃 |
| 4 | Co-producer | 공동제작(사람) | 회사는 Companies 블록 |
| 5 | Director of Photography | 촬영 | |
| 6 | Lighting | 조명 | |
| 7 | Production Design | 미술 | Losange "Sets" |
| 8 | Editing | 편집 | |
| 9 | Music | 음악 | |
| 10 | Sound | 사운드(동시녹음 · 사운드 디자인 · 믹싱) | Losange는 Sound / Sound mixing 분리 |
| 11 | Costume | 의상 | |
| 12 | Make-up & Hair | 분장·헤어 | |
| 13 | VFX | 시각효과 | 있으면 |
| 14 | Casting | 캐스팅 | 있으면 |

- 감독(Directed by)은 Key Crew 위에 따로(3-5 순서 7).
- 이름 표기 규칙은 U5(현재 페이지는 한국인 "LEE Wanmin"(성 먼저), mcglobal은 "Hanki GOH"(이름 먼저) — 사이트 안에서 다름).
- Production Service 작품(Vanishing, #jesuislà, T.A.N.K 2, Cities of Last Things)은 크레딧 범위가 다름(해외 본 제작진 전체 vs 한국 촬영분만) — U3-d.

### 4-5. 자산

원칙: **영상은 전부 YouTube(자체 영상 파일 추가 금지 — check.py 오류)**, 이미지는 포스터 위주.

| 자산 | 경로(제안) | 상태 | 처리 |
|---|---|---|---|
| 포스터 13장 | `images/films/<id>.jpg`(폴더·이름 규칙 F-P4) | **누락 — 사용자 제공** | 웹용 축소본은 build(IMAGE_VARIANTS 방식, F-P4). 권리 U2 |
| 차기작 이미지 | `images/Housewife Teasing.png` | 있음(파일 이름 공백 — check.py 경고 대상) | 이름 정리 F-P4. 포스터가 나오면 교체 |
| A Day, Seoul 이미지 | `images/ADaySeoul.png` | 있음(포스터인지 스틸인지 미확인) | 포스터 아니면 팝업 이미지로 |
| 예고편 12편 | YouTube ID만 | 있음(@MereCinema_Seoul) | 2편은 BTS — U4 |
| 배경 영상 | `videos/Nature_Water_2K.mp4`(15MB) | 있음(index 공용) | U6 / STATUS 답변 대기 1과 함께 |
| 공유 이미지(og:image) | — | 없음 | 대표 포스터 또는 기존 이미지 — 사용자 선택(U10과 함께), 만들지 않음 |
| 크레딧 원본 | — | **누락** | U3 |
| 사무실 사진·지도 | `images/Office0N-800/1600.jpg`, Google 지도 iframe | 있음 | 그대로 |

---

## 5. 동작/인터랙션 요구사항

| 항목 | 데스크톱 | 모바일 |
|---|---|---|
| 페이지 열기 | YouTube 플레이어·스크립트 **0개**. 포스터는 화면에 가까워질 때 불러오기 | 같음 |
| 첫 화면 | 낮은 높이, 아래쪽에 포스터가 보이기 시작. 배경 영상 여부 U6 | 같음. 배경 영상이면 데이터 절약 고려(Designy·Programmy) |
| 스크롤 | 섹션 단위 강제 끊김(`scroll-snap`) **없앰** — 그리드·크레딧을 자유롭게 읽게 | 같음 |
| 포스터 호버 | 밝기·확대 정도의 가벼운 반응(Designy) | 없음(탭) |
| 포스터 클릭/탭 | 팝업 열림 + 예고편 재생. 열자마자 재생 vs 재생 버튼 누를 때 — U4-b(기본안: mcglobal과 같이 **열자마자 재생**) | 같음, 팝업은 전체 화면 |
| 팝업 안 | 예고편 → 정보 → 크레딧 순 세로 스크롤, 뒤 페이지 스크롤 잠금 | 같음 |
| Full credits | 버튼으로 펼침/접기 | 같음(터치 영역 44px 이상) |
| 이전/다음 | ‹ › 버튼, 키보드 ←/→, 그리드 순서대로 순환, "n / 13" | 하단 버튼 |
| 닫기 | ✕, Esc, 어두운 배경 클릭 | ✕(배경 탭으로는 안 닫힘 — mcglobal과 같음) |
| 닫을 때 | 영상 정지·플레이어 제거(소리 남지 않음), 초점은 누른 포스터로 | 같음 |
| 예고편 없는 작품 | 팝업에 포스터/스틸 크게 + 같은 정보·크레딧 | 같음 |
| 작품 앵커 | `films.html#<id>` 로 열면 그 포스터 위치로 이동. 팝업 자동 열기 여부 F-P5 | 같음 |
| 헤더 | 스크롤하면 바탕(현재 동작 유지) | Designy |
| 연락처 | 이메일 = 메일 앱 | 전화 탭 = 전화 걸기, 메일 탭 = 메일 앱 |
| 움직임 줄이기 설정 | 애니메이션 끔 | 같음 |
| JS 꺼짐 | 포스터·제목 목록은 보임, 클릭 시 YouTube 예고편 페이지(예고편 없으면 이미지) | 같음 |

**접근성**
- 포스터 = 링크(또는 버튼) 1개, 키보드로 열기. 이름 = 영문 제목 + 한글 제목 + 연도. 포스터 이미지 `alt`는 같은 링크 안 제목과 중복되지 않게(mcglobal 규칙: `alt=""`) — Designy·Programmy.
- 팝업: 열리면 초점이 팝업으로, 닫으면 누른 포스터로. 팝업 이름 = 작품 제목. iframe `title` = "<제목> — trailer".
- Full credits 버튼은 펼침 상태를 알림. 크레딧 목록은 표 또는 정의 목록 등 화면 읽기 프로그램이 "역할-이름" 짝을 읽을 수 있는 구조(Programmy).
- 글자 대비 4.5:1 이상, 터치 영역 44px 이상.
- `lang`: 본문 언어에 맞춤(U5 결정 후), 한글 제목에는 한국어 표시(F-P7).

---

## 6. 수용 기준 (체크리스트)

- [ ] films.html 한 페이지 안에서 모든 작품 정보를 볼 수 있다. 작품 상세용 다른 페이지가 없다.
- [ ] 페이지를 열고 끝까지 스크롤해도 YouTube 플레이어가 하나도 로드되지 않는다(포스터를 눌렀을 때만 1개).
- [ ] 작품 섹션은 2:3 포스터 그리드이고, 포스터 위에 글자가 겹치지 않는다(포스터 자체 글자·작은 아이콘 제외).
- [ ] 확정된 작품 전부가 확정된 순서대로 보이고, 포스터 아래 영문 제목·한글 제목·연도·역할이 데이터와 같다.
- [ ] 포스터를 누르면 팝업에 예고편(있는 작품)과 3-5 순서의 정보가 나온다. 예고편이 없는 작품은 포스터/스틸이 대신 보이고 빈 플레이어가 없다.
- [ ] 크레딧 데이터가 있는 작품은 Key Crew가 4-4 순서로 보이고, Full credits를 펼치면 부서별 전체 목록이 팝업 안에서 스크롤된다. 데이터가 없는 블록은 제목째 숨겨진다.
- [ ] 팝업: ✕·Esc로 닫히고 소리가 멈춘다. ←/→와 버튼으로 이전/다음 작품, 이동 시 크레딧 접힘·맨 위. 키보드만으로 열기·닫기·이동·펼치기가 된다.
- [ ] 작품 1편 추가 = **작품 데이터 파일 한 곳 + 포스터 파일**만 → build 후 그리드·팝업이 함께 바뀐다.
- [ ] 팝업 동작 코드가 mcglobal과 복사본으로 따로 존재하지 않는다(F-P3 결정대로 공유 또는 의도적 분리를 문서화).
- [ ] 예고편 영상 ID는 U4에서 정한 채널 영상이다(점검 스크립트가 확인).
- [ ] 저장소에 영상 파일이 새로 추가되지 않았다.
- [ ] `scroll-snap` 강제 끊김이 없다. 390px에서 가로 넘침이 없다.
- [ ] Contact 정보(주소·전화·이메일·US Office·사무실 사진·지도)가 현재와 같다.
- [ ] title·description·공유 이미지가 있고, `lang`이 본문 언어와 맞다. 첫 화면 오타가 없다.
- [ ] 로딩 목표(mcglobal P4와 같은 기준 제안): 페이지 열 때 YouTube 요청 0건, 첫 화면 LCP 2.5초 이내(휴대폰 4G), 스크롤 전 전송량 1MB 이하(배경 영상 유지 시 이 기준은 U6 결정에 따라 조정).
- [ ] `python3 tools/build.py && python3 tools/check.py` 오류 0건(깨진 링크·미사용 코드(구 films.css 섹션·자동 재생·패럴랙스 JS)·공통 부분 불일치).
- [ ] 개편 전후 캡처(1440 / 390) + 팝업(예고편 있음·없음·크레딧 펼침) 캡처로 보고. 이전 디자인 백업(mcglobal과 같은 방식 — git 태그 + docs/backup).

---

## 7. 확인 필요 사항 (사용자 결정 — 추측으로 확정하지 않음)

### 7-0. 사용자 답변 (2026-12-01)

| # | 결정 |
|---|---|
| U1·U4 | **13편 모두 그리드에 포함** + 차기작(처음엔 예고편 없는 3편 제외 → 포스터 원본이 모두 있어 사용자가 재결정, 12-01). 예고편 없는 3편(Metaverse – VR, L'Enfant et le Poulpe, A Day, Seoul)은 팝업 영상 자리에 포스터를 크게 보여 주고 크레딧만 표시. Metaverse·L'Enfant의 메이킹 영상을 'Behind the scenes'로 붙일지는 Designy·구현 단계에서 제안 후 확인. 가능한 변화들(2005) 추가 여부는 미정 |
| U2 | 포스터 **사용 권리 OK(해외 작품 포함, 사용자 확인) — Lawyer 검토 생략**. 원본 = 사용자 보관 폴더 `/Volumes/MC_SSD2TB/MC/[MC]/[법인]/포트폴리오/Features/@포스터/` — `All/` 9편(ReturnToSeoul.jpeg, Archaeologyoflove.jpg, ALivingBeing.jpeg, Vanishing.jpg, #iamhere.jpg, TANK.jpg, CitiesofLastThings.jpg, WarmAfterAll.jpg, HanRiver.jpg, 모두 1000×1360 ≈ 1:1.36) + 백두대간 `20230919_백두대간/Main-Poster-Bekdu-v3_LQ.jpg`(1600×2370 ≈ 1:1.48) + `All/Metaverse.jpg`·`All/ChildandOctopus.JPG`(1000×1360) + A Day, Seoul `어떤날서울/ADaySeoul01.jpeg`·`ADaySeoul02.jpeg`(1000×1360, 둘 중 선택 필요 — 02는 파일명 앞에 보이지 않는 문자 있음). **Warm After All(짐작보다 따뜻하게)은 `All/WarmAfterAll.jpg` 대신 `20160519_짐작보다따뜻하게/짐작보다따뜻하게_포스터_A형.pdf` 사용(사용자 지정 12-01) — 인쇄용 PDF 1쪽·192MB라 웹용 JPG 변환 필요(F-P4).** **Han River(한강블루스)는 `All/HanRiver.jpg` 대신 `20160922_한강블루스/웹용이미지파일/HanRiver_Poster_B형.jpg` 사용(사용자 지정 12-01) — 16418×23623·44MB(≈1:1.44)라 축소본 생성 필요(F-P4).** **A Living Being(천화)은 `All/ALivingBeing.jpeg` 대신 `20180125_천화/04_메인포스터/01_최종/jpg/천화_메인포스터_450x621(print).jpg` 사용(사용자 지정 12-01) — 같은 폴더의 695x995판과 디자인 동일, 비율(≈1:1.375)이 다른 포스터(1:1.36)에 더 가까워 450x621판 선택. 5386×7406·20MB·**CMYK**라 sRGB 변환 + 축소본 필요(F-P4).** 웹 수집 안 함. **3-4의 2:3 가정과 실제 비율이 다름 → F-P4·Designy에서 처리** |
| U3 | 크레딧 출처 = **KOBIS·KMDb에서 수집**(1차). 범위는 두 출처에 등록된 만큼. 직함 영문 표기·출처 표시는 미정 |
| U12 | Return to Seoul의 맑은시네마 역할 = **공동제작사(Co-production)** |
| F-P3 | **mcglobal은 지금 그대로 둔다**(사용자 12-01). 공용 팝업(`js/player.js`·`css/player.css`·`partials/player-controls.html`)은 films가 먼저 쓰고, mcglobal 전환은 나중 별도 작업. 그 사이 팝업 로직이 mcglobal.js와 player.js 두 곳에 있는 상태 → STATUS 다음 할 일에 전환 작업으로 남김 |
| U5(일부) | 크레딧 스태프 이름 = **영문·한글 병기**(예: LEE Wanmin 이완민). 영문은 공식 표기(KMDb 영문명·영문 크레딧·본인 표기)를 우선, 없으면 로마자 초안을 만들어 사용자 확인. 영문 이름 순서 규칙(성 먼저/이름 먼저)은 U5 나머지로 미정 |
| U2(추가) | A Day, Seoul 포스터 = **`어떤날서울/ADaySeoul01.jpeg`** |
| 크레딧 미등록 5편 | Metaverse – VR, A Day, Seoul, Bekdu, L'Enfant et le Poulpe, T.A.N.K 2 — **사용자가 영상자료를 주면 엔딩 크레딧을 화면에서 추출**해 데이터로 만든다(사용자 12-01). 받기 전까지는 기본 정보만 |
| U6ⓐ / D1 | 첫 화면 배경 = **물결 영상(Nature_Water_2K.mp4) 유지**(사용자 12-01 — 디자인 명세 기본안) |
| U5 / D2 | 한국인 영문 이름 = **성 먼저, 성 대문자**(LEE Wanmin 이완민). 해외 스태프는 이름 먼저 + 성 대문자(Davy CHOU). films 기준이며 mcglobal("Hanki GOH")과 다름 |
| U5 / D3 | 영문 제목 = **Title Case 통일**(Return to Seoul, Archaeology of Love) |
| U9 / D4 | 메뉴 FILMS · CONTACT · WATCH MC FILMS ↗, **로고 = 이 페이지 맨 위** |
| U4ⓑ / D6 | Metaverse – VR·L'Enfant et le Poulpe 팝업에 **메이킹 영상을 'BEHIND THE SCENES' 라벨로 붙임**(fIqdYPJwwWg, gAkEx7OSLRA — @MereCinema_Seoul). A Day, Seoul만 영상 없음(포스터 크게) |
| U13 / D10 | 카드 연도 = **제작연도**(미개봉작 포함 13편 모두 연도 표시) |
| D4(데이터) | Return to Seoul 칸 주목할 만한 시선(2022)·95회 오스카 국제장편 예비후보(캄보디아 출품) 문구 **유지** — KOBIS·KMDb 미기재일 뿐 공개 사실 |
| D3(데이터) | KOBIS와 KMDb가 다른 항목(제작국가·제작사·배급사·출연자 이름·러닝타임) = **KOBIS 기준**, KOBIS에 없는 항목만 KMDb |
| D7·D14(데이터) | 해외 작품 크레딧 = KMDb + **공식 배급사·제작사 크레딧으로 보완**(예: Return to Seoul — Les Films du Losange의 편집·음악·사운드·믹싱·의상) |
| D15(데이터) | 팝업에 크레딧 **출처 표시 안 함** |
| D9(데이터) | Han River 역할 = **Distribution, Co-presenter** |
| D12(데이터) | T.A.N.K 2 = **Series 표시**(팝업 작품 정보 줄, 예: Series · 10 × 10 min) |
| D1(데이터) | **스태프 목록 = KMDb**(KOBIS 오픈API 안 씀). 작품 정보·출연자는 KOBIS 기준(D3) |
| D5(데이터) | Metaverse = KOBIS 20239970(2022, 단편 25분 50초), Bekdu = KOBIS 20234228(2022, 단편 11분) — **같은 작품 확인** |
| D13(데이터) | ① 공식 영문 미확인 이름 = **국립국어원 로마자 표기법으로 초안 → 주요 스태프 목록을 사용자 확인** ④ 크레딧의 '조나단박/조나단 박'(Return to Seoul·#iamhere 프로듀서) = **Bekdu 감독 K.Jonathan PARK와 같은 사람** → 영문 하나로 통일 |
| U7 | 작품 순서 = **현재 films 순서 그대로**(1-2 표 순) |
| D8(데이터) | Cities of Last Things·T.A.N.K 2(및 #iamhere·Vanishing) 역할 **Production Service 그대로**(사용자 확인 — 근거 있음) |
| U10 | 공유 이미지(og:image 1200×630) = **포스터 모음**(그리드 첫 줄 5장, build가 자동 생성) |
| D7(디자인)·D11(데이터) | Cities of Last Things(`All/CitiesofLastThings.jpg`)·Bekdu(`All/Bekdu.jpg`, _LQ) **지금 파일로 진행**, 더 좋은 파일이 생기면 교체 |
| U11 / D5 | 차기작 전업주부 양과장 영문 제목 = **Housewife Mr. YANG**. 그리드 위 낮은 띠 + 현재 이미지 |
| **U8** | **역할은 3가지만: Production / Distribution / Production Service.** Co-production → Production으로, Co-presenter → Distribution으로 통합(사용자 12-01). 따라서 공개 표기: Return to Seoul = **Production**(U12 '공동제작'은 사실관계로만 기록), Han River = **Distribution**(D9 'Co-presenter' 표시는 취소). 여러 역할은 쉼표(예: Production, Distribution) |
| D12(포스터) | T.A.N.K 2 세로 포스터 = **사용자가 나중에 제공**(All 폴더에 넣을 예정). 받기 전 구현은 빈 칸 처리 방식으로 |
| 영문 이름 규칙 (romanization 1-0, 12-01) | **Q1 붙여 쓰기**(MIN Byungkook, LEE Sangmin, LEE Mooyoung, MAENG Juhyun) / **Q2 공식 성 철자 그대로**(Jeong·Choe 등 유지) / Q3 K. Jonathan PARK·Steve M. CHOE 이름 먼저(점 뒤 띄움) / Q4 한글 없는 해외 스태프 영문만 / Q5 원어 미확인 14명 한글만 / Q6 Wi Ding HO / Q7 동명 18명 같은 사람 / **Q8 출연자는 주연급만 영문 병기**(KMDb 영문 출연명 오류 있어 확인 필요), 나머지 출연자는 한글만. 출처 충돌(1-1)은 추천안대로: SHIN Bokoung, LEE Chungyeon, KANG Donggeon, NAM Yunseok, Éric LARTIGAU, Edouard WEIL(한글 에드아르드 웨일) |
| Return to Seoul 프로듀서 라벨 | **해외 크레딧 기준**: Producer = Charlotte VINCENT, Katia KHAZAK / Associate Producer = HA Minho / Production Manager = Rémi VEYRIÉ, K. Jonathan PARK |
| U13(추가) | L'Enfant et le Poulpe = **2019**, T.A.N.K 2 = **2017** (사용자 확인 12-01) |
| U10(영화제) | 팝업 영화제 목록 = **주요 영화제·수상만, 작품당 최대 5개 정도**. 고를 목록은 Planny 초안 → 사용자 확인 |
| 카피 | meta description·역할/직함 영문·영화제 영문·소개 문구 = **Marketty 검토 후 확정** |
| 디자인 검수 후 (12-01) | 영화제 = **작품당 5개만**(나머지는 넣지 않음, 펼치기 없음). 사무실 사진 = **600~768px 3열 유지, 599px 이하만 1열**. 스태프 '원석박' 한글 → 박원석 |
| 카피 (사용자 12-01) | 첫 화면 문장 = **Marketty A안**(MereCinema is a Seoul-based film company — producing and distributing films, and providing production services, since 2014.) / ABOUT = **Marketty 3문단 제안문**(blockchain 삭제, from VR to AI) / Return to Seoul 팝업 회사 줄 = **Aurora Films, Vandertastic, Frakas Productions, MereCinema 함께**(카드 역할 Production 유지) / title = MereCinema (맑은시네마) — Korean Film Production & Distribution, meta description = **A안(작품명 포함)** |
| **디자인 재검토 (12-02, 사용자)** | 구현본 디자인(첫 화면·그리드·차기작·ABOUT·CONTACT·톤·글꼴) **전부 불만 → Designy 3방향 시안 비교**(`docs/specs/2026-12-02-films-design-options.md`). **팝업은 유지.** **첫 화면 = 물결 영상 + 옛 films.html 소개 문구(슬로건 + 4문단) 글자 그대로**(슬로건 철자 수정만), 화면 높이 100%로 **처음엔 물결·소개만 보이고 스크롤하면 포스터**. → 위 '카피' 줄의 첫 화면 A안은 첫 화면에서 쓰지 않음(ABOUT 처리는 시안에서) |
| **카테고리 (12-02, 사용자)** | 작품 영역을 **처음부터 3개 구획(단)으로 나눔: Production → Production Service → Distribution**(순서 사용자 정정 12-02)(구획마다 제목). 필터·All 버튼 없음. 역할이 2개인 작품(사랑의 고고학·천화·A Day, Seoul)은 두 구획에 모두 나옴. 팝업 ‹ ›는 그 구획 안에서만. 구획 안 순서 = 현재 순서 |
| **구획 구성 (12-02, 사용자)** | **Production** = Return to Seoul → Archaeology of Love → A Living Being → A Day, Seoul → Metaverse – VR → L'Enfant et le Poulpe → Bekdu(A Day, Seoul은 제작에만 — **역할 Production 하나로 변경**, 천화 다음) / **Distribution** = Archaeology of Love, A Living Being, Warm After All, Han River / **Production Service** = Vanishing, #jesuislà, T.A.N.K 2, Cities of Last Things. **Short Film 표시** = Metaverse – VR, L'Enfant et le Poulpe, Bekdu |
| **구획 재정정 (12-02, 사용자 — 위 '카테고리'·'구획 구성' 줄 대체)** | 작품 구획 = **형식별 Features → Shorts → Series**. 역할(Production / Distribution / Production Service)은 구획이 아니라 **카드·팝업 설명 줄에 표시**(이전 방식). Features = Return to Seoul → Archaeology of Love → A Living Being → A Day, Seoul → Vanishing → #jesuislà → Cities of Last Things → Warm After All → Han River / Shorts = Metaverse – VR → L'Enfant et le Poulpe → Bekdu / Series = T.A.N.K 2. 중복 카드 없음. A Day, Seoul 역할 = Production. Short Film·Series 라벨은 팝업 정보 줄에만. 팝업 ‹ ›·n/N은 구획 기준 |
| T.A.N.K 2 포스터 (12-02, 사용자) | Series 구획이 한 편뿐이라 **가로 포스터 사용**: `@포스터/20180601_TANK2/TANK2.jpg`(1000×563). 1000:1360 규칙의 예외(가로 16:9 칸). 세로 포스터 제공 대기 취소 |
| A Day, Seoul 회사 줄 (12-02, 사용자) | 역할 Production 하나만 — 팝업 Companies의 Distribution: MereCinema 줄 삭제 |
| 차기작 라벨 (12-02, 사용자) | Housewife Mr. YANG 라벨 = **Ongoing Project**(Coming soon 대체) |
| 팝업 자동 재생 (12-02, 사용자) | 팝업을 열면(‹ › 이동 포함) 트레일러·BTS **자동 재생**. 브라우저가 소리 있는 자동 재생을 막으면 음소거로 재생 |
| Return to Seoul 세부 (12-02, 사용자) | 제작국가 = **France / South Korea / Germany / Belgium**(KOBIS 'France' 대체). HA Minho = **Co-producer**(위 'Return to Seoul 프로듀서 라벨'의 Associate Producer 대체) |
| Return to Seoul Line Producer (12-02, 사용자) | Key Crew 'Production Manager — Rémi VEYRIÉ, K. Jonathan PARK' → **Line Producer**(사람 그대로) |
| 사랑의 고고학 (12-02, 사용자) | 영문 제목 = **Archaeology of love**(Title Case 예외), 장르에서 Romance 삭제. Key Crew에 **Line Producer — BANG Hansol 방한솔**(Co-producer 바로 밑, Full credits 제작실장 줄에서 이동) |
| 강동건 직함 (12-02, 사용자) | KANG Donggeon 강동건 = **Lighting Director**(사랑의 고고학·Return to Seoul Key Crew. Return to Seoul은 Bertrand PRÉVOT과 줄 분리) |
| 팝업 역할 줄 삭제 (12-02, 사용자) | 팝업의 'MereCinema — Production, Distribution' 역할 줄 **전 작품 삭제**(카드 설명 줄·Companies·크레딧에 이미 나옴). 카드 역할 표시는 유지 |
| 부산영화제 추가 (12-02, 사용자 요청·웹 확인) | Vanishing = 2021 26th Busan International Film Festival — World Cinema / #jesuislà = 2019 24th Busan International Film Festival — World Cinema (출처: Wikipedia 해당 회차 페이지, 섹션 표) |
| 천화 제작국가 (12-02, 사용자) | **France 추가**(사랑의 고고학과 같은 형식) |
| 역할 Co-production 부활 (12-02, 사용자) | **Return to Seoul·L'Enfant et le Poulpe = Co-production**(카드·팝업 역할 줄). U8의 '역할 3가지만'에 Co-production 추가 — 나머지 작품은 그대로 |
| **시안 선택 (12-02, 사용자)** | **A안(Programme) 채택.** C안(Index)은 `docs/backup/films-option-c-2026-12-02/`에 백업(나중에 재사용 가능). B안 정리 |
| A안 회사 소개 문구 (12-02, 사용자 지정) | 큰 표제: "We make films, / Good films across the continents." → "We are a filmmaking team of award-winning producers, writers, directors, artists, and engineers, who consistently deliver projects that connect with spectators, and inspire."(원문 spectaters 철자만 수정) → "With a highly acclaimed Film Production Management System, MereCinema minimizes anticipated risks and maintains the efficient production conditions in all international filmmaking collaboration processes." → "Films we have worked on have screened at Cannes, Toronto, Busan, Göteborg, Singapore and Jeonju." (Marketty 1문단 대체, 영화제 목록 변경). 'highly acclaimed' 표현은 사용자 확인 — 해외 파트너들로부터 실제 인정받은 시스템, 그대로 사용 |

**아래는 사용자 위임("임의로 해줘, 나중에 보고 수정", 12-01)으로 Claude가 각 에이전트 추천안 기준으로 정한 것 — 사용자 사후 검토 대상.**

| 항목 | Claude 임의 결정 (근거) |
|---|---|
| 카피 Q1 | Production Service 라벨만 유지, 설명 추가 안 함(Marketty 기본안) |
| 카피 Q2·Q3 | Production Service 작품의 한국 측 직함에 **(Korea)** 붙임: Vanishing 남윤석 = Producer (Korea), #jesuislà 남윤석·하민호 = Executive Producer (Korea) — 작품 전체 EP/프로듀서로 오인 방지(Marketty 필수 3) |
| 카피 Q6~Q12 | blockchain 삭제(사용자 선택과 일치) / Coming soon 유지 / 수상명은 공식 확인된 것만 교체(전주 = Best Actor Prize, Special Mention 삭제), 나머지 현행 / 기획 = Executive Producer 현행 / 이일화 = LEE Ilhwa / 타이틀 직함·각색 표기 현행 |
| 직함 번역 | Marketty 2-9의 **필수·권장 반영, 선택은 보류**. 제작실장 Production Manager → **Production Supervisor**(Return to Seoul Key Crew Production Manager와 중복 해소), A Living Being 하민호 위계 역전 수정 |
| 영화제 | Planny 1-1 '남길 것' 기준 작품당 최대 5개. Return to Seoul = Cannes UCR · Oscar 예비후보 · FILMeX 심사위원특별상 · LAFCA New Generation · **APSA Best New Performer**(공식 페이지 확인, Q-F2 추천). 표기 = 회차 서수 + 공식 영문명 — 부문 · 상, 'Cannes Film Festival'. 개인상에 수상자 이름 괄호(Q-F1 추천). T.A.N.K 2 영화제 3개 추가(제작사 공식 사이트 출처, Q-F7), Bekdu 사랑영화제 유지 |
| 주연 영문 | Planny 2장 추천안 그대로. 박지민 = PARK Jimin, 기윤 = Kiyoon, 출처 충돌은 표 추천안, 김정팔 = KOBIS 한글 + 영문 초안 KIM Jeongpal(본인 표기 확인 전), Guka HAN·Blanche GARDIN 추가 안 함(KOBIS 기준) |
| 디자인 검수 | Designy 검수 표의 상·중·하 전부 수정, Designy가 자체 판단 가능하다고 한 명세 변경 제안(배니싱 여백 기준, Key Crew 역할 칸 12em, 정보 줄 줄바꿈 규칙, 휴대폰 위치 표기) 적용. iOS Safari 실기기 확인은 사용자 몫으로 남김 |

**포스터 최종 선택 (사용자 12-01 최종 — 위 U2 줄의 작품별 개별 지정(짐작보다 따뜻하게 A형 PDF·한강블루스 B형·천화 CMYK 등)은 모두 취소하고 아래로 대체).** 기준 폴더 `/Volumes/MC_SSD2TB/MC/[MC]/[법인]/포트폴리오/Features/@포스터/`. 사용자가 이미 같은 비율로 정리해 둔 **`All/` 폴더(1000×1360)를 쓴다.**

| 작품 | 원본 | 크기 | 메모 |
|---|---|---|---|
| Return to Seoul | `All/ReturnToSeoul.jpeg` | 1000×1360 | |
| Archaeology of Love | `All/Archaeologyoflove.jpg` | 1000×1360 | |
| A Living Being(천화) | `All/ALivingBeing.jpg` | 5386×7406 CMYK | 12-01 사용자가 All을 메인포스터 최종본으로 교체 → sRGB 변환 + 1000:1360 맞춤 |
| Metaverse – VR | `All/Metaverse.jpg` | 1000×1360 | |
| Vanishing | `All/Vanishing.jpeg` | 1400×1995 | 12-01 사용자가 KR판으로 교체 → 1000:1360 맞춤 |
| #jesuislà | `All/#iamhere.jpg` | 1000×1360 | |
| T.A.N.K 2 | **웹에서 세로형 탐색 중** | — | 1편 포스터 `TANK.jpg`는 사용자가 All에서 뺌(12-01). 찾은 뒤 1000:1360 맞춤 |
| Cities of Last Things | `All/CitiesofLastThings.jpg` | 1000×1360 | |
| Warm After All | `All/WarmAfterAll.jpg` | 1000×1360 | |
| Han River | `All/HanRiver.jpg` | 1000×1360 | |
| A Day, Seoul | `All/ADaySeoul.jpeg` | 1000×1360 | 12-01 사용자가 All에 추가(= ADaySeoul01) |
| Bekdu: Under the Water | `All/Bekdu.jpg` | 1600×2370 | 12-01 사용자가 All에 추가 → 1000:1360 맞춤(디자인 명세의 크롭 규칙) |
| L'Enfant et le Poulpe | `All/ChildandOctopus.JPG` | 1000×1360 | |

→ **원본 기준 = 구현 시점의 `@포스터/All/` 폴더**(사용자가 정리 중 — 구현 때 `sips`로 다시 재서 적용). **모든 포스터를 같은 비율 1000:1360(≈1:1.36)으로 통일**(사용자 12-01). 그리드 칸 비율도 이 값. 비율이 다른 원본(천화·배니싱·백두대간·T.A.N.K 2 웹본)은 이 비율로 맞춰서 넣는다. CMYK 변환은 천화에 적용(F-P4).

| # | 질문 | Planny 기본안(답이 없을 때 쓰지 않음 — 참고용) |
|---|---|---|
| **U1** | **작품 범위**: 현재 13편 그대로? comemc.net에 있는 **가능한 변화들(2005)** 추가? BTS 영상만 있는 Metaverse – VR, L'Enfant et le Poulpe(단편·VR 여부 포함)도 장편과 같은 그리드에 둘지? | 13편 그대로, 같은 그리드 |
| **U2** | **포스터 이미지와 권리**: ① 13편 포스터 원본을 누가 언제 줄 수 있는지 ② 포스터 저작권(디자인 스튜디오·사진가·배급사)과 포스터 속 배우 초상 사용에 대한 허락 — 특히 **Production Service 4편(Vanishing, #jesuislà, T.A.N.K 2, Cities of Last Things)과 Return to Seoul은 해외 권리자** 소유 포스터 ③ 법률 검토(Lawyer) 요청 여부 | 맑은시네마 제작·배급작부터 확보, 해외 작품은 권리자 허락 확인 후. Lawyer 검토 권장 |
| **U3** | **크레딧 데이터 출처·범위**: ⓐ 출처 = 사용자 제공(엔딩 크레딧 원본·파일) / KOBIS·KMDb에서 수집(이용 조건 확인 필요, 등록 정도가 작품마다 다름 — 이번 조회에서 KOBIS 사랑의 고고학 상세에 회사·영화제는 있었고 스태프 목록은 확인 못 함) / 혼합. 출처·확인일을 팝업에 표시할지 ⓑ 시놉시스(요청 범위 밖)를 넣을지 ⓒ 한국 크레딧의 제작·프로듀서·기획 등 직함을 영문으로 어떻게 옮길지(기준표 필요) ⓓ "전체 크레딧"의 범위 — 엔딩 크레딧 전원(수백 명) / 부서장급까지 / Production Service 작품은 한국 촬영분만 | 사용자 제공 원본 우선, KOBIS는 보조. 전원 수록 + 펼치기 |
| **U4** | **예고편 정책**: ⓐ @MereCinema_Seoul 채널 영상만 쓰기(mcglobal의 @Logosha_Seoul 규칙과 같은 방식)? ⓑ BTS 2편(Metaverse, L'Enfant)은 예고편 대신 그대로 쓸지, 예고편을 올릴지 ⓒ A Day, Seoul 예고편 유무 ⓓ 팝업 열자마자 재생 vs 재생 버튼 누를 때 | 채널 규칙 적용, BTS는 "Behind the scenes" 표시로 사용, 열자마자 재생 |
| **U5** | **언어·표기**: 본문 영어 + 한글 제목 병기(현재) 유지? 한국어 페이지 별도 없이. 이름 표기 규칙 — 한국인 성 먼저 대문자("LEE Wanmin", 현재 films) vs 이름 먼저 성 대문자("Wanmin LEE", mcglobal "Hanki GOH" 방식) / 크레딧의 한국 스태프 이름을 영문으로만? 한글 병기? 제목 대소문자("Archaeology of love" → "Archaeology of Love"?), "K.Jonathan PARK" vs "K. Jonathan PARK"(mcglobal 표기), "Bekdu: Under the Water" vs 채널 제목 "백두대간 Under the Water" | 영어 + 한글 제목, 이름 표기는 사이트 전체 한 규칙(사용자 선택) |
| **U6** | **첫 화면·소개**: ⓐ 배경 영상 `Nature_Water_2K.mp4` 유지 / 정지 이미지 / 없음(STATUS 답변 대기 1번과 연결) ⓑ 소개 4문단을 ABOUT으로 옮기고 첫 화면은 한 문장만? 4문단 축약(Marketty)? ⓒ 오타 "CINÉMATOGHRAPHE" → "CINÉMATOGRAPHE" 수정 | 유지하되 높이 축소 / ABOUT으로 이동 / 오타 수정 |
| **U7** | **작품 순서**: 현재 순서 그대로 / 연도 역순 / 역할별(제작 → 공동제작 → 배급 → 프로덕션 서비스) | 현재 순서 그대로 |
| **U8** | **역할 표기 통일**: "CO-PRODUCTION"(대문자) vs "Production, Distribution" 형식 통일, "Production Service"를 공개 페이지에서 그대로 쓸지(해외 작품 참여 범위를 오해 없이 보여 주는 문구 — Marketty 검토 대상) | 4-1 통일안 |
| **U9** | **메뉴**: Films · Contact · WATCH MC Films(외부) 3개로 충분한지. About 메뉴 추가? 로고 클릭 = 맨 위(현재는 merecinema.net 새 탭)? | 3개, 로고 = 맨 위 |
| **U10** | **영화제·수상 범위**: 현재 2편만 표기 — 다른 작품의 영화제 상영·수상 목록을 받아 넣을지. 공유 이미지(og:image)로 쓸 대표 작품 | 받아서 넣기 |
| **U11** | **차기작(전업주부 양과장)**: 영문 제목, 노출 위치(그리드 위 별도 띠 / 그리드 첫 칸), 현재 이미지(이미지 안 한글 문구 다수, "사진 = 슈퍼문뉴스" 표기 포함) 그대로 쓸지, 공개해도 되는 정보 범위(각본·감독 이름) | 별도 띠, 현재 이미지 |
| **U12** | **맑은시네마 역할의 근거**: Return to Seoul — KOBIS 제작사 "(주)맑은시네마", 그러나 프랑스 배급사·세일즈사 공개 크레딧엔 제작사로 Aurora Films 등만 있음. 공식 크레딧(엔딩·계약) 상 표기("Co-producer"? "In association with"? "Korean co-production"?)를 확인해 그대로 쓰기. Production Service 4편도 엔딩 크레딧상 맑은시네마 표기 확인 | 엔딩 크레딧 표기를 그대로 |
| **U13** | **연도 기준**: 제작연도 vs 개봉연도(천화: KOBIS 제작 2017 / 영상 제목·comemc 2018, 사랑의 고고학: 제작 2022 / 개봉 2023). 미상 4편(Metaverse, A Day Seoul, Bekdu, L'Enfant) 연도 | 한국 개봉연도(없으면 제작연도), 사용자 확인 |

---

## 8. Designy에게 / Programmy에게 전달 메모

### Programmy 검토 요청 — **Designy 착수 전 결정 필요(차단 항목)**

| # | 질문 | Planny 의견(결정 아님) |
|---|---|---|
| **F-P1** | **작품 데이터 파일**: `data/works.json`에 합칠지(예: `"films": [...]` 키 추가) vs `data/films.json` 분리. 함께 정할 것: build의 `load_works()`·check.py 검증·`_readme` 구조, YouTube 캐시(`data/youtube.json`) 공용 여부와 **채널 규칙이 페이지별로 다름**(mcglobal = @Logosha_Seoul, films = @MereCinema_Seoul — U4) | 필드 구성이 크게 다르고(크레딧·포스터·연도) 채널 규칙도 달라 분리가 자연스러워 보임. 캐시는 공용 가능 |
| **F-P2** | **긴 크레딧을 어디에 둘지**: mcglobal처럼 카드 `data-*` 속성은 수백 명 크레딧엔 부적합. 후보: ⓐ build가 작품별 숨은 정적 HTML(`<template>`/`hidden` 블록)로 페이지에 넣음 — JS 없이도 검색·Ctrl+F 가능, 페이지 HTML 무게 증가 ⓑ 공개 경로의 작품별 JSON/HTML 조각을 팝업 열 때 불러옴(`data/`는 비공개라 다른 위치 필요 — `_routes.json`·check.py 대조 영향) ⓒ 혼합(Key Crew는 페이지에, Full credits는 열 때). 13편 × 크레딧 규모에서 전송량 기준 | 결정은 Programmy. 원뎁스라 검색 노출에 정적 HTML이 유리하다는 점만 고려 요청 |
| **F-P3** | **팝업 컴포넌트를 mcglobal과 공유할지**: 현재 팝업 로직(열기·iframe 생성/제거·이전/다음·초점 복귀·닫자마자 재오픈 처리)은 `js/mcglobal.js` 안에만 있음. ⓐ 공용 `js/player.js`(+ 공용 CSS 일부)로 빼고 페이지별로 내용 채우기만 ⓑ films 전용으로 따로(복사본 위험 — 구조 원칙 위반 소지). mcglobal은 구현완료·푸시 대기 상태라 공용화하면 mcglobal도 다시 건드림 → 시점 판단 | 구조 원칙상 공용화 권장. mcglobal 재검수 범위 함께 정리 |
| **F-P4** | **포스터 이미지 처리**: 폴더·파일 이름 규칙(`images/films/<id>.jpg`? `check.py` PUBLIC_TOP·미사용 이미지 검사 영향), 원본 크기 기준, build IMAGE_VARIANTS 축소본 폭(2:3 그리드·팝업·og:image), 공백 있는 기존 파일명(`Housewife Teasing.png`) 정리 | 사용자에게 받을 원본 규격(최소 해상도·형식)을 정해 주면 U2 요청 때 함께 전달 |
| **F-P5** | **원뎁스에서의 작품별 주소**: 작품 앵커(`#<id>`) 형식, 앵커로 들어왔을 때 팝업 자동 열기 여부(mcglobal P7은 "자동으로 열지 않음"), 팝업 열 때 주소 갱신 여부, 검색엔진용 구조화 데이터(Movie) 필요 여부 | mcglobal P7과 일관되게. 공유 시 팝업이 열려야 한다는 요구가 생기면 사용자 확인 |
| **F-P6** | **공통 부분 범위**: films Contact(주소·전화·이메일·US Office)와 index 푸터 주소를 `partials/` 또는 회사 정보 파일로 단일화할지(mcglobal 기획 P2에서 미룬 `partials/company.json` 후보), 사무실 사진 블록(films·mcglobal 공용)을 partial로, 헤더는 films 전용 유지 확인 | 이번 개편이 films Contact를 다시 쓰는 시점이라 함께 정리 권장 |
| F-P7 | `lang`·메타: 본문 언어(U5)에 맞는 `lang`, 한글 제목 `lang="ko"` 표시, description·og:image | — |
| F-P8 | **정리 대상**: `css/films.css` 구 섹션(film-section·youtube-background·scroll-snap), `js/films.js` 패럴랙스·페이드인, 인라인 배경 영상 재시도 스크립트(U6 결과에 따라), 이전 디자인 백업 방식(mcglobal처럼 git 태그 + `docs/backup/`) | 구현 단계에서. 백업은 mcglobal과 같은 방식 |
| F-P9 | **점검 추가**: check.py에 films 데이터 필수 필드·포스터 파일 존재·예고편 채널(@MereCinema_Seoul)·oEmbed 재생 가능 여부·`kind` 값 검사 | mcglobal P4와 같은 수준 |

### Programmy 결정 (2026-12-01)

**사람용 3줄 요약**
1. 작품 정보(크레딧 포함)는 새 파일 `data/films.json` 하나가 원본이고, build가 포스터 그리드·팝업·전체 크레딧을 페이지 안 정적 HTML로 만든다. 크레딧이 작품마다 수백 명이어도 압축 전송량 수십 KB라 따로 불러오지 않는다.
2. 팝업 동작·버튼·사무실 사진 블록은 mcglobal과 공용 파일로 뺀다. 이미 공개된 mcglobal을 화면 변화 없이 한 번 고쳐야 해서 **사용자 확인 필요**.
3. 포스터 = `images/films/<작품 id>.jpg`(폭 1000px, sRGB) + build가 만드는 축소본. 사용자 원본(인쇄용 CMYK·PDF·초대형 포함)은 저장소에 넣지 않고 `build.py --poster`로 변환한 중간본만 `images/_src/`(git 제외)에 둔다. 13편 중 11편이 약 1:1.36이라 그리드 칸은 2:3 대신 **1000:1360 권장**(최종 Designy).

**결정 전 확인한 사실 (12-01)**
| 확인 | 결과 |
|---|---|
| mcglobal 공개 상태 | **이미 공개됨** — 원격 `main` = 로컬 `0429e6d`(`git ls-remote`), `c43a4df 개편 디자인 공개` 포함. STATUS의 "푸시 대기"는 지난 표기 |
| 현재 `check.py` | **오류 1건**: 마지막 커밋(`0429e6d`)이 mcglobal.html 생성 영역을 직접 고침(TUCSON 크레딧 `HYUNDAI / INNOCEAN / Planit / MAMMA TEAM`), `data/works.json`은 `Hyundai / INNOCEAN / LOVEANDMONEY / MAMMA TEAM` 그대로 → **다음 `build.py` 실행 때 공개 크레딧이 옛 값으로 되돌아감.** films 작업(빌드) 전에 works.json을 고쳐야 함(이번 범위에서는 수정 안 함) |
| films 예고편 채널 | oEmbed `author_url` = `https://www.youtube.com/@MereCinema_Seoul`(paCbGAwueUw·M2WpXRSQomw 확인) |
| `check.py --youtube` | 캐시에서 works.json에 없는 ID를 지움 → 캐시를 공용으로 쓰면 films ID가 지워짐(수정 필요, F-P9) |
| 미사용 이미지 검사 | `images/` 하위 폴더는 건너뜀 → `images/films/` 도입 시 검사 확장 필요(F-P9) |
| `css/office.css` | 지금은 films만 씀(mcglobal은 `mcglobal.css`의 `.office` 규칙 — 같은 사진 3장, 다른 마크업·CSS 복사본) |
| 기존 이미지 | `images/ADaySeoul.png` 1280×720(포스터 아닌 16:9 스틸), `images/Housewife Teasing.png` 1920×1080 PNG 861KB |
| 사용자 포스터 원본 (`…/Features/@포스터/`, `sips`로 읽기만) | 1000×1360(1:1.36) sRGB: Return to Seoul·Archaeology of Love·Vanishing·#iamhere·T.A.N.K 2·Cities of Last Things·Metaverse·L'Enfant(`ChildandOctopus.JPG`) / **A Day, Seoul** `ADaySeoul01.jpeg`·`ADaySeoul02.jpeg` 1000×1360 **Display P3**(02는 이름 앞 U+200E) / **A Living Being** `천화_메인포스터_450x621(print).jpg` 5386×7406(1:1.375) **CMYK, Japan Color 2001 Coated**, 300dpi — 450×621mm = 5315×7335px라 사방 약 3mm 재단 여백으로 보임 / **Warm After All** `짐작보다따뜻하게_포스터_A형.pdf` 192MB, Illustrator CS6, **DeviceCMYK**, MediaBox 1357.8×1831.18pt, TrimBox 사방 14.17pt(5mm 재단 여백) → 재단 후 1:1.356 / **Han River** `HanRiver_Poster_B형.jpg` 16418×23623(1:1.439) **sRGB**(CMYK 아님), 600dpi / **Bekdu** `Main-Poster-Bekdu-v3_LQ.jpg` 1600×2370(1:1.481) sRGB. 참고: `All/` 안 HanRiver·WarmAfterAll은 Adobe RGB |
| 이 Mac 변환 도구 | `sips`만 있음(ImageMagick·Ghostscript·poppler·ffmpeg 없음). `sips`는 ICC 변환(`--matchTo`)·가운데 자르기(`-c`)·크기 줄이기 지원 |

#### F-P1 작품 데이터 파일 — `data/films.json` 분리, YouTube 캐시는 공용
- **결정:** works.json에 합치지 않고 `data/films.json`을 새로 둔다. `data/youtube.json` 캐시는 두 파일이 같이 쓴다(영상 ID 하나에 공개 여부·업로드 채널·maxres 유무 — 페이지와 무관한 사실). 채널 규칙은 파일별 상수: mcglobal `OUR_CHANNEL`(@Logosha_Seoul) 그대로, films `FILMS_CHANNEL`(@MereCinema_Seoul).
- **근거:** 필드·검증·채널이 모두 달라 한 파일이면 build·check가 분기투성이가 됨. 공개 중인 mcglobal의 원본 파일을 films 작업이 건드리지 않는 편이 안전.
- **형식** (4-2·4-3 기준, 바꾼 점만):
  - 최상위: `_readme` · `role_labels`(`production` 등 값 → 표시 문구. U8 결과는 여기만 고침) · `key_crew_roles`(4-4 영문 라벨 목록 = 표시 순서) · `next`(차기작 목록, 그리드 밖 띠) · `films`(파일 순서 = 그리드 순서).
  - `poster` 필드 없음 → 경로는 `images/films/<id>.jpg`로 고정(F-P4. 경로와 id가 어긋날 수 없게). 대신 `poster_source`(원본 위치 + 변환 옵션 기록, 예: `"@포스터/20180125_천화/…/천화_메인포스터_450x621(print).jpg · CMYK→sRGB · bleed 3mm"` — `build.py --poster`가 출력하는 줄을 그대로 붙임. 다시 변환할 때 같은 결과가 나오게). 선택 `poster_focus`(Designy가 자르기를 고른 작품만, CSS `object-position` 값 예: `"50% 0%"`).
  - 사람 이름 = 문자열(표시 그대로) 또는 `{"en": "…", "ko": "…"}` — U5 결과(영문만/한글만/병기)를 데이터 형식 변경 없이 수용.
  - `key_crew`: 역할은 `key_crew_roles`에 있는 라벨만(아니면 check 오류). 표시 순서는 build가 표준 순서로 정렬 — 입력 순서 무관. `full_credits`는 입력 순서 그대로(엔딩 크레딧 순).
  - `festivals`: `{year, event, section, award?}`. `companies` 키: `production · co_production · in_association · distribution · sales`(표시 순서 고정).
  - **`video`(선택)**: `{youtube, kind, start?}` — `kind` = `trailer` · `teaser` · `bts`(표시 라벨 Trailer · Teaser · Behind the scenes, `trailer`가 아니면 팝업에 작게 표시). **필드가 없으면 = 영상 없음**(별도 `none` 값 두지 않음). 13편 중 영상 있음 10편(A Living Being = `teaser`), 없음 3편(Metaverse – VR, L'Enfant et le Poulpe, A Day, Seoul). 영상 없는 작품 = 카드 링크(JS 없을 때)는 포스터 이미지, 팝업 영상 자리는 포스터 크게(F-P3). Metaverse·L'Enfant 메이킹(`fIqdYPJwwWg`·`gAkEx7OSLRA`, @MereCinema_Seoul)은 **사용자 확인 전까지 데이터에 넣지 않음** — 확정되면 `"video": {"youtube": "…", "kind": "bts"}` 한 줄 추가로 끝(구조 변경 없음).
  - 4-2의 `trailer` → `video`로 이름 변경(예고편이 아닌 메이킹도 담으므로). 4-2의 `still`·`popup_image`는 두지 않음 — 13편 모두 포스터가 있어 예고편 없는 팝업도 포스터로 충분. 기존 `images/ADaySeoul.png`(16:9 스틸)는 쓰이지 않게 되어 구현 때 삭제(원본은 사용자 폴더에 있음).
  - 작품 id(앵커·포스터 파일 이름, 공개 후 바꾸지 않음) 제안 13개: `return-to-seoul` · `archaeology-of-love` · `a-living-being` · `metaverse-vr` · `vanishing` · `jesuisla-iamhere` · `tank-2` · `cities-of-last-things` · `warm-after-all` · `han-river` · `a-day-seoul` · `bekdu-under-the-water` · `lenfant-et-le-poulpe`. 차기작 id는 U11 영문 제목 확정 때.
- **영향 파일:** `data/films.json`(신규) · `tools/build.py`(`load_films`, `FILMS_CHANNEL`, 표시 주석 `@films`, 없는 캐시 ID 찾기를 두 파일 합쳐서) · `tools/check.py`(F-P9) · `README.md`("Films 작품 추가" 절).
- **구현 때:** Planny 수집본(`docs/specs/2026-12-01-films-data-draft.md`) → films.json 변환은 Programmy. build의 표시 주석 정규식을 `@works`·`@films`·`@company` 공용으로 일반화.

#### F-P2 긴 크레딧 — ⓐ 페이지 안 정적 HTML
- **결정:** build가 작품마다 팝업 내용(제목·정보 한 줄·역할·영화제·감독·Cast·Key Crew·Companies·Full credits)을 `<dialog>` 안 `<article hidden>`으로 넣는다. JS는 고른 작품의 `hidden`만 풀고, 예고편 iframe(또는 영상 없는 작품의 큰 포스터)은 공용 플레이어 자리에 만든다. 따로 불러오는 파일·공개 경로 없음.
- **근거 (전송량 추정):** 크레딧 한 줄(역할 + 이름) HTML 약 80바이트. 13편 × 150줄 ≈ 160KB → 압축 전송 약 20~25KB. 13편 × 300줄이어도 압축 약 50KB — 스크롤 전 1MB 기준에 영향이 작다. ⓑ·ⓒ는 공개 경로 신설(`data/`는 비공개)·`_routes.json`·check 대조·불러오기 실패 처리가 늘고 검색엔진에 불리.
- **마크업 (Designy는 모양만 정하면 됨):**
  - Cast·Key Crew·Companies: `<dl>`(역할 `<dt>` + 이름 `<dd>`) — 화면 읽기 프로그램이 "역할-이름" 짝으로 읽음.
  - Full credits: `<details>` + `<summary>Full credits</summary>` — 펼침 상태 알림·키보드 동작이 기본 제공, JS 불필요. 부서마다 제목 + `<dl>`. 작품을 바꾸면 JS가 `open`을 풀고 팝업 스크롤을 맨 위로.
  - Ctrl/Cmd+F: 팝업이 열린 상태에서 찾을 수 있음(Chrome은 접힌 `<details>`도 찾으면 펼쳐 줌). 팝업이 닫혀 있으면 안 찾아짐 — 3-5 "펼친 상태 기준"과 맞음.
  - 데이터가 없는 블록은 build가 제목째 만들지 않음(빈 "Key Crew" 제목이 생길 수 없음).
- **전환 기준:** check.py가 films.html 크기(원본·gzip)를 출력하고, gzip 100KB를 넘으면 경고 → 그때 ⓒ(Full credits만 공개 경로 조각을 열 때 불러오기)로 바꿀지 다시 결정.
- **영향 파일:** `tools/build.py`(films 그리드·팝업 내용 템플릿) · `films.html` · `js/films.js`.

#### F-P3 팝업 — 공용화(ⓐ), mcglobal 공용화 커밋을 먼저 따로
- **결정:** 동작은 공용 파일 하나, 페이지는 내용만 채운다.
  - `js/player.js`: 열기·닫기(iframe 생성/제거 = 소리 정지), 이전/다음 순환과 "n / N", ←/→, Esc(`showModal` 기본), PC만 어두운 배경 클릭으로 닫기, 초점 복귀, 닫자마자 다시 열 때 처리, 작품을 바꿀 때 팝업 스크롤 맨 위. 페이지는 `list()`(이동 대상 목록)와 `render(항목, 플레이어 자리)`(정보 채우기)만 넘긴다. 열 때 주소 `#<id>` 갱신은 옵션(films만 켬, F-P5).
  - `partials/player-controls.html`: ✕ ‹ › 버튼 3개(SVG 포함) — 두 페이지 `<dialog>` 안 표시 주석. 이름은 `Close · Previous · Next`로 일반화(mcglobal의 "Previous work / Next work"가 바뀌는 것이 mcglobal의 유일한 마크업 변화).
  - `css/player.css`: 팝업 뼈대 — 전체 화면 `<dialog>`, 배경, 뒤 페이지 스크롤 잠금, 버튼 크기·위치, 휴대폰 아래 고정 바, 움직임 줄이기. 색은 변수로 두고 페이지가 덮어씀. 플레이어 크기·정보 영역 배치는 페이지 CSS(mcglobal = 가운데 고정, films = 크레딧까지 세로로 스크롤하는 문서형이라 다름).
  - 카드 클릭 연결·정보 채우기는 각 페이지 JS(`mcglobal.js`: 필터·브랜드 띠·`data-*` / `films.js`: article 표시·`<details>` 접기).
  - **영상 없는 팝업:** player.js의 플레이어 자리 채우기는 두 가지 — 영상(`youtube-nocookie` iframe) / 이미지(`<img srcset>`). mcglobal의 사진 작품(Chanel·Coming soon)이 이미 쓰는 경우라 새 동작이 아니라 같은 함수. films는 영상 없는 3편에서 포스터(800/1000 srcset, `alt` = 작품 제목)를 넣고 플레이어 상자에 세로 포스터용 클래스를 붙임(크기·배치는 Designy). 영상 작품 ↔ 포스터 작품으로 ←/→ 이동할 때 이전 iframe은 항상 제거(소리 남지 않음), 닫을 때도 같음. "n / 13"·이동 순서는 영상 유무와 무관하게 그리드 순서.
- **순서·시점 제안:**
  1. "mcglobal 먼저 푸시"는 이미 충족(위 확인 — 공개 중).
  2. films 구현의 첫 커밋 = 공용화만(`refactor(mcglobal): 팝업·사무실 사진 공용 파일로 분리`, F-P6 사무실 사진 포함 — mcglobal을 건드리는 일을 한 번으로). 검증: mcglobal `--shots` 1440·390이 변경 전 사본과 픽셀 동일, `--same-dom` 차이 = CSS·JS 링크·표시 주석·aria-label 2개뿐, 팝업 수동 점검(가로·세로 영상·사진 작품·Coming soon·이전/다음·Esc·닫자마자 재오픈·휴대폰 배경 탭으로 안 닫힘), check 오류 0.
  3. 이 커밋을 films 개편과 분리해 **먼저 푸시**(문제가 생기면 이것만 되돌림) — **사용자 확인 필요**.
  4. Designy의 남은 mcglobal 검수(STATUS 다음 할 일 2)는 공용화 뒤 버전으로 한 번에 — 검수를 두 번 하지 않게.
  5. Designy 시안의 팝업은 공용화 커밋 뒤 `js/player.js`·`css/player.css`를 그대로 연결(시안도 같은 구조).
  - 사용자가 지금 mcglobal을 건드리지 않길 원하면: films만 player.js를 쓰고 mcglobal.js 팝업 코드는 "의도적 임시 중복"으로 STATUS에 기록, films 공개 직후 mcglobal 전환(수용 기준 "복사본 없음"은 그때 충족).
- **영향 파일:** `js/player.js` · `css/player.css` · `partials/player-controls.html`(신규) · `js/mcglobal.js`(팝업 부분 삭제) · `css/mcglobal.css`(팝업 뼈대 삭제, 색 변수만) · `mcglobal.html` · `films.html` · `tools/build.py`(`PAGES`).

#### F-P4 포스터 — 원본은 저장소 밖, `build.py --poster` 변환 → `images/films/<id>.jpg` + 자동 축소본
사용자 원본 13편(사용 권리 OK, 웹 수집 안 함 — 7-0 U2)을 기준으로 정함. 지금은 결정만, 복사·변환은 구현 때.

**1) 3단계 파일 구조**

| 단계 | 위치 | 내용 | git |
|---|---|---|---|
| 원본 | 사용자 폴더 `/Volumes/MC_SSD2TB/MC/[MC]/[법인]/포트폴리오/Features/@포스터/…` | 그대로 둠. 인쇄용 PDF(192MB)·초대형 JPG(44MB·20MB)는 **저장소 폴더로 복사하지 않음** | 밖 |
| 중간본 | `images/_src/films/<id>.jpg` | `build.py --poster`가 원본에서 만듦: 재단 여백 제거 → **sRGB 변환** → 폭 최대 2000px(작으면 그대로, 확대 안 함), JPEG 품질 90 | 제외(기존 `images/_src/` 규칙) |
| 웹용 | `images/films/<id>.jpg` + `<id>-400.jpg` · `<id>-800.jpg` | 일반 `build.py`가 중간본에서 만듦: 웹 원본 **폭 1000px**(13편 원본 모두 1000px 이상 → 같은 폭), 축소본 400·800. sRGB JPEG 품질 80(기존 build와 같음) | 커밋 |

- 축소본은 build가 films.json에서 자동 등록(`IMAGE_VARIANTS`에 손으로 적지 않음 — 작품 추가 = 데이터 + 포스터). 그리드 `srcset` 400/800/1000(`sizes`는 Designy 열 수로), 영상 없는 팝업은 800/1000. `<img>`의 `width`·`height`는 build가 실제 파일 크기로 넣음(자리 흔들림 방지).
- 13편 웹용 합계 예상: 1000px 약 150~250KB × 13, 400px 약 30~40KB × 13 — 휴대폰 첫 화면에서 받는 포스터는 400px 몇 장뿐(나머지 지연 로딩).

**2) 변환 명령 `python3 tools/build.py --poster <id> "<원본 경로>" [--bleed-mm N]`** (구현 때 추가 — 인라인 스크립트 없이 같은 명령으로 반복 가능)

| 처리 | 방법 (이 Mac은 `sips`만 사용 가능) |
|---|---|
| 입력 형식 | JPG·PNG·TIFF·PDF(1쪽) |
| PDF 래스터화 | `sips -s format png`로 1쪽을 그림 — `sips`는 PDF를 72dpi(pt = px)로 그리므로 짐작보다 따뜻하게 A형은 1358×1831px → 재단 후 약 1329×1803px(웹 원본 1000px에 충분). **미확인: 실제 품질(글자 선명도)은 구현 때 확인.** 부족하면 대안 = 미리보기(Preview) "내보내기 → JPEG, 150dpi" 수동 1회 후 그 JPG를 `--poster` 입력으로(PDF는 그대로 저장소 밖) |
| 재단 여백(bleed) | PDF: 파일 안 **TrimBox**를 읽어 자동으로 자름(A형 = MediaBox 1357.8×1831.18pt, TrimBox 사방 14.17pt = 5mm). TrimBox를 못 읽으면 오류 → `--bleed-mm` 지정. JPG 인쇄 파일: 자동 판단 불가 → **`--bleed-mm`으로 명시**(천화 450×621(print) = 사방 약 3mm로 보임 — 구현 때 화면으로 재단선 확인 후 적용). 사방 같은 폭이라 `sips -c`(가운데 자르기) |
| 색 공간 | **항상 sRGB로 변환 후 sRGB 프로필 포함**: `sips --matchTo "/System/Library/ColorSync/Profiles/sRGB Profile.icc"` — 파일에 들어 있는 ICC 프로필 기준으로 변환(천화 = CMYK Japan Color 2001 Coated, A Day, Seoul = Display P3, `All/`의 HanRiver·WarmAfterAll = Adobe RGB). **프로필 없는 CMYK**는 `Generic CMYK Profile.icc`를 먼저 붙인 뒤(`--embedProfileIfNone`) 변환. PDF는 래스터화 단계에서 RGB로 그려진 뒤 같은 변환. 프로필을 떼어 내기만 하는 방식(변환 없이)은 금지 — 색이 틀어짐 |
| 크기 | 폭 2000px 초과면 2000으로(한강블루스 B형 16418px·44MB, 천화 5386px). 그보다 작으면 그대로 |
| 기록 | 명령이 `poster_source`에 붙일 한 줄을 출력(원본 위치·색 변환·bleed). 원본 경로의 보이지 않는 문자는 기록에서 빼고 "(원본 이름에 U+200E)"로 표시 |
| 색 확인 | CMYK·PDF 변환본(천화·짐작보다 따뜻하게)은 같은 디자인의 기존 RGB 파일(`All/ALivingBeing.jpeg`·`All/WarmAfterAll.jpg`)과 나란히 캡처해 색이 탁해지지 않았는지 확인 → Designy 검수 항목 |

- 한강블루스 B형은 큰 파일이지만 **sRGB**(CMYK 아님, `sips` 확인) — 크기만 줄임. 짐작보다 따뜻하게 A형 PDF는 **DeviceCMYK**(파일 안 확인), 천화 print JPG는 **CMYK**.

**3) 파일 이름 규칙**
- 저장소 안 포스터 이름 = **작품 id만**: `[a-z0-9-]` + `.jpg`(소문자 확장자). 원본 이름의 `#`(`#iamhere.jpg`)·공백·한글·괄호(`450x621(print)`)·대문자 확장자(`.JPG`)·보이지 않는 문자(`ADaySeoul02.jpeg` 앞 U+200E)는 저장소로 들어오지 않음 — 원본 이름은 `poster_source` 기록에만.
- check.py: `images/films/` 안에 규칙 밖 이름이 있으면 **오류**(지금 `images/` 공백 이름은 경고 — films 폴더는 처음부터 엄격하게).
- 포스터 교체: `--poster`를 새 원본으로 다시 실행 → `images/films/<id>*.jpg` 삭제 → `build.py`. 파일 이름은 그대로(Pages 이미지 캐시 4시간 + 재검증 — 길어야 몇 시간 옛 포스터, 감수).
- 차기작: `images/Housewife Teasing.png` → `images/films/housewife-teaser.jpg`(1920 JPEG, PNG는 `_src`로) + 1280·640 축소본. 공백 이름 경고 1건 해소.

**4) 작품별 원본 → 처리 (사용자 지정 12-01 기준)**

| id | 원본(`@포스터/` 아래) | 비율 | 처리 |
|---|---|---|---|
| return-to-seoul · archaeology-of-love · vanishing · jesuisla-iamhere · tank-2 · cities-of-last-things · metaverse-vr · lenfant-et-le-poulpe | `All/ReturnToSeoul.jpeg` · `Archaeologyoflove.jpg` · `Vanishing.jpg` · `#iamhere.jpg` · `TANK.jpg` · `CitiesofLastThings.jpg` · `Metaverse.jpg` · `ChildandOctopus.JPG` | 1:1.36 | sRGB 그대로, 크기 그대로(1000) |
| a-day-seoul | `어떤날서울/ADaySeoul01.jpeg` 또는 `ADaySeoul02.jpeg` — **둘 중 선택 필요** | 1:1.36 | Display P3 → sRGB |
| a-living-being | `20180125_천화/04_메인포스터/01_최종/jpg/천화_메인포스터_450x621(print).jpg` | 1:1.375(재단 후 약 1:1.38) | CMYK → sRGB, bleed 약 3mm, 2000px로 |
| warm-after-all | `20160519_짐작보다따뜻하게/짐작보다따뜻하게_포스터_A형.pdf` | 재단 후 1:1.356 | PDF 래스터화, TrimBox 재단, CMYK → sRGB |
| han-river | `20160922_한강블루스/웹용이미지파일/HanRiver_Poster_B형.jpg` | **1:1.439** | 2000px로 |
| bekdu-under-the-water | `20230919_백두대간/Main-Poster-Bekdu-v3_LQ.jpg` | **1:1.481** | 그대로(1600 → 웹 1000) |

**5) 그리드 칸 비율 — 3-4의 "2:3 고정"과 실제가 다름 → 최종은 Designy**
- 실제: 13편 중 **11편이 1:1.36 ±1.5%**(재단 후 기준), 한강블루스 1:1.44(+5.8%), 백두대간 1:1.48(+8.9%).

| 안 | 결과 |
|---|---|
| ⓐ 원본 비율 그대로 | 잘림 0. 같은 줄 안에서 포스터 높이·제목 줄 위치가 어긋남(백두대간 칸이 약 9% 김) |
| **ⓑ 칸 = 1000:1360 고정 (Programmy 권장)** | 11편 잘림·여백 0. 한강블루스·백두대간만 처리 필요: 꽉 채우기(위아래 합계 약 6%·8% 잘림 — 포스터 위·아래 글자(빌링 블록)가 잘릴 수 있어 `poster_focus`로 기준점 지정) 또는 맞춤(양옆 약 3%·4%씩 바탕색 여백) |
| ⓒ 2:3 자르기 | 11편 모두 양옆 약 9%씩 잘림(포스터 옆 글자 손상) 또는 위아래 여백 — 비권장 |

- 칸 비율 값은 build.py 상수 하나(`POSTER_RATIO`)에 두고, build가 그리드에 CSS 변수(`--poster-ratio`)로 넣어 CSS가 그대로 씀 — check의 비율 경고 기준도 같은 값(값이 한 곳).
- **Designy 몫:** 칸 비율 확정(3-4의 2:3 표기 갱신은 Planny), 한강블루스·백두대간 꽉 채우기/맞춤과 기준점(원본을 보고), 맞춤일 때 여백 색, 영상 없는 팝업에서 세로 포스터 크기.

**6) 앞으로 받을 포스터(차기작 등) 원본 규격**

| 항목 | 요구 |
|---|---|
| 종류·비율 | 세로 본 포스터. 1:1.36~1:1.48 범위면 그대로 받음(칸 맞춤은 Designy 규칙대로) |
| 크기 | 최소 폭 1000px, 인쇄용 큰 파일 환영(`--poster`가 줄임). 폭 1000px 미만은 check 경고, 600px 미만 오류 |
| 형식 | JPG·PNG·TIFF·PDF(1쪽). CMYK도 받음(`--poster`가 ICC 기준 sRGB 변환) — RGB판이 따로 있으면 그쪽이 색 차이가 적음 |
| 재단 여백 | 인쇄용 파일이면 재단 여백(mm)을 함께 알려 주거나, 재단선 포함 PDF로 |
| 내용 | 글자·로고가 들어간 최종 포스터 그대로. 워터마크·다른 사이트 로고가 덧씌워진 이미지는 안 됨 |
| 파일 이름 | 자유 — 저장소에는 id 이름으로만 들어감 |

- **영향 파일:** `images/films/`(신규) · `images/_src/films/`(git 제외) · `tools/build.py`(`--poster`, 포스터 축소본 자동 등록, `POSTER_RATIO`) · `tools/check.py`(F-P9) · `README.md`(포스터 추가 절차).

#### F-P5 작품별 주소 — 접두어 없는 앵커, 자동 열기 없음, films만 주소 갱신
- **앵커:** 그리드 `<li id="<id>">` → `merecinema.net/films#return-to-seoul`. mcglobal은 `w-` 접두어(id 기본값이 YouTube ID라서)지만 films id는 사람이 읽는 이름이라 접두어 없이. 섹션 id(intro·next·films·about·contact)와 겹치면 check의 중복 id 오류로 걸림.
- **앵커로 들어오면** 그 포스터 위치로 스크롤만, 팝업은 자동으로 열지 않음(mcglobal P7과 같음 — "페이지 열 때 플레이어 0개"). 위치 강조(`:target`)는 Designy 선택.
- **팝업 열 때 주소 갱신: films만 함.** `history.replaceState`로 `#<id>`(방문 기록 안 쌓임, 스크롤 안 움직임), 닫으면 원래 주소로. 이유: 시나리오 2(크레딧 확인 → 주소 공유)에서 주소창을 그대로 복사하면 작품 주소가 됨. mcglobal은 공개 중인 동작이라 바꾸지 않음(player.js 옵션 기본 끔).
- **구조화 데이터:** build가 `<script type="application/ld+json">` 하나를 같은 데이터에서 생성 — Organization(회사명·주소, `data/company.json`) + ItemList(Movie: 제목·한글 제목·감독·연도·포스터·`#id` 주소). 추가 관리가 없어 넣음(검색 결과 노출 효과는 보장 안 됨). 회사 역할(productionCompany)은 넣지 않음 — U12 표기 근거 문제와 오해 소지.
- **영향 파일:** `tools/build.py`(`@films ld` 템플릿) · `js/player.js`(옵션) · `js/films.js`.

#### F-P6 공통 부분 — 회사 정보 파일 + 사무실 사진 partial, 헤더는 전용
- **회사 정보:** `data/company.json`(본사 주소 구성요소·전화·이메일·US Office·지도 검색어) → build 템플릿 `@company contact`(films Contact의 ADDRESS·CONTACT·US OFFICE) · `@company footer`(index 푸터 주소 한 줄) · films 구조화 데이터. 두 곳의 현재 문구는 구성요소로 **둘 다 글자 그대로 재현 가능**(index 화면 변화 없음 — 캡처 픽셀 비교로 확인). films는 전화 `tel:`·이메일 `mailto:` 링크(5장 요구). index의 한국어 자회사 안내 문장은 index 전용이라 그대로. 지도 iframe은 films에만 있어 films.html에 둠.
- **사무실 사진:** `partials/office.html` 하나(사진 3장·alt·`aria-label`) → mcglobal·films 표시 주석. 마크업은 mcglobal 현재 것(같은 크기 3장, `sizes` 33vw) 기준, `css/office.css`를 이 공용 블록용으로 다시 씀(mcglobal.css의 `.office` 규칙을 옮김, films 옛 "첫 장 크게" 배치는 백업으로). films도 같은 3장 배치가 기본 — Designy가 다른 배치를 원하면 공용 블록에 변형 클래스로(사진 목록은 계속 한 곳).
- **헤더:** films 전용 유지(mcglobal P2와 같음, 이견 없음).
- **시점:** mcglobal 쪽 변경은 F-P3 공용화 커밋에 함께.
- **영향 파일:** `data/company.json` · `partials/office.html`(신규) · `css/office.css`(다시 씀) · `css/mcglobal.css`(`.office` 삭제) · `mcglobal.html` · `films.html` · `index.html` · `tools/build.py`(`PAGES`).

#### F-P7 `lang`·메타 (의견)
- U5 기본안(영어 본문)이면 `<html lang="en">`. 한글이 들어간 값(한글 제목·한글 이름)은 build가 자동으로 `<span lang="ko">`로 감쌈 — 데이터에 lang을 따로 적지 않음. 원제(프랑스어 등)는 선택 필드 `title_original_lang`.
- title·description(4-1 초안, Marketty 검토 후), canonical `https://merecinema.net/films`, og:type·site_name·title·description·url·image — mcglobal과 같은 항목. **og:image는 U10 답 전까지 비움** — 포스터(세로)는 공유 미리보기(가로 약 1.91:1)에서 크게 잘리므로 가로 이미지가 적합.
- check: `<html lang>` 존재 확인.

#### F-P8 정리 대상 (의견 — Planny안에 동의, 구체화)
- 백업: 구현 시작 전 커밋에 git 태그 `films-legacy-2026-12-01` + `docs/backup/films-legacy-2026-12-01/`(films.html·css/films.css·css/office.css·js/films.js) — mcglobal과 같은 방식.
- `css/films.css` 전면 교체(hero·film-section·youtube-background·scroll-snap·teaser·contact 옛 규칙 전부 삭제). `js/films.js` 전면 교체(헤더 배경 + 팝업 연결만, 페이드인·패럴랙스 삭제).
- 인라인 배경 영상 재생 재시도 스크립트: U6에서 배경 영상을 유지하면 films.js로 옮김(인라인 안 둠), 없애면 삭제하고 check 9의 "자체 영상 참조" 검사를 films.html에도 적용.
- `Housewife Teasing.png` 이름 정리(F-P4). 남은 미사용 CSS는 check 6이 오류로 잡음.

#### F-P9 점검 추가 (의견 — 구현 범위로 확정)
| 항목 | 수준 |
|---|---|
| films.json 형식: id(소문자-하이픈)·중복, 필수(title·title_ko·year 정수·mc_roles(`role_labels` 키)·director), `key_crew` 역할이 `key_crew_roles`에 있음, 이름 빈 값 없음, `companies` 키, `festivals` 형식, `poster_focus` 형식 | 오류 |
| `video`(있을 때만): `youtube` 11자, `kind` ∈ trailer·teaser·bts, `start` 정수. 없는 작품은 영상 검사 건너뜀. 영상 개수·종류 요약 출력(예: "영상 10 — trailer 9 · teaser 1, 영상 없음 3") | 오류 |
| 영상 채널: 캐시 `author_url` = @MereCinema_Seoul, oEmbed 200 | 다르면 오류(임시 영상이 필요해지면 mcglobal처럼 `pending` 추가) |
| works.json·films.json 사이 YouTube ID 중복 | 경고 |
| **영상도 포스터도 없는 작품**(팝업 플레이어 자리가 빔) | 오류 |
| 포스터 `images/films/<id>.jpg` 없음(영상 있는 작품) / 폭 1000px 미만 / `POSTER_RATIO`에서 ±3% 넘게 벗어남(지금 한강블루스·백두대간 — Designy 처리 대상 표시용) / `poster_source` 없음 | 경고(공개 전 "없음"은 0건 목표) |
| 포스터 폭 600px 미만, sRGB가 아닌 포스터(`sips` 프로필 확인), `images/films/` 이름 규칙(`[a-z0-9-]` + `.jpg`) 위반 | 오류 |
| films.html 크기 출력(원본·gzip), gzip 100KB 초과 | 경고(F-P2 전환 기준) |
| 구조화 데이터가 JSON으로 읽힘 | 오류 |
| `images/` 하위 폴더(`films/`)도 미사용·공백 이름 검사(`_src` 제외) | 경고 |
| `--youtube` 캐시 정리를 두 파일 ID 합집합으로(지금은 films ID가 지워짐), `--live` 샘플에 `/data/films.json`·`/data/company.json` | 수정 |
| `application/ld+json`은 미사용 CSS 판정용 JS 소스에서 제외 | 수정 |
- 차단 경로(`_routes.json`·`_middleware.js`)는 그대로 — `data/` 전체가 이미 비공개.

#### 구현 순서 (제안)
0. (films와 별개, 먼저) TUCSON 데이터 불일치 수정 — works.json을 공개 값에 맞춤.
1. 공용화 커밋(F-P3·F-P6의 mcglobal 쪽) → 사용자 확인 후 먼저 푸시.
2. Designy 디자인 명세·시안(공용 파일 사용).
3. films 구현: 백업 태그 → films.json·company.json → build 템플릿 → films.css·films.js → check·캡처.

#### Designy에게 (구조상 정해진 것)
- 카드 = `<li id="<id>">` 안 링크 1개(JS 없으면 YouTube 영상, 영상 없는 작품은 포스터 이미지로) — 포스터 + 아래 글자 3줄. 칸 비율은 F-P4 5)(1000:1360 권장, 한강블루스·백두대간 처리 포함). 13편 모두 원본이 있어 대체 칸은 앞으로 생길 작품용(간단히).
- 영상 없는 3편 팝업: 플레이어 자리에 세로 포스터 크게(크기·배치), 영상 종류 라벨(Teaser·Behind the scenes) 위치.
- 팝업 뼈대(✕ ‹ › 위치·크기, 배경, 휴대폰 아래 고정 바, 스크롤 잠금)는 mcglobal 값을 공용으로 씀 — films 명세는 **내용 영역**(플레이어 크기·고정 여부, 정보·`<dl>`·`<details>` 모양, 스크롤)만. 뼈대 값을 바꾸면 두 페이지가 같이 바뀐다는 점을 명세에 적어 줄 것.
- Full credits = `<details>`/`<summary>`, Cast·Key Crew·Companies = `<dl>`.
- 사무실 사진 = mcglobal과 같은 공용 블록(3장), 지도는 films만.
- 포스터 축소본 400/800/1000 — `sizes`를 위해 폭별 열 수를 정해 줄 것.
- CMYK·PDF에서 변환한 포스터 2편(천화·짐작보다 따뜻하게)의 색은 구현 뒤 검수 항목.

#### 사용자 확인 필요
1. **(F-P3·F-P6) 공개 중인 mcglobal 공용화 승인**: 팝업 동작·버튼·사무실 사진을 공용 파일로 옮김(화면 변화 없음 목표, 팝업 버튼 이름 2개만 바뀜). 공용화 커밋을 **films보다 먼저 따로 푸시(권장)** / films 개편과 함께 푸시 / 지금은 mcglobal 그대로(임시 중복 기록).
2. **(U5 중 크레딧 이름 — 데이터 정리 전에 필요)** KOBIS·KMDb 스태프 이름은 대부분 한글만 등록 → 영어 페이지에서 ⓐ 한글 그대로 ⓑ 로마자(본인 공식 영문 표기 확인이 어려워 오기 위험) ⓒ 영문 + 한글 병기. 데이터 형식은 셋 다 수용.
3. **(U10) og:image**: 포스터는 세로라 공유 미리보기에서 잘림 — 가로 이미지(대표작 스틸 등) 중 선택.
4. **(F-P4) A Day, Seoul 포스터**: `ADaySeoul01.jpeg` / `ADaySeoul02.jpeg` 중 어느 것.
5. **(F-P4) 인쇄용 원본 색 확인**: 천화(CMYK)·짐작보다 따뜻하게(CMYK PDF)는 sRGB 변환 후 색이 원본 인쇄물·기존 RGB 파일과 조금 다를 수 있음 — 변환본 캡처를 보고 확정(구현 때).

### Designy에게 (Programmy 결정 이후 착수)
- 원칙: 포스터 위 글자 없음, 포스터가 주인공, 텍스트 최소(포스터 아래 3줄). 예고편 위 글자 없음, 작품 정보는 플레이어 밖.
- 결정할 것: 그리드 열 수·간격(PC 1440 13편 2화면 이내 목표), 포스터 비율이 다른 원본 처리, 포스터 없는 작품 대체 칸, 첫 화면 높이(포스터가 첫 화면 아래쪽에 보이게), 차기작 띠, 팝업 레이아웃(플레이어 고정 여부, Key Crew 2단 여부, Full credits 다단), 휴대폰 팝업, 헤더 메뉴.
- mcglobal 디자인 명세의 금지 스타일(강조선 금지, 1px 회색 테두리만 등)과 팝업 조작 방식은 사이트 일관성을 위해 그대로 참고. 다만 films는 영화사 브랜드라 톤(색·글꼴)을 mcglobal과 같게 할지 다르게 할지는 Designy 판단 — 현재 films.css 톤(검정·흰 글자·가는 글씨)과 비교해 제안.
- 시안도 F-P1~F-P3에서 정한 구조(데이터 파일·공용 팝업)를 그대로 사용.

### 추가 제안 (요청 범위 밖 — 사용자 승인 시에만)
- 역할 필터(All · Production · Co-production · Distribution · Production Service) — 작품이 20편 이상이 되면.
- comemc.net에서 볼 수 있는 5편(사랑의 고고학·천화·한강블루스·짐작보다 따뜻하게·가능한 변화들)의 팝업에 "Watch on MC Films" 링크(새 탭).
- 팝업에 스틸 2~3장.
- films ↔ mcglobal 상호 링크(같은 회사의 다른 사업).
- 영문 보도 인용 한 줄(NEON·Losange처럼).

---

## 디자인 명세 (Designy, 2026-12-01)

작성: Designy, 2026-12-01 · 기준: 이 기획서 3·5·6장, 7-0(사용자 결정, **"포스터 최종 선택" 표 포함**), 8장 Programmy 결정 F-P1~F-P9, mcglobal 디자인 명세(`docs/specs/2026-11-30-mcglobal-redesign.md`)와 실제 `css/mcglobal.css`, 현재 `css/films.css`·`films.html`, 포스터 원본 `@포스터/All/`(눈으로 확인만).
시안: **만들지 않음**(구현 단계에서 Programmy가 공통 구조 — `js/player.js`·`css/player.css`·`partials/` — 로 바로 만든다). 이 명세의 값이 기준.

### 한 쪽 요약 (사람용)

**한 줄로:** mcglobal과 같은 검정 바탕·흰 글자·간격·팝업 조작을 그대로 쓰되, 큰 제목만 **아주 가는 글씨(200)**로 써서 "광고 제작(굵은 글씨) / 영화사(가는 글씨)"를 구분합니다. 색은 포스터가 담당하고 페이지에는 포인트 색이 없습니다.

| 부분 | 이렇게 보입니다 |
|---|---|
| 헤더 | 왼쪽 MC 로고 이미지(지금 그대로), 오른쪽 FILMS · CONTACT · WATCH MC FILMS ↗. **휴대폰도 메뉴를 숨기지 않음**(지금은 휴대폰에서 메뉴가 아예 사라지고 로고도 처음엔 숨겨짐 → 둘 다 항상 보이게) |
| 첫 화면 | 화면 절반 정도 높이. 가운데에 가는 대문자 슬로건 2줄 + 한 문장. 배경 영상은 U6 결정 전까지 기본안대로 유지(어둡게 덮음). "SCROLL" 표시 삭제 |
| 차기작 띠 | 살짝 밝은 검정 띠 안에 차기작 이미지(작게, 16:9) + COMING SOON · 전업주부 양과장. 높이를 낮게 해서 **첫 화면 아래쪽에 포스터 첫 줄이 보이기 시작** |
| 작품 그리드 | 큰 제목 FILMS + 포스터 **PC 5열 · 노트북/태블릿 가로 4열 · 태블릿 세로 3열 · 휴대폰 2열**. 칸은 모두 1000:1360(포스터와 같은 비율 — 잘림 없음). 포스터 위 글자·아이콘 없음, 아래에 영문 제목 · 한글 제목 · 연도 · 역할 |
| 팝업 | 화면 전체 검정. 맨 위 예고편(16:9), 그 아래로 문서처럼 세로 스크롤: 제목(가는 큰 글씨) → 정보 한 줄 → 맑은시네마 역할 → 영화제 → 감독·출연 → 주요 스태프(PC 2단) → 회사 → **Full credits 펼치기**(PC 3단). 휴대폰 세로에서는 **예고편이 위에 붙어 있고 아래 글만 스크롤**(크레딧을 읽으며 계속 볼 수 있게) |
| 예고편 없는 3편 | 영상 자리에 포스터를 크게(화면 높이에 맞춤), 나머지는 같음 |
| 이름 | 영문·한글 병기 — 영문은 흰색, 한글은 조금 흐린 흰색, 한 쌍은 줄바꿈 안 됨 |
| ABOUT · CONTACT | 소개 문단(PC 좌 제목·우 본문) → 연락처 3칸 → 사무실 사진 3장(mcglobal과 같은 공용 블록) → 지도 → © |
| 선·테두리 | **강조선 없음.** 선은 Full credits 버튼의 1px 회색 테두리(사방 같음)와 포스터 둘레의 아주 옅은 1px 선(사방 같음, 어두운 포스터가 바탕에 묻히지 않게)뿐 |

---

### 0. 금지 스타일 (다시 적음 — 검수 때 가장 먼저 확인, `tools/check.py` 13번)
- 박스·카드·안내·인용·표 행·메뉴 활성 상태·목록 항목 **어디에도 강조선(엣지) 금지 — 위·아래·왼쪽·오른쪽 모든 방향.** `border-top/bottom/left/right`·`border-inline-*`·`border-block-*` 2px 이상, `box-shadow: inset` 가로·세로 2px 이상 모두 금지.
- 테두리가 필요하면 **1px 회색 한 가지 굵기, 사방 동일.** 이 페이지에서 허용되는 선은 둘뿐: ① Full credits 버튼(`<summary>`) 1px `--c-line` ② 포스터 칸 둘레 1px `--c-hairline`(사방, 안쪽). 그 밖의 구분은 **간격·배경 밝기·굵은 글자·작은 대문자 라벨**로.
- 팝업 블록 사이(영화제·감독·크레딧·회사) **구분선 없음** — 간격 40px(휴대폰 32px)과 작은 대문자 라벨로 나눈다. 크레딧 부서 제목에도 밑줄·윗선 없음.
- 메뉴 현재 위치 표시 없음(mcglobal과 같음). Full credits 펼친 상태 표시는 아이콘 회전만(밑줄·선 아님).
- 지금 films.css에서 개편 때 같이 없어지는 선: `.site-footer { border-top: 1px }`(→ 간격으로), `.scroll-indicator`(1px 세로 막대 애니메이션 — SCROLL 표시 삭제와 함께).
- 예외 1개: 키보드 포커스 링 `outline: 2px solid #fff`(사방 같음, Tab 이동 때만). 강조선이 아니라 상태 표시(mcglobal과 같음).
- 정보 한 줄의 구분 기호는 세로선(│) 대신 **가운뎃점 `·`**(글자, `--c-text-50`) — 3-5 그림의 `│`를 바꿈. 이유: 카드 셋째 줄(`2023 · Production`)과 같은 기호로 통일, 세로선 글자가 "선"처럼 보이는 것도 피함.

### 1. 톤 결정 — mcglobal과 같은 뼈대, 영화사 목소리는 글꼴 굵기로

| 비교 | 현재 films.css | mcglobal(공개 중) | **films 개편(결정)** |
|---|---|---|---|
| 바탕·글자색 | `#000` / `#0a0a0a` 교대, 흰 글자, `white-80` | `#000`, `--c-text` 4단계(100·80·60·50%) | **mcglobal 토큰 그대로**(이름·값 같음). 포인트 색 없음 — 색은 포스터가 담당 |
| 글꼴 | 시스템 글꼴(SF Pro 등), 웹폰트 없음 | Inter 300~600 | **Inter**(mcglobal과 같은 파일·캐시) + 한글 시스템 글꼴 대체 |
| 큰 제목 | 슬로건·CONTACT **200(아주 가늘게)**, 작품 제목 700 | 섹션 제목 600 대문자 | **200 대문자**(현재 films의 가장 뚜렷한 특징을 유지) — 같은 크기 체계, 굵기만 다름 |
| 작은 글자 | 300 가는 본문 | 300~600 | mcglobal과 같음(작은 글씨를 200으로 쓰면 읽기 어려움) |
| 간격·브레이크포인트·팝업 | — | 8px 단위, 1024/768, 팝업 뼈대 | **같음**(`css/player.css` 공용) + 포스터 2열 전환용 600px 하나 추가(2-4) |

- 이유: 같은 회사(MereCinema, Inc.)의 두 사업 페이지이고 팝업 뼈대를 공용 파일로 나눠 쓰므로 색·간격이 다르면 공용 CSS가 분기투성이가 된다. 한편 films는 영화사 홈페이지 역할이라 광고 제작(mcglobal)과 첫인상이 달라야 한다 → **굵기 한 가지**로 구분(굵은 600 = 광고의 힘, 가는 200 = 영화 타이틀 카드·엔드 크레딧의 정적). 지금 films 방문자가 아는 "가는 대문자 슬로건" 인상도 그대로 남는다.
- 포스터 13장이 이미 색이 강하다(빨강·하늘색·흰 바탕·짙은 남색). 페이지에 포인트 색을 더하면 포스터와 부딪힌다 → 무채색만.

### 2. 기준 토큰

`css/films.css` 맨 위 `:root`. 이름은 mcglobal과 같게(`--c-*`) — 지금 films.css의 `--color-*`·`--spacing-*`는 전부 대체. 팝업 뼈대 색은 `css/player.css` 변수를 페이지가 덮어쓰는 방식(F-P3)이며 films는 mcglobal과 같은 값을 넣는다.

**2-1. 색**

| 토큰 | 값 | 쓰임 | 검정 위 대비 |
|---|---|---|---|
| `--c-bg` | `#000` | 페이지·팝업 바탕 | — |
| `--c-surface` | `#0a0a0a` | 차기작 띠 바탕 | — |
| `--c-thumb` | `#111` | 포스터 도착 전 칸 | — |
| `--c-text` | `#fff` | 제목·영문 이름 | 21:1 |
| `--c-text-80` | `rgba(255,255,255,.8)` | 한글 제목(카드), 본문 문단, 정보 한 줄, 영화제 | 13:1 |
| `--c-text-60` | `rgba(255,255,255,.6)` | 카드 셋째 줄, 한글 이름, 영상 종류 라벨 | 7.4:1 |
| `--c-text-50` | `rgba(255,255,255,.5)` | 블록 라벨·역할(`dt`)·구분 기호·개수·© — **글자 최저 밝기** | 5.3:1 (`#0a0a0a` 위 5.4:1) |
| `--c-line` | `rgba(255,255,255,.2)` | Full credits 버튼 1px 테두리만 | — |
| `--c-hairline` | `rgba(255,255,255,.1)` | **새 값** — 포스터 칸 둘레 1px(사방, 안쪽). 이유: 3-1 참고(어두운 포스터가 검정 바탕에 묻힘) | — |
| `--c-backdrop` | `#000` | 팝업 뒤(사용자 11-30 결정, mcglobal과 같음) | — |

**2-2. 글꼴**
- `--font: 'Inter', -apple-system, BlinkMacSystemFont, 'Apple SD Gothic Neo', 'Noto Sans KR', 'Malgun Gothic', 'Segoe UI', Roboto, sans-serif` — mcglobal 스택에 **한글 대체 글꼴 3개 추가**(Inter에는 한글이 없음. 한글 웹폰트는 무거워 받지 않음). 한글은 build가 `<span lang="ko">`로 감쌈(F-P7) — 글꼴은 위 스택이 자동 처리.
- Google Fonts 요청 굵기: `200;300;400;500;600`(mcglobal 300~600에 **200 추가** — 큰 제목용).
- 숫자: 연도·"3 / 13"·영화제 연도는 `font-variant-numeric: tabular-nums`.

| 쓰임 | 크기 (PC → 휴대폰) | 굵기 | 자간 | 행간 | 대소문자 |
|---|---|---|---|---|---|
| 메뉴 | 14px → 12px | 500 | .1em | 1 | 대문자 |
| 첫 화면 슬로건 (`h1`) | `clamp(26px, 4.4vw, 64px)` | **200** | .02em | 1.08 | 대문자 |
| 첫 화면 한 문장 | 18px → 15px | 300 | 0 | 1.6 | 원문 |
| 섹션 제목 FILMS·ABOUT·CONTACT (`h2`) | `clamp(32px, 3.5vw, 48px)`(mcglobal과 같음) | **200** | .04em | 1 | 대문자 |
| 차기작 라벨 COMING SOON | 11px | 500 | .14em | 1.4 | 대문자 |
| 차기작 제목 | 22px → 16px | 500 | -.01em | 1.3 | 원문 |
| 카드 ① 영문 제목 | 14px → 13px, **최대 2줄** | 500 | -.005em | 1.35 | 데이터 그대로(U5) |
| 카드 ② 한글 제목 | 13px → 12px, 1줄(넘치면 …) | 400 | 0 | 1.45 | — |
| 카드 ③ 연도 · 역할 | 11px → 10px, **줄바꿈 허용** | 500 | .08em | 1.45 | 대문자(CSS) |
| 팝업 영상 종류 라벨 | 11px | 500 | .14em | 1.4 | 대문자 |
| 팝업 영문 제목 (`h2`) | `clamp(28px, 3vw, 40px)` → 26px | **200** | 0 | 1.15 | 데이터 그대로 |
| 팝업 한글 제목·원제 | 16px → 15px | 400 | 0 | 1.5 | — |
| 팝업 정보 한 줄·역할 줄 | 14px | 400 (역할 줄의 "MereCinema"만 600) | 0 | 1.6 | 원문 |
| 팝업 블록 라벨(FESTIVALS & AWARDS·CAST·KEY CREW·COMPANIES) | 11px | 500 | .14em | 1.4 | 대문자 |
| 팝업 영화제 줄 | 14px → 13px | 300 | 0 | 1.6 | 원문 |
| 크레딧 역할 (`dt`) | 13px → 12px | 400 | 0 | 1.6 | 원문 |
| 크레딧 이름 (`dd`) 영문 / 한글 | 14px → 13px / 같은 크기 | 400 | 0 | 1.6 | 영문은 데이터 그대로(성 대문자 등 U5) |
| Full credits 부서 제목 | 12px | 600 | .12em | 1.4 | 대문자 |
| Full credits 버튼 | 13px | 500 | .08em | 1 | 대문자 |
| ABOUT 본문 | 18px → 16px | 300 | 0 | 1.7 | 원문 |
| 연락처 라벨 / 값 | 12px 500 `--c-text-50` / 16px 300 | — | .08em / 0 | 1.7 | 라벨만 대문자 |
| © | 13px | 300 | 0 | 1.6 | 원문 |

새 값 이유: 200은 32px 이상(큰 글자)에서만 쓴다 — 작은 글자에 쓰면 획이 1px 아래로 떨어져 흐려짐. 카드 영문 제목은 mcglobal(600)보다 한 단계 가는 500: 포스터 자체에 큰 제목 글자가 있어 아래 제목은 "캡션" 역할이면 충분.

**2-3. 간격** — mcglobal과 같은 8px 단위(4 · 8 · 12 · 16 · 24 · 32 · 40 · 48 · 64 · 96).

| 토큰 | PC (>1024) | 769~1024 | ≤768 | 근거 |
|---|---|---|---|---|
| `--container` | 1400px | 1400px | — | mcglobal·현재 films 같음 |
| `--pad` | 32px | 32px | 16px | mcglobal 같음 |
| `--nav-h` | 80px | 80px | 64px | mcglobal 같음 |
| `--gap-x` / `--gap-y` (그리드) | 24 / 40px | 16 / 32px | 12 / 28px | mcglobal 같음(아래 글자 3줄 → 세로 간격 더 큼) |
| `--section-y` | 96px | 96px | 64px | mcglobal 같음 |
| `--player-max` | 1120px | — | — | **새 값(films만)** — 팝업 예고편·정보 폭. mcglobal(1280)보다 좁힘: 아래 크레딧 글줄이 너무 길어지지 않게, 1440×900에서 제목이 첫 화면 안에 보이게(4-1) |

**2-4. 브레이크포인트** — 기존 `1024px`·`768px`·`480px`(max-width) + **`599px` 추가**(그리드 3열 → 2열). 이유: 481~599px에서 3열이면 포스터 폭이 141~180px로 포스터 속 제목이 읽히지 않음 → 600 미만은 2열(포스터 폭 ≥ 173px 유지).

**2-5. 모서리·그림자** — 모서리 0(포스터·플레이어·띠), 예외: Full credits 버튼 `999px`(알약 — mcglobal 필터 칩과 같은 "누르는 것" 표시), 팝업 버튼 원 `50%`(공용). **그림자 없음.**

**2-6. 호버·포커스 공통** — mcglobal 1-6과 같음: 메뉴 호버 `#999`, 링크 호버 밑줄 1px(`text-underline-offset: 4px`), `:focus-visible { outline: 2px solid #fff; outline-offset: 3px }`(카드 4px), 이징 `--ease: cubic-bezier(.2,.6,.2,1)`.

### 3. 포스터 칸 비율 — **1000:1360 확정** (3-4·6장의 "2:3"을 대체)

**3-0. 결정**
- 그리드 칸 = `aspect-ratio: 1000 / 1360`(≈1:1.36). 값은 Programmy 결정대로 build.py 상수 `POSTER_RATIO` 한 곳 → CSS 변수 `--poster-ratio`. 3-4 "세로 2:3 고정"과 6장 "2:3 포스터 그리드"는 이 값으로 읽는다(문구 갱신은 Planny).
- 근거: 사용자 결정(7-0 "포스터 최종 선택" — 모든 포스터를 같은 비율 1000:1360으로 통일). `@포스터/All/` 정리본과 A Day, Seoul이 이미 이 비율이라 칸에서 **잘리거나 여백이 생기는 포스터가 없다.** 2:3이었다면 13편 모두 양옆이 약 9%씩 잘림(포스터 옆 글자 손상).
- 칸 안 이미지: `object-fit: cover`(파일이 이미 같은 비율이라 실제로는 그대로 꽉 참). 칸별 `poster_focus`(F-P1 선택 필드)는 쓰지 않는다 — 맞춤은 **파일 단계**(3-1)에서 끝낸다. 이유: 그리드·팝업·공유 이미지·JS 꺼짐 링크 어디서 보든 같은 포스터가 보여야 함.

**3-1. 비율이 다른 원본을 1000×1360 파일로 맞추는 규칙** (`build.py --poster` 변환 때 적용 — 방법은 Programmy, 결과 기준은 이 표)

| 순서 | 원본 비율(세로 ÷ 가로) | 처리 | 기준 |
|---|---|---|---|
| ① | 1.34~1.38 (±1.5%) | 크기만 줄이고 남는 몇 px는 **가운데 기준**으로 자름 | 눈에 띄는 손실 없음 |
| ② | 1.38보다 김(예: 백두대간 1.48, 미국식 원시트 27×40in = 1.48) | **위아래를 잘라 꽉 채움.** 자르는 위치는 작품마다 정함 — 제목·빌링 블록(출연·스태프 글자)·영화제 문구가 **하나도 잘리지 않고 가장자리에서 원본 높이의 2% 이상 떨어지게** | 최대 잘라낼 양: 원본 높이의 10%. 넘으면 ④ |
| ③ | 1.34보다 넓음(예: 1:1.27) | **양옆을 잘라 꽉 채움**, 단 양옆 잘리는 띠에 글자·얼굴이 없을 때만 | 최대 원본 폭의 8%. 안 되면 ④ |
| ④ | ②·③으로 글자가 잘릴 때 | **맞춤(자르지 않음) + 여백.** 여백 색 = **그 포스터 가장자리의 바탕색 한 가지**(원본 가장자리에서 뽑음). 가장자리 바탕이 한 색이 아니면(사진이 가장자리까지 있음 등) `#000` | 여백 색이 포스터와 어긋나 "액자"처럼 보이면 안 됨 — Designy가 변환본 캡처로 확인 |

- 흰색·검정 같은 임의의 여백 색은 쓰지 않는다(④의 `#000`은 페이지 바탕과 같아 칸이 좁아 보일 뿐 띠로 보이지 않는 경우만).
- 저해상도: 가로 1000px 미만 원본은 F-P4대로 check 경고(600 미만 오류). **확대해서 1000px로 만든 파일**은 check가 못 잡으므로 사용자가 고른 원본이 확대본인지 변환 때 함께 확인(아래 3-3 Cities of Last Things).

**3-2. 작품별 적용 (7-0 "포스터 최종 선택" 기준)**

| 작품 | 원본 | 처리 |
|---|---|---|
| Return to Seoul · Archaeology of Love · Metaverse – VR · #jesuislà · Cities of Last Things · Warm After All · Han River · L'Enfant et le Poulpe · A Day, Seoul | `All/…`·`어떤날서울/ADaySeoul01.jpeg`, 1000×1360 | ① 그대로 |
| **Bekdu: Under the Water** | `20230919_백두대간/Main-Poster-Bekdu-v3_LQ.jpg` 1600×2370(1:1.48) — 현재 `All/Bekdu.jpg`도 같은 크기 | **② 위아래 자르기.** 1600×2176을 남김 = 위 **40px**, 아래 **154px** 잘라냄(원본 px 기준, 합계 194px = 8.2%) → 1000×1360으로 축소. 근거(원본에서 측정): 맨 위 출연진 줄 글자 시작 약 y=90, 맨 아래 글자 "EXCLUSIVELY IN SHORT FILM FESTIVALS" 끝 약 y=2150 → 남는 창(40~2216) 안에서 위 여백 약 50px·아래 약 66px로 글자가 모두 남음. 잃는 것: 맨 아래 파란 띠와 아이들 신발 아래쪽(사진 하단 약 6%). ④(맞춤)를 쓰지 않는 이유: 가장자리 바탕이 위 빨강·아래 파랑 두 색이라 한 색 여백이 안 맞고, 검정 여백이면 이 포스터만 8% 좁아 보여 "같은 비율 통일" 취지와 어긋남. Programmy 참고: 변환 후 캡처를 Designy 검수 — 측정은 축소 화면 기준이라 ±20px 오차 가능, 글자가 가장자리에 붙으면 위치만 조정 |
| **T.A.N.K 2** | 웹에서 세로형 탐색 중(`All/TANK.jpg`는 1편이라 안 씀) | 찾은 원본에 3-1 규칙 적용. 해외 원시트(1:1.48)라면 백두대간처럼 ② — 위아래 빌링·제목 위치를 보고 Designy가 자르기 위치를 정함(원본 받으면 요청). 가로 1000px 이상 원본 권장 |

- 참고(12-01 확인): `@포스터/All/` 폴더가 정리 중이라 일부 파일 이름·크기가 7-0 표와 다름(`ALivingBeing.jpg` 5386×7406 ≈1:1.375, `Vanishing.jpeg`, `Bekdu.jpg` 1600×2370, `TANK.jpg` 없음). **구현 때 실제 크기를 `sips`로 다시 재서** 1000×1360이 아니면 위 3-1 규칙을 적용(천화 1:1.375는 ①, 그 밖은 실측 후 판단).

**3-3. 밝기가 극단적인 포스터 — 흰 바탕(Metaverse)·검정 바탕(천화·Cities 등)**
- **Metaverse – VR(거의 흰 바탕)**: 검정 페이지에서 그리드 안 가장 밝은 칸이 된다. **이 포스터만 어둡게 하지 않는다**(사용자 "통일" 취지 + 포스터 색은 원본 그대로가 원칙). 흰 가장자리가 검정 바탕과 이미 선명하게 나뉘어 따로 처리 불필요. 다만 **팝업에서는**(이 작품은 예고편이 없어 포스터를 크게 띄움) 화면 거의 전체가 흰색이 되어 눈부심 → 팝업 포스터 높이 상한(4-3: 화면 높이 − 220px, 최대 720px)으로 면적을 제한. 필터·밝기 조절 없음.
- L'Enfant(아래 흰 띠), Warm After All·#jesuislà(밝은 하늘·땅)도 같은 방식 — 손대지 않음.
- **어두운 포스터(천화 위 검정, Cities of Last Things 사방이 거의 검정, Return to Seoul 위쪽 남색)**: 포스터 가장자리가 `#000` 바탕에 묻혀 칸 모양이 흐려지고 줄 윗선이 들쭉날쭉해 보인다 → **모든 포스터 칸에 사방 같은 1px `--c-hairline`(흰색 10%) 테두리**를 칸 안쪽에 그림(`outline: 1px solid var(--c-hairline); outline-offset: -1px` 또는 1px 사방 `box-shadow: inset 0 0 0 1px` — 둘 다 사방 1px이라 금지 규칙에 걸리지 않음. 키보드 포커스 링은 카드 링크 바깥에 따로 그려져 겹치지 않음). 밝은 포스터에서는 거의 보이지 않고 어두운 포스터에서만 윤곽이 생김. 팝업 큰 포스터에도 같은 1px.
- **Cities of Last Things 해상도**: 현재 `All/CitiesofLastThings.jpg`는 1000×1360이지만 눈으로 보면 작은 이미지를 확대한 것(글자·얼굴이 뭉개짐). 그리드 248px(2배 화면 약 500px)에서도 흐림이 보이고 팝업(예고편 있음 — 포스터 크게 쓰는 곳은 없음)보다 그리드에서 문제. → **더 큰 원본으로 교체 권장(사용자 확인 D7)**.

### 4. 섹션별 레이아웃

**화면 그림 — 데스크톱 1440×900**
```
┌──────────────────────────────────────────────────────────────────────┐
│ [MC 로고]                          FILMS    CONTACT    WATCH MC FILMS ↗│ 80px, 투명 → 스크롤 50px 후 검정 90%
│                                                                      │
│                 C I N É M A T O G R A P H E ,                        │ 첫 화면 높이 clamp(360, 46svh, 480)
│                 I N N E R   V I T A L   M O V E M E N T              │ 200 대문자 64px, 가운데
│   MereCinema has been making good films across the continents …     │ 18px 300 --c-text-80
├──────────────────────────────────────────────────────────────────────┤ (선 아님 — 띠 바탕 #0a0a0a)
│  ┌───────────┐  COMING SOON                                          │ 띠 위아래 32px
│  │ 차기작 16:9 │  전업주부 양과장                                        │ 이미지 320×180
│  └───────────┘  (영문 제목 — U11)                                      │
├──────────────────────────────────────────────────────────────────────┤
│  FILMS                                                               │ 200 대문자 48px, 아래 32px
│  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐                        │ 5열, 칸 248×337
│  │포스터 │ │      │ │      │ │      │ │      │  ← 첫 화면 아래 약 100px  │
│  │      │ │      │ │      │ │      │ │      │     보이기 시작             │
│  └──────┘ └──────┘ └──────┘ └──────┘ └──────┘                        │
│  Return to Archaeology A Living Metaverse  Vanishing                 │ 14px 500
│  Seoul     of Love     Being    – VR                                 │
│  리턴 투 서울 사랑의 고고학 천화(遷化) 메타버스  배니싱: 미제사건            │ 13px --c-text-80
│  2022 · CO-PRODUCTION  2023 · PRODUCTION, DISTRIBUTION …            │ 11px 대문자 --c-text-60
│  … 5 · 5 · 3 (마지막 줄 왼쪽 정렬) …                                    │
├──────────────────────────────────────────────────────────────────────┤ 96px
│  ABOUT            MereCinema has been making good films …            │ 좌 제목 / 우 본문 4문단
├──────────────────────────────────────────────────────────────────────┤
│  CONTACT                                                             │
│  ADDRESS            CONTACT              US OFFICE                   │ 3칸
│  288 Digital-ro …   +82 70 4177 0224     372 Bellver …               │
│  [사무실 1 4:3]     [사무실 2 4:3]        [사무실 3 4:3]                │ 공용 partial
│  [ 지도 ─────────────────────────────────────────── 높이 360px ]     │
│  © 2026 MereCinema, Inc. All rights reserved.                        │
└──────────────────────────────────────────────────────────────────────┘
```

**화면 그림 — 휴대폰 390×844**
```
┌──────────────────────────┐
│ [로고]  FILMS CONTACT WATCH MC FILMS ↗│ 64px, ☰ 없음, 12px·간격 16px
│   CINÉMATOGRAPHE,        │ 첫 화면 clamp(320, 44svh, 400)
│   INNER VITAL MOVEMENT   │ 26~28px 200, 가운데
│   MereCinema has been …  │ 15px
├──────────────────────────┤
│ ┌──────┐ COMING SOON     │ 띠: 이미지 144×81 + 글자, 위아래 24px
│ └──────┘ 전업주부 양과장   │
│ FILMS                    │
│ ┌──────┐ ┌──────┐        │ 2열, 칸 173×235 — 첫 화면 안에서 첫 줄 시작
│ │      │ │      │        │
│ └──────┘ └──────┘        │
│ Return to  Archaeology   │ 13px, 2줄까지
│ Seoul      of Love       │
│ 리턴 투 서울 사랑의 고고학  │ 12px
│ 2022 ·     2023 ·        │ 10px, 줄바꿈 허용
│ CO-PRODUCTION PRODUCTION,│
│            DISTRIBUTION  │
│ … 7줄 …                   │
│ ABOUT / 본문              │
│ CONTACT 3칸 세로 / 사진 세로 3장 / 지도 280px / © │
└──────────────────────────┘
```

**4-1. 헤더 (`#navbar`)** — 기존 구조 유지, 값은 mcglobal과 같게
- 고정, 높이 `--nav-h`(80/64), 투명 → 스크롤 50px 후 `rgba(0,0,0,.9)` + `blur(10px)`(현재 films `.95`·패딩 변화 → mcglobal 값으로 통일, 헤더 높이는 스크롤해도 그대로).
- 로고: 현재 이미지(`white_logo_transparent_background_withoutslogan.png`) 높이 35px(휴대폰 28px), 호버 투명도 .8. 링크 대상은 **U9**(기본안: 맨 위로 이동). Programmy 참고: PNG 안 투명 여백이 커 보임 — 화면에서 로고 글자 크기가 지금과 같으면 그대로.
- 메뉴: `FILMS`(#films) · `CONTACT`(#contact) · `WATCH MC FILMS ↗`(comemc.net 새 탭, ↗는 10px 아이콘 `aria-hidden`, 링크 이름에 "(opens in a new tab)" 숨은 글자). 간격 40px(≤768 16px, ≤360 12px), 각 링크 높이 44px, `white-space: nowrap`. 메뉴 구성은 **U9**.
- **삭제:** 현재 `≤768 .nav-menu { display: none }`(휴대폰 메뉴 없음)과 `.navbar:not(.scrolled) .nav-logo` 숨김. 390px 계산: 로고 약 50~60px + 메뉴 3개 약 260px + 좌우 32px = 약 350px — 들어감.
- `#films`·`#about`·`#contact`에 `scroll-margin-top: var(--nav-h)`, 작품 앵커 `li[id]`에는 `calc(var(--nav-h) + 24px)`(포스터 윗부분이 헤더에 붙지 않게).

**4-2. 첫 화면 (`#intro`)**
- 높이: PC·태블릿 `clamp(360px, 46svh, 480px)`, ≤768 `clamp(320px, 44svh, 400px)`. 헤더 아래 영역(`padding-top: var(--nav-h)`)에서 내용 세로·가로 가운데. 현재 `100vh` + SCROLL 표시 → 삭제(포스터가 바로 보이므로 안내 불필요).
- 슬로건 2줄(줄마다 `display:block`) + 아래 24px(휴대폰 16px) 뒤 한 문장(최대 46ch, 가운데). 오타 수정본은 U6.
- **배경 (U6 — 사용자 확인 필요)**: 기본안 = 기존 영상 유지. `object-fit: cover`, 위에 `rgba(0,0,0,.5)` 덮개(현재 .4 → .5: 가는 200 글씨 대비 확보. 흰 글자 큰 글씨 기준 3:1 이상을 밝은 물결 프레임에서도 유지). 영상이 없으면 검정 바탕 그대로(덮개 없음).
  - Programmy 참고: 영상 유지 시 `poster`(영상 한 장면 정지 이미지) 필수 — 로딩 전·`prefers-reduced-motion: reduce`·휴대폰(≤768)에서는 정지 이미지만 보이게(자동 재생 안 함). 인라인 재생 재시도 스크립트는 F-P8대로.
  - Designy 추천: **배경 영상 없이 검정 + 가는 슬로건**(또는 정지 이미지). 이유: 포스터 13장이 이 페이지의 주인공이고, 높이가 절반으로 줄어든 띠에서는 물결 영상의 효과가 약함, 15MB·LCP·움직임 부담 제거.

**4-3. 차기작 띠 (`#next`)** — U11 기본안(그리드 위 별도 띠)
- 전체 폭 `--c-surface` 띠, 위아래 32px(휴대폰 24px). 컨테이너 안에서 [이미지][글자] 가로 배치, 세로 가운데, 사이 32px(휴대폰 16px). **휴대폰도 가로 배치**(세로로 쌓으면 띠가 약 330px로 높아져 포스터가 첫 화면에서 밀려남).
- 이미지: 16:9, 폭 320px(휴대폰 144px), `object-fit: cover`, 모서리 0. 클릭 동작 없음(팝업 대상 아님 — 순환 "n / 13"에도 안 들어감).
- 글자: COMING SOON(11px 라벨, `--c-text-60`) → 아래 6px 한글 제목(22/16px 500, `lang="ko"`) → 영문 제목(14px 400 `--c-text-80`, **U11 확정 전에는 줄 자체 없음**). 각본·감독 줄은 U11에서 공개 범위가 정해질 때까지 넣지 않음(이미지 안에 이미 적혀 있음).
- 나중에 세로 포스터가 나오면: 그리드 첫 칸으로 옮기고 카드 셋째 줄을 `COMING SOON`으로(포스터 위 배지 없음). 그때 띠는 삭제.

**4-4. 작품 그리드 (`#films`)**

| 화면 폭 | 열 | 칸(포스터) 폭 · 높이 | 간격 가로/세로 | 13편 배치 |
|---|---|---|---|---|
| 1440 (컨테이너 1400) | **5** | 248 × 337px | 24 / 40 | 5 · 5 · 3 |
| 1024 | **4** | 228 × 310px | 16 / 32 | 4 · 4 · 4 · 1 |
| 768 | **3** | 237 × 322px | 12 / 28 | 3 × 4 + 1 |
| 600~768 | 3 | 181~237px | 12 / 28 | |
| 390 (≤599) | **2** | 173 × 235px | 12 / 28 | 2 × 6 + 1 |

- 열 규칙: `>1024` 5열 · `769~1024` 4열 · `600~768` 3열 · `≤599` 2열. 1400px보다 넓은 화면은 컨테이너가 멈춰 칸 최대 248px(포스터 웹 원본 1000px의 1/4 — 2배 화면에서도 선명).
- 1440 높이 확인: 줄 높이 = 337 + 12 + 글자 약 75 = 약 424px, 3줄 + 간격 2개 = 약 1350px(+ 제목 80px) → **스크롤 2화면(1800px) 이내** 목표 충족. 7열(2줄)도 가능하나 칸이 174px로 휴대폰 수준이라 채택 안 함.
- 마지막 줄은 **왼쪽 정렬**(가운데 정렬하면 열 위치가 줄마다 달라짐). 13편은 어느 열 수로도 끝줄이 남음 — 5열 끝줄 3칸이 가장 덜 비어 보임.
- 순서 = `data/films.json` 순서(U7). 그리드는 위 맞춤(`align-items: start`) — 제목이 1줄/2줄이라 카드 높이가 달라도 포스터 줄은 가지런함.
- 첫 화면에서 포스터가 보이는지: 1440×900 = 헤더·첫 화면 약 414 + 띠 약 244 + 섹션 위 여백 64 + 제목 80 → 포스터 첫 줄이 약 800px에서 시작(약 100px 보임). 390×844 = 첫 화면 약 371 + 띠 약 129 + 64 + 제목 56 → 약 620px에서 시작. **구현 캡처로 "첫 화면 안에 포스터 첫 줄 시작"을 확인**(수용 기준 보탬).

**4-5. 카드 (포스터 + 아래 3줄)** — `<li id="<id>">` 안 링크 1개(F-P1·F-P3)
```
┌──────────────┐
│              │  포스터 1000:1360, 글자·아이콘 없음
│              │  둘레 1px --c-hairline(사방, 안쪽)
│              │  도착 전 바탕 --c-thumb
└──────────────┘
 12px (휴대폰 8px)
 Archaeology of Love          ← ① 14/13px 500 흰색, 최대 2줄(넘치면 …)
 사랑의 고고학                  ← ② 2px 위, 13/12px 400 --c-text-80, 1줄(…)
 2023 · PRODUCTION, DISTRIBUTION  ← ③ 6px 위(휴대폰 4px), 11/10px 500 대문자 .08em --c-text-60, 줄바꿈 허용
```
- ③ 구성: `연도 · 역할` — 역할은 `role_labels` 표시 문구를 CSS `text-transform: uppercase`로(데이터 대소문자와 무관하게 카드에선 같은 모양 — U8 결과가 카드 모양을 바꾸지 않음). 연도가 없으면 역할만(앞 `·` 없음). ③은 자르지 않음 — 휴대폰 2열에서 "PRODUCTION, DISTRIBUTION"이 2줄이 되는 것 허용(역할은 이 페이지의 핵심 정보라 …로 숨기지 않음).
- ② 원제가 따로 있는 작품(#jesuislà)도 카드에는 한글 제목만. 원제는 팝업에서.
- 포스터 위: **아무것도 없음**(3-4 "작은 아이콘 하나까지" 허용이지만 쓰지 않음). 이유: 예고편 없는 3편과 구분 표시를 하지 않기로 했으므로(3-4) ▶ 아이콘을 모두에 붙이면 3편에서 거짓 표시가 되고, 일부만 붙이면 구분이 생김. 포스터 자체가 "누르는 것"임은 호버·커서로 충분.
- 포스터 기본 밝기 = **원본 그대로**(mcglobal 썸네일의 `brightness(.88)`를 쓰지 않음 — 포스터는 완성된 그림이라 어둡게 하면 흰 바탕 Metaverse가 회색이 됨).
- 대체 칸(포스터 파일이 없는 미래 작품용, 지금 13편엔 해당 없음): 같은 1000:1360 칸, 바탕 `--c-surface`, 가운데 영문 제목 20px 200 + 한글 제목 13px `--c-text-60`(칸 안 글자 — 포스터가 아니므로 "포스터 위 글자 없음"의 예외). 빈 칸·깨진 이미지 아이콘 금지.

**4-6. ABOUT (`#about`)**
- 위아래 `--section-y`. PC(>1024): 12칸 기준 제목 3칸 / 본문 7칸(오른쪽 2칸 비움), 제목은 본문 첫 줄과 윗선 맞춤. ≤1024: 제목 아래 32px 뒤 본문.
- 본문 4문단(또는 U6 축약본): 18/16px 300 `--c-text-80`, 문단 사이 16px, 최대 62ch. 첫 문단만 `--c-text`(첫 화면 한 문장과 같은 문장이면 U6에서 중복 정리 — Marketty).

**4-7. CONTACT (`#contact`) + 푸터**
- 제목 CONTACT(`h2` 같은 모양, 왼쪽 정렬 — 현재 가운데 거대 글씨에서 변경), 아래 40px.
- 연락처 3칸(ADDRESS · CONTACT · US OFFICE, 내용은 `data/company.json` → `@company contact` F-P6): PC·태블릿 3칸 사이 48px, ≤768 1칸 사이 24px **왼쪽 정렬**(현재 휴대폰 가운데 정렬 → mcglobal과 같게). 라벨 12px 대문자 `--c-text-50` 아래 8px 값 16px 300.
  - 전화 `tel:`·이메일 `mailto:` 링크: 호버 밑줄 1px. ≤768 터치 44px은 mcglobal과 같은 방식(링크 `::after` 위아래 10px 투명 확장, 줄 높이 그대로).
- 사무실 사진: 공용 `partials/office.html`(F-P6) — mcglobal과 같은 3장 같은 크기(4:3, 사이 `.4rem`, ≤768 1열), 연락처 아래 48px. 현재 films의 "첫 장 크게 + 지도 옆" 배치는 버림(공용 블록 1종으로).
- 지도: 사진 바로 아래 `.4rem`(사진 사이 간격과 같아 갤러리의 마지막 칸처럼 읽힘), 전체 폭, 높이 360px(≤768 280px), 현재 `filter: grayscale(20%) brightness(.9)` 유지, `border: 0`. iframe `title="Map — MereCinema office, Seoul"`(지금 없음 — 추가). 지도는 films 전용(F-P6).
- © (partial): 지도 아래 64px(휴대폰 40px), 13px 300 `--c-text-50`, 왼쪽 정렬, 아래 여백 48px. **윗선 없음.**

### 5. 팝업 (`<dialog>`)

**5-0. 공용 뼈대 vs films 전용 — 바꾸면 두 페이지가 같이 바뀌는 값**
- **공용 뼈대(`css/player.css`, mcglobal 현재 값 그대로 — films 명세에서 바꾸지 않음):** 전체 화면 `<dialog>`, 배경 `--c-backdrop: #000`, 뒤 페이지 스크롤 잠금(`html:has(dialog[open])`), ✕ 48px 원(위·오른쪽 16px, 투명 → 호버 `rgba(255,255,255,.1)`), ‹ › 48px 원(`rgba(255,255,255,.06)` → 호버 `.16`, PC 좌우 24px·세로 가운데 고정), 휴대폰(≤768) 팝업 `#000` 전체 화면 + 위 56px·아래 72px 자리 + ‹ › 아래 12px 고정·✕ 위 4px, "n / N" 12px `--c-text-50`, 열기 `.2s` opacity + scale(.98→1), PC만 빈 곳 클릭으로 닫힘, Esc, ←/→. **이 값을 고치면 mcglobal도 공용 팝업으로 전환된 뒤 같이 바뀐다** — 고칠 일이 생기면 두 페이지 캡처를 함께 검수.
- **films 전용(`css/films.css`에서 덮어씀, 팝업에 films 전용 클래스 — 이름은 Programmy):** 아래 5-1~5-6 전부 — 문서형 세로 스크롤, 플레이어 크기(`--player-max` 1120), 휴대폰 세로 플레이어 고정과 위·아래 검정 바, 세로 포스터 상자, 정보·`<dl>`·`<details>` 모양.

**5-1. 배치 원칙 — "문서형"**: mcglobal 팝업은 영상 + 짧은 정보가 화면 가운데에 고정된 형태. films는 크레딧이 수백 줄이라 **팝업 자체가 세로로 스크롤되는 문서**: 맨 위 플레이어 → 아래로 정보. 예고편 위에는 글자 0개(종류 라벨도 플레이어 밖).

**화면 그림 — 팝업 PC 1440×900 (영상 있음)**
```
┌──────────────────────────────────────────────────────────────────┐
│                                                              (✕) │ 위 64px 여백(✕ 자리)
│ (‹)      ┌──────────────────────────────────────────┐       (›) │ ‹ › 화면 세로 가운데 고정
│          │          YouTube 16:9  1120 × 630          │           │
│          └──────────────────────────────────────────┘           │
│          TEASER (예고편이면 줄 없음)                                │ 20px 아래, 11px 라벨
│          Archaeology of Love                          3 / 13     │ 200 40px
│          사랑의 고고학                                              │ 16px
│          2023 · 162 min · South Korea, France                    │ 16px 아래
│          MereCinema — Production, Distribution                   │
│                                                                  │ 40px
│          FESTIVALS & AWARDS                                      │
│          2023  46th Göteborg Film Festival — Ingmar Bergman …    │
│          2022  33rd Singapore IFF — Asian Feature Film …         │
│          DIRECTED BY   LEE Wanmin 이완민                           │ 40px 아래
│          CAST          OK Ja-yeon 옥자연, KI Yoon 기윤              │
│          KEY CREW                                                │
│          Screenplay        LEE Wanmin 이완민   Editing    …        │ PC 2단
│          Producer          …                Music      …         │
│          COMPANIES                                               │
│          Production    MereCinema, Zzzam Films                    │
│          ( FULL CREDITS  ▾ )                                      │ 알약 버튼 48px
│          ── 펼치면 ──                                              │
│          CAMERA              LIGHTING             ART            │ 부서 제목 가로 전체
│          1st AC              Gaffer               Art Director   │ 부서 안 3단
│          KIM … 김…            …                    …              │
│          Credits: KOBIS · KMDb, checked 2026-12 (U3)             │
└──────────────────────────────────────────────────────────────────┘
                                                      ↕ 팝업 안 세로 스크롤
```

**화면 그림 — 휴대폰 세로 390×844 (영상 있음)**
```
┌──────────────────────────┐
│                      (✕) │ 56px 검정 바(고정)
│┌────────────────────────┐│
││ YouTube 16:9 390×219    ││ ← 바로 아래 고정(sticky)
│└────────────────────────┘│
│ TEASER                   │ ↑
│ Archaeology of Love      │ │ 이 영역만 스크롤
│ 사랑의 고고학              │ │ (약 497px)
│ 2023 · 162 min · …       │ │
│ DIRECTED BY  LEE Wanmin… │ │
│ KEY CREW … (1단)          │ │
│ ( FULL CREDITS ▾ )        │ ↓
│ (‹)       3 / 13     (›) │ 72px 검정 바(고정)
└──────────────────────────┘
```

**5-2. 플레이어 크기·위치**

| 화면 | 플레이어 폭 | 위치 | 고정(sticky) |
|---|---|---|---|
| PC·태블릿 가로(>768, 높이 >500) | `--mw: min(var(--player-max), 100vw − 192px, (100dvh − 200px) × 16/9)` → 1440×900: **1120×630**, 1024×768: **832×468** | 가로 가운데, 팝업 위 여백 64px | **안 함** — 고정하면 630px 플레이어 아래 270px로 크레딧을 읽어야 함. 아래로 내려도 소리는 계속(3-5) |
| 휴대폰·태블릿 세로(≤768, 세로 방향) | `100vw` (390 → 390×219) | 위 56px 바 바로 아래 | **고정** — `position: sticky; top: 56px`. 390×844에서 남는 읽기 영역 약 497px, 375×667에서 약 328px |
| 휴대폰 가로 — 폭 >768 (예: 844×390, 932×430) | `min(100vw − 192px, (100dvh − 32px) × 16/9)` → 844×390: **636×358** | 위 여백 16px(높이 우선), ✕·‹ ›는 PC 뼈대 그대로(겹치지 않음 확인: 영상 오른쪽 끝 740 < ✕ 시작 780) | 안 함 |
| 휴대폰 가로 — 폭 ≤768 (예: 667×375) | `min(100vw, (100dvh − 128px) × 16/9)` → 약 439×247, 가운데 | 모바일 뼈대(위 56·아래 72) | 안 함 |

- 조건 정리(Programmy 참고): 가로 휴대폰 = `(orientation: landscape) and (max-height: 500px)`. sticky는 `(max-width: 768px) and (orientation: portrait)` + **영상 있는 작품만**(포스터 작품은 세로로 길어 고정하지 않음).
- 휴대폰 위·아래 검정 바(films 전용): 공용 뼈대는 ✕·‹ › 버튼만 떠 있고 바탕이 없어 긴 크레딧이 버튼 밑으로 지나가며 겹쳐 보임 → films 팝업에만 위 56px·아래 72px **`#000` 고정 바**(팝업의 `::before`·`::after` 등 — 방법 Programmy). 버튼은 바 위에. 바에 선 없음. 나중에 mcglobal도 필요하면 그때 공용으로 올림.
- PC 내용 폭 = 플레이어 폭(`--mw`)과 같음 → 좌우에 최소 96px가 남아 고정된 ‹ ›(24~72px)와 ✕(오른쪽 16~64px)가 스크롤되는 글자와 겹치지 않음. 팝업 아래 여백 96px.
- 로딩: 플레이어 상자 바탕 `#000`(공용). 스피너 없음(스피너의 `border-top-color` 방식은 금지 스타일과도 충돌). 선택: iframe 뒤에 그 작품 포스터를 `object-fit: contain`으로 깔아 빈 검정 시간을 덜 어색하게(Programmy 판단, mcglobal 3장의 썸네일 깔기와 같은 아이디어).

**5-3. 예고편 없는 3편 (Metaverse – VR · L'Enfant et le Poulpe · A Day, Seoul) — 세로 포스터 상자**
- 플레이어 자리에 포스터(`<img>` 800/1000 srcset, `alt` = 작품 제목 — 5-7). 상자 비율 1000:1360, 둘레 1px `--c-hairline`, 바탕 없음.
- 크기: PC 높이 `min(100dvh − 220px, 720px)` → 1440×900: 680px 높이 × 500px 폭, 가로 가운데. 그 아래 정보 영역은 영상 작품과 **같은 폭(`--mw`)·같은 왼쪽 선** — ←/→로 영상 작품과 오갈 때 제목 위치가 옆으로 흔들리지 않게.
- 휴대폰 세로: 폭 `min(100vw − 32px, (100dvh − 56px − 72px − 120px) / 1.36)` → 390×844: 358×487, 가운데, 고정 안 함(스크롤하면 위로 올라감). 휴대폰 가로: 높이 `100dvh − 32px`(뼈대에 따라 −128px).
- 영상 종류 라벨 줄 없음. "예고편 없음" 같은 문구 없음(3-5).
- Metaverse는 흰 바탕이라 팝업에서 가장 밝음 → 위 높이 상한이 곧 눈부심 대책(3-3). 필터 없음.

**5-4. 정보 영역 (위 → 아래, 3-5 순서)**

| 블록 | 모양 | 위 간격 |
|---|---|---|
| 영상 종류 라벨 | `kind`가 `teaser`·`bts`일 때만 — `TEASER` / `BEHIND THE SCENES`(11px 대문자 `--c-text-60`), 플레이어 바로 아래 왼쪽. `trailer`는 줄 없음 | 20px(휴대폰 16px, 좌우 `--pad`) |
| 제목 줄 | 영문 제목(200) 왼쪽 + "3 / 13" 오른쪽 위 맞춤(공용 `.p-count`) — 제목이 2줄이 되어도 개수는 첫 줄 높이 | 라벨 있으면 6px, 없으면 20px |
| 한글 제목·원제 | 한글 제목 16px `--c-text-80`. 원제(`title_original`)가 있으면 같은 줄 뒤에 ` · #jesuislà`(`--c-text-60`, `lang` 원어) | 6px |
| 정보 한 줄 | `2023 · 162 min · South Korea, France · Drama` 14px `--c-text-80`, 구분 `·`는 `--c-text-50` 좌우 8px(`aria-hidden`). 없는 값은 빼고 이어 씀 | 16px |
| 맑은시네마 역할 | `MereCinema`(600 흰색) + ` — Production, Distribution`(400 `--c-text-80`). 표기 U8 | 4px |
| FESTIVALS & AWARDS | 라벨 + 줄마다 1건: 연도(4ch 칸, `--c-text-50`, 숫자 고정폭) + `영화제 — 부문`(300 `--c-text-80`). 수상(`award`)이 있으면 줄 끝에 ` · Winner, …`(500 흰색). 최신 → 과거. 없으면 블록째 없음. 월계관 그림 없음 | 40px(휴대폰 32px) |
| 시놉시스 (U3-b, 선택) | 16px 300 `--c-text-80`, 최대 64ch, 행간 1.7, 라벨 없음 | 24px |
| DIRECTED BY · CAST | 아래 `<dl>` 규칙. Directed by는 이름을 16px로 한 단계 크게. Cast 배역명(선택)은 이름 뒤 ` as 배역`(`--c-text-50`) | 40px |
| KEY CREW | 라벨 + `<dl>`, **PC(정보 폭 ≥ 720px) 2단**(`columns: 2`, 단 사이 48px, 역할-이름 한 쌍은 단 사이에서 안 끊김), 그 밖 1단. 순서는 build가 4-4 표준대로 — 2단에서는 왼쪽 단 위→아래, 오른쪽 단 위→아래로 읽힘 | 40px |
| COMPANIES | 라벨 + `<dl>` 1단: Production · Co-production · In association with · Distribution · International Sales(있는 줄만) | 40px |
| Full credits | 5-5 | 40px |
| 출처 줄 (U3) | 12px `--c-text-50` 예: `Credits: KOBIS · KMDb, checked 2026-12`. 표시 여부 U3 — 기본안 표시 | 32px |

- **`<dl>` 한 줄 (Cast·Key Crew·Companies)**: 역할 `dt` 고정 폭 **11em**(PC, "Director of Photography"가 한 줄에 들어감) / **9.5em**(휴대폰, 긴 역할은 2줄) + 이름 `dd`가 오른쪽에서 줄바꿈. 줄 사이 6px. `dt` 13px `--c-text-50`, `dd` 14px 흰색.
- 블록 라벨 아래 12px 뒤 내용. 블록 사이에 선 없음(0장).

**5-5. 영문·한글 병기 이름 (U5 일부 확정 — 크레딧 줄 타이포)**
- 한 사람 = `영문 이름` + 공백 + `한글 이름`. 영문 `--c-text`(400), 한글 `--c-text-60`(400, 같은 크기, `lang="ko"`). 예: **LEE Wanmin** <span>이완민</span>.
  - 이유: 페이지 본문이 영어라 영문을 앞·밝게, 한글은 확인용으로 한 단계 흐리게. 굵기·크기를 같게 둬 한 사람으로 읽힘.
- 한 사람(영문 + 한글)은 **줄바꿈하지 않음**(`white-space: nowrap` 묶음). 여러 사람은 쉼표 `, `로 이어 쓰고 사람 단위로 줄바꿈 — 쉼표는 화면 읽기에서도 구분되게 실제 글자(CSS 장식 아님).
- 한글 이름이 없는 해외 스태프는 영문만. 영문이 없는 사람은 한글만(U5 로마자 초안 확정 전 임시).
- 영문 이름 순서·성 대문자 규칙은 **U5 미정** — 디자인은 어느 쪽이든 같은 모양(데이터 문자열 그대로 표시, CSS로 대소문자 바꾸지 않음). 추천은 D2.
- 휴대폰 390에서 `dd` 폭 약 220px: "SEOKHOON JANG 장석훈" 약 150px로 한 사람이 한 줄에 들어감. 더 긴 한 사람이 폭을 넘으면 그때만 줄바꿈 허용(`overflow-wrap: anywhere`는 쓰지 않고 영문/한글 사이에서만 꺾임).

**5-6. Full credits (`<details>` + `<summary>`)**
- 버튼(`summary`): 높이 48px, 좌우 24px, `border: 1px solid var(--c-line)`(사방), `border-radius: 999px`, 13px 500 대문자 `--c-text-80`, 오른쪽에 ▾ 아이콘 12px(사이 10px). 기본 삼각형 표시 숨김(`list-style: none`, `::-webkit-details-marker { display: none }`).
  - 호버: 글자 흰색, 테두리 `rgba(255,255,255,.5)`(mcglobal 칩과 같음). 포커스: 공용 2px 흰 링. **펼침(`[open]`)**: 같은 모양, ▾가 180° 회전(.2s, 움직임 줄이기면 즉시). 배경·밑줄 변화 없음.
  - 선택: 이름 수 표시 `FULL CREDITS · 214`(숫자 `--c-text-50`) — build가 셀 수 있으면(Programmy). 크기를 미리 알면 펼칠지 판단이 쉬움.
- 펼친 내용: 버튼 아래 32px. **부서 단위**로 쌓음:
  - 부서 제목(12px 600 대문자 흰색, `h3` 수준) — 가로 전체, 위 32px(첫 부서 0), 아래 12px. 선 없음.
  - 부서 안 항목들 = 여러 단: `columns: 3 220px; column-gap: 40px` → 정보 폭 1120(PC)에서 **3단**, 832(1024 화면)에서 3단, 636(휴대폰 가로)에서 2단, 390(휴대폰 세로)에서 **1단** — 폭에 따라 자동.
  - 항목 하나 = 역할(12px `--c-text-50`) 위 / 이름(14px, 5-5 규칙) 아래, 항목 사이 12px. 항목은 단 사이에서 끊지 않음(`break-inside: avoid`).
  - 이유(여러 단을 **부서 안에서만** 쓰는 것): 전체 크레딧을 통째로 3단으로 흘리면 수백 줄이 단마다 아래까지 내려간 뒤 다시 맨 위로 올라가 읽어야 함(팝업 스크롤을 거꾸로). 부서별로 끊으면 위로 돌아가는 거리가 한 부서 길이뿐.
  - 한 역할에 이름이 아주 많은 경우(보조출연 등): 이름을 쉼표로 이어 쓰므로 220px 단에서 여러 줄이 될 뿐 레이아웃은 깨지지 않음.
- 펼침·접힘 애니메이션 없음(즉시). 다른 작품으로 이동하면 접힘 + 팝업 맨 위(F-P2·F-P3 — JS).
- 크레딧 데이터가 없는 작품: Key Crew·Full credits 블록이 build에서 아예 생성되지 않음(빈 라벨 없음 — F-P2).

**5-7. 팝업 접근성 메모** — 팝업 이름 = 영문 제목(`aria-labelledby`), iframe `title` = "<영문 제목> — trailer"(종류가 teaser면 "— teaser", bts면 "— behind the scenes"), 영상 없는 작품의 포스터 `alt` = "<영문 제목> — poster". `<details>`는 펼침 상태를 기본으로 알림(JS 불필요).

### 6. 상태·모션

| 대상 | 동작 | 속도·이징 | `prefers-reduced-motion: reduce` |
|---|---|---|---|
| 포스터 호버(`@media (hover: hover)`만) | 포스터 `scale(1.03)`(칸 밖으로 안 넘침, `overflow: hidden`) + 영문 제목 밑줄 1px(offset 3px) | .4s `--ease` | 크기 변화 없음, 밑줄만 |
| 카드 누름(`:active`) | 포스터 `brightness(.8)` | 즉시 | 같음 |
| 카드 포커스 | 카드 전체(포스터 + 3줄)에 흰 2px 링, offset 4px | — | 같음 |
| 포스터 로딩 | 칸 바탕 `--c-thumb`, 이미지 도착 시 바로 표시(페이드 없음) | — | — |
| 앵커로 들어옴(`#id`) | 그 칸으로 스크롤만, **강조 없음**(`:target` 스타일 안 씀 — 테두리·배경 강조는 금지 스타일과 가깝고, 포스터가 화면 위쪽에 오는 것으로 충분) | 브라우저 | `scroll-behavior` 끔 |
| 헤더 바탕 | 투명 → 검정 90% | .3s ease | 같음 |
| 팝업 열기 / 닫기 | 공용: `.2s` opacity + scale(.98→1) / 즉시 | — | 없음 |
| 작품 이동(←/→) | 내용 즉시 바뀜 + 팝업 맨 위 | — | 같음 |
| Full credits ▾ | 180° 회전 | .2s ease | 즉시 |
| 첫 화면 영상(U6 유지 시) | 자동 재생 무음 반복 | — | **정지 이미지만**(자동 재생 안 함) |
| 삭제 | 현재 `fadeInUp`(슬로건·작품·연락처 등장), `.film-content` 지그재그 등장, 패럴랙스, `scrollDown` | — | — |

- 키보드: Tab 순서 = 로고 → 메뉴 3개 → 카드 13개(순서대로) → 연락처 링크 → 지도. 팝업 안 Tab = ✕ · ‹ · 플레이어 · › · Full credits 버튼(`showModal` 기본 — 순서는 마크업 순서, Programmy).

### 7. 반응형 요약

| 폭 | 헤더 | 첫 화면 | 차기작 띠 | 그리드 | Contact | 팝업 |
|---|---|---|---|---|---|---|
| >1024 | 80px, 메뉴 14px | 46svh(360~480) | 이미지 320 | **5열** | 3칸 · 사진 3열 · 지도 360 | 문서형, 플레이어 최대 1120, Key Crew 2단, 크레딧 3단 |
| 769~1024 | 같음 | 같음 | 같음 | **4열** | 같음 | 플레이어 `100vw − 192px`, 크레딧 3단 |
| 600~768 | 64px, 메뉴 12px | 44svh(320~400) | 이미지 144 | **3열** | 1칸 · 사진 1열 · 지도 280 | 전체 화면 + 위·아래 검정 바, 세로면 플레이어 고정, 1단 |
| ≤599 | 같음 | 같음 | 같음 | **2열** | 같음 | 같음 |
| 가로 휴대폰(높이 ≤500) | — | — | — | — | — | 플레이어 높이 우선, 고정 안 함 |

- 390px에서 가로 넘침 0(헤더 메뉴 포함 — 360px까지 확인).

### 8. 접근성 체크

- 대비: 모든 글자 4.5:1 이상 — 최저 `--c-text-50` 5.3:1(검정), 5.4:1(`#0a0a0a` 띠). 첫 화면 슬로건(큰 글자, 3:1 기준)은 영상 위 `rgba(0,0,0,.5)` 덮개로 밝은 장면에서도 확보 — 구현 캡처로 가장 밝은 프레임 확인(Designy 검수).
- 포커스: `:focus-visible` 2px 흰 링, 사방 같음. 포스터 칸 1px hairline과 구분되게 offset 4px.
- 터치 영역 44px 이상: 메뉴 링크(44), Full credits 버튼(48), 팝업 버튼(48, 공용), 휴대폰 전화·메일 링크(확장 영역). 카드는 충분히 큼.
- 대체 텍스트:
  - 그리드 포스터 **`alt=""`** — 같은 링크 안에 제목 글자가 있어 두 번 읽지 않게(mcglobal 규칙). 링크 이름 = 영문 제목 + 한글 제목 + 연도·역할.
  - 팝업 포스터(영상 없는 3편) = "<영문 제목> — poster".
  - 차기작 이미지 = "Coming soon: 전업주부 양과장 — teaser artwork"(영문 제목 U11 확정 후 교체).
  - 사무실 사진·묶음 = 공용 partial 값. 지도 iframe `title` 추가.
  - 첫 화면 영상·↗ 아이콘·구분 `·` = `aria-hidden`.
- `lang`: `<html lang="en">`(U5 기본안), 한글 `<span lang="ko">`(F-P7 자동) — 화면 읽기 발음과 한글 글꼴 선택 둘 다에 필요.
- 움직임 줄이기: 6장 표대로.

### 9. 에셋 규격 (F-P4 위에 디자인 값만)

| 자산 | 쓰는 곳 | 파일 | `sizes`·속성 |
|---|---|---|---|
| 포스터 13장 | 그리드 | `images/films/<id>-400.jpg 400w, -800.jpg 800w, <id>.jpg 1000w` (모두 1000:1360) | `(max-width: 599px) calc(50vw - 22px), (max-width: 768px) calc(33.3vw - 19px), (max-width: 1024px) calc(25vw - 28px), (max-width: 1400px) calc(20vw - 32px), 248px` · `loading="lazy" decoding="async"` · `width="1000" height="1360"`. **첫 줄 5장만**(1440 기준) lazy 대신 즉시 — 포스터가 첫 화면 아래쪽에 걸리므로(Programmy 판단, 휴대폰은 첫 줄 2장) |
| 포스터 | 팝업(영상 없는 3편) | 800w · 1000w | `(max-width: 768px) calc(100vw - 32px), 500px`, 열 때만 |
| 차기작 이미지 | 띠 | `images/films/housewife-teaser-640.jpg 640w, -1280.jpg 1280w`(F-P4 이름) | `(max-width: 768px) 144px, 320px`, lazy 아님(첫 화면 근처) |
| 첫 화면 영상(U6 유지 시) | 배경 | 기존 mp4 + **정지 이미지 1장 새로 필요**(영상 한 장면, 1920×1080 JPEG 약 150KB 이하, `poster` 속성 + 휴대폰·움직임 줄이기용) | `preload="none"`(휴대폰)·`metadata`(PC) — Programmy |
| 사무실 사진 | Contact | 공용 partial(현재 800/1600) | partial 값 |
| 아이콘 ✕ ‹ › | 팝업 | 공용 `partials/player-controls.html` | — |
| 아이콘 ↗ ▾ | 메뉴·Full credits | CSS 한 곳(mask) 또는 인라인 SVG 1회 — 방식 Programmy | `aria-hidden` |

- 전송량: 1440 첫 화면 = 폰트(Inter 5굵기) + CSS + 차기작 640px(약 60KB) + 포스터 첫 줄 800px × 5(약 100KB × 5) ≈ 0.7MB(배경 영상 제외). 스크롤 전 1MB 목표 안(영상 유지 시 6장 기준은 U6에 따라 조정 — 기획 그대로).
- 색 확인 검수 항목: 변환한 백두대간(자르기 위치)과 T.A.N.K 2 웹본(받은 뒤). 7-0 최종 선택으로 CMYK·PDF 변환 대상이 없어져 F-P4 "색 확인"은 실측에서 CMYK/P3 파일이 나올 때만(`ADaySeoul01`은 Display P3 → sRGB 변환 후 캡처 비교).

### 10. Programmy 구현 메모
- `css/films.css` 전면 교체(F-P8). 토큰 이름은 mcglobal과 같게 — 두 파일 `:root` 값이 같으므로 나중에 공용 토큰 파일로 합칠 수 있음(지금은 하지 않음, 의견).
- 그리드 칸 비율: `aspect-ratio: var(--poster-ratio)`(build가 `POSTER_RATIO`에서 넣음). `poster_focus` 필드는 지금 쓸 작품 없음.
- 팝업: 공용 `player.css` 값은 손대지 않고 films 전용 클래스로 덮어씀(5-0). PC 문서형 = 팝업 `display: block; overflow-y: auto`(공용의 `display: grid; place-items: center` 대신).
- 영상 종류 라벨·제목·개수 줄은 플레이어 밖 정보 영역 안(예고편 위 글자 0개).
- 휴대폰 세로 sticky 플레이어 + 위·아래 검정 바는 films만(5-2).
- 검수 캡처(구현 후): 1440·1024·768·390 페이지, 팝업 = 영상 있음(1440·390 세로·844×390 가로) / 영상 없음(Metaverse — 흰 바탕) / Full credits 펼침(1440 3단·390 1단) / 이름 병기 줄바꿈(390), 백두대간 변환본 원본 대조.

### 11. 사용자 확인 필요 (디자인 질문 — 답이 없으면 왼쪽 기본안으로 구현, 추측으로 확정하지 않음)

| # | 질문 (관련 U) | 기본안(기획·명세에 그린 것) | Designy 추천 |
|---|---|---|---|
| D1 | 첫 화면 배경 영상 (U6) | 기존 물결 영상 유지, 높이 절반, 검정 50% 덮개, 휴대폰은 정지 이미지 | **영상 없이 검정 + 가는 슬로건**(또는 정지 이미지 1장). 포스터가 주인공, 15MB·움직임 제거 |
| D2 | 영문 이름 순서 (U5) | 데이터 표기 그대로(현재 films "LEE Wanmin") | 한국인은 **성 먼저 + 성 대문자**(LEE Wanmin 이완민) — 뒤에 붙는 한글(이완민)과 순서가 같아 병기가 자연스럽고 국제 영화제 표기 관행과 맞음. 해외 스태프는 이름 먼저 + 성 대문자(Davy CHOU). mcglobal("Hanki GOH")과 달라지는 점은 사이트 전체 규칙으로 함께 결정 필요 |
| D3 | 영문 제목 대소문자 (U5) | 데이터 그대로("RETURN TO SEOUL"·"Archaeology of love" 섞임) | **모두 Title Case**(Return to Seoul, Archaeology of Love) — 카드 첫 줄·팝업 큰 제목이 CSS 변환 없이 데이터 그대로라 섞이면 그리드가 들쭉날쭉 |
| D4 | 메뉴·로고 (U9) | FILMS · CONTACT · WATCH MC FILMS ↗, 로고 = 맨 위 | 기본안 그대로. ABOUT은 메뉴에 넣지 않음(그리드 바로 아래라 짧은 스크롤) |
| D5 | 차기작 (U11) | 그리드 위 낮은 띠, 현재 이미지, 한글 제목만 | 띠 유지 + **영문 제목 확정** 요청. 세로 포스터가 나오면 그리드 첫 칸으로 옮김 |
| D6 | 예고편 없는 2편에 메이킹 영상 붙이기 (U1·U4, Metaverse·L'Enfant) | 붙이지 않음 — 팝업에 포스터 크게 | **붙이지 않음** 추천: 메이킹을 예고편 자리에 두면 영화제·세일즈 관계자가 작품 영상으로 오해할 수 있고, 포스터 팝업이 더 단정함. 붙이면 "BEHIND THE SCENES" 라벨로 표시(구조 준비됨) |
| D7 | Cities of Last Things 포스터 해상도 | 현재 `All/` 파일 사용 | 확대된 저해상도로 보임 → **더 큰 원본으로 교체** 요청 |
| D8 | 연도 (U13) | 연도 없는 작품은 카드 셋째 줄에 역할만 | 13편 모두 연도 확정 권장(셋째 줄 모양이 통일됨). 기준(개봉/제작)은 사용자 |

- 그 밖에 디자인 영향 없음: U7(순서 — 어떤 순서든 같은 그리드. 참고로 PC 첫 줄 5편이 첫인상), U8(역할 표기 — 카드는 CSS 대문자라 모양 불변, 팝업 문구만 바뀜), U10(공유 이미지 — 가로 1200×630 권장, 세로 포스터는 크게 잘림. 선택은 사용자).

---

## 구현 기록 (Programmy, 2026-12-01)

브랜치 `films-redesign`(main 1c7abc6에서 분기), **커밋 없음(로컬)**. 이전 디자인 백업: git 태그 `films-legacy-2026-12-01`(1c7abc6) + `docs/backup/films-legacy-2026-12-01/`(films.html·films.css·office.css·films.js·build.py·check.py).

### 변경 파일
| 구분 | 파일 |
|---|---|
| 새 데이터 | `data/films.json`(13편 — 데이터 초안에서 변환, 이후 유일한 원본) · `data/company.json`(F-P6) |
| 새 공용(지금 films만 불러옴) | `js/player.js` · `css/player.css` · `partials/player-controls.html` · `partials/office.html` |
| 전면 교체 | `films.html` · `css/films.css` · `js/films.js` |
| 확장 | `tools/build.py`(@films·@company 블록, `--poster`, `--video-still`, 공유 이미지 자동 생성, 포스터 축소본 자동 등록, works·films 공용 YouTube 캐시) · `tools/check.py`(10 films 데이터·포스터, 11 mcglobal 보호, 12 금지 스타일, `--popup-shots`, `--allow-mcglobal`) · `README.md` |
| 표시 주석만 추가 | `index.html` 푸터 주소 → `@company footer`(결과 글자 동일) |
| 이미지 | 새 `images/films/`: 포스터 12장(1000×1360 sRGB) + 400·800 축소본, `housewife-teaser.jpg`(+640·1280), `intro-still.jpg`(배경 영상 정지 이미지, 159KB), `og-<해시>.jpg`(1200×630). 삭제: `images/ADaySeoul.png`(16:9 스틸, 미사용), `images/Housewife Teasing.png`(→ `images/_src/`, git 제외) |
| 자동 갱신 | `data/youtube.json`(films 영상 12개 추가 — 전부 @MereCinema_Seoul·200) |
| 손대지 않음 | `mcglobal.html` · `css/mcglobal.css` · `js/mcglobal.js` · `css/office.css`(`git diff --stat HEAD` 결과 없음) · `data/works.json` · `docs/STATUS.md` · 데이터 초안·로마자 초안 문서 |

### 구현 결정(명세에서 정하지 않았거나 조정한 것)
- **mcglobal 분리(코디네이터 조건)**: 공용 팝업·사무실 사진 partial은 새 파일이고 films만 참조. 사무실 사진 스타일은 `css/office.css`(mcglobal 보호 대상)를 고치지 않고 `css/films.css`에 둠 → `css/office.css`는 지금 어느 페이지도 안 씀(mcglobal 전환 때 정리).
- **check 11번 mcglobal 보호**: `css/mcglobal.css`·`js/mcglobal.js`·`css/office.css`가 HEAD와 바이트 동일, `data/works.json`이 HEAD와 같으면 `mcglobal.html`과 **build가 만드는 mcglobal.html이 HEAD와 바이트 동일**해야 오류 0. 의도한 mcglobal 작업이면 `--allow-mcglobal`(경고로). 실패를 흉내 내 오류가 나는 것 확인.
- 포스터 맞춤(명세 3-1): 천화 5386×7406 CMYK(Japan Color 2001) → sRGB, 가운데 기준 위 40·아래 41px(①). **배니싱 1400×1995 → 위 72·아래 19px(②)** — 위 문구 시작 약 110px, 아래 "3월 30일 대개봉" 끝 약 1939px라 남는 여백 위 38·아래 37px(원본 높이 약 1.9%, 명세 2%에 약간 못 미침 → **Designy 검수**). 백두대간 위 40·아래 154px(명세 값). ADaySeoul(P3)·HanRiver·WarmAfterAll(Adobe RGB) → sRGB 변환. 원본 폴더는 읽기만.
- `sips --cropOffset`이 0이나 이미지 끝에 닿는 값에서 무시되는 문제 → `--poster`가 위아래 1px 덧댄 뒤 오프셋 +1로 자름(결과 1000×1360 확인).
- 공유 이미지 = 그리드 첫 줄 5장(검정 바탕 1200×630, 228×310 × 5) — 파일 이름에 포스터 내용 해시(포스터가 바뀌면 새 이름).
- 첫 화면 영상: `preload="none"` + 정지 이미지 `poster`, PC·움직임 줄이기 꺼짐일 때만 JS가 재생(휴대폰은 영상 안 받음). 인라인 재생 재시도 스크립트 삭제.
- 팝업 문서형: 영상 작품은 열자마자 재생, 영상 없는 작품(A Day, Seoul)은 포스터 크게. 휴대폰 세로 고정 플레이어는 `top: 0`(Chrome은 sticky 기준을 팝업 위 여백 56px 아래로 잡음 — 56px로 두면 제목을 가렸음).
- 팝업 Tab 순서 = ✕ ‹ › → 영상 → 정보(버튼 partial이 앞에 있음). "n / 13"은 build가 article마다 정적으로 넣음.
- Full credits = Key Crew에 올린 역할을 뺀 나머지(KMDb 등록 순서, 부서로 묶음). 버튼에 이름 수 표시(`FULL CREDITS · 68`).
- 출연(Cast) = KOBIS 목록(KOBIS 없으면 KMDb — Cities of Last Things). 배역명은 넣지 않음. Warm After All은 KOBIS 24명 중 데이터 초안에서 KOBIS로 확인되는 5명만.
- 회사(Companies) = KOBIS(없으면 KMDb). 제공·공동제공·수입사 줄은 두지 않음(U8 'Co-presenter 표시 취소'와 충돌 방지).
- 러닝타임 = KOBIS 분 값(초 버림, 사랑의 고고학 162분). 한글 제목은 현재 사이트 표기 유지(천화(遷化), 아이엠히어 등).
- 영화제: KOBIS·KMDb 목록 전부 + Return to Seoul 칸·오스카 문구. KOBIS 한국어 부문명 중 공식 영문을 확신할 수 없는 것(꿈, 그리고 꿈을 꾸는 사람들·국제 작품 시사회·장편·세계영화·스포트라이트·발견·산보·국내장편)은 부문을 비움.
- 이름 영문 = 데이터 초안 2-E(KMDb 영문·Losange)·기존 사이트 감독 표기만, U5 형식(한국인 성 먼저·성 대문자 / 해외 이름 먼저·성 대문자)으로 대소문자·순서만 맞춤. 나머지는 `en: ""`(한글만 표시). 한글만인 이름은 흐리게 하지 않고 흰색.
- Return to Seoul 보완(D14): Editing Dounia SICHOV, Music Jérémie ARCACHE·Christophe MUSSET, Sound Dirk BOMBEY, Sound Mixing Vincent VILLA, Costume Claire DUBIEN.
- 조나단박·조나단 박 = `K. Jonathan PARK`(D13④, mcglobal 표기와 같은 띄어쓰기). 직함 영문은 Programmy 번역 초안.

### 수용 기준 확인 (6장)
| 기준 | 결과 |
|---|---|
| 한 페이지 안에서 모든 작품 정보, 상세 페이지 없음 | 통과 |
| 열고 끝까지 스크롤해도 YouTube 0개, 누를 때 1개 | 통과(헤드리스 Chrome: 열기 전 YouTube 요청·iframe 0, 열면 1, 넘겨도 1, 닫으면 0) |
| 포스터 그리드(칸 1000:1360 — 명세 3장), 포스터 위 글자 없음 | 통과. T.A.N.K 2는 포스터 대기 → 대체 칸(제목 글자) |
| 확정 작품·순서, 카드 3줄이 데이터와 같음 | 통과(build 생성). L'Enfant 연도 없음 → 역할만 |
| 팝업 3-5 순서, 영상 없는 작품은 포스터, 빈 플레이어 없음 | 통과(A Day, Seoul 포스터 확인) |
| Key Crew 4-4 순서, Full credits 부서별·팝업 안 스크롤, 데이터 없는 블록 제목째 숨김 | 통과(크레딧 없는 6편은 Key Crew·Full credits 블록 없음) |
| ✕·Esc 닫기·소리 정지, ←/→·버튼 이동, 이동 시 접힘·맨 위, 키보드 | 통과(←/→·버튼·닫기·초점 복귀 자동 점검). Esc·Tab은 `<dialog>` 기본 — 실제 키 입력은 미확인 |
| 작품 1편 추가 = films.json + 포스터 | 통과(README 'Films 작품 추가') |
| 팝업 코드 mcglobal과 복사본 없음 | **의도적 임시 중복**(사용자 12-01 결정 — mcglobal 전환은 별도 작업) |
| 예고편 채널 점검 | 통과(check 10: @MereCinema_Seoul, 12개 모두 200) |
| 영상 파일 추가 없음 | 통과 |
| scroll-snap 없음, 390 가로 넘침 없음 | 통과(360·390·1440 확인) |
| Contact 정보 같음 | 통과(주소·전화·이메일·US Office 글자 동일, 사진 3장·지도) |
| title·description·공유 이미지·lang, 오타 | 통과(`lang="en"`, 한글 `lang="ko"`, CINÉMATOGRAPHE 수정). description은 Marketty 검토 전 초안 |
| 로딩 목표 | 부분 확인: 페이지 열 때 YouTube 0, films.html 122KB(압축 약 18KB). LCP·4G 전송량은 측정 못 함 |
| build·check 오류 0 | 통과(경고 5: 기존 3 + T.A.N.K 2 포스터 없음 + L'Enfant 연도 없음) |
| 전후 캡처·백업 | 1440·390 페이지, 팝업(영상 있음 1440·390·844×390 / 영상 없음 1440·390 / Full credits 1440·390) 캡처 확인. index·mcglobal·financing·scenaverse는 변경 전 사본과 픽셀·마크업 동일 |

### 2차 반영 (Programmy, 2026-12-01)
- 영문 이름 = `docs/specs/2026-12-01-films-romanization.md` 1-00 사용자 결정 + 3장 "영문(표시안)" 적용(스태프 408곳, 감독 13명 — MIN Byungkook·LEE Sangmin·LEE Mooyoung·MAENG Juhyun·HA Minho·K. Jonathan PARK·Wi Ding HO·Éric LARTIGAU). 원어 미확인 14명·회사/업체는 한글만. 2-2 정정(허진·한강블루스 공동제작 = 임희철·김지연 KIM Jiyeon 등) 반영. 조나단박/조나단 박 한글은 "조나단 박" 하나로.
- Return to Seoul Key Crew = 해외 크레딧 기준: Producer Charlotte VINCENT·Katia KHAZAK / Associate Producer HA Minho / Production Manager Rémi VEYRIÉ·K. Jonathan PARK(`key_crew_roles`에 Associate Producer·Production Manager 추가). 각본 협력 Laure BADUFLE(Losange)을 Full credits에 추가.
- 출연 = 주연급만 영문(Q8) — 주연급 영문 확인 전이라 비움. KMDb 영문 크레딧으로 확인된 해외 배우만 입력: Alain CHABAT(#iamhere), Olga KURYLENKO(Vanishing), Jack KAO(Cities, 고첩). 리홍기는 KMDb "Li Hongqi"(성 먼저 병음)라 순서 확인 전까지 비움.
- 연도 확정(사용자): L'Enfant et le Poulpe 2019, T.A.N.K 2 2017. 영화제 목록은 Planny 선정·사용자 확인 전이라 그대로.
- 검수 캡처: `check.py --shots DIR --eager`(지연 로딩 포함 전체 길이), `--popup-shots … --credits`(첫 화면·정보·Key Crew·Full credits). build·check 오류 0, mcglobal 4개 파일 diff 없음.

### 3차 반영 (Programmy, 2026-12-01) — 기준: 7-0 "카피 (사용자 12-01)"·"디자인 검수 후"·"Claude 임의 결정" 줄
| 무엇 | 기준 문서 | 반영 |
|---|---|---|
| 디자인 검수 #1 영화제 | `2026-12-01-films-festivals-cast.md` 1장 + 7-0 | 작품당 최대 5개(나머지 데이터에서 삭제, 펼치기 없음). Return to Seoul = Cannes UCR · Oscar Shortlist · FILMeX Special Jury Prize · LAFCA New Generation (Davy CHOU, PARK Jimin) · Asia Pacific Screen Awards Best New Performer (PARK Jimin). 사랑의 고고학 5개(전주 Best Actor Prize (OK Jayeon), Special Mention 삭제). T.A.N.K 2 3개 추가, Bekdu 유지. 표기 1-0(75th Cannes Film Festival, 연도는 year 칸). check: 5개 넘으면 경고 |
| #2·#7·#8 정보 한 줄 | 디자인 검수 | 항목마다 `.fact`(줄바꿈 안 함), 구분 ·은 화면 읽기에서 숨기고 숨은 쉼표. T.A.N.K 2 `format` = ["Series", "10 × 10 min"](목록 허용). `tabular-nums` 제거 |
| #3 휴대폰 고정 플레이어 | 디자인 검수 | films 팝업만 위 여백을 padding → 본문 margin(56px)으로, sticky `top: 56px` — 기준이 스크롤 영역 맨 위라 브라우저와 무관하게 같은 위치. Chrome 수치 확인(스크롤 후 플레이어 top 56px). **iOS Safari 실기기 미확인** |
| #4 ✕ 포커스 링 | 디자인 검수 | 마우스·터치로 열면 `<dialog tabindex="-1">` 자체에 초점(링 없음), Enter로 열면 ✕에 초점·링(`js/player.js` open 세 번째 인자, films.js가 `e.detail === 0`으로 판단). 휴대폰은 링을 안쪽(`outline-offset: -4px`) — 390에서 ✕ 오른쪽 386px. 실제 마우스·키 입력 이벤트로 확인 |
| #5 수상 줄 | 디자인 검수 | 수상 앞 구분을 `.fa-sep`로 감싸고 ≤768에서 수상은 다음 줄(구분 숨김) |
| #6 Key Crew `dt` | 명세 변경 제안 3 | PC 12em(휴대폰 9.5em 그대로) |
| #9 공유 이미지 | 디자인 검수 | 포스터 199×270, 사이 24px, 가운데 → `images/films/og-9b2b7ee8.jpg`(옛 og-baf7c801 삭제) |
| #10 박원석 | 7-0 디자인 검수 후 | 원석박 → 박원석. 다른 뒤집힌 한글 이름은 데이터에서 찾지 못함 |
| 사무실 사진 | 7-0 디자인 검수 후 | 600~768 3열, ≤599만 1열 |
| 카피 | `2026-12-01-films-copy-review.md` + 7-0 카피 | 첫 화면 A안, ABOUT 3문단 제안문(blockchain 삭제, from VR to AI), title·meta description A안·og:description. Return to Seoul 회사 줄 = Aurora Films, Vandertastic, Frakas Productions, MereCinema(카드 역할 Production 그대로). 해외 작품 한국 배급 = **Distribution (Korea)**(3장 통일표, `company_labels.distribution_korea` — Return to Seoul·Vanishing·#jesuislà) |
| 직함 | 카피 2-9 필수·권장(C1~C7, C9~C35) | (Korea): Vanishing 남윤석 Producer (Korea)(줄 분리), #jesuislà 남윤석·하민호 Executive Producer (Korea). 제작실장 → Production Supervisor(4편). A Living Being 하민호 Head of Distribution & Marketing / 김진웅 Distribution Manager. Team → Department/Crew/복수 직함(1명이면 단수 — Assistant Director). Costume/Make-up for LEE Ilhwa 등 |
| 주연 영문 | festivals-cast 2장 추천안 | 주연급만 en: PARK Jimin, OH Kwangrok, KIM Sunyoung / OK Jayeon, Kiyoon / LEE Ilhwa, YANG Dongkeun, HAH Yeongsoo / YOO Yeonseok, Olga KURYLENKO, YEA Jiwon / Alain CHABAT, BAE Doona / Hong-Chi LEE, Jack KAO, Louise GRINBERG / LEE Sun, IM Haksun / BONG Mandae, KI Taeyoung, KIM Jeongpal(초안), KIM Huijeong / PAIK Soojang, LEE Sanghee / LEE Somin. 데이터에 없던 출연 추가: T.A.N.K 2 Alban LENOIR, L'Enfant LIM Yusung·KANG Seungho·JUNG Minjung(영문만). 나머지 출연자 한글만. 백수장은 스태프 줄(Warm After All)도 PAIK Soojang으로 통일. Guka HAN·Blanche GARDIN 추가 안 함 |

**보류(이번에 하지 않음):** 카피 2-9 선택 C8·C36~C46, Full credits 개수 표기 "(118)", Contact 안내 한 줄·"Phone & Email", 영화제 F2(Wildflower … Korea)·F3((Cambodia)), 직함 구조 메모 중 ALB "Post-production" 부서 정리. 예외로 구조 메모의 한강블루스 Full credits "Casting Director"(신준호)는 삭제 — Key Crew 역할은 Full credits에서 뺀다는 구현 규칙과 어긋나 있었음.

**확인 결과:** build·check 오류 0(경고 4 — 기존 3 + T.A.N.K 2 포스터), mcglobal 4개 파일 `git diff --stat HEAD` 없음. 검수 캡처 `scratchpad/review-2026-12-01-v2/`(페이지 1440·1024·768·390 전체 길이, 팝업 5편 × 1440x900·390x844 — 첫 화면·정보·Key Crew·Full credits).

**새로 확인이 필요한 것:** ① APSA 회차(2022 = 15th로 보이나 출처에서 확인 못 해 서수 없이) ② L'Enfant 출연 3명 성·이름 판단은 Planny 추정(★) ③ 휴대폰에서 정보 한 줄이 꺾이면 새 줄이 "· 항목"으로 시작하고 구분 앞 4px만큼 들여 보임(Designy 확인) ④ 첫 화면 A안 문장이 1440에서 3줄(46ch) — Designy 확인 ⑤ 수상명 공식 영문(Maverick Award 등)·FILMeX 공동 수상 여부는 여전히 미확인(카피 Q8·festivals Q-F5·Q-F6).

### 남은 일 · 사용자 확인 필요
1. T.A.N.K 2 세로 포스터(받으면 `build.py --poster tank-2 …`), 크레딧 미확보 5편 영상자료(엔딩 크레딧).
2. (해결 — 사용자 확정: L'Enfant 2019, T.A.N.K 2 2017)
3. 로마자 초안(`2026-12-01-films-romanization.md`) 확정 후 `en` 채우기. 같은 인물 표기 통일 필요: **하민호 — KMDb "Ha Min-ho"(크레딧) / 기존 사이트 "HA Minho"(Metaverse 감독)**, 신보경(KMDb Shin Bo-kyung / Losange SHIN Bo-Koung), 이상민 감독(사이트 LEE Sang-Min / KMDb LEE Sangmin). 김지연(Return to Seoul)은 KMDb 영문 짝이 "Kim Jiyeong"이라 짝짓기 오류로 보고 비움.
4. 해외 출연자·스태프 원어 이름(알랭 샤바, 올가 쿠릴렌코, 샬롯 뱅상, 레미 베리에, 로랑 탕기 등) — 지금 한글만. 공식 출처 확인 후 입력.
5. 직함 영문 번역(Full credits 역할명)과 영화제 영문명 — Programmy 초안, 사용자·Marketty 확인 권장. KMDb 자동 추출본이라 공개 전 원문 대조(데이터 초안 D2).
6. Designy 검수 요청: 배니싱·백두대간 자르기 위치, 공유 이미지 배치, 첫 화면 정지 이미지, 팝업 전체(휴대폰 세로 고정·가로), Cities of Last Things 저해상도.
7. mcglobal 팝업·사무실 사진을 공용 파일로 전환(그때 `css/office.css` 정리, check 11번 해제) — 별도 작업.

---

### 시안 3개 (Programmy, 2026-12-02) — 기준: 7-0 "디자인 재검토"·"카테고리"·"구획 구성" 줄 + `2026-12-02-films-design-options.md`

**구획 기준 변경(사용자 정정 12-02, 작업 중 반영):** 구획을 역할이 아니라 **형식**으로 — **Features(9) → Shorts(3) → Series(1)**. 역할은 이전처럼 카드·팝업 설명 줄(예 `2022 · PRODUCTION, DISTRIBUTION`). 작품마다 카드 하나(중복 카드·id 중복 처리 없음). Short Film·Series는 **팝업 정보 줄에만**(카드에는 없음 — 구획 제목이 형식). 7-0 "카테고리"·"구획 구성" 줄의 역할 구획과 시안 명세의 "역할 3구획"은 이 형식 구획으로 대응해 적용(구획 제목 모양·구획 사이 모양·B 레일 3개·C 목록 구획). C의 역할 색 점은 목록 줄 역할 칸에만 남김(구획 제목에는 없음).

- 보기(로컬 서버, MChome 루트): `/docs/mockup/films-a.html`(A Programme) · `films-b.html`(B Screen) · `films-c.html`(C Index). 화면 왼쪽 아래 띠로 서로 이동(보기 파일에만).
- **구조(공통):** 원본 `docs/mockup/src/films-a|b|c.html` = 사이트 루트에 있는 것처럼 쓴 페이지(같은 표시 주석·같은 data/films.json·company.json·partials·같은 팝업 마크업). build가 채운 뒤 경로 앞에 `../../`·`<html data-root>`·제목 [시안]·noindex·비교 띠만 더해 보기 파일을 만든다. **고르면 원본을 films.html로 옮기고 시안 CSS·JS 경로만 `css/films.css`·`js/`로** 바꾸면 끝(구조 새로 짜지 않음). 시안마다 다른 것 = 페이지 CSS(`docs/mockup/css/films-?.css`, 토큰 `--a-*`·`--b-*`·`--x-*`)와 build 템플릿 `@films sections-a|b|c`·`next-a|b|c`(+ C `frame`).
- **팝업 고정(명세 2-1):** films.css의 팝업 절을 `css/film-popup.css`로 그대로 옮김(값 변경 0). `css/player.css` 맨 위에 "페이지 값 차단" — 팝업이 페이지에서 물려받던 글꼴(Inter 스택)·줄 간격·글자 다듬기·색 토큰(`--c-*`·`--player-max`·`--pad`·`--i-down`)·리셋·포커스 링(흰색 2px)·`.vh`를 `.player` 안에 다시 선언. 모든 페이지에서 팝업 CSS를 페이지 CSS **다음에** 불러옴. 확인: `check.py --popup-shots`(5편 × 1440·390, Full credits 포함)를 films.html 이전·지금·시안 A·B·C로 찍어 `--compare` — 글자 영역 차이는 n / N, A Day, Seoul 역할 줄, Short Film 항목뿐(그 밖의 차이는 YouTube 자리 캡처 흔들림). A안(종이·세리프) 위에서도 팝업 글꼴·색 그대로.
- **팝업 ‹ ›·n / N:** `js/films.js`가 `data-film-list` 목록(구획 하나, 지금 films.html은 `#grid` 하나)을 여는 순간 범위로 잡고, "n / N"을 그 목록 기준으로 다시 씀(Q6 기본안). 끝에서 ›는 지금 `player.js`대로 처음으로 돈다.
- **데이터(`data/films.json`):** 작품마다 `form`(feature·short·series), `sections`(구획 순서·구획 안 순서), A Day, Seoul `mc_roles` = production만, Short Film 3편 `format: "Short Film"`(L'Enfant et le Poulpe 새로 추가 — 팝업 정보 줄 `2019 · Short Film`), T.A.N.K 2 `poster_ratio: [16, 9]`. check 10번: 작품마다 자기 form 구획에 한 번, 구획 형식.
- **T.A.N.K 2 가로 포스터(사용자 12-02):** `@포스터/20180601_TANK2/TANK2.jpg`(1000×563, 읽기만) → `build.py --poster tank-2 …`가 `poster_ratio`를 읽어 16:9로 → `images/films/tank-2.jpg` 1000×562 sRGB(+400·800). Series 구획 가로 칸 **최대 표시 폭: A 648px · B 960px · C 액자 432px**(휴대폰 A·B 화면 폭 − 32px, C 작은 칸 96px). 1000px 원본이라 2배 화면에서는 A·B가 원본보다 크게 늘어남(B 960px는 2배 화면에서 약 1.9배 확대 — 흐림 가능, 더 큰 원본이 오면 교체). 팝업 "포스터 크게"에 가로 비율 상태(`is-wide`) 추가(T.A.N.K 2는 영상이 있어 지금은 안 쓰임). 지금 films.html 세로 그리드는 가로 포스터 대신 지금처럼 제목 글자 칸. "포스터 없음" 경고 사라짐.
- **첫 화면(세 안 공통):** `partials/films-intro.html` = 슬로건 CINÉMATOGRAPHE, INNER VITAL MOVEMENT + 옛 4문단 글자 그대로. `min-height: 100svh`(넘치면 길어짐), 헤더는 첫 화면 아래 끝이 헤더 아래로 지나갈 때 바탕(`data-solid="intro"`). 영상 파일 위아래 검은 띠(1080 중 80px)가 화면 높이 첫 화면에서 보여 영상만 `scale(1.08)`.
- **메뉴:** `partials/films-menu.html`(films.html·시안 3개 공통, films.html 결과는 그대로).
- **check:** 시안 원본을 루트 페이지처럼 1~6번 점검, 보기 파일 = build 결과인지(4번), 시안 CSS는 1px 한쪽 선·inset 그림자도 오류(12번). `--option-shots DIR`(시안 캡처), `--popup-shots --page`(다른 페이지의 같은 팝업).
- 결과: build·check 오류 0, mcglobal 4개 파일 diff 없음. 캡처 1440×900·390×844(첫 화면·작품 구획·팝업·전체 길이).

**남은 것·사용자 확인 필요**
- 명세 6장 Q1~Q6은 기본안대로(휴대폰 정지 이미지, 팝업 제목 글꼴 그대로, 길이 그대로, ABOUT 문구 Marketty 제안문, 첫 화면 원문, n / N 구획 기준).
- A Day, Seoul 팝업 Companies 블록에 `Distribution: MereCinema`가 남아 있음(역할 줄은 Production) — 크레딧 사실로 둘지 지울지 사용자 확인.
- Short Film 위치: 명세 예시(`2022 · 25 min · South Korea · Short Film`)와 달리 Series와 같은 방식으로 정보 줄 **맨 끝**(장르 뒤).
- B 레일 포커스 링이 잘리지 않게 위 안쪽 여백 4px → 8px.
- 첫 화면 375×667·1024×768도 캡처 확인(물결 + 소개만, 포스터 0px).
- 확인 못 함: 실기기(iOS Safari 주소창·svh), 768×1024 캡처, 360px 메뉴 한 줄, 키보드 Tab 이동·B `#작품id` 레일 위치·C 액자 키보드 전환의 실제 조작(코드만), 영상 가장 밝은 프레임 대비.

### A안 채택 (Programmy, 2026-12-02) — 사용자가 시안 A(Programme) 선택

- **films.html = A안.** 시안 원본 `docs/mockup/src/films-a.html`을 films.html로, `docs/mockup/css/films-a.css`를 `css/films.css`로 옮김(이전 films.css 전체 교체 — 이전 디자인은 `docs/backup/films-legacy-2026-12-01`). 시안 비교 띠·`data-root`·noindex는 films.html에 없음.
- **정리:** build의 이전 그리드(`@films grid`)·이전 차기작(`@films next`)·B안 템플릿(레일 버튼 등)·`GRID_SIZES`·`GRID_EAGER` 삭제. `js/films.js` 헤더는 "첫 화면 아래 끝이 헤더 아래로 지나가면" 하나만(50px 기준 삭제). 포스터 없는 작품 대체 칸 CSS(`.poster-none` 등)는 13편 모두 포스터가 있어 미사용으로 지움(build 대체 칸 마크업은 남김 — 포스터 없는 작품이 생기면 A안 명세 3-2 값으로 다시 넣을 것). check 12번: `css/films.css`도 1px 한쪽 선 금지.
- **팝업:** `css/player.css`·`css/film-popup.css`·`js/player.js` 그대로.
- **C안 보관:** `docs/backup/films-option-c-2026-12-02/`(원본·CSS·JS·보기 파일 스냅숏·캡처·README — 되살리는 법·의존 데이터·명세 위치). build `MOCKUP_PAGES`는 비움(시안 방식·C 템플릿 `sections-c`·`next-c`·`frame`은 되살리기용으로 남김). A·B 시안 파일은 지움.
- **회사 소개(사용자 지정 문구):** 큰 세리프 표제 두 줄 "We make films," / "Good films across the continents."(1440 76px, 390 32px) → 본문 두 단락 → 영화제 한 줄 "Films we have worked on have screened at Cannes, Toronto, Busan, Göteborg, Singapore and Jeonju." 사용자 원문 "spectaters"는 철자 오류로 보아 **spectators**로 고침. 첫 화면 슬로건 + 4문단은 그대로.
- **차기작 라벨:** "Coming soon" → **"Ongoing Project"**(라벨·섹션 aria-label·이미지 alt 모두, build `NEXT_LABEL`).
- **A Day, Seoul:** Companies의 `Distribution: MereCinema` 삭제(사용자 답 — Production만).
- 확인: build·check 오류 0, mcglobal 4개 파일 diff 없음. `check.py --view-shots`로 1440×900·390×844 첫 화면·작품 구획·회사 소개·팝업(사랑의 고고학 "2 / 9")·전체 길이 캡처를 보고 확인.
- 남은 것: 실기기(iOS Safari) 확인, 768×1024·360px 메뉴, 키보드 조작 실제 확인. 회사 소개 새 문구·영화제 목록(Singapore 추가)은 Marketty 검토 전.

## 디자인 검수 (Designy, 2026-12-01)

기준: 이 기획서 7-0(최우선), "디자인 명세 (Designy, 2026-12-01)", "구현 기록". 자료: Programmy 캡처(페이지 1440·1024·768·390 전체 길이, 팝업 5편 × 1440x900·390x844 — 지도 iframe·YouTube iframe은 캡처 도구가 숨기거나 일부만 그림), `css/films.css`·`css/player.css`·`films.html`·`data/films.json`, `images/films/` 변환본(백두대간·배니싱·og·intro-still) 직접 확인. 실기기(iOS Safari) 확인은 못 함.

**판정: 수정 후 통과.** 레이아웃·토큰·그리드·팝업 뼈대는 명세대로입니다. 공개 전에 고칠 것은 영화제 목록 길이(7-0 U10 결정과 다름) 1건과 팝업 세부 3건(정보 한 줄, 휴대폰 고정 플레이어 브라우저 확인, ✕ 포커스 링)입니다.

### 금지 스타일 (가장 먼저 확인) — 위반 없음
- `films.css`·`player.css`·`films.html` 인라인 스타일에 한쪽 강조선(`border-top/bottom/left/right`·`border-inline/block-*`·2px 이상 inset 그림자) 0건.
- 쓰인 선은 명세가 허용한 둘뿐: Full credits 버튼 1px `--c-line` 사방(`films.css:212`), 포스터 칸·팝업 포스터 1px `--c-hairline` 사방(`box-shadow: inset 0 0 0 1px`, `films.css:102·167`). 그 밖은 포커스 링 `outline 2px` 사방(예외 허용분).
- 팝업 블록 사이·크레딧 부서 제목·차기작 띠·푸터에 구분선 없음, `.site-footer` 윗선·SCROLL 막대 삭제 확인.

### 명세대로 확인된 것 (통과)
| 항목 | 결과 |
|---|---|
| 그리드 열·칸 | 1440 5열 248×337, 간격 24/40 · 1024 4열 약 227 · 768 3열 약 234 · 390 2열 173. 칸 `aspect-ratio: 1000/1360`, 마지막 줄 왼쪽 정렬 |
| 카드 아래 3줄 | 1440: 14px 500 흰색 / 13px 80% / 11px 대문자 60%. 390: 13/12/10px, 셋째 줄 "PRODUCTION, DISTRIBUTION" 2줄 허용대로. 13편 모두 연도 표시(7-0 U13·D10), 역할 3종만(7-0 U8), Title Case(D3) |
| 첫 화면 | 1440 높이 약 413px, 물결 영상 + 정지 이미지 + 덮개 .5(7-0 D1), SCROLL 없음, 오타 수정. 포스터 첫 줄 시작 1440×900 약 800px(약 100px 보임) · 390×844 약 619px → 둘 다 첫 화면 안 |
| 차기작 띠 | 1440 이미지 320×180, 띠 높이 약 244px · 390 이미지 144×81 가로 배치. 한글 제목 + Housewife Mr. YANG(7-0 U11) |
| 헤더 | 390에서도 로고·메뉴 3개 모두 보임, 가로 넘침 없음 |
| ABOUT·CONTACT | PC 제목 3칸/본문 7칸 윗선 맞춤, 연락처 3칸 → 사진 3장 4:3 → 지도 → ©(윗선 없음), 휴대폰 왼쪽 정렬 1칸 |
| 팝업 PC 문서형 | 플레이어 1120×630, 위 64px, 정보 폭 = 플레이어 폭, ‹ ›·✕와 글자 안 겹침. 제목·정보 한 줄·역할 줄이 1440×900 첫 화면 안 |
| 팝업 휴대폰 | 위 56·아래 72 검정 바, 영상 작품은 플레이어가 위에 고정되고 아래 글만 스크롤(Chrome 캡처 기준 — 아래 #3) |
| 영상 없음(A Day, Seoul) | 1440 포스터 500×680 가운데, 정보는 같은 왼쪽 선 · 390 포스터 358×487, 고정 안 함. 영상 종류 라벨·"예고편 없음" 문구 없음 |
| BTS(Metaverse – VR) | 플레이어 아래 `BEHIND THE SCENES` 라벨(11px 60%), 예고편 위 글자 0개(7-0 U4ⓑ·D6) |
| 포스터 없음(T.A.N.K 2) | 그리드 대체 칸(바탕 `--c-surface`, 200 제목 + 한글 60%, 1px hairline) — 빈 칸·깨진 이미지 없음. 팝업은 영상 있음 + "Series · 10 × 10 min"(7-0 D12) |
| Key Crew | PC 2단(단 사이 48px, 한 쌍 안 끊김) · 휴대폰 1단, `dt` 9.5em에서 긴 역할 2줄 |
| Full credits | 알약 버튼 48px + 이름 수(`· 118`), 펼치면 부서 제목 가로 전체 + 부서 안 PC 3단 · 390 1단, 펼침 ▾ 회전만 |
| 영문·한글 병기 | 영문 흰색 400 / 한글 60% 같은 크기, 한 사람 안 끊김·사람 단위 줄바꿈(390 Directing Team·Production Team 확인), 한글만 이름은 흰색(구현 결정 — 수용) |
| 백두대간 자르기 | `images/films/bekdu-under-the-water.jpg`: 맨 위 출연진 줄 위 약 2.2%, 맨 아래 "EXCLUSIVELY IN SHORT FILM FESTIVALS" 아래 약 2.9% — 글자 손실 없음, 명세 3-2 값대로 |
| 배니싱 자르기 | `images/films/vanishing.jpg`: 위 "전대미문의 사건"·아래 "3월 30일 대개봉" 모두 남음, 여백 위아래 각 약 1.9%로 같음. 원본 비율 1.425에서 위아래 글자 사이 길이가 1829px이라 ② 자르기로는 2%를 만들 수 없는 구조 — **통과**(명세 기준은 아래 명세 변경 제안 2로 고침). ④(맞춤 + 검정 여백)로 바꾸면 이 포스터만 좁아져 손해가 더 큼 |

### 문제 목록

| # | 화면·폭 | 현상 | 명세 기준 | 수정 지시 | 심각도 |
|---|---|---|---|---|---|
| 1 | 팝업 전 폭 (Return to Seoul 1440·390, Archaeology of Love) | 영화제 목록이 Return to Seoul **33줄**, 사랑의 고고학 9줄. Return to Seoul은 PC에서 감독·Key Crew가 첫 화면에서 약 2화면 아래, 390에서는 약 4~5화면 아래로 밀림 | 7-0 U10(영화제) "주요 영화제·수상만, **작품당 최대 5개 정도**" / 명세 5-4 순서(영화제 → 감독·출연 → Key Crew) | Planny 선정 목록 → 사용자 확인을 받은 뒤 `data/films.json`의 `festivals`를 작품당 5개 이내(수상 → 주요 경쟁 부문 우선)로 줄인다. 확정 전에는 공개하지 않음. 더 많이 보여 주고 싶다면 명세 변경 제안 1(사용자 확인) | **상** |
| 2 | 팝업 정보 한 줄 전 폭 (`films.html:237` 등, build 생성) | ① 항목이 감싸는 요소 없이 이어지고 구분 `·`가 `aria-hidden` → 화면 읽기에서 "2022119 min France…"처럼 숫자가 붙어 읽힐 수 있음 ② 390에서 항목 중간이 꺾임("Drama, / Romance", "Sci-Fi, / Drama") | 5-4 정보 한 줄(구분 `·` `aria-hidden`), 8장 접근성 | build가 항목마다 `<span class="fact">`로 감싸고 `.fact { white-space: nowrap }`(줄바꿈은 항목 사이에서만). 화면 읽기용으로 항목 사이에 숨은 쉼표(`<span class="vh">, </span>`) 또는 실제 공백을 둔다. 보이는 모양은 지금과 같게 | **중** |
| 3 | 팝업 휴대폰 세로 (`films.css:247`) | 고정 플레이어 `top: 0`이 "Chrome은 sticky 기준을 팝업 위 여백 56px 아래로 잡는다"는 동작에 기대고 있음. 캡처는 Chrome만. iOS Safari 등에서 기준이 스크롤 영역 맨 위로 잡히면 영상 위 56px가 검정 바(`::before`, z-index 2) 밑에 가려짐 | 5-2 "위 56px 바 바로 아래 고정" | iOS Safari 실기 또는 WebKit 엔진 캡처(390×844, 스크롤 후)로 확인. 어긋나면 브라우저와 상관없이 같은 결과가 나오는 방식으로 바꾼다(예: films 팝업만 위 여백을 팝업 padding 대신 본문 쪽 여백으로 두고 `top: 56px` — 방법은 Programmy) | **중** |
| 4 | 팝업 전 폭 (모든 캡처의 ✕) | 팝업을 열자마자 ✕에 흰 2px 포커스 링이 보임. 390에서는 링 오른쪽이 화면 끝에 걸려 잘림(✕ 오른쪽 4px + 링 간격 3px + 2px) | 2-6·8장: 포커스 링은 키보드(Tab) 이동 때만. 5-0 공용 뼈대 | ① 실제 마우스 클릭·손가락 탭으로 열었을 때도 링이 보이는지 확인. 보이면 마우스·터치로 열 때는 링이 없고 키보드(Enter)로 열 때만 보이게(초점 이동 방식은 Programmy, 팝업 안 Tab 순서는 지금 그대로). ② 휴대폰에서 ✕ 링이 화면 안에 들어오게 films 팝업에서만 링 간격을 안쪽으로(공용 `player.css`는 건드리지 않음) | **중** |
| 5 | 팝업 영화제 줄 390 | 수상 문구가 꺾일 때 "· Shortlisted"처럼 줄 머리가 `·`로 시작하거나, "Awards ·"처럼 줄 끝에 `·`가 남음 — 두 경우가 섞임 | 5-4 FESTIVALS & AWARDS(수상은 줄 끝 ` · Winner`) | build가 수상 앞 구분 기호를 따로 감싸고(`<span class="fa"><span class="fa-sep"> · </span>Shortlisted</span>` 식), ≤768에서는 `.fa { display: block }` + 구분 기호 숨김 → 수상이 영화제 이름 아래 줄에 들여쓴 채 놓임. PC는 지금 그대로 | 하 |
| 6 | 팝업 Key Crew 1440 (`films.css:198`) | "Director of Photography"가 `dt` 11em(143px)에서 2줄로 꺾임 | 5-4 "`dt` 11em — Director of Photography가 한 줄" (명세 계산이 틀림) | PC `dt` 폭 `12em`(약 156px). Key Crew 2단 한 단 폭 536px라 이름 칸 여유 충분. 휴대폰 9.5em은 그대로 | 하 |
| 7 | 팝업 T.A.N.K 2 정보 한 줄 | "Series · 10 × 10 min"의 안쪽 `·`가 데이터 글자라 다른 구분 기호(좌우 8px, `--c-text-50`)와 간격·밝기가 다름 | 5-4 구분 기호 규칙 | `Series`와 `10 × 10 min`을 두 항목으로 나눠 build 구분 기호를 쓴다(#2 처리와 함께) | 하 |
| 8 | 팝업 정보 한 줄 (Metaverse·Cities) | "Sci-Fi"의 하이픈 양옆이 벌어져 "Sci - Fi"처럼 보임. 추정 원인: 줄 전체에 건 `font-variant-numeric: tabular-nums`(`films.css:182`)가 Inter의 하이픈 폭도 바꿈 | 2-2(숫자 고정폭은 연도·개수 등 숫자에만) | `.fp-facts`에서 `tabular-nums` 제거(한 줄짜리라 숫자 정렬이 필요 없음) 후 다시 캡처. 원인이 다르면 보고 | 하 |
| 9 | 공유 이미지 `images/films/og-baf7c801.jpg` | 포스터 5장(228×310)이 좌우 끝에서 약 6px, 위아래 약 160px — 좌우만 꽉 붙어 균형이 어긋나고, 가장자리를 자르는 미리보기(메신저 작은 카드 등)에서 양 끝 포스터가 먼저 잘림 | 7-0 U10 "포스터 모음(첫 줄 5장)", 명세 9장(가로 1200×630) | 포스터 높이 약 270px(폭 약 199px), 사이 24px, 좌우 여백 약 60px로 줄여 가운데 배치(위아래 약 180px). 배경 검정·포스터 순서는 그대로. 파일 이름 해시 규칙 그대로 | 하 |
| 10 | 팝업 Return to Seoul Full credits (`data/films.json:168`) | "PARK Wonseok **원석박**" — 한글 성·이름 순서가 뒤집힌 것으로 보임 | 7-0 U5·로마자 규칙(한글은 원표기) | 출처(KMDb) 원문 확인 후 "박원석"이면 고침. 같은 방식으로 뒤집힌 한글 이름이 더 있는지 build 데이터에서 한 번 훑기(데이터 항목 — 디자인 외) | 하 |

참고(수정 아님): 1024 캡처의 화면 높이에 따라 포스터 첫 줄이 첫 화면 밖일 수 있음 — 명세의 확인 기준은 1440×900·390×844뿐이라 문제로 올리지 않음. Cities of Last Things 저해상도는 7-0 D7(지금 파일로 진행)대로 둠.

### 명세 변경 제안
1. **영화제가 5개를 넘는 작품(사용자 확인 필요)** — 7-0 U10 결정(작품당 최대 5개)을 그대로 따르는 것이 기본. 다만 Return to Seoul처럼 공개 사실이 30건 넘게 있는 작품에서 전부 남기고 싶다면: 위 5개(수상 우선)만 보이고 나머지는 그 아래 글자 버튼 `+ 28 MORE FESTIVALS`(11px 대문자 `--c-text-60`, 테두리·배경 없음, `<details>` — Full credits와 같은 방식, 기본 닫힘)로 펼친다. 감독·Key Crew 위치가 5줄 기준으로 고정됨.
2. **3-1 ② 글자 여백 기준** — "가장자리에서 원본 높이의 2% 이상" → "**2% 목표. 원본 비율상 2%가 나올 수 없으면 1.5% 이상 + 위아래 같게**". 배니싱(1.9%)이 이 경우. 그리드 248px 칸에서 1.9%와 2%의 차이는 0.3px 미만이라 눈으로 구분되지 않음.
3. **5-4 `<dl>` `dt` 폭** — PC 11em → **12em**(13px 기준 156px). "Director of Photography"(약 150px)가 한 줄에 들어가는 실측값.
4. **5-4 정보 한 줄** — "없는 값은 빼고 이어 씀"에 **"항목 하나는 줄바꿈하지 않고 항목 사이에서만 꺾임, 화면 읽기에서 항목이 구분됨"**을 추가(#2).
5. **5-1 휴대폰 그림의 "3 / 13" 위치** — 그림은 아래 72px 바 안이지만 5-4 본문은 제목 줄 오른쪽. 구현(제목 줄)이 맞으므로 그림을 고친다. 아래 바에는 ‹ ›만.
6. **(선택, 하) 600~768 사무실 사진** — 지금 ≤768에서 1열이라 768 폭에서 사진 3장만 약 1,700px. 3열은 ≤599에서만 1열로 바꾸는 것을 제안(films 전용 CSS라 mcglobal 영향 없음, 지도 높이 규칙은 그대로). 원하지 않으면 현재 명세 유지.

---

### 마무리 반영 (2026-12-02, Claude)
- 팝업 역할 줄(`fp-role`) 삭제 — build.py·film-popup.css. 카드 설명 줄 역할 표시는 유지.
- A Living Being 제작국가 South Korea / France.
- Vanishing 영화제에 2021 26th Busan International Film Festival — World Cinema 추가(출처 https://en.wikipedia.org/wiki/26th_Busan_International_Film_Festival). #jesuislà 2019 24th BIFF — World Cinema(출처 https://en.wikipedia.org/wiki/24th_Busan_International_Film_Festival).
- build·check 오류 0, mcglobal diff 없음.

## 참고 출처
- 리서치: [filmrnk.com](https://filmrnk.com/), [filmrnk.com/portfolios](https://filmrnk.com/portfolios/), [filmrnk.com/movie/veteran2](https://filmrnk.com/movie/veteran2/), [barunsonena.com/contents](https://www.barunsonena.com/contents), [cinemadal.com](https://www.cinemadal.com/), [a24films.com/films](https://a24films.com/films), [a24films.com/films/marty-supreme](https://a24films.com/films/marty-supreme), [neonrated.com](https://neonrated.com/), [neonrated.com/film/anora](https://neonrated.com/film/anora), [annapurna.com/film](https://www.annapurna.com/film), [annapurna.com/film/the-invite](https://www.annapurna.com/film/the-invite), [aurorafilms.fr/en](https://www.aurorafilms.fr/en), [aurorafilms.fr/en/longsmetrages](https://www.aurorafilms.fr/en/longsmetrages), [filmsdulosange.com — Retour à Séoul](https://www.filmsdulosange.com/en/film/retour-a-seoul/), [mk2films.com — Return to Seoul](https://www.mk2films.com/en/film/return-to-seoul/)
- 작품 정보: KOBIS 영화 검색(사랑의 고고학 20224475, 리턴 투 서울 20225512, 천화 20166083), [comemc.net](https://comemc.net), YouTube oEmbed(12개 ID, 2026-12-01)
