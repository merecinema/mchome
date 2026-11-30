# MC Global 페이지 전면 개편
상태: **디자인완료** (기획완료 → 공통 구조 결정완료(Programmy) → 디자인완료(Designy, 11-30 — 맨 끝 "디자인 명세 (Designy)") → (Programmy 구현 대기, 확인 필요 3건 답변 후)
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
- 2026-11-30 (Designy): 디자인 명세 추가(맨 끝) + 시안 `docs/mockup/mcglobal-redesign.html`. 확인 필요 3건.
- 2026-11-30 (6차): 사용자 확정 — 첫 화면 이미지 = **`images/Chanel KV 2026.jpg`**(2560×1440, Dior 권장 철회, 3-5), 작품 영역 **A안(썸네일 그리드)** 확정, 채널 전체 보기 링크 **안 둠**. 코디네이터가 우리 채널 영상으로 교체: Boucheron Quatre `pcWv_CU1_hA` → `rQzyPnRnaFA`, S25 Ultra BTS `sGZrq4EjhEY` → `W9T9iw152t0`. 남은 5편은 브랜드 영상 유지 + **채널 업로드 대기**(1-4). 확인 필요 사항 없음.
- 2026-11-30 (Designy 검수): 휴대폰 Contact 줄 간격 수정 — 라벨이 세로 배치에서 78px 높이가 되던 문제·링크 44px 줄 높이 제거, 라벨-값 4px / 항목 16px, 터치 44px은 링크 확장 영역으로(2-8, 시안 반영).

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
│ WORK   [All] [Seoul] [Worldwide] [Casting]         │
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
│ [All] [Seoul] [Worldwide] [Casting]  ← 헤더 아래 고정 │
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
| 서비스 1 | **Seoul Production Service** — Crew, locations, permits and logistics for international shoots in South Korea. |
| 서비스 2 | **Global Line Production** — Line producing for Korean brands and agencies shooting abroad — budget, schedule and crew, with trusted local partners. (11-30 사용자 확정, 마케티 추천안. 이전: Global Shoot Coordination) |
| 서비스 3 | **Korean Talent Casting** — Korean cast for productions shooting anywhere in the world. |
| 필터 | All · Seoul · Worldwide · Casting (개수 표시 안 함 — 사용자 11-30) |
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
| 필터 | 즉시 전환, 개수 표시 안 함 | 가로 스크롤 칩 |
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
- [ ] 필터 4개(All·Seoul·Worldwide·Casting)에 숫자가 없다. 작품 38편(Seoul 12·Worldwide 24·Casting 2)이 맞게 걸러진다.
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
| 필터 | `<button aria-pressed>` 4개(개수 표시 없음), 카드에 `hidden` 토글. JS 없으면 필터 버튼 숨김·전체 표시 |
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

---

## 디자인 명세 (Designy)

작성: Designy, 2026-11-30 · 시안: **`docs/mockup/mcglobal-redesign.html`** (브라우저로 열기 → 오른쪽 아래 "휴대폰 390px로 보기" 버튼으로 모바일 확인. 영상 재생까지 보려면 MChome 폴더에서 `python3 -m http.server 8000` 후 `http://localhost:8000/docs/mockup/mcglobal-redesign.html` — 파일을 직접 열면 YouTube가 재생을 막을 수 있음)
상태: 디자인 명세는 **문서·시안에만 있음** — 사이트(mcglobal.html·css)는 아직 그대로. Programmy 구현 때 반영.

### 한 쪽 요약 (사람용)

**한 줄로:** 지금의 검정 바탕·흰 글자·굵은 대문자 톤은 그대로 두고, 글자는 사진·영상 **밖**에만, 장식은 거의 없이 작품 썸네일이 주인공이 되게 했습니다.

| 부분 | 이렇게 보입니다 |
|---|---|
| 헤더 | 왼쪽 MC GLOBAL, 오른쪽 WORK · CONTACT. **휴대폰도 햄버거(☰) 없이 두 단어를 그대로** 보여 줌(메뉴가 2개뿐이라 숨길 이유 없음). 헤더의 소개 문장은 첫 화면으로 옮김 |
| 첫 화면 | Chanel KV에서 위아래 검정 띠를 잘라내고 **3컷 사진만** 화면 폭 가득. 사진 **아래** 검정 바탕에 소개 문장 한 줄(가운데). 휴대폰은 **가운데 컷(향수병 클로즈업)만** 크게 |
| 서비스 | 작은 굵은 대문자 이름 + 한 줄 설명 × 3. PC는 가로 3칸, 휴대폰은 세로 |
| 작품 | 큰 제목 WORK + 오른쪽에 필터 4개(알약 모양, 누른 것만 흰 바탕). PC·태블릿 3열, 휴대폰·작은 태블릿 2열. 썸네일 아래에 제목(최대 2줄) · 지역 · 감독 |
| 쇼츠 5편 | **다른 카드와 같은 16:9 칸**에 그대로 둠. YouTube가 세로 영상 썸네일을 "가운데 세로 화면 + 양옆 흐린 배경"으로 이미 만들어 줘서 따로 손댈 필요 없음(직접 확인). 누르면 팝업은 **세로 플레이어** |
| 썸네일 위 | 글자 없음. 왼쪽 아래 작은 동그라미 아이콘 하나만(▶ 재생 / Chanel은 ⤢ 확대) |
| 팝업 | 화면을 거의 검게 덮고 가운데 영상. 영상 **아래**에 제목·감독·크레딧·지역, 오른쪽에 "3 / 36". 오른쪽 위 ✕, 양옆 ‹ › 화살표. 휴대폰은 전체 화면, 화살표는 아래쪽 |
| 브랜드 띠 | 살짝 밝은 검정 띠 위에 "Brands we've worked with" + 브랜드 16개 이름을 점(·)으로 이어 가운데 정렬. 움직이지 않음 |
| Contact | 큰 제목 CONTACT(WORK와 같은 모양) → 담당자 카드 2개(살짝 밝은 검정 바탕, 선 없음) → 사무실 사진 3장 → 아랫줄에 MereCinema 홈 링크와 © |
| 움직임 | 마우스를 올리면 썸네일이 살짝 밝아지고 3% 커짐. 필터를 누르면 0.2초 흐릿하게 나타남. 팝업 열 때 0.2초. "움직임 줄이기" 설정이면 전부 꺼짐 |
| 선·테두리 | **강조선 없음.** 선은 필터 버튼의 1px 회색 테두리(사방 같음)뿐. 구분은 간격과 배경 밝기 차이로 |

**확인 필요 3건(아래 8장):** ① 휴대폰 첫 화면 가운데 컷만(기본) ② 쇼츠도 같은 16:9 칸(기본) ③ 브랜드 띠 제목 문구 표시(기본).

---

### 금지 스타일 (다시 적음 — 검수 때 가장 먼저 확인)
- 박스·카드·안내·인용·표 행·메뉴 활성 상태·목록 항목 **어디에도 강조선(엣지) 금지 — 위·아래·왼쪽·오른쪽 모든 방향.** `border-top/bottom/left/right`·`border-inline-*`·`border-block-*` 2px 이상, `box-shadow: inset` 2px 이상 모두 금지.
- 테두리가 필요하면 **1px 회색 한 가지 굵기, 사방 동일**(이 페이지에서는 필터 칩만). 강조·구분은 배경색·굵은 글자·아이콘으로.
- 필터 활성 = **흰 바탕 + 검정 글자**(밑줄·아래선 아님). 메뉴 현재 위치 표시 없음.
- 지금 CSS에서 개편 때 함께 없어지는 선: `.contact-card:not(:first-child)::before`(담당자 사이 1px 세로선 → 간격으로 대체), `.contact-footer { border-top: 1px }`(→ 간격으로 대체), `.lazy-video::after` 스피너(`border-top-color` — 자동 재생 삭제와 함께 제거).
- 예외 1개: 키보드 포커스 링 `outline: 2px solid #fff`(사방 같음, Tab으로 이동할 때만 보임). 접근성 필수라 유지 — 강조선이 아니라 상태 표시.

### 1. 기준 토큰

`css/mcglobal.css` 맨 위 `:root`에 둔다. 이름은 `films.css`(`--color-*`)와 같은 계열.

**1-1. 색** (현재 톤 유지 — 검정 바탕, 흰 글자. 포인트 색 없음)

| 토큰 | 값 | 근거·쓰임 | 검정 위 대비 |
|---|---|---|---|
| `--c-bg` | `#000` | 현재 body | — |
| `--c-surface` | `#0a0a0a` | films.css `--color-black-alt` 재사용. 브랜드 띠·담당자 카드 바탕 | — |
| `--c-thumb` | `#111` | 썸네일 로딩 전 자리 | — |
| `--c-text` | `#fff` | 제목·본문 | 21:1 |
| `--c-text-80` | `rgba(255,255,255,.8)` | 서비스 설명, 브랜드 이름, 팝업 감독 줄(현재 `.nav-description`·films `--color-white-80`) | 13:1 |
| `--c-text-60` | `rgba(255,255,255,.6)` | 카드 지역·감독, 팝업 크레딧(현재 `.contact-role`) | 7.4:1 |
| `--c-text-50` | `rgba(255,255,255,.5)` | 라벨·©·개수 — **글자 최저 밝기**(이보다 흐리게 쓰지 않음) | 5.3:1 |
| `--c-line` | `rgba(255,255,255,.2)` | 필터 칩 1px 테두리만 | — |
| `--c-backdrop` | `rgba(0,0,0,.92)` | 팝업 뒤 어둡게(거의 검정 — 극장 느낌, 뒤 썸네일이 비쳐 산만하지 않게) | — |

**1-2. 글꼴** — 본문 `Inter`(현재), 로고만 `Helvetica Neue` 700(현재 그대로). Google Fonts 요청 굵기를 `300;400;500;600`으로 줄임(700·900 안 씀 — 전송량 절약).

| 쓰임 | 크기 (PC → 휴대폰) | 굵기 | 자간 | 행간 | 대소문자 |
|---|---|---|---|---|---|
| 로고 MC GLOBAL | 24px → 20px | 700 (Helvetica Neue) | .03em | 1 | 원문 |
| 메뉴 | 14px → 12px | 500 | .1em | 1 | 대문자(현재 그대로) |
| 첫 화면 문장 (`h1`) | `clamp(20px, 2.2vw, 32px)` | 400 | -.02em | 1.3 | 원문 |
| 섹션 제목 WORK·CONTACT (`h2`) | `clamp(32px, 3.5vw, 48px)` | 600 | -.02em | 1 | 대문자 |
| 서비스 이름 | 13px | 600 | .1em | 1.4 | 대문자 |
| 서비스 설명 | 15px | 300 | 0 | 1.6 | 원문 |
| 필터 칩 | 13px → 12px (개수는 400, `--c-text-50`) | 500 | .08em | 1 | 대문자 |
| 카드 제목 | 15px → 13px, **최대 2줄**(넘치면 …) | 600 | -.01em | 1.35 | 원문(데이터 표기 그대로) |
| 카드 지역(캡션) | 11px → 10px | 500 | .08em | 1.4 | 대문자 |
| 카드 감독 줄 | 13px, 1줄(넘치면 …) · **휴대폰 숨김** | 400 | 0 | 1.5 | 원문 |
| 브랜드 이름 띠 | 15px → 12px | 500 | .12em | 1.6 | 대문자 |
| 담당자 이름 | `clamp(24px, 2.4vw, 32px)` | 600 | -.01em | 1.2 | 원문 |
| 담당자 라벨 / 값 | 12px 500 대문자 `--c-text-50` / 16px 300 | — | .08em / 0 | 1.9 | — |
| 팝업 제목 / 감독 / 크레딧 / 지역 | 18 / 14 / 13 / 11px | 600 / 400 / 400 / 500 | -.01em / 0 / 0 / .08em | 1.3~1.5 | 지역만 대문자 |
| © · 푸터 문장 | 13px | 300 | 0 | 1.6 | 원문 |

새 값 이유: 현재 페이지는 "작품 1개 = 화면 1개"라 제목이 40px였지만, 그리드 카드에서는 3열 폭(약 440px)에 맞춰 15px로 줄임. 섹션 제목은 지금 CONTACT(가는 200, 최대 128px)와 작품 제목(굵은 600)이 서로 달라 **굵은 600 대문자 하나로 통일**("Inter 굵은 대문자" 현재 톤).

**1-3. 간격** — 8px 단위(4px 보조): 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96.

| 토큰 | PC (>1024) | 태블릿 (769~1024) | 휴대폰 (≤768) | 근거 |
|---|---|---|---|---|
| `--container` | 1400px | 1400px | — | 현재 `.nav-container` |
| `--pad` (좌우 여백) | 32px | 32px | 16px | 현재 `nav { padding: 0 2rem }` / 768 이하 1rem |
| `--nav-h` | 80px | 80px | **64px** | 현재 80. 휴대폰은 첫 화면 사진을 위해 16px 줄임 |
| `--gap-x` / `--gap-y` (그리드) | 24 / 40px | 16 / 32px | 12 / 28px | 카드 아래 글자 2~3줄이 있어 세로 간격을 더 줌 |
| `--section-y` (섹션 위아래) | 96px | 96px | 64px | 현재 contact 6rem/4rem |

**1-4. 브레이크포인트** — 현재 값 그대로 `1024px`·`768px`(max-width). 첫 화면 자르기에만 `480px` 추가(films.css에 이미 있는 값).

**1-5. 모서리·그림자** — 모서리 0(사진·카드·팝업 모두 각진 그대로, 현재 톤). 예외: 필터 칩 `999px`(알약 — 버튼임을 알아보게), 아이콘 원·팝업 버튼 원 `50%`. **그림자 없음.**

**1-6. 호버·포커스 공통**
- 링크 글자 호버: 메뉴 = `#999`(현재 그대로), 연락처·푸터 링크 = 밑줄 1px(`text-underline-offset: 4px`) — 글자 장식이라 박스 선 아님.
- 포커스: `:focus-visible { outline: 2px solid #fff; outline-offset: 3px }`(카드는 offset 4px). 마우스 클릭 때는 안 보임.
- 이징 `--ease: cubic-bezier(.2,.6,.2,1)`.

### 2. 섹션별 레이아웃

**화면 그림 — 데스크톱 1440×900**
```
┌──────────────────────────────────────────────────────────────────────┐
│ MC GLOBAL                                              WORK   CONTACT │ 80px, 투명 → 스크롤 50px 후 검정 90%
├──────────────────────────────────────────────────────────────────────┤
│┌────────────────────┬────────────────────┬──────────────────────────┐│
││  컷1 (의자, 컬러)   │  컷2 (향수병 클로즈업) │  컷3 (흑백)               ││ 1440×600 (2.4:1)
││                    │                    │                          ││ 위아래 검정 띠는 잘라냄
│└────────────────────┴────────────────────┴──────────────────────────┘│
│                                                                      │ 48px
│        Seoul-Based Production Service, Driving Global Campaigns.     │ h1, 가운데
│                                                                      │ 64px
│  SEOUL PRODUCTION SERVICE   GLOBAL SHOOT COORDINATION  KOREAN TALENT… │ 13px 굵은 대문자
│  Crew, locations, permits…  Connecting Korean brands…  Korean cast…   │ 15px 가는 글씨
├ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ (선 없음, 96px 간격) ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┤
│  WORK                        (All 36) (Seoul 11) (Worldwide 23) (Casting 2)│
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐                    │
│  │ Chanel KV    │ │ YouTube 썸네일 │ │              │  16:9, 약 443px 폭   │
│  │(⤢)           │ │(▶)           │ │(▶)           │                    │
│  └──────────────┘ └──────────────┘ └──────────────┘                    │
│  JUNGKOOK x CHANEL BEAUTY  RANGE ROVER - EVOQUE  HERMÈS TWILLY - EAU…  │ 15px 600, 2줄까지
│  SEOUL                     SEOUL                 SEOUL                 │ 11px 대문자
│                            Directed by Boo GEORGE Directed by Arnaud…  │ 13px
│  … 12줄 (쇼츠 5편도 같은 16:9 칸, 순서 그대로 맨 끝) …                     │
├──────────────────────────────────────────────────────────────────────┤ #0a0a0a 띠
│                    BRANDS WE'VE WORKED WITH                          │
│   CHANEL · LAND ROVER · HERMÈS · BOUCHERON · RALPH LAUREN · DIOR · COS │
│   · NIKE · BUDWEISER · SAMSUNG · CENTRUM · SHINSEGAE · KIA · SAMYANG …│
├──────────────────────────────────────────────────────────────────────┤
│  CONTACT                                                             │
│  ┌──────────────────────────────┐ ┌──────────────────────────────┐  │ #0a0a0a, 선 없음
│  │ Logos HA                      │ │ K. Jonathan PARK              │  │
│  │ Executive Producer            │ │ Executive Producer            │  │
│  │ LANGUAGES  Korean / English / │ │ LANGUAGES  Korean / English   │  │
│  │ MOB.       +82 10 3782 7769   │ │ MOB.       +82 10 6742 1195 / │  │
│  │ EMAIL      logos.ha37@gmail…  │ │ EMAIL      k.jonathan.park@…  │  │
│  └──────────────────────────────┘ └──────────────────────────────┘  │
│  [사무실 1 4:3]   [사무실 2 4:3]   [사무실 3 4:3]                        │
│  MC Global is the commercial production service of MereCinema, Inc.  © 2026 MereCinema, Inc. …│
└──────────────────────────────────────────────────────────────────────┘
```

**화면 그림 — 휴대폰 390×844**
```
┌──────────────────────────┐
│ MC GLOBAL    WORK CONTACT│ 64px, ☰ 없음
├──────────────────────────┤
│┌────────────────────────┐│
││                        ││
││  가운데 컷만            ││ 390×490 (425:534)
││  (향수병 클로즈업)       ││
││                        ││
│└────────────────────────┘│
│ Seoul-Based Production   │ h1 20px, 왼쪽 정렬
│ Service, Driving Global  │
│ Campaigns.               │
│ SEOUL PRODUCTION SERVICE │ 서비스 세로 3개
│ Crew, locations, …       │
│ …                        │
│ WORK                     │
│ (All 36)(Seoul 11)(World…│ → 가로로 밀어서 보기
│ ┌──────────┐┌──────────┐ │ 2열, 카드 폭 약 173px
│ │   (▶)    ││   (▶)    │ │
│ └──────────┘└──────────┘ │
│ RANGE ROVER  HERMÈS TWIL…│ 13px 2줄까지
│ SEOUL        SEOUL       │ 10px (감독 줄 숨김)
│ …                        │
│ BRANDS WE'VE WORKED WITH │
│ CHANEL · LAND ROVER · …  │
│ CONTACT                  │
│ [Logos HA 카드]           │ 1열, 전화·메일 줄 높이 44px
│ [K. Jonathan PARK 카드]   │
│ [사무실 1] [2] [3] 세로    │
│ MC Global is … / ©       │
└──────────────────────────┘
```

**2-1. 헤더 (`#navbar`)**
- 현재 구조·동작 유지: 고정, 높이 80px(휴대폰 64px), 투명 → 스크롤 50px 후 `rgba(0,0,0,.9)` + `blur(10px)`.
- 왼쪽 로고(누르면 맨 위), 오른쪽 `WORK` `CONTACT`(간격 40px, 휴대폰 20px). 각 링크 높이 44px(터치 영역).
- **삭제:** `.nav-description`(문장은 첫 화면 `h1`로 이동 — 중복 방지), `.mobile-menu-button`(☰). 휴대폰도 두 단어를 그대로 표시 — 390px에서 로고(약 120px) + 메뉴(약 130px)가 여유 있게 들어감. 메뉴 2개를 햄버거로 숨기면 한 번 더 눌러야 해서 손해.
- 섹션 이동 시 제목이 헤더에 가리지 않게 `#work`·`#contact`·카드 앵커(`#w-<id>`)에 `scroll-margin-top: var(--nav-h)`.

**2-2. 첫 화면 (`#intro`)**
- KV 이미지 구성(1280 축소본에서 측정): 전체 1280×720 중 **위 0~93px·아래 627~720px가 검정 띠**, 사진 영역 1280×534 = **약 2.4:1**. 3컷 폭 427 / 425 / 428px.
- **PC·태블릿(>480px):** 사진 상자 `aspect-ratio: 2.4 / 1`, `object-fit: cover` → 이미지 속 검정 띠만 잘려 3컷이 빠짐없이 화면 폭 가득. 상자는 헤더 아래에서 시작(`padding-top: var(--nav-h)`) → 헤더가 사진을 덮지 않음.
  - 낮은 화면 대비: 상자 폭 = `min(100%, (100svh − nav − 160px) × 2.4)`, 가운데 정렬. 노트북 1440×800에서도 문장이 첫 화면 안에 보임(남는 양옆은 검정).
  - 이유: 이미지 속 검정 띠 위에 글자를 얹으면 "이미지 위 글자"가 되고 화면 크기에 따라 사진과 겹칠 위험 → 띠를 잘라내고 문장은 **진짜 페이지 배경**에 둠. 띠의 검정이 `#000`이 아니어도 경계가 안 생김.
  - Programmy 참고: 띠 위치는 2560 원본에서 다시 재서 비율이 2.4에서 크게 다르면(±0.02 이상) 값 조정.
- **문장 (`h1`):** 사진 바로 아래, 위 48px·아래 64px(휴대폰 24/40px), 가운데 정렬(≤480px 왼쪽 정렬 — 3줄로 꺾이면 왼쪽이 읽기 쉬움). 사진 위에는 글자 0개.
- **휴대폰(≤480px):** **가운데 컷만** 보여 줌 — 상자 `aspect-ratio: 425 / 534`(약 4:5), 이미지 폭 301.2%를 가운데 정렬(시안 CSS 참고). 390px에서 390×490 → 헤더·문장까지 한 화면(약 700px)에 들어감. 3컷 전체를 그대로 줄이면 390×163으로 인물이 손톱만 해짐.
  - 대안(Programmy 판단): CSS 대신 가운데 컷만 잘라 낸 파일(`chanel-kv-2026-center-800.jpg`, 원본에서 가운데 850×1068을 `sips -c`로 자르면 정확히 가운데 컷)을 `<picture>`로 — 휴대폰 전송량이 더 작음. 어느 쪽이든 보이는 결과는 같아야 함.
- 이미지 `alt`: "JUNGKOOK x CHANEL BEAUTY — shot in Seoul"(기획 4-1).

**2-3. 서비스 (`#services`)**
- 첫 화면 문장 바로 아래(위 32px, 아래 96px). 제목 없음.
- PC(>1024): 3칸 같은 폭, 칸 사이 48px, 설명 최대 36자 폭. ≤1024: 1칸 세로 3개, 사이 24px.
- 선·번호·아이콘 없음. 이름(13px 굵은 대문자) + 설명(15px 가는 글씨)만.

**2-4. 필터 바**
- `WORK` 제목과 같은 줄 오른쪽(아래끝 맞춤), 아래 32px 뒤 그리드. ≤768: 제목 아래 줄, 가로 스크롤(스크롤바 숨김, 화면 끝까지 밀리게 좌우 여백 상쇄).
- 칩: 높이 44px, 좌우 18px(휴대폰 14px), 칩 사이 8px. 글자 "SEOUL" + 개수 "11"(옅게).
- 상태: 기본 = 투명 + 1px `--c-line` 테두리(사방) + `--c-text-80` 글자 / 호버 = 글자 흰색, 테두리 `rgba(255,255,255,.5)` / **선택(`aria-pressed="true"`) = 흰 바탕 + 검정 글자**(개수 `rgba(0,0,0,.6)`) / 포커스 = 1-6.
- JS가 꺼지면 필터 바 숨김(Programmy P3) — 제목 WORK만 남음.

**2-5. 작품 그리드** — 열 수

| 화면 폭 | 열 | 카드 폭(대략) | 간격 가로/세로 |
|---|---|---|---|
| 1440 | 3 | 443px | 24 / 40 |
| 1024 | 3 | 304px | 16 / 32 |
| 768 | 2 | 360px | 12 / 28 |
| 390 | 2 | 173px | 12 / 28 |

- 1400px 이상 넓은 화면도 컨테이너가 1400에서 멈춰 카드는 **최대 약 445px**. Nike SNKRS 2편(480×360 저해상도 → 16:9로 잘라 480×270)이 1배 화면에서 거의 원래 크기라 흐림이 티 나지 않음. 1열로 크게 보여 주는 폭은 만들지 않음(768도 2열).
- 순서 = `data/works.json` 순서. 필터는 카드 숨김만(재배치 애니메이션 없음).
- **쇼츠 5편 처리 — 권장: 같은 16:9 칸에 넣기(기본안).**
  - 근거(직접 확인, 11-30): 세로 영상의 YouTube `maxresdefault.jpg`는 1280×720 가로 이미지이고, **가운데에 세로 화면 + 양옆은 같은 장면을 흐리게 늘린 배경**으로 이미 만들어져 있음(`Qn8l7pon2gg`, `gGH0sxhG964` 확인). 16:9 칸에 `cover`로 넣으면 세로 영상이 가운데에 자연스럽게 보임 → 추가 처리 0.
  - 별도 9:16 칸·별도 줄로 모으면: 그리드 줄 높이가 깨지고(9:16 칸은 16:9 칸보다 3.2배 높음), "현재 순서 그대로" 원칙과 충돌, 필터별로 줄 구성이 달라짐 → 채택 안 함.
  - 카드에 "세로 영상" 표시는 하지 않음(팝업에서 세로 플레이어로 열리면 충분).
- 썸네일 상자 `aspect-ratio: 16/9`, `object-fit: cover`, 바탕 `--c-thumb`. hqdefault(4:3, 위아래 검은 띠 포함)도 `cover`로 띠가 정확히 잘림.

**2-6. 카드 구성** (카드 전체가 링크 1개 — Programmy P3의 `<a>`)
```
┌────────────────────┐
│                    │  썸네일 16:9 (글자 없음)
│ (▶)                │  ← 왼쪽 아래 12px(휴대폰 8px)에 아이콘 원 40px(32px)
└────────────────────┘
 12px (휴대폰 8px)
 RANGE ROVER - EVOQUE        ← 제목 15px 600, 최대 2줄
 SEOUL                       ← 지역 11px 대문자 --c-text-60 (6px 위)
 Directed by Boo GEORGE      ← note 13px --c-text-60, 1줄 (2px 위, 휴대폰 숨김)
```
- 지역 줄: `location` 그대로(모든 작품 동일). ~~Casting 접두어~~ — 11-30 사용자 지시로 삭제: Casting은 셋째 줄 "Korean talent casting"으로 드러남.
- `note` 없는 작품(Chanel·Boucheron 2·Dior)은 감독 줄 없음 → 카드 높이가 조금 달라도 그리드는 위 맞춤이라 문제없음.
- 크레딧(긴 회사 목록)은 카드에 넣지 않고 **팝업에만**.
- 아이콘 원: `rgba(0,0,0,.55)` 바탕 + 흰 ▶(14px). Chanel은 ⤢(확대, 대각선 화살표 2개). `aria-hidden`.
- `pending` 작품(S24 One UI 6)은 화면상 차이 없음.

**2-7. 브랜드 이름 띠 (`#clients`)**
- 전체 폭 `--c-surface` 띠, 위아래 56px(휴대폰 40px), 가운데 정렬, 최대 폭 1100px.
- 위에 라벨 "Brands we've worked with"(11px 대문자 `--c-text-50`, 확인 필요 ③), 아래 브랜드 이름을 `·`(`--c-text-50`, 좌우 14px/휴대폰 8px)로 이어 여러 줄로 감김. 이름 하나는 줄바꿈 안 함.
- 목록 = `works.json`의 `brand` 처음 나온 순서, 중복 제거 → 현재 16개: CHANEL, LAND ROVER, HERMÈS, BOUCHERON, RALPH LAUREN, DIOR, COS, NIKE, BUDWEISER, SAMSUNG, CENTRUM, SHINSEGAE, KIA, SAMYANG, ASIANA AIRLINES, MALTO.
- 흐르는 띠(마키) 안 씀 — 움직임 최소, 16개는 한눈에 읽힘.

**2-8. Contact (`#contact`) + 푸터**
- 제목 `CONTACT` = WORK와 같은 `h2` 스타일, 왼쪽 정렬(현재 가운데 큰 가는 글씨에서 변경 — 1-2 이유).
- 담당자 카드 2개: PC 2열(사이 24px), ≤768 1열. 카드 = `--c-surface` 바탕, 안쪽 32px(휴대폰 24px), **선·그림자 없음**. 이름 → 직함(`--c-text-60`, 아래 20px) → 라벨/값 줄(라벨 폭 6.5em).
  - 전화·메일은 링크(`tel:`·`mailto:`). Jonathan 전화 2개는 각각 링크. 휴대폰(≤768)에서는 라벨 위·값 아래로 쌓는다: **라벨-값 사이 4px, 항목 사이 16px, 줄 높이 1.5**(값 24px). 라벨의 `flex: 0 0 6.5em`은 세로 배치에서 높이(78px)로 바뀌므로 휴대폰에서는 `flex: none`. **터치 영역 44px은 링크 줄 높이를 키우지 말고** 링크에 투명 확장 영역(위아래 10px, `::after`)을 얹어 확보 — 줄 간격은 그대로. (라벨을 값 왼쪽 한 줄로 두는 안은 390px에서 값 칸이 약 220px라 Jonathan 전화 2개가 줄바꿈되어 채택 안 함.)
  - 정보 내용은 현재 그대로(개인 gmail·휴대폰).
- 사무실 사진 3장: 카드 아래 24px, 기존 `office.css`의 `.office-grid--3` 그대로(4:3, 사이 0.4rem, ≤768 1열). office.css는 films와 공용이라 **고치지 않음** — 간격 차이가 필요하면 mcglobal.css에서 덮어씀.
- 아랫줄(사진 아래 64px, 휴대폰 40px): 왼쪽 "MC Global is the commercial production service of **MereCinema, Inc.**"(링크 → `index.html`, 같은 탭, 밑줄 1px) / 오른쪽 © (`partials/copyright.html`). 13px `--c-text-50`. 휴대폰은 위아래로.
- 현재 `.contact-section { min-height: 100vh }` 삭제(내용 높이만큼).

### 3. 팝업 (`<dialog>`, 영상·Chanel 이미지 공용)

**화면 그림 — 데스크톱**
```
┌──────────────────────────────────────────────────────────────────┐
│ (뒤 페이지 92% 검게)                                          (✕) │ ✕ 48px 원, 위·오른쪽 16px
│                                                                  │
│ (‹)     ┌────────────────────────────────────────────┐      (›)  │ ‹ › 48px 원, 좌우 24px, 세로 가운데
│         │                                            │           │
│         │        YouTube 플레이어 16:9 (최대 1280)      │           │
│         │                                            │           │
│         └────────────────────────────────────────────┘           │
│          HERMÈS TWILLY - EAU POIVRÉE                      3 / 36  │ 영상 아래 20px
│          Directed by Arnaud UYTTENHOVE                            │
│          HERMÈS / Publicis EtNous / Cavia Paris / Keystone Films  │
│          SEOUL                                                    │
└──────────────────────────────────────────────────────────────────┘
세로 영상: 플레이어 9:16(높이 = 화면 높이 − 220px), 정보 폭 320~480px, 가운데
```
**휴대폰(≤768)**
```
┌──────────────────────────┐
│                      (✕) │ 56px 윗줄
│┌────────────────────────┐│
││ 플레이어 16:9 (폭 가득)  ││ 세로 영상은 높이 = 화면 − 56 − 72 − 150px
│└────────────────────────┘│
│ 제목 / 감독 / 크레딧 / 지역 │ 좌우 16px
│                          │
│ (‹)       3 / 36     (›) │ 아래 고정 72px
└──────────────────────────┘
```
- 크기: 가로 영상 폭 = `min(1280px, 100vw − 192px, (100dvh − 220px) × 16/9)`. 세로 영상 폭 = `min((100dvh − 220px) × 9/16, 100vw − 32px)`. 220px = 위 버튼 여백 + 아래 작품 정보 자리.
- 플레이어 상자 바탕 `#000`, 모서리 0. Chanel은 같은 상자(16:9)에 `<img>` `object-fit: contain`, 두 손가락 확대 허용.
- 작품 정보: **영상 밖, 아래**. 제목(18px 600) + 오른쪽 "현재 / 필터 결과 수"(12px `--c-text-50`), 감독(`--c-text-80`), 크레딧(`--c-text-60`), 지역 캡션(카드와 같은 규칙 — 접두어 없음).
- 닫기 ✕: 48px 원(투명, 호버 `rgba(255,255,255,.1)`), `aria-label="Close"`. Esc. **PC는 어두운 배경 클릭으로도 닫힘, 휴대폰은 안 닫힘**(스크롤하다 잘못 닫히지 않게).
- 이전/다음 ‹ ›: 48px 원 `rgba(255,255,255,.06)` → 호버 `.16`. 키보드 ←/→. 필터 결과 안에서 순환.
- 배경: `::backdrop` `rgba(0,0,0,.92)`. 휴대폰은 팝업 자체를 `#000` 전체 화면(배경이 안 보이게).
- 열려 있는 동안 뒤 페이지 스크롤 잠금(`html:has(dialog[open]) { overflow: hidden }` 또는 JS — Programmy).
- 로딩 중: 플레이어 상자는 검정. Programmy 참고 — 가능하면 iframe 뒤에 그 작품 썸네일을 깔아 두면 빈 검정 시간이 덜 어색함(선택).

### 4. 상호작용·모션

| 대상 | 동작 | 속도·이징 | 움직임 줄이기 설정 |
|---|---|---|---|
| 썸네일 호버 (마우스 기기만, `@media (hover: hover)`) | 밝기 `brightness(.88)` → `1`, 크기 `scale(1.03)`(상자 밖으로 안 넘침), 아이콘 `opacity .85 → 1` | .4s `--ease` | 크기 변화 없음, 밝기만 |
| 카드 누름(`:active`) | 밝기 `.75` | 즉시 | 같음 |
| 필터 전환 | 카드 숨김/표시는 즉시, 그리드 전체가 `opacity 0 → 1` | .2s ease-out | 없음(즉시) |
| 필터 칩 상태 | 색·테두리·바탕 전환 | .2s ease | 같음 |
| 팝업 열기 | `opacity 0→1` + `scale(.98→1)` | .2s ease-out | 없음 |
| 팝업 닫기 | 즉시(iframe 제거로 소리 정지) | — | — |
| 헤더 바탕 | 투명 → 검정 90% | .3s ease(현재 그대로) | 같음 |
| 메뉴 클릭 이동 | 부드러운 스크롤 | 브라우저 기본 | `scroll-behavior` 끔 |

- 키보드: Tab 순서 = 메뉴 → 필터 4개 → 카드(순서대로) → 연락처 링크 → 푸터 링크. 카드 포커스 = 카드 전체 흰 링(offset 4px). 팝업 안 Tab은 ✕ · ‹ · 플레이어 · › 안에서만(`showModal` 기본), 닫으면 누른 카드로 돌아감.

### 5. 반응형 규칙 요약·접근성

| 폭 | 헤더 | 첫 화면 | 서비스 | 그리드 | Contact | 팝업 |
|---|---|---|---|---|---|---|
| >1024 | 80px | 3컷 2.4:1, 문장 가운데 | 3칸 | 3열 | 카드 2열·사진 3열 | 가운데 상자 + 양옆 화살표 |
| 769~1024 | 80px | 같음 | 1칸 | 3열 | 같음 | 같음 |
| 481~768 | 64px, 메뉴 12px | 3컷 2.4:1 | 1칸 | 2열, 감독 줄 숨김 | 카드·사진 1열 | 전체 화면, 화살표 아래 |
| ≤480 | 같음 | **가운데 컷 425:534**, 문장 왼쪽 | 같음 | 2열 | 같음 | 같음 |

- 390px에서 가로 넘침 0(필터 줄은 자기 안에서만 가로 스크롤).
- 대비: 모든 글자 4.5:1 이상(최저 `--c-text-50` = 5.3:1). 선택된 칩 흰 바탕·검정 글자 21:1. 칩 테두리(.2)는 장식 — 버튼은 글자로 식별됨.
- 터치 영역 44px 이상: 메뉴 링크, 필터 칩, 팝업 버튼(48px), 휴대폰 전화·메일 링크. 카드는 충분히 큼.
- 대체 텍스트 규칙:
  - 첫 화면 KV: "JUNGKOOK x CHANEL BEAUTY — shot in Seoul".
  - **카드 썸네일: `alt=""`** — 같은 링크 안에 제목 글자가 바로 있어 화면 읽기 프로그램이 제목을 두 번 읽지 않게. 링크 이름 = 제목 + 지역 + 감독.
  - 아이콘: `aria-hidden="true"`.
  - 팝업: `aria-labelledby` = 팝업 제목, iframe `title` = "<작품 제목> — video", Chanel 확대 이미지 `alt` = 작품 제목.
  - 사무실 사진: 현재 alt 그대로("MereCinema office in Seoul"), 묶음에 `aria-label="Our office in Seoul"`.
- 필터: `role="group" aria-label="Filter work"` 안의 `<button aria-pressed>`.
- `prefers-reduced-motion: reduce`에서 4장 표대로 움직임 끔.

### 6. 에셋·성능 제약 + Programmy 구현 메모

**에셋 규격**

| 자산 | 쓰는 곳 | 파일 | `sizes`·속성 |
|---|---|---|---|
| Chanel KV | 첫 화면 | `chanel-kv-2026-640/-1280.jpg`·`chanel-kv-2026.jpg`(2560) srcset | `(max-width: 480px) 302vw, 100vw`, `fetchpriority="high"`, **lazy 아님**, `width="2560" height="1440"` |
| Chanel KV | Chanel 카드 | 640 / 1280 srcset | 카드와 같은 sizes, lazy |
| Chanel KV | 팝업 | 1280 / 2560 srcset | `sizes="100vw"`, 열 때만 |
| YouTube 썸네일(maxres 있음 33편) | 카드 | `hqdefault.jpg 480w, maxresdefault.jpg 1280w` srcset | `(max-width: 768px) 50vw, (max-width: 1400px) 33vw, 450px`, `loading="lazy" decoding="async"`, `width="1280" height="720"` |
| YouTube 썸네일(maxres 없음 — Nike 2편) | 카드 | `hqdefault.jpg` 하나 | 같음, `width="480" height="360"` |
| 사무실 사진 | Contact | 현재 800/1600 그대로 | 현재 그대로 |

- 썸네일 srcset 이유: 휴대폰 2열(약 173px)에서 1280px 이미지(약 100KB)를 36장 받을 필요 없음 → 2배 화면 휴대폰은 hq(약 25KB)를 받음. hq는 4:3(위아래 검은 띠)이지만 `cover`로 정확히 잘림.
- 목표(Programmy P4와 같음): 페이지 열 때 YouTube iframe·스크립트 0건, 첫 화면 KV LCP 2.5초 이내(4G), 스크롤 전 전송량 1MB 이하(1440 화면: KV 2560 약 504KB + 폰트 + CSS).
- 아이콘 ▶ ⤢ ✕ ‹ ›: 인라인 SVG 또는 CSS 한 곳 정의(36장 카드에 같은 SVG 복사가 싫으면 CSS `mask`로 한 번만) — 방식 Programmy.

**Programmy 구현 메모**
- 수정 파일: **`css/mcglobal.css`**(전면 교체), `mcglobal.html`의 헤더·정적 섹션, `tools/build.py`의 `grid` 템플릿(카드 마크업), 팝업 JS. **`css/office.css`는 고치지 않음**(films 공용).
- 클래스 이름은 Programmy가 템플릿에 맞춰 정함. 시안 클래스(`.card`, `.thumb`, `.p-media` 등)는 예시. 값(크기·색·간격)은 이 명세와 시안 CSS가 기준.
- `mcglobal.css`에서 삭제: `.nav-description`, `.mobile-menu-button`, `.hero-section`·`::before`, `.hero-content/title/subtitle/credits`, `.mobile-break`, `.shorts-section`, `.video-background` 전부, `.lazy-video` 스피너·`@keyframes spin`, 16:9 `@media (min/max-aspect-ratio)` 블록, `.contact-card::before`, `.contact-footer` border, `.contact-info`의 `margin-bottom: 10rem`, `.contact-section` `min-height: 100vh`.
- 유지: reset, 스크롤바 스타일, nav 고정·`.scrolled`.
- `<html lang="en">`, Google Fonts 굵기 `300;400;500;600`.
- 표기 통일(Keystone Films·Galaxy S25 Ultra·Wonyoung)은 `works.json`에서 — 시안 데이터에는 미리 반영해 둠.
- 구현 후 Designy 검수: 1440·1024·768·390 캡처 + 팝업(가로·세로·Chanel) 캡처.

### 7. 시안
- **`docs/mockup/mcglobal-redesign.html`** — 데스크톱은 그대로, 휴대폰은 오른쪽 아래 "휴대폰 390px로 보기"(같은 파일을 390×844 틀에 띄움).
- 실제 데이터: `works.json` 36편 전부, 실제 YouTube 썸네일(`i.ytimg.com`), 실제 KV·사무실 사진(`../../images/`). 필터·팝업·이전/다음·Esc 동작함.
- 시안은 한 파일(공통 헤더·푸터가 여러 페이지에 복사되는 구조 아님). 작품 목록은 시안 편의상 JS로 그림 — 실제 사이트는 build가 정적 HTML로(P1).

### 8. 확인 필요 사항 (사용자)

| # | 질문 | 기본안(답 없으면 이대로) | 다른 선택 |
|---|---|---|---|
| ① | 휴대폰 첫 화면 사진 | **가운데 컷(향수병 클로즈업)만 크게** — 인물이 잘 보임 | 3컷 전체를 작게(390px에서 높이 163px, 인물 작음) |
| ② | 쇼츠 5편 카드 모양 | **다른 작품과 같은 가로 칸** — YouTube 썸네일이 세로 화면을 가운데 두고 양옆을 흐리게 채워 줌. 줄이 가지런함 | 세로(9:16) 칸으로 따로 — 줄 높이가 들쭉날쭉해지고 순서 유지가 어려움 |
| ③ | 브랜드 띠 위 제목 | **"Brands we've worked with" 작게 표시** | 제목 없이 이름만 |


> **11-30 코디네이터 메모:** ① 'Brands we've worked with' 띠는 글로벌 인지도 순(data/works.json `brand_order`). ② 필터 옆 숫자 삭제. ③ 작품 정렬 순서는 Marketty 검토 중(docs/specs/2026-11-30-mcglobal-order-review.md).

> **11-30 코디네이터 메모(작품 순서):** Marketty 권장 순서 적용(사용자 승인), 둘째 줄 첫 칸 Bibigo, COS SS26은 2026 작품이라 3줄로 올리고 Dior(2021)는 8줄로. 작품 연도 출처 = `/Volumes/HMH&MC Global Backup/MC Global/01 국내·02 해외`(연도별 폴더). data/works.json 순서 변경, 시안 목록은 works.json에서 다시 생성.

> **11-30 코디네이터 메모(썸네일 크기):** 와이드(시네마스코프) 영상 7편은 YouTube 썸네일 안에 검은 띠가 있어 작게 보였음 → 띠 높이를 재서 data/works.json `thumb_zoom`(1.07~1.33)로 확대해 띠를 잘라 모든 카드가 같은 크기로 보이게 함. 구현 때 build 템플릿이 `style="--z:<thumb_zoom>"`을 넣고 CSS는 `transform: scale(var(--z,1))`(호버는 ×1.03). Budweiser는 띠가 아니라 어두운 장면이라 제외.

> **11-30 코디네이터 메모(카드 표기):** Casting 작품도 카드 둘째 줄은 촬영지만(예: "South Africa"). "Casting ·" 접두어 삭제 — 셋째 줄 "Korean talent casting"으로 충분(사용자 지시).

> **11-30 구현·검수 메모:** 개편 디자인을 사이트에 구현(mcglobal.html·css/mcglobal.css·js/mcglobal.js, build `grid`·`brands` 템플릿). 이전 디자인 백업 = git 태그 `mcglobal-legacy-2026-11-30` + `docs/backup/mcglobal-legacy-2026-11-30/`. Designy 검수 반영: 사무실 사진 `height:auto`(4:3 유지), 브랜드 띠 줄 첫머리 점 숨김(JS `row-start`), 연락처 라벨 칸 7.5em, 팝업 배경 완전 검정(#000, 사용자 결정). 팝업 닫자마자 다시 열면 영상이 비던 문제 수정.
