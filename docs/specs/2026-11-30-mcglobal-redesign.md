# MC Global 페이지 전면 개편
상태: 기획완료 → **공통 구조 결정완료(Programmy, 11-30 — 맨 끝 "Programmy 결정")** → (Designy) → (Programmy)
대상 사이트/파일: MChome/mcglobal.html (공개 주소 https://merecinema.net/mcglobal.html)
관련 파일: css/logosha.css(mcglobal 전용 CSS), index.html(진입 링크 "Commercial"), videos/, images/
작성: Planny, 2026-11-30

변경 이력
- 2026-11-30 (1차): 최초 작성 — 쇼릴 중심, 메뉴 단순 유지, 영상/글자 분리, 작품 데이터 단일 소스.
- 2026-11-30 (2차): 사용자 결정 "영상은 전부 YouTube, 자체 mp4 호스팅 없음" — 썸네일 YouTube 기본, 미리보기 클립 삭제, 기존 mp4 저장소 제외(P5).
- 2026-11-30 (3차): 사용자 답변 6건 — 쇼릴 편집 안 함(작품별로 보여 줌), 서비스 3개·분류 확정, 영어만, 연락처 그대로(대표 이메일 버튼 없음), 브랜드 이름 글자만, 작품 순서 현재 그대로.
- 2026-11-30 (4차): 사용자 결정 — **자동 재생 없음(PC·모바일 동일).** 첫 화면 = 정지 이미지 + 회사 소개 한 문장, [Watch Reel] 버튼 없음. 영상은 작품 영역에서 작품을 눌러 팝업 재생. A/B 비교를 이 전제로 다시 그리고 권장안을 B → **A**로 변경(3-4).
- 2026-11-30 (5차): 사용자 결정·정보 반영 — 첫 화면 이미지 = **YouTube 썸네일**(권장 Dior #CHINUP, 3-5), Chanel만 `images/Chanel KV 2026.jpg` 직접 지정(클릭 시 이미지 확대 팝업), 작품 영상 = **@Logosha_Seoul 채널 ID만**(대조 결과 7편이 다른 채널 — 1-4), Land Rover는 채널 영상 `MgoVhVhlhmE`로 교체·mp4 삭제 완료(코디네이터, 미커밋) → 작품 36 = YouTube 35 + Chanel 이미지 1.
- 2026-11-30 (Programmy): P1~P9 결정·구조 구현(맨 끝). 사용자가 4편을 채널에 올려 ID 교체 — Samsung Members `s8l42hLEFC8`→`uS5Sgbis560`, Ultra Unfolds `XPl2SKEvgcA`→`Qn8l7pon2gg`(Subway)·`JXDwuy64b8U`→`7MuGucq3U4g`(Drive by)·`MIqM-8EnIMc`→`rXKxNJEAdjI`(Rooftop). **채널 업로드 대기는 Galaxy S24 One UI 6(`v2KVHkaKhfE`) 1편만.**
- 2026-11-30 (6차): 사용자 확정 — 첫 화면 이미지 = **`images/Chanel KV 2026.jpg`**(2560×1440, Dior 권장 철회, 3-5), 작품 영역 **A안(썸네일 그리드)** 확정, 채널 전체 보기 링크 **안 둠**. 코디네이터가 우리 채널 영상으로 교체: Boucheron Quatre `pcWv_CU1_hA` → `rQzyPnRnaFA`, S25 Ultra BTS `sGZrq4EjhEY` → `W9T9iw152t0`. 남은 5편은 브랜드 영상 유지 + **채널 업로드 대기**(1-4). 확인 필요 사항 없음.

---

## 한 쪽 요약 (사람용)

**무엇을 하나:** MC Global 페이지를 다시 짭니다. 첫 화면은 사진 한 장과 한 문장, 그 아래 작품들. 작품을 누르면 YouTube 영상이 팝업으로 재생됩니다. 페이지가 저절로 영상을 틀지 않습니다.

**왜 바꾸나**

| 지금 문제 | 개편 후 |
|---|---|
| 영상 위에 작품명·크레딧을 얹어서 영상 속 자막·로고와 겹침 | 작품 글자는 썸네일 **아래**에만. 영상은 팝업에서 깨끗하게 |
| 작품 36개가 각각 한 화면씩, 연락처까지 아주 김 | 필터(Seoul / Worldwide / Casting) + 썸네일 그리드 |
| 영상 30여 개가 스크롤하면 계속 켜짐 → 무거움 | 자동 재생 없음, 누른 영상 1개만 재생 |
| 작품 추가 = HTML 블록 손으로 복사 | 작품 정보를 **한 파일**에서 관리 → 페이지 자동 생성 |
| 서비스 설명 없음 | 서비스 3줄만 |

**확정된 것**

| 항목 | 결정 |
|---|---|
| 메뉴 | Work · Contact 2개 |
| 첫 화면 | **`Chanel KV 2026.jpg`**(2560×1440) + 회사 소개 한 문장, 버튼 없음. 문장은 이미지 아래 검정 여백에 |
| 작품 영역 | **A안 — 썸네일 그리드**(PC 3열, 휴대폰 2열), 누르면 팝업 재생 |
| 영상 | 전부 YouTube(**@Logosha_Seoul 채널**), 자동 재생 없음. 5편은 채널 업로드 대기(그때까지 브랜드 영상) |
| 작품 추가 방법 | 채널에 업로드 → 작품 목록 파일에 영상 ID 한 줄 |
| 썸네일 | YouTube 썸네일. **Chanel만** 기존 `Chanel KV 2026.jpg`(영상 없음 → 클릭 시 이미지 크게) |
| 서비스·분류 | Seoul Production Service 11 · Global Shoot Coordination 23 · Korean Talent Casting 2 |
| 언어 | 영어만 |
| 연락처 | 담당자 2명 정보 그대로(대표 이메일 버튼 없음) |
| 브랜드 표시 | 이름 글자만(로고 없음) |
| 작품 순서 | 지금 페이지 순서 그대로 |
| 채널 전체 보기 링크 | 안 둠 |

**새 페이지 순서:** 헤더 → 첫 화면(Chanel KV + 한 문장) → 서비스 3줄 → 작품(필터 + 썸네일 그리드) → 브랜드 이름 띠 → Contact + 푸터

**사용자가 줘야 할 것:** 새 파일 없음. 채널에 없는 5편(Galaxy S24 One UI 6, Samsung Members, Ultra Unfolds ×3)은 채널에 올리면 ID만 교체.

**남은 질문:** 없음. Programmy 구조 결정(8장 P1~P9)이 Designy 착수 전 필수.

---

## 1. 목적 / 배경

- **목적:** 해외 제작사·에이전시가 30초 안에 "서울(한국) 촬영, 그리고 한국 클라이언트의 해외 촬영을 믿고 맡길 수 있는 회사"라고 판단하고 바로 연락하게 한다.
- **배경 (사용자 요청·결정):**
  1. 전면 개편 — 글로벌 주요 Production Service Company 사이트 벤치마킹.
  2. 메뉴는 지금처럼 단순하게.
  3. 영상(작품) 중심, 텍스트 최소. 쇼릴은 따로 만들지 않고 작품별로.
  4. 영상은 전부 YouTube(서버 용량 절약), 자동 재생 없이 클릭 재생.
  5. 개편 이유: (a) 영상 속 글자와 페이지 글자 겹침, (b) 작품 수 증가에 견디는 구조와 작품 데이터 단일 소스.

### 1-1. 현재 페이지 파악 (2026-11-30 기준)

| 항목 | 현재 상태 |
|---|---|
| 구조 | 헤더(MC GLOBAL / "Seoul-Based Production Service, Driving Global Campaigns" / Contact) → 작품 섹션 36개(각 100vh 전체화면 영상 + 영상 위 글자) → Contact(담당자 2명) → © |
| 작품 | 36개 = 이미지 1(Chanel KV) + YouTube 35(가로 30, 세로 Shorts 5). Land Rover는 11-30 코디네이터가 mp4 → YouTube `MgoVhVhlhmE`로 교체, mp4 삭제(미커밋) |
| 영상 처리 | YouTube iframe을 화면 200px 전에 지연 로딩, 무음·반복·컨트롤 없음, 한 번 로드되면 계속 재생. Samsung Galaxy AI만 73~90초 구간 반복(전용 JS) |
| 모바일 | 작품 섹션 16:9 비율로 축소, 글자 0.6~1rem. 햄버거 버튼은 Contact로 스크롤만 |
| CSS/JS | `css/logosha.css`(전용), JS는 HTML 안 인라인 |
| 공통 요소 | 페이지마다 헤더·푸터가 모두 다름(1-3) |
| 메타 | `lang="ko"`인데 내용은 영어, description·공유 미리보기 없음, 제목 "MC Global" |
| 진입 | index.html "Commercial"이 새 탭으로 엶. MereCinema 홈으로 돌아가는 링크 없음 |

### 1-2. 콘텐츠 목록화 — 가져갈 것 / 빠진 것

**작품 분류 (사용자 확인 완료)**

| 분류 | 작품 | 개수 |
|---|---|---|
| Seoul (해외 → 한국 촬영 지원) | Chanel×Jungkook, Range Rover Evoque, Hermès Twilly, Boucheron Quatre, Boucheron Serpent Bohème, Ralph Lauren Polo EST.67, Dior #CHINUP, COS SS26, Nike SNKRS ×2, Budweiser | 11 |
| Casting (해외 촬영의 한국 배우 캐스팅) | Samsung Galaxy AI(Spain), Centrum(South Africa) | 2 |
| Worldwide (한국 클라이언트 해외 촬영 코디네이션) | Samsung Privacy ×2, S24, Shinsegae Poiret, KIA Tasman, KIA EV Day ×3, KIA EV9, Samsung Vision AI ×4, Samyang, Samsung Members, S25 Ultra BTS, Asiana, Malto, Bespoke AI Jet Ultra ×2(Shorts), Ultra Unfolds ×3(Shorts) | 23 |

해외 촬영 지역: Madrid, Barcelona, Argentina, Poland, Swiss, California, Spain, Romania, Georgia, Chicago, Hawaii, Paris, Vietnam, Italy, Dubai.

| 구분 | 항목 |
|---|---|
| **그대로 가져감** | 작품 36개(제목·감독·크레딧·YouTube ID, 순서 그대로), Chanel KV 이미지(Chanel 작품 썸네일), 담당자 2명 정보 그대로, 한 줄 소개, © 문구, 어두운 배경 톤 |
| **고쳐서 가져감** | 크레딧 표기 통일("Keystone films" → "Keystone Films", "Galaxy 25 Ultra" → "Galaxy S25 Ultra" — HTML 주석이 S25, "Woonyoung" → 채널 제목은 "Wonyoung" — 표기 확인 후 통일), 작품 글자 위치(영상 위 → 썸네일 아래), 재생 방식(자동 → 클릭 팝업) |
| **새로 추가** | 첫 화면(정지 이미지 + 한 문장), 서비스 3줄, 분류 필터, 브랜드 이름 띠, 메타(title·description·공유 이미지), MereCinema 홈 링크, `lang="en"` |
| **넣지 않음** | 쇼릴·[Watch Reel] 버튼, 자동 재생, 대표 이메일 버튼, 브랜드 로고, 국문 페이지, 로케이션·인센티브·장비·팀 소개 |

### 1-3. 공통 요소 관리 현황 (구조 원칙 점검)

| 페이지 | 헤더 | 푸터 | CSS |
|---|---|---|---|
| index.html | 없음(로고+사업 링크 3개) | 주소·자회사 안내 | style.css |
| films.html | 로고 이미지 + WATCH MC Films · Contact | © 한 줄 + Contact(주소·전화·사무실 사진·지도) | films.css + office.css |
| financing.html | 로고 이미지만 | 없음 | style.css |
| mcglobal.html | 글자 로고 MC GLOBAL + 소개 + Contact | Contact 섹션 안 © | logosha.css |
| scenaverse.html | 별도 앱(3탭, 비밀번호 게이트) | © 한 줄 | scenaverse/style.css |

→ 공통 헤더·푸터가 **단일 소스 없이 페이지마다 손으로 작성**, © 문구 3종. 작품 목록·푸터 관리 방식은 Programmy 결정이 먼저(8장).

### 1-4. YouTube 채널 대조 (2026-11-30, YouTube oEmbed로 영상별 업로드 채널 확인)

원칙(사용자 결정): 작품 영상은 **https://www.youtube.com/@Logosha_Seoul** 채널 영상의 ID만 쓴다. 작품 추가 = 채널에 업로드 → 작품 목록 파일에 ID 한 줄.

- 1차 대조 결과: YouTube 35편 중 28편은 @Logosha_Seoul(Land Rover `MgoVhVhlhmE` 포함), 7편은 다른 채널. → 6차에 2편 교체, **현재 30편 @Logosha_Seoul + 5편 채널 업로드 대기**.

| # | 작품 (현재 페이지 제목) | 영상 ID | 실제 업로드 채널 | 상태 |
|---|---|---|---|---|
| 1 | BOUCHERON — Quatre | `pcWv_CU1_hA` → **`rQzyPnRnaFA`** | @boucheron → @Logosha_Seoul | **교체 완료**(11-30 코디네이터) |
| 2 | SAMSUNG Galaxy S25 Ultra — BTS of 'We Are Ocean' | `sGZrq4EjhEY` → **`W9T9iw152t0`** | @Samsung → @Logosha_Seoul | **교체 완료**(11-30 코디네이터) |
| 3 | SAMSUNG Galaxy S24 — One UI 6 | `v2KVHkaKhfE` | @samsunguk (Samsung UK) | **채널 업로드 대기** — 그때까지 브랜드 영상 유지 |
| 4 | SAMSUNG Members | `s8l42hLEFC8` | @SamsungArgentina | **채널 업로드 대기** |
| 5 | SAMSUNG — Ultra Unfolds (Shorts) | `XPl2SKEvgcA` | @SamsungSouthAfricaChannel | **채널 업로드 대기** |
| 6 | SAMSUNG — Ultra Unfolds (Shorts) | `JXDwuy64b8U` | @SamsungGulf1 | **채널 업로드 대기** |
| 7 | SAMSUNG — Ultra Unfolds (Shorts) | `MIqM-8EnIMc` | @SamsungGulf1 | **채널 업로드 대기** |

- 현재: @Logosha_Seoul 30편 + 브랜드 채널 5편(업로드 대기) + Chanel 이미지 1 = 36.
- 위험(대기 5편): 브랜드가 비공개·삭제·삽입 금지로 바꾸면 사이트에서 깨짐 → 작품 데이터에 "채널 업로드 대기" 표시를 두고, 점검 스크립트가 재생 가능 여부를 확인(P4). 사용자가 채널에 올리면 ID만 교체.
- 그 밖의 28편 채널 확인 완료: Hermès, Land Rover, Boucheron Serpent Bohème, Ralph Lauren, Dior, COS, Nike ×2, Budweiser, Samsung Galaxy AI, Centrum, Samsung Privacy ×2, Shinsegae, KIA Tasman, KIA EV Day ×3, KIA EV9, Vision AI ×4, Samyang, Asiana, Malto, Bespoke AI Jet Ultra ×2.

---

## 2. 대상 사용자와 핵심 시나리오

| 타깃 | 근거 |
|---|---|
| 1순위: 해외 프로덕션·에이전시 프로듀서(서울 촬영 의뢰) | Seoul 11개, 해외 파트너(Keystone Films — 프랑스) |
| 2순위: 한국 광고 에이전시·프로덕션(해외 촬영 의뢰) | Worldwide 23개(Cheil·INNOCEAN·TBWA). 언어는 영어만 |
| 3순위: 해외 촬영 중 한국 배우가 필요한 제작사 | Casting 2개 |

**시나리오**
1. 파리 프로듀서가 링크 클릭 → 첫 화면 Chanel KV·한 문장으로 정체 파악 → 바로 아래 Chanel·Land Rover·Hermès 썸네일 → Hermès 클릭, 팝업 재생 → Contact → 담당자 이메일.
2. 한국 에이전시 PD → Worldwide 필터 → KIA EV Day 팝업 재생 → 담당자 전화.
3. 휴대폰(데이터 사용 중) → 이미지만 내려받음(영상 자동 로드 없음) → 관심 작품만 탭해서 재생 → 전화 탭.

---

## 3. 페이지·섹션 구성 (IA)

### 3-1. 벤치마킹 (2026-11-30 조사)

| # | 회사 (국가) | 메뉴 | 첫 화면 | 핵심 섹션 순서 | 신뢰 요소 | 문의 동선 | 다국어 |
|---|---|---|---|---|---|---|---|
| 1 | [Truenorth](https://truenorth.is/) (아이슬란드 외 북유럽) | Locations · Showcase · Originals · Our clients · Services · Company · Fossa Studios | 쇼릴 자리 정지 이미지 + "#1 Production service company in Northern Europe…" + Explore Locations | 히어로 → 국가 타일 → Let's work together → Showcase(No Time to Die, Dune) → 친환경 → Originals → 사무소 목록 | 대작 타이틀, SPA 회원 | 헤더에 전화·이메일 상시, 중간 문의 블록 | 영어만 |
| 2 | [Pegasus](https://www.pegasus.is/) (아이슬란드) | Showreel · Production Services · Pegasus Originals · Company | 작품 슬라이드(Game of Thrones, Lost in Space) | 히어로 → 짧은 소개 → 국가별 이메일 | 대표작 제목 | "WATCH OUR SHOWREEL", 세제 혜택 버튼 | 영어만 |
| 3 | [Stillking](https://www.stillking.film/) (체코 외 6개국) | About Us · Network · Contact · News · Green Filming | (본문 확인 불가) | 국가 네트워크 중심 | 연혁(1993~) | Contact 메뉴 | 영어만 |
| 4 | [Film Afrika](https://filmafrika.com/) (남아공) | About · Culture · Projects · Why South Africa? · … · Contact | 이미지 슬라이더 | 소개 → 팀 13명 → 문화 → 최근 작품(One Piece S2) → Why SA → 제휴 → 연락처 | 팀 얼굴, 최신 작품 | 대표 이메일 하나 | 영어만 |
| 5 | [Moonlighting](https://www.moonlighting.co.za/) (남아공·크로아티아) | News · Showcase · Locations · About · Contact(팝업) | 광고 작품 캐러셀(정지 썸네일 + 감독·제작 크레딧) | 작품 → 추가 작품 → "30년" 소개 → More commercials / More locations → 푸터 | 30년, 협회 배지 | 푸터 "PRODUCTION Ready? LET'S GO!" + CONTACT US | 영어만 |
| 6 | [Living Films](https://www.livingfilms.com/) (태국) | Series · Features · Commercials · Documentaries · About Us · Contact · Blog | Vimeo 배경 영상(무음 시작, 첫 클릭에 소리) | 작업 분야별 메뉴 | 30년, 스튜디오 고객 | Contact 메뉴 | 영어 |
| 7 | [Benetone Films](https://www.benetonefilms.com/) (태국·인도) | Advertising · Services · Originals · About · Contact | 이미지 슬라이더 | 서비스 3블록 → Highlights 4개 → Why Thailand 등 → 사무소 | 20년 | 각 블록 "More" | 영어 + 中文 |
| 8 | [Fresco Film](https://www.frescofilm.com/) (스페인) | We are · Team · Projects · Tax Experts · Spain Factor · Locations · … · Contact | 한 문장 서비스 정의 + 타일 4개 | 타일 → 클라이언트 로고 12개 → 방법론 4개 → 수상 → 푸터 | 로고 벽, 수상 | 푸터 연락처 | 영어 |
| 9 | [Mid Atlantic Films](https://www.midatlanticfilms.com/) (헝가리) | Our story · Filmography · Values · Showreel(팝업) | 한 문장 + learn more(배경 영상 없음) | 히어로 → 필모그래피 정지 타일 약 60개 → 파트너 로고 약 50개 | 대작 타일, 20년 | 쇼릴 팝업 | 영어만 |
| 10 | [Production Service Network](https://www.productionservicenetwork.com/) (전 세계) | WHERE? · What? · Added Value · Blog · Contact | "We Deliver — Full Local Shoot Support Worldwide." | 사례 그리드 → 서비스 → 어디서/무엇을 → 협회 로고 → 인센티브 카드 | 협회 로고(AICP 등) | Let's talk! · 실시간 상담 예약 | 영어만 |
| 11 | [37th Degree](https://37thdegree.com/) (서울·뉴욕·LA) — 국내 경쟁사 | About · Work · Services(도시별) | 히어로 없이 Selected Work 그리드 | 작품 그리드(필터: Commercials / Music Videos / Films & Series) → Let's Talk | 작품 제목 속 브랜드(CHANEL, Samsung) | "Let's Talk" | 영어만 |

참고(공식 사이트 미확인): 뉴질랜드 Batch Film([PSN](https://www.productionservicenetwork.com/page_category/new-zealand/)), 모로코 Dune Films([PSN](https://productionservicenetwork.com/page_category/morocco/page/3)), 일본 IINO Productions(사이트 접속 실패, [Production Paradise](https://www.productionparadise.com/member/tokyo/iino-productions.html)). Keystone Films = 프랑스 프로덕션 서비스사([Film France](https://www.filmfrance.net/en/plan-your-production/production-services-companies/keystone-films)).

**영상 처리 관찰 (조사 도구 한계로 확인된 것만)**
- 정지 이미지 첫 화면이 흔함: Truenorth(쇼릴 자리 정지 이미지), Film Afrika·Benetone(이미지 슬라이더), Mid Atlantic(글자 + 버튼, 배경 영상 없음).
- 작품 목록은 정지 썸네일 + 클릭 팝업 재생: Moonlighting, Mid Atlantic. 목록에서 영상을 동시에 틀지 않음.
- 자동 배경 영상은 Living Films(Vimeo) 정도 — 이번 결정(자동 재생 없음)과 반대 사례.

**공통 패턴**
1. 첫 화면 = 대표 비주얼 + 회사 정의 한 문장. 긴 설명 없음.
2. 작품은 정지 썸네일 그리드/타일로 한꺼번에(Mid Atlantic 60개, 37th Degree), 클릭 시 재생.
3. 작품 글자는 짧게, 썸네일 아래·팝업 안.
4. 신뢰 = 유명 작품명·브랜드명·연차.
5. 문의 = 상단 Contact + 페이지 끝 CTA.
6. 영어 단일이 표준.

**MC Global 차별 포인트**
- 양방향 서비스(Seoul + Worldwide 15개 이상 지역 + Casting) → 필터 3개로 바로 보여 줌.
- 럭셔리 브랜드 서울 촬영 실적이 작품 목록 맨 앞(현재 순서 그대로).
- EP 2명 직접 응대(한·영·불) → 담당자 카드 유지.

### 3-2. 새 정보 구조 (섹션 순서)

메뉴: **Work · Contact** 2개. 로고 MC GLOBAL 클릭 = 맨 위.

| # | 섹션 (id) | 목적 | 내용 | 자산 |
|---|---|---|---|---|
| 1 | 헤더 (`#navbar`) | 정체성·문의 즉시 | MC GLOBAL · Work · Contact (한 줄 소개는 첫 화면으로 옮김 — 중복 방지, Designy 판단) | 있음 |
| 2 | 첫 화면 (`#intro`) | 3초 안에 "무슨 회사인지" | Chanel KV 1장 + 한 문장(이미지 아래 검정 여백). 버튼 없음, 자동 재생 없음(3-5) | `images/Chanel KV 2026.jpg`(있음) |
| 3 | 서비스 (`#services`) | 무엇을 해주는지 | 3줄 | 문구 4-1 |
| 4 | 작품 (`#work`) | 실적 전체 | 필터 + **썸네일 그리드(A안 확정)**. 클릭 → 팝업 재생(Chanel은 이미지 확대) | YouTube ID 35 + Chanel KV(모두 있음) |
| 5 | 브랜드 (`#clients`) | 신뢰 | 브랜드 이름 띠(글자만) | 작품 데이터에서 추출 |
| 6 | Contact (`#contact`) + 푸터 | 문의 | 담당자 카드 2개(그대로) + © + MereCinema 홈 링크 | 있음 |

**공통 요소 목록 (단일 소스로 관리해야 함)**

| 요소 | 쓰이는 곳 | 단일 소스 |
|---|---|---|
| 작품 데이터(제목·감독·크레딧·지역·분류·YouTube ID·형식·순서) | 작품 목록, 필터, 팝업, 브랜드 띠 | **필수** — 작품 목록 파일 하나(예: `data/mcglobal-works.json`) → HTML 생성. 방식 Programmy(P1) |
| 푸터(©·회사 정보) | mcglobal, films, index, financing, scenaverse | 필수 — 범위·시점 Programmy(P2) |
| 연락처(담당자 2명) | mcglobal Contact | 회사 정보 파일과 함께 관리 권장 |
| 헤더 | mcglobal 전용 | 다른 페이지와 공통화 여부 Programmy(P2) |

### 3-3. 글자 배치 원칙

- 첫 화면: 한 문장은 **이미지 밖**(KV 아래쪽 검정 여백 또는 이미지 아래)에 둠. KV 속 인물·CHANEL 병 라벨과 겹치지 않음(3-5).
- 작품 썸네일 위에는 글자 없음(작은 재생 아이콘만 예외). 작품명·크레딧은 썸네일 아래.
- 팝업: 영상 위 글자 없음, 작품 정보는 플레이어 아래.

### 3-4. 작품 영역 — **A안(썸네일 그리드) 확정** (11-30 사용자)

아래 B안 그림·비교는 결정 근거 기록으로만 남김.

**A안. 썸네일 그리드 — 확정**

데스크톱
```
┌──────────────────────────────────────────────────────────────┐
│ MC GLOBAL                                         WORK  CONTACT│
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  [ Chanel KV — 3컷 패널 전체가 보이게, 위아래 검정 여백 포함 3-5 ]   │
│                                                              │
│   Seoul-Based Production Service, Driving Global Campaigns.  │ ← 한 문장, KV 아래 검정 여백
├──────────────────────────────────────────────────────────────┤
│ SEOUL PRODUCTION SERVICE │ GLOBAL SHOOT COORD. │ KOREAN CASTING │
│ 한 줄                    │ 한 줄               │ 한 줄            │
├──────────────────────────────────────────────────────────────┤
│ WORK   [All 36] [Seoul 11] [Worldwide 23] [Casting 2]         │
│ ┌────────┐ ┌────────┐ ┌────────┐                              │
│ │YouTube ▶│ │썸네일 ▶ │ │      ▶ │  ← 3열, 클릭 → 팝업 재생      │
│ └────────┘ └────────┘ └────────┘                              │
│ JUNGKOOK x   RANGE ROVER   HERMÈS TWILLY  ← 썸네일 아래 2줄      │
│ CHANEL BEAUTY — EVOQUE     — EAU POIVRÉE                       │
│ CHANEL · Seoul  LAND ROVER · Seoul  HERMÈS · Seoul             │
│ … (현재 순서대로) …                                             │
│ ┌──┐┌──┐┌──┐┌──┐┌──┐  ← Shorts 5편 9:16 한 줄 (Designy)        │
├──────────────────────────────────────────────────────────────┤
│ CHANEL · HERMÈS · DIOR · BOUCHERON · SAMSUNG · KIA · NIKE …   │
├──────────────────────────────────────────────────────────────┤
│ CONTACT  Logos HA … │ K. Jonathan PARK …     © 2026 MereCinema│
└──────────────────────────────────────────────────────────────┘

[팝업] 작품 클릭 → 화면 어둡게 + 가운데 YouTube 플레이어(소리·컨트롤 있음)
       플레이어 아래: 작품명 / 감독 / 크레딧 · 지역     [✕] [← →]
```
모바일
```
┌────────────────────────┐
│ MC GLOBAL        ☰     │
│ [Chanel KV — 가운데 컷 위주]│ ← 3컷이 너무 작아지면 가운데 컷 중심 자르기(Designy)
│ Seoul-Based Production …│ ← 한 문장, 이미지 아래
│ 서비스 3줄(세로)         │
│ [All][Seoul][World][Cast]│ ← 가로 스크롤 칩
│ ┌──────┐┌──────┐        │ ← 2열 썸네일, 탭 → 팝업
│ │  ▶   ││  ▶   │        │
│ 작품명    작품명           │
│ 브랜드 띠 / CONTACT      │
└────────────────────────┘
```

**B안. 작품별 큰 카드 세로 나열 (지금 흐름과 비슷) — 채택 안 함(기록)**

데스크톱
```
┌──────────────────────────────────────────────────────────────┐
│ MC GLOBAL                                         WORK  CONTACT│
│ [정지 이미지 + 한 문장]  /  서비스 3줄                           │ ← A와 같음
├──────────────────────────────────────────────────────────────┤
│ [All 36] [Seoul 11] [Worldwide 23] [Casting 2]  ← 헤더 아래 고정 │
│ ┌──────────────────────────────────────────────┐             │
│ │        작품 1 썸네일 16:9 (크게)  ▶            │ ← 클릭 → 팝업 │
│ └──────────────────────────────────────────────┘             │
│ JUNGKOOK x CHANEL BEAUTY      CHANEL / Keystone Films · Seoul │
│ ┌──────────────────────────────────────────────┐             │
│ │        작품 2 썸네일 16:9  ▶                    │             │
│ └──────────────────────────────────────────────┘             │
│ RANGE ROVER — EVOQUE  Dir. Boo GEORGE  LAND ROVER / … · Seoul │
│ … 36편 계속(처음 12편 + Show more — 선택) …                     │
│ 브랜드 띠 / CONTACT                                            │
└──────────────────────────────────────────────────────────────┘
```
모바일
```
┌────────────────────────┐
│ [정지 이미지 + 한 문장]  │
│ [All][Seoul][World][Cast]│
│ [작품 1 썸네일 16:9 ▶]   │
│ JUNGKOOK x CHANEL …     │
│ [작품 2 썸네일 16:9 ▶]   │
│ …                       │
└────────────────────────┘
```

**비교 (자동 재생 없음 전제)**

| 기준 | A. 썸네일 그리드 (권장) | B. 큰 카드 세로 나열 |
|---|---|---|
| 한 화면에 보이는 작품 | PC 6~9편 / 휴대폰 4~6편 | 1~2편 |
| 36편 훑어보기 | 빠름 | 느림(긴 스크롤) |
| 작품 증가(100편) | 강함 | 약함 — Show more 필수 |
| 지금 느낌("작품마다 한 화면") | 달라짐 | 비슷함, 다만 움직임 없는 사진이 이어짐 |
| 썸네일 화질 영향 | 작게 보여 YouTube 썸네일로 충분 | 크게 보여 저화질 썸네일이 눈에 띔(maxresdefault 없는 영상) |
| 데이터 | 이미지만, 가벼움 | 이미지만, 큰 이미지라 조금 무거움 |
| 연락처까지 거리 | 짧음 | 김(헤더 Contact로 해결) |
| 벤치마킹 | Mid Atlantic·37th Degree·Moonlighting과 같은 방식 | 대응 사례 적음 |

**Chanel 카드:** 썸네일 = `images/Chanel KV 2026.jpg`(직접 지정), 재생 아이콘 대신 확대 아이콘(또는 아이콘 없음 — Designy). 클릭 → **같은 팝업 틀에서 이미지를 크게 표시**(플레이어 자리 = 이미지, 아래 작품 정보, ✕·Esc 닫기, ←→로 앞뒤 작품 이동 유지).

**결정: A (11-30 사용자 확정, Planny 권장과 같음).** 근거: 자동 재생을 하지 않기로 하면서 B의 장점(작품별로 움직이는 큰 화면)이 사라졌고, 같은 클릭 재생이면 A가 더 많이·빨리 보여 주며 작품이 늘어도 견딘다. "작품별로 보여 주기"는 A에서도 썸네일 1칸 = 작품 1편, 팝업 1편씩으로 지켜진다. 작품 데이터가 한 파일이라 나중에 바꿔도 데이터는 그대로 씀.

### 3-5. 첫 화면 이미지 — `images/Chanel KV 2026.jpg` (11-30 사용자 확정)

- 파일: 2560×1440, 516KB, 저장소에 있음. 해상도가 충분해 YouTube 썸네일 흐림 문제 없음.
- 이미지 구성(직접 확인): **3컷 패널**(왼쪽 의자에 앉은 컬러 컷 / 가운데 향수병을 든 클로즈업 / 오른쪽 흑백 컷) + **위아래 검정 여백**(각각 높이의 약 13%). 이미지 속 글자는 향수병 라벨("1957 CHANEL PARIS PARFUM" 등)뿐.
- 배치:
  1. 3컷이 모두 보이게 **전체를 보여 주기**(가장자리 컷이 잘리지 않게, 바깥은 검정 배경). 화면 가득 채우려고 위아래를 확대·자르면 양옆 컷이 잘림 → 피함.
  2. 한 문장은 **이미지 아래쪽 검정 여백 또는 이미지 바로 아래**에 둠 → 인물·병 라벨과 겹치지 않음. 어둡게 덮기 불필요.
  3. 모바일(세로 화면): 3컷 전체면 인물이 아주 작아짐 → 가운데 컷 중심으로 자르는 방안과 전체 축소 방안 중 Designy가 결정.
  4. 같은 이미지가 작품 그리드의 Chanel 카드에도 쓰임(중복 노출 허용 — 첫 작품이라 자연스러움).
- 웹용 크기·파일 이름 공백 처리: P9.

<details><summary>철회된 안(5차 기록): 첫 화면 = YouTube 썸네일, Dior #CHINUP 권장</summary>

- 후보 비교(2026-11-30 maxresdefault 직접 확인, 5편 모두 1280×720 있음):

| 후보 | 이미지 속 글자·로고 | 한 문장 놓을 자리 | 확대 시 흐림 티 | 판단 |
|---|---|---|---|---|
| **Dior #CHINUP** `iDYXPq-bmCQ` | 없음 | **오른쪽 절반이 어두운 단색 배경** | 적음(배경이 원래 부드러움) | **권장** |
| Hermès Twilly `KnHxKPyN99Q` | 없음 | 없음(두 얼굴이 화면 가득) | 큼(피부 클로즈업) | 차선 |
| Boucheron Serpent Bohème `8Obn3eWaB9M` | 없음 | 왼쪽 파란 배경 일부 | 보통 | 가능 |
| COS SS26 `DV6BjAUTdxs` | 없음 | 밝은 흰 공간 — 흰 글자 읽기 어려움 | 보통 | 비권장 |
| Ralph Lauren `bblD370eL-Q` | **큰 Polo 로고 + EST. 67** | — | — | 제외 |

- 권장 이유: 글자·로고가 없어 페이지 문장과 겹치지 않고, 어두운 빈 배경이 문장 자리를 자연스럽게 만들며, 흐림이 덜 보인다. 서울 촬영(Seoul 분류) + 럭셔리 브랜드라 회사 성격과 맞다. 인물(김연아) 이미지를 회사 대표 이미지로 쓰는 것이 부담이면 Boucheron Serpent Bohème로(Designy와 사용자 확인).
- **해상도 한계:** 1280×720이 최대 → 1920px 화면에서 1.5배, 2560px에서 2배 확대되어 흐려 보일 수 있음. 처리:
  1. 어둡게 덮기(검정 반투명·그라데이션) — 흐림을 줄여 보이게 하고 문장 가독성도 확보.
  2. 크기 제한 — 높이를 화면 전체가 아닌 약 70vh 또는 가로 최대 폭(예: 1440px) 안에 두고 바깥은 검정 배경(Designy가 값 결정).
  3. 인위적 선명화·늘리기 금지, `object-fit: cover`로 인물 쪽(왼쪽)을 기준으로 자르기.
  4. hqdefault(480×360)로 떨어지는 영상은 첫 화면 후보에서 제외.

</details>

---

## 4. 콘텐츠 목록

### 4-1. 문구 초안 (영어, Marketty 검토 대상)

| 위치 | 초안 |
|---|---|
| `<title>` | MC Global — Production Service in Seoul & Worldwide |
| meta description | Seoul-based production service for global campaigns. Chanel, Hermès, Dior, Samsung, KIA. Shoots in Korea and worldwide, Korean talent casting. |
| 첫 화면 한 문장 | Seoul-Based Production Service, Driving Global Campaigns. (기존 문구 유지) |
| 첫 화면 이미지 alt | JUNGKOOK x CHANEL BEAUTY — shot in Seoul |
| 서비스 1 | **Seoul Production Service** — Crew, locations, permits and logistics for international shoots in Korea. |
| 서비스 2 | **Global Shoot Coordination** — Connecting Korean brands and agencies with trusted local partners, from Madrid to Hawaii. |
| 서비스 3 | **Korean Talent Casting** — Korean cast for productions shooting anywhere in the world. |
| 필터 | All · Seoul · Worldwide · Casting (개수 표시) |
| 더 보기 | Show more (작품이 많아질 때, 선택) |
| 브랜드 띠 | 제목 없이 이름만, 또는 "Brands we've worked with" (Designy) |
| Contact 제목 | CONTACT (기존 유지) |
| 푸터 | MC Global is the commercial production service of MereCinema, Inc. · © 2026 MereCinema, Inc. All rights reserved. |

### 4-2. 작품 데이터 필드 (작품 목록 파일 1건 = 작품 1개)

| 필드 | 예 | 현재 |
|---|---|---|
| title | JUNGKOOK x CHANEL BEAUTY | 있음 |
| director / note | Directed by … / Korean talent casting / Live directed by … | 일부 있음 |
| credits | CHANEL / Keystone Films | 있음 |
| location | Seoul | 있음(괄호 안) |
| category | seoul / worldwide / casting | 확정(1-2 표) |
| youtube | KnHxKPyN99Q — **@Logosha_Seoul 채널 영상 ID만** | 35개 있음(Land Rover `MgoVhVhlhmE`, Boucheron Quatre `rQzyPnRnaFA`, S25 Ultra BTS `W9T9iw152t0`). 5개는 브랜드 채널(1-4) |
| pending (선택) | "채널 업로드 대기" 표시 — 브랜드 채널 영상을 임시로 쓰는 작품 | 5개(S24 One UI 6, Samsung Members, Ultra Unfolds ×3) |
| start (선택) | 73 — 팝업 재생 시작 지점 | Samsung Galaxy AI |
| format | landscape / vertical | 있음(Shorts 5) |
| thumb (선택, 썸네일 직접 지정) | 비우면 YouTube 썸네일 자동. 지정하면 그 이미지 사용 | **Chanel에만** `images/Chanel KV 2026.jpg` |
| hero (선택) | 첫 화면 이미지로 쓸 작품 1개 표시(그 작품의 thumb 또는 YouTube 썸네일 사용) | Chanel × Jungkook(KV) |

※ youtube가 비어 있고 thumb만 있는 작품(Chanel) = 클릭 시 이미지 확대 팝업.
| brand | 브랜드 띠용(CHANEL, HERMÈS…) | 제목·크레딧에서 추출 |
| 순서 | 파일 안 순서 = 페이지 순서(현재 그대로) | 있음 |

### 4-3. 자산

원칙: **영상은 전부 YouTube, 이미지 파일 최소화.** 썸네일 = YouTube 이미지(maxresdefault, 없으면 hqdefault).

| 자산 | 경로 | 상태 | 처리 |
|---|---|---|---|
| 첫 화면 이미지 | `images/Chanel KV 2026.jpg` | 있음 | 3-5 배치, 웹용 크기 P9 |
| YouTube 35편 | ID만 | 있음 | 30편 @Logosha_Seoul, 5편 브랜드 채널 — 채널 업로드 대기(1-4) |
| Land Rover Evoque | YouTube `MgoVhVhlhmE`(@Logosha_Seoul) | **완료** — mp4 삭제(git rm, 미커밋) | — |
| Chanel × Jungkook | `images/Chanel KV 2026.jpg`(2560×1440, 516KB) | 있음 | 썸네일 직접 지정, 클릭 시 이미지 확대 팝업. 웹용 크기 P9 |
| Nature_Water_2K | `videos/Nature_Water_2K.mp4` | index·films 배경 | mcglobal과 무관, P5에서 함께 결정 |
| 공유 미리보기 이미지 | — | 새 파일 만들지 않음 | 첫 화면과 같은 Chanel KV(웹용 버전)를 og:image로 지정(P9와 함께) |
| 브랜드 로고 | — | 사용 안 함 | — |

---

## 5. 동작/인터랙션 요구사항

| 항목 | 데스크톱 | 모바일 |
|---|---|---|
| 첫 화면 | Chanel KV(3컷 전체 보이게) + 이미지 아래 한 문장. 영상·버튼 없음 | 가운데 컷 중심 자르기 또는 전체 축소(Designy) + 한 문장 |
| Chanel 카드 클릭 | 팝업에 이미지 크게 + 작품 정보, ✕·Esc 닫기, ←→ 이동 | 같음(두 손가락 확대 허용) |
| 자동 재생 | **없음** — 페이지 진입·스크롤만으로 YouTube 플레이어를 만들지 않음 | 같음 |
| 작품 클릭 | 팝업(어두운 배경 + 가운데 YouTube 플레이어, 소리·컨트롤 있음, `youtube-nocookie.com`). 아래 작품 정보. Esc·✕로 닫기, ←→ 이전/다음(필터 결과 안에서) | 탭 → 같은 팝업, 전체화면 허용. 세로 Shorts는 세로 플레이어 |
| 팝업 닫기 | 재생 중지 + 플레이어 제거(소리 남지 않게) | 같음 |
| 썸네일 | YouTube 이미지, 화면에 가까워지면 불러오기(지연 로딩). 마우스 올림 = 밝기·확대 정도 | 2열 |
| 필터 | 즉시 전환, 개수 표시 | 가로 스크롤 칩 |
| Show more (선택) | 처음 12편 후 | 처음 8편 후 |
| 헤더 | 스크롤 50px 이후 검정(기존 유지) | ☰ → Work·Contact 메뉴(지금은 Contact 스크롤만) |
| 연락처 | 이메일 = 메일 앱 | 전화 탭 = 전화 걸기, 메일 탭 = 메일 앱 |
| 접근성 | 썸네일은 버튼(키보드로 열기), alt = 작품명, 팝업 열리면 초점 이동·닫으면 원위치 | 같음 |
| Samsung Galaxy AI | 팝업에서 73초부터 시작(`start`). 구간 반복 전용 JS는 삭제 대상 | — |

---

## 6. 수용 기준

- [ ] 메뉴는 Work · Contact 2개뿐이다.
- [ ] 첫 화면은 Chanel KV + 한 문장뿐이다(버튼·영상 없음). 데스크톱에서 3컷이 잘리지 않고, 문장이 인물·병 라벨과 겹치지 않는다.
- [ ] 작품 영상 ID는 @Logosha_Seoul 채널 영상이다. 예외는 "채널 업로드 대기" 표시된 5편뿐이다.
- [ ] Chanel 카드는 KV 이미지로 보이고, 클릭 시 이미지 확대 팝업이 열린다.
- [ ] 페이지를 열고 끝까지 스크롤해도 YouTube 플레이어가 하나도 로드되지 않는다(작품을 눌렀을 때만).
- [ ] 썸네일·팝업 영상 위에 작품명·크레딧이 겹치지 않는다(재생 아이콘 제외).
- [ ] 작품 36개가 현재 순서대로 모두 보이고, 제목·감독·크레딧이 현재와 같다(표기 통일 제외).
- [ ] 작품 1개 추가 = **작품 목록 파일 한 곳만** 수정 → 목록·필터·브랜드 띠·팝업이 함께 바뀐다.
- [ ] 필터 All 36 / Seoul 11 / Worldwide 23 / Casting 2가 맞다.
- [ ] 페이지에 자체 영상 파일이 없다 — 모든 영상은 `youtube-nocookie.com` 팝업.
- [ ] 팝업을 닫으면 소리가 멈춘다. 키보드로 열기·닫기·이전/다음이 된다.
- [ ] 모바일(390px) 가로 넘침 없음, 전화·메일이 탭으로 열린다. 담당자 정보가 현재와 같다.
- [ ] 브랜드 표시는 이름 글자만.
- [ ] `lang="en"`, title·description·공유 이미지, MereCinema 홈 링크가 있다.
- [ ] 개편 전후 캡처(1440 / 390) 비교 후 보고.
- [ ] 점검 스크립트로 깨진 링크·미사용 코드(구 섹션 CSS·자동 재생 JS·Samsung 구간 반복 JS)·공통 부분 불일치 0건.
- [ ] `docs/`가 공개 주소에서 열리지 않는다.

---

## 7. 확인 필요 사항

없음 (11-30 모두 답변 완료 — A안 확정, 채널 전체 보기 링크 안 둠, 브랜드 채널 5편은 업로드 대기로 유지). 남은 결정은 8장 Programmy 검토 요청 P1~P9.

참고 — 사용자 할 일(질문 아님): 채널 업로드 대기 5편(1-4 표)을 @Logosha_Seoul에 올리면 ID 교체.

---

## 8. Designy에게 / Programmy에게 전달 메모

### Programmy 검토 요청 — **Designy 착수 전 결정 필요(차단 항목)**

| # | 질문 | Planny 의견 |
|---|---|---|
| P1 | **작품 데이터 단일 소스**: 작품 목록 파일(JSON 등) → 빌드 스크립트로 HTML 생성 vs 브라우저 JS로 그리기 | 빌드 생성 권장(JS 없이도 작품 목록·링크 노출 — JS 꺼지면 썸네일이 YouTube 페이지로 연결). MILLEWALLS `tools/build.py`·`check.py` 참고 |
| P2 | **공통 헤더·푸터 단일 소스**: 5개 페이지 모두 손으로 작성, © 문구 3종. `partials/` + 동기화 스크립트로 바꿀지, 이번엔 mcglobal만 할지 | 최소한 푸터는 partials. 다른 페이지 반영 시점은 STATUS에 기록 |
| P3 | **팝업 플레이어**: 클릭 시에만 `youtube-nocookie.com` iframe 생성, 닫으면 제거, 이전/다음, 세로 Shorts, `start` 값, 영상 없는 작품(Chanel)은 같은 팝업에서 이미지 표시. 썸네일 `i.ytimg.com` 직접 사용(maxresdefault 없으면 hqdefault 대체 — maxresdefault가 없으면 회색 120×90 이미지가 와서 단순 오류 처리로는 감지 안 됨, 크기로 판별 필요) vs 빌드 때 받아 두기 | 직접 사용 권장(이미지 파일 최소화) |
| P4 | **로딩 목표·점검**: 첫 화면 이미지 표시 시간, 썸네일 지연 로딩. 점검 스크립트에 "영상 ID가 @Logosha_Seoul 채널인지(oEmbed author_url)·재생 가능한지" 확인 추가 여부 — "채널 업로드 대기" 5편은 경고로만 | 목표치를 수용 기준에 추가 |
| P5 | **저장소 영상 파일 정리**: ~~Land Rover mp4 → YouTube~~ **완료**(11-30 코디네이터: @Logosha_Seoul `MgoVhVhlhmE`로 교체, `videos/2023_LAND ROVER_Range Rover Evoque.mp4` git rm, 미커밋 — 커밋은 사용자 요청 시). 남은 것: `Nature_Water_2K.mp4`(index·films 배경)도 채널로 옮길지. `.gitattributes`는 `*.mov`만 LFS라 mp4가 일반 git 이력에 남음 → 이력 정리(LFS 이전·재작성)와 강제 푸시 위험 판단 | 이후 영상 파일 추가 금지 규칙 우선. 이력 정리는 사용자 확인 후 |
| P6 | **배포 방식과 `docs/` 제외**: remote `github.com/merecinema/mchome`, `.htaccess`(Apache) 있음, GitHub Actions·`.assetsignore` 없음 → 실제 배포 경로 확인 후 `docs/`·`data/`·`tools/` 비공개 처리 | **커밋·푸시 전 필수** |
| P7 | 필터 상태·팝업 작품을 주소에 남길지(공유용 링크) | 선택 |
| P8 | `css/logosha.css` 이름 정리, 자동 재생·Samsung 구간 반복 JS 삭제 | 정리 권장 |
| P9 | **Chanel KV 이미지**: 파일 이름 공백(`Chanel KV 2026.jpg`) 경로 처리(`%20` 인코딩 vs 소문자-하이픈 이름 변경, 다른 참조 없음 확인), 2560×1440·516KB 원본 → 첫 화면·그리드 카드·팝업·og:image 네 곳에 쓰임. 화면 크기별 버전·그리드용 축소본·웹 최적화본(WebP 등) 필요 여부 | 첫 화면은 크기별 버전, 그리드는 축소본 권장 |

### Designy에게
- 원칙: 첫 화면 이미지 위 글자는 한 문장만, 썸네일·영상 위 글자 없음, 텍스트 최소(서비스 3줄, 작품 정보 2줄).
- 결정할 것: 첫 화면 Chanel KV 배치(3컷 전체 보이기, 위아래 검정 여백 활용, 모바일 자르기 — 3-5), 문장 위치(이미지 아래 검정 여백), 헤더 한 줄 소개 제거 여부, 그리드 열 수·간격, Shorts 5편 배치, 팝업 디자인(영상·이미지 공용), Chanel 카드 아이콘, 브랜드 이름 띠.
- 기존 톤(검정 배경, Inter, 흰 글자) 유지 여부는 Designy 판단. 시안도 P1·P2 공통 구조 사용.

### 추가 제안 (요청 범위 밖)
- 촬영 지역 지도(해외 15개 지역).
- index.html "Commercial" 링크를 같은 탭으로.


> **11-30 코디네이터 메모:** 사용자가 Samsung Members(uS5Sgbis560), Ultra Unfold Subway(Qn8l7pon2gg)·Drive by(7MuGucq3U4g)·Rooftop(rXKxNJEAdjI)를 @Logosha_Seoul에 업로드 — 교체는 Programmy 구조 작업에서 반영. Galaxy S24 One UI 6(v2KVHkaKhfE)만 브랜드 영상 유지.
→ 반영 완료(Programmy 11-30): 4편 모두 oEmbed 작성자 LogosHA(@Logosha_Seoul) 확인, `data/works.json`·현재 mcglobal.html 교체, 업로드 대기 표시 해제.

---

## Programmy 결정 (2026-11-30)

**사람용 3줄 요약**
1. 작품 36개는 이제 `data/works.json` 한 파일이 원본이고, `python3 tools/build.py`가 페이지를 만든다(지금은 기존 화면 그대로 — 캡처 1440·390 전 페이지 픽셀 동일 확인).
2. 사이트는 Cloudflare Pages가 저장소 전체를 그대로 공개하는 방식이라, `docs/`·`data/`·`tools/` 등을 404로 막는 설정을 넣었다. **푸시 후 `python3 tools/check.py --live`로 404 확인되기 전까지 docs/는 커밋하지 않는다.**
3. 사용자 확인 필요: Nature_Water 영상(15MB) 처리, 저장소 옛 영상 이력(592MB) 정리 여부, 없는 주소 처리(지금은 200 + 홈 화면).

### 배포 경로 확인 결과 (P6)
| 확인 | 결과 |
|---|---|
| 배포 방식 | **Cloudflare Pages**, 프로젝트 `mchome`(GitHub 커밋 체크 "Cloudflare Pages", 미리보기 `*.mchome-9rf.pages.dev`). `main` 푸시 → 저장소 루트 그대로 배포(빌드 명령 없음) |
| 근거 | 응답 `server: cloudflare`, `.html` → 확장자 없는 주소 308, 공개 HTML = 로컬 HEAD(Cloudflare 이메일 난독화만 다름) |
| `.htaccess` | **쓰이지 않음**(Apache 아님). 파일 자체가 공개 다운로드됨 → 차단 목록에 넣음(캐시·보안 헤더 설정은 원래부터 효과 없음) |
| 없는 주소 | 200 + index.html(Pages 기본: 루트에 404.html이 없으면 SPA처럼 홈을 돌려줌) |
| 지금 docs/ | 저장소에 없음(미추적) → 공개 안 됨. `/docs/…` 200은 홈 화면 대체 응답 |
| 차단 방법 | Pages는 업로드 제외 기능이 없음 → `_routes.json`(이 경로만 함수 실행) + `functions/_middleware.js`(404, `X-MC-Blocked: 1`, noindex). 대상: `/docs` `/data` `/tools` `/partials` `/functions` `/.claude` `/README.md` `/.htaccess` `/.gitignore` `/.gitattributes`. 다른 요청은 함수 호출 없음(무료 한도 영향 없음). 함수 안에서도 목록을 다시 확인해 목록 밖이면 통과(설정 실수로 사이트 전체가 막히지 않게) |
| 검증 | 로컬에서 Pages 함수 실행 도구(wrangler)가 없어 **공개 주소 확인은 푸시 후**. `check.py --live`가 차단 10개 경로 404 + 공개 5페이지 200을 확인(현재 기준값: 차단 경로 200 = 아직 미배포). `.claude/`는 `.gitignore` |

### P1~P9 결정
| # | 결정 | 이유 |
|---|---|---|
| P1 작품 데이터 | **`data/works.json` → `tools/build.py`가 정적 HTML 생성**(표시 주석 `<!-- @works 템플릿 -->`). 브라우저 JS 그리기는 채택 안 함 | JS 없이도 목록·링크가 HTML에 있음(검색·공유 미리보기), 표준 라이브러리만, 결과 HTML을 그대로 커밋 → 배포에 빌드 단계 불필요. 지금은 `legacy` 템플릿이 현재 화면을 그대로 재현(마크업 비교: 주석 외 동일), 개편 때 템플릿만 `grid`로 교체 |
| | 필드: `id`(선택, 기본=YouTube ID — 공유 앵커용, 바뀌지 않음) · `title` · `brand` · `note` · `credits` · `location` · `category` · `format` · `youtube` · `pending` · `start` · `thumb` · `hero` | 기획서 4-2 그대로. `credits`와 `location`을 분리(Shinsegae는 "TFP & Watchmen" / "Poland & Swiss"). 현재 화면 표기 그대로 옮김 — **표기 통일(Keystone Films·Galaxy S25·Wonyoung)은 개편 반영 때 데이터에서 한 번에** |
| | 팝업용 정보는 build가 카드의 `data-*` 속성으로 넣음 → `data/`는 비공개 유지, 추가 요청 없음 | |
| P2 공통 부분 | **5페이지 모두 지금 전환**, 단 실제로 같은 것만: `partials/head.html`(charset·viewport·파비콘, scenaverse 제외 4페이지), `partials/copyright.html`(films·mcglobal·scenaverse). 헤더는 페이지마다 디자인이 달라 공용화하지 않음 | 복사본이 생기는 곳만 단일 소스. © 문구는 `© 2026 MereCinema, Inc. All rights reserved.`로 통일 → **scenaverse만 ", Inc." 추가**(비밀번호 화면 뒤라 기본 캡처엔 안 보임). 파비콘 `sizes="16x16"` 제거(표시 영향 없음). 회사 주소(index 푸터·films Contact, 형식이 다름)는 다음에 `partials/company.json` 후보 |
| P3 팝업·썸네일 | 아래 "팝업·필터 기술 방식" | |
| P4 로딩·점검 | 목표: 페이지 열 때 YouTube 요청 0건(iframe·iframe_api 없음), 첫 화면 KV 표시 2.5초 이내(휴대폰 4G 기준 Lighthouse LCP), 스크롤 전 전송량 1MB 이하. 점검: `check.py`(오프라인, 캐시 기준 채널·공개 여부) + `check.py --youtube`(전체 재확인). 다른 채널 = 오류, `pending` = 경고 | 수용 기준에 추가 제안 |
| P5 영상 파일 | 이후 영상 파일 추가 금지(`check.py` 오류: `videos/`는 `Nature_Water_2K.mp4`만). Nature_Water·이력 정리는 **결정만, 변경 안 함 — 사용자 확인** | 아래 "사용자 확인 필요" |
| P6 배포·docs | 위 표 | |
| P7 주소 공유 | 필터 상태는 주소에 안 남김. 작품마다 `id="w-<id>"` 앵커 → `mcglobal#w-uS5Sgbis560` 공유 시 그 카드로 스크롤(JS 없이 동작), 팝업 자동으로 열지 않음 | "페이지 열 때 플레이어 0개" 원칙 유지 |
| P8 정리 | `css/logosha.css` → **`css/mcglobal.css` 이름 변경 완료**. 자동 재생·Samsung 구간 반복·Vimeo JS는 개편 구현 때 삭제(지금 지우면 현재 화면 동작이 바뀜) | |
| P9 Chanel KV | `images/Chanel KV 2026.jpg` → **`images/chanel-kv-2026.jpg`**(이름 변경, 다른 참조 없음). 원본 2560×1440·504KB가 가장 큰 웹용 버전을 겸함(별도 원본 보관 안 함 — git 이력에 있음). 축소본 `-1280.jpg`(151KB)·`-640.jpg`(47KB)를 build가 생성(sips, JPEG 80). WebP 안 씀(이 Mac sips가 WebP 저장 불가, JPEG로 충분) | 첫 화면 `srcset` 640/1280/2560, 그리드 카드 640(2배 화면 1280), 팝업 2560, og:image 1280 |
| 캐시 | CSS·JS `?v=`는 build가 **파일 내용 해시 8자리**로 자동(손으로 올리지 않음). 응답 캐시는 Pages 기본 유지(HTML 0초, 그 밖 4시간 + 재검증). 이미지는 바꿀 때 파일 이름을 바꿈 | `_headers` 긴 캐시는 효과 대비 위험(해시 없는 scenaverse 자원) — 보류 |

### 팝업·필터 기술 방식 (P3, 개편 구현 때 적용 — Designy는 모양만 정하면 됨)
| 항목 | 방식 |
|---|---|
| 카드 | `<a href="https://www.youtube.com/watch?v=ID">` + `data-*`(제목·감독·크레딧·지역·형식·start). JS 없으면 YouTube로 이동, JS 있으면 팝업. Chanel 카드는 `href`=KV 이미지 |
| 썸네일 | `i.ytimg.com` 직접 사용. maxres 유무는 build가 미리 확인해 캐시(`data/youtube.json`)에 기록 → 있으면 `maxresdefault.jpg`, 없으면 `hqdefault.jpg`(현재 없음: Nike SNKRS 2편). `loading="lazy"`·`width/height` 지정. 새 ID가 캐시에 없을 때만 브라우저에서 120px 회색 이미지 감지 후 hq로 교체 |
| 팝업 | 기본 `<dialog>` + `showModal()`(초점 가두기·Esc·배경 비활성 기본 제공). 열 때 iframe 생성 `https://www.youtube-nocookie.com/embed/ID?autoplay=1&rel=0&playsinline=1&start=N`, 닫을 때 iframe 제거(소리 정지), 초점은 누른 카드로 복귀. ←/→ 키·버튼 = 현재 필터 결과 안에서 앞뒤. Chanel = 같은 틀에 `<img>`(srcset) |
| 세로 영상 | `format: "vertical"` 5편 → 팝업에 세로(9:16) 플레이어 클래스. 그리드 썸네일은 YouTube 썸네일이 가로 이미지라 비율 처리 필요(Designy) |
| 필터 | `<button aria-pressed>` 4개(개수는 build가 넣음), 카드에 `hidden` 토글. JS 없으면 필터 버튼 숨김·전체 표시 |
| YouTube API | iframe_api 스크립트 안 씀(start는 주소 값으로 충분) |

### 바뀐 파일 구조
`data/works.json`(원본) · `data/youtube.json`(자동 캐시) · `partials/head.html` · `partials/copyright.html` · `tools/build.py` · `tools/check.py` · `functions/_middleware.js` · `_routes.json` · `README.md` · `css/mcglobal.css`(이름 변경) · `images/chanel-kv-2026*.jpg`(이름 변경 + 축소본 2) · 5개 페이지에 표시 주석 · `videos/.DS_Store` 추적 해제 · `.gitignore`(`.claude/`·`__pycache__`)

### 검증
- 캡처(1440·390, 5페이지 10장): 변경 전 사본과 **10장 모두 픽셀 동일**(외부 iframe은 자리만 두고 숨김, 영상 첫 프레임 고정 — 같은 조건 두 번 캡처도 동일 확인).
- 마크업 비교(`--same-dom`): 차이는 파비콘 `sizes` 제거, CSS·이미지 이름, scenaverse © ", Inc."뿐. 36개 작품 섹션은 주석 외 동일. 이후 사용자 요청 4편 ID 교체 반영.
- `build.py --check` 0건, `check.py` 오류 0건(경고 7: 업로드 대기 1편, 파일 이름 공백 2, 축소본 2(개편용), 미사용 `favicon_HA.svg`, scenaverse 미사용 CSS 14개 — 별도 앱이라 보류).
- YouTube 35편: 34편 @Logosha_Seoul, 1편(S24 One UI 6) Samsung UK — 업로드 대기. 모두 oEmbed 200(공개·삽입 가능).
- **미확인:** 공개 주소 404 차단(푸시 후 `check.py --live`), Pages 함수 실제 동작.

### 사용자 확인 필요
1. **Nature_Water_2K.mp4**(15MB, index·films 배경 자동 재생): (a) 그대로 둠(권장 — 배경 반복 영상은 YouTube로 대체가 어려움: 로고·컨트롤·광고 노출) / (b) 1080p로 다시 압축해 5MB 안팎 + 첫 프레임 이미지(이 Mac에 ffmpeg 없음, 설치 필요) / (c) YouTube로 이동.
2. **저장소 옛 영상 이력**: `.git` 592MB(삭제한 Land Rover·Boucheron·Nike mp4가 이력에 남음). 정리하려면 이력 재작성 + 강제 푸시가 필요해 위험 — 권장: 그대로 둠.
3. **없는 주소 처리**: 지금은 200 + 홈 화면(검색엔진에 "가짜 페이지"로 보일 수 있음). 루트에 `404.html`을 두면 404로 바뀜 — 만들지 여부(만들면 Designy 간단 디자인).
4. 미사용 `images/favicon_HA.svg` 삭제 여부(지금 어느 페이지도 안 씀).

### Designy에게
- 시안도 같은 구조 사용: 작품 데이터는 `data/works.json`, 카드·팝업 마크업은 build 템플릿이 만듦 → 시안에서는 **카드 1개·팝업 1개·필터 모양**만 정하면 된다. 클래스 이름은 Programmy가 템플릿에 맞춰 정함.
- **세로 영상(쇼츠) 5편**(Bespoke AI Jet Ultra ×2, Ultra Unfolds ×3): 그리드 썸네일과 팝업 모두 세로 비율 처리 필요 — 그리드에서 따로 한 줄로 모을지/같은 칸에 넣을지, 팝업 세로 플레이어 크기.
- 썸네일: 2편(Nike SNKRS ×2)은 YouTube 고화질 썸네일이 없어 480×360(위아래 검은 띠 포함)을 16:9로 잘라 씀 — 카드 크기를 너무 크게 잡지 않기.
- Chanel KV 크기별 파일: 640 / 1280 / 2560px 준비됨.
- 수정 경로: CSS는 `css/mcglobal.css`(이름 변경됨).

> **11-30 코디네이터 메모:** 사용자 요청으로 Contact 카드 아래에 사무실 사진 3장(Office01~03, 축소본 800/1600px, 4:3, 모바일 1열)을 현재 페이지에 추가함 — 개편 디자인의 Contact 섹션에도 포함할 것.
