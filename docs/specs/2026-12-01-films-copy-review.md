# Films(맑은시네마) 카피 검토·수정 제안
상태: **제안완료**(Marketty 12-01) → (사용자 승인) → (Programmy 반영)
대상: `films.html`(브랜치 `films-redesign`, 로컬 구현본) · `data/films.json`(역할·직함·영화제 영문) · `data/company.json`
근거 문서: `2026-12-01-films-redesign.md`(1장 목적·대상, 4-1 문구 초안, **7-0 사용자 결정**, 구현 기록), `2026-12-01-films-data-draft.md`(KMDb 한국어 원문 직함), `2026-11-30-mcglobal-redesign.md`(같은 사이트 용어 "Production Service")
작성: Marketty, 2026-12-01

> HTML·CSS·데이터 파일은 고치지 않았다. 승인된 항목만 Programmy가 `data/films.json`·`films.html`(build 대상 아닌 부분)에 반영한다.

---

## 0. 꼭 바꿔야 할 것 (우선순위 요약)

| # | 무엇 | 왜 급한가 | 우선순위 |
|---|---|---|---|
| 1 | **첫 화면 한 문장 = ABOUT 첫 문단과 글자까지 같음**, 그리고 "무슨 회사인지"(제작·배급·프로덕션 서비스)가 없음 | 첫 화면 3초 안에 프로그래머·공동제작사가 알아야 할 정보가 비어 있고, 같은 문장이 두 번 나와 성의 없어 보임 | 필수 |
| 2 | **meta description·og 문구에 "Production Service"와 검색어 "Korean film company"가 없음** | 해외 공동제작사·세일즈사가 찾는 핵심 서비스(13편 중 4편)가 검색 결과·공유 미리보기에서 빠짐 | 필수 |
| 3 | **Production Service 작품에서 맑은시네마 쪽 사람이 "Executive Producer"(#jesuislà)·"Producer"(Vanishing)로 프랑스 제작진과 같은 줄에 나옴** | 역할 칸은 "Production Service"인데 크레딧은 작품 전체의 EP·프로듀서처럼 읽혀 범위를 부풀려 보일 수 있음(표시광고법상 오인 소지). 같은 작품에 이미 쓰인 "Producer (Korea)" 방식으로 "(Korea)"를 붙이면 해결 | 필수(사실 확인 후) |
| 4 | **Return to Seoul 팝업의 Companies가 "Production: MereCinema" 한 줄뿐**(국가 France) | 해외 프로그래머는 Aurora Films 작품으로 알고 있음. 맑은시네마가 단독 제작사로 보여 신뢰를 잃을 수 있음. 역할 표기(Production)는 그대로 두고, 회사 줄에 공식 제작사를 함께 적기를 권함 | 필수(사용자 결정) |
| 5 | **ABOUT 2~4문단의 영어가 어색함**("is going through with", "top new technology trends", "dressed with the various affections", 3인칭 MereCinema와 "our" 혼용), "blockchain"은 근거 없이 신뢰를 떨어뜨림 | 영어 원어민 업계 독자가 가장 먼저 읽는 회사 소개 | 필수(문안은 사용자 선택) |
| 6 | 크레딧 직함 중 **위계가 뒤집힌 것**(A Living Being: 하민호 "Distribution & Marketing" < 김진웅 "Head of Distribution", 원문은 하민호가 총괄) | 회사 대표급 인물이 부하 직함보다 아래로 보임 | 필수 |
| 7 | `<title>`에 무엇을 하는 회사인지 없음("— Films") | 검색 결과 클릭률·검색어 일치 | 권장 |

---

## 1. 총평

**핵심 문제**
1. **정체성 문장이 없다.** 슬로건(CINÉMATOGRAPHE, INNER VITAL MOVEMENT)은 시적이지만 뜻을 설명하지 않고, 그 아래 한 문장도 "good films … as an inner vital movement"라서 결국 무엇을 하는 회사인지 말하지 않는다. 대상(프로그래머·공동제작사·세일즈사·투자배급)은 "제작·배급·프로덕션 서비스"를 바로 확인하고 싶어 한다.
2. **역할 범위가 크레딧·회사 줄에서 흐려진다.** 역할 3종(Production / Distribution / Production Service)은 명확한데, 팝업 아래쪽에서 맑은시네마 쪽 사람의 직함·회사 줄이 실제보다 넓게 읽힌다(0번 3·4).
3. **ABOUT 영어가 번역투이고 길다.** 4문단이 모두 "MereCinema …"로 시작하고, 수치·사실 없이 추상어(integrity, excellence, sublime value)만 있다. 신뢰 근거(영화제, 해외 파트너)가 페이지에 이미 있는데 소개 문단에는 연결되지 않는다.
4. **크레딧 직함의 "Team" 직역과 대응이 안 맞는 직함**(Production Investment, Editing Room, Thanks 등)이 섞여 있다. 업계 표준 직함으로 맞추면 Full credits의 신뢰가 올라간다.
5. **문의 유도 문장이 없다.** Contact는 주소·전화·메일만 있다. 어떤 문의를 받는지 한 줄이 있으면 행동으로 이어진다(선택).

**메시지 하우스**
- 핵심 메시지: **"Seoul-based film company — production, distribution and production services since 2014."**(서울의 영화사, 2014년부터 제작·배급·프로덕션 서비스)
- 받침 1 — 작품: 장편·단편 13편, 포스터·예고편·전체 크레딧을 한 페이지에서 공개(투명성).
- 받침 2 — 국제 경험: 프랑스·대만 등 해외 작품과의 작업, 칸·토론토·부산·전주·예테보리 상영작.
- 받침 3 — 태도: "inner vital movement" — 영화를 대하는 진정성과 새로운 기술(VR 등)에 대한 탐구.

---

## 2. 페이지별 수정안

### 2-1. head (SEO·공유 미리보기) — 상세는 4장

| 위치 | 현재 | 제안 | 이유 | 우선순위 |
|---|---|---|---|---|
| `<title>` (films.html 9행) | MereCinema (맑은시네마) — Films | **MereCinema (맑은시네마) — Korean Film Production & Distribution** | 검색어 "Korean film production company"와 일치, 회사가 하는 일을 제목에서 바로 보여 줌. 약 60자(검색 결과에서 잘리지 않는 범위) | 권장 |
| meta description (10행) | MereCinema (맑은시네마) is a Seoul-based film company producing and distributing independent films since 2014 — Return to Seoul, Archaeology of Love, A Living Being. | **Korean film company MereCinema (맑은시네마), based in Seoul — production, distribution and production services since 2014. Return to Seoul, Archaeology of Love and more.** | Production Service(해외 대상 핵심 서비스)가 빠져 있음. 13편 중 4편이 프로덕션 서비스, 2편이 배급만 한 작품이라 "producing … independent films"만으로는 부정확함. 약 160자 | 필수 |
| og:title (14행) | MereCinema (맑은시네마) — Films | MereCinema (맑은시네마) — Films | 공유 카드는 포스터 모음 이미지가 맥락을 줘서 짧은 현재 문구가 좋음. 유지 | — |
| og:description (15행) | Seoul-based film company producing and distributing independent films since 2014. | **Seoul-based film company — production, distribution and production services since 2014. Posters, trailers and full credits.** | description과 같은 메시지, 공유를 받은 사람에게 페이지에서 무엇을 볼 수 있는지 알려 줌 | 필수 |

### 2-2. 첫 화면 (`#intro`)

| 위치 | 현재 | 제안 | 이유 | 우선순위 |
|---|---|---|---|---|
| 슬로건 h1 (50행) | Cinématographe, Inner Vital Movement | (유지) | 브랜드 슬로건, 7-0 U6 오타 수정만 확정. 5장 참고 | — |
| 소개 한 문장 `.intro-line` (51행) | MereCinema has been making good films across the continents as an inner vital movement since 2014. | **A안(권장): MereCinema is a Seoul-based film company — producing and distributing films, and providing production services, since 2014.**<br>B안(기존 어조 유지): Since 2014, MereCinema has been making films across continents, from Seoul. | ① ABOUT 첫 문단과 글자까지 같음(중복) ② "good films"는 근거 없는 자기평가 ③ "across the continents"는 관사 오류(→ across continents) ④ 슬로건 말을 다시 반복해 정보가 늘지 않음. A안은 회사명·지역·역할 3종을 모두 담아 SEO에도 유리. 길이 비슷(약 115자) | 필수 |

### 2-3. 차기작 띠 (`#next`)

| 위치 | 현재 | 제안 | 이유 | 우선순위 |
|---|---|---|---|---|
| `.next-label` (62행) | Coming soon | 개봉·공개 일정이 정해졌으면 **유지**. 아직 제작 중이면 **In production**, 개발 단계면 **In development** | 업계 독자에게 "Coming soon"은 공개가 임박했다는 뜻. 실제 단계와 다르면 오해(6장 Q7) | 권장(확인 후) |
| 이미지 alt (60행) | Coming soon: Housewife Mr. YANG — teaser artwork | 라벨을 바꾸면 alt 앞부분도 같은 말로 | 일관성 | 선택 |
| 영문 제목 | Housewife Mr. YANG | (유지 — 7-0 U11 확정) | | — |

### 2-4. 작품 그리드 (`#films`)

| 위치 | 현재 | 제안 | 이유 | 우선순위 |
|---|---|---|---|---|
| 섹션 제목 | Films | (유지) | 메뉴와 같은 말 | — |
| 카드 3줄째 | 2022 · Production | (유지) | 역할 3종 확정(U8), 형식 깔끔 | — |

### 2-5. 팝업 라벨

| 위치 | 현재 | 제안 | 이유 | 우선순위 |
|---|---|---|---|---|
| 역할 줄 `.fp-role` | **MereCinema** — Production Service | (유지) | 확정. 의견은 2-8 | — |
| 블록 제목 | Festivals & Awards · Directed by · Cast · Key Crew · Companies | (유지) | 업계 표준 라벨 | — |
| Full credits 버튼 | Full credits · 118 | **Full credits (118)** | "· 118"은 연도·편수 등으로 오독할 수 있음. 괄호가 "개수"로 가장 빨리 읽힘. 길이 같음 | 선택 |
| 영상 종류 | Teaser · Behind the Scenes | (유지 — 7-0 D6 확정) | | — |
| 닫기·이동 aria-label | Close · Previous · Next | (유지) | 표준 | — |
| Companies "Distribution" (해외 작품의 한국 배급사) | Distribution: Atnine Film / 로아앤코홀딩스 … / Next Entertainment World | **Distribution (Korea)** — Return to Seoul·Vanishing·#jesuislà | 해외 작품에서 한국 배급사만 "Distribution"으로 적으면 전 세계 배급사로 읽힘. `company_labels`에 키 하나 추가(Programmy) | 권장 |
| Return to Seoul Companies "Production" | MereCinema 맑은시네마 | **Aurora Films, Vandertastic, Frakas Productions, MereCinema** (공식 배급사 Les Films du Losange 크레딧 + KOBIS) | 0번 4. 역할 표기(Production)는 그대로. 회사 줄은 사실 보완(7-0 D7·D14가 스태프를 공식 배급사 크레딧으로 보완한 것과 같은 방식). D3(KOBIS 기준)의 예외라 **사용자 결정 필요** | 필수(사용자 결정) |

### 2-6. ABOUT (`#about`)

현재 4문단(약 95단어) → 제안 3문단(약 100단어, 길이 비슷 — 레이아웃 영향 적음, 그래도 **Designy 확인**).

| 위치 | 현재 | 제안 | 이유 | 우선순위 |
|---|---|---|---|---|
| 1문단 | MereCinema has been making good films across the continents as an inner vital movement since 2014. | **MereCinema (맑은시네마) is a film company based in Seoul. Since 2014 we have produced and distributed feature and short films in Korea and with partners abroad, and provided production services for international productions.** | 첫 화면 문장과 중복 제거, 역할 3종을 사실로 설명. 국문 사명 병기로 "맑은시네마" 검색 대응 | 필수 |
| 2문단 | MereCinema is going through with integrity, excellence, and love in all filmmaking. | **Films we have worked on have screened at Cannes, Toronto, Busan, Jeonju and Göteborg.** | "go through with"는 "(망설이던 일을) 끝내 해내다"라는 뜻이라 의미가 어긋남. 신뢰 근거(영화제)를 소개에 연결. "worked on"으로 제작·배급·서비스를 모두 포괄해 과장 없음(근거: Return to Seoul 칸, Cities of Last Things 토론토, #jesuislà·Han River 부산, Archaeology of Love 전주·예테보리 — films.json). 영화제 범위 정리(Planny) 뒤 이름 확정 | 권장(사용자 승인) |
| 3문단 | MereCinema continually tries to understand the essence of the cinematographic image and the top new technology trends, such as blockchain and AI, to make a valuable film. | **For us, cinema is an inner vital movement. We approach every film with integrity, craft and care — searching for the essence of the cinematic image and the many affections of human life it can carry — and we keep exploring new technology, from VR to AI, in its service.** | 원문 2~4문단의 뜻(진정성·이미지의 본질·인간의 감정·신기술)을 한 문단에 살림. 슬로건 뜻을 여기서 풀어 줌. "top new technology trends"(어색), "a valuable film"(단수 어색), "blockchain"(근거 작품 없음, 업계 독자에게 유행어로 읽힘 — 삭제는 **사용자 결정**, 6장 Q6). VR은 Metaverse – VR이 근거 | 필수(문안 사용자 선택) |
| 4문단 | MereCinema hopes to share with our spectators and partners the sublime value of our life through cinematic images dressed with the various affections of human beings. | (3문단에 합침) | "MereCinema … our" 인칭 혼용, "dressed with … affections"는 비문, "sublime value"는 과한 수사 | 필수 |

대안(짧게, 2문단만 원할 때): 1문단 + 3문단.

### 2-7. Contact (`#contact`)

| 위치 | 현재 | 제안 | 이유 | 우선순위 |
|---|---|---|---|---|
| 섹션 제목 아래(새 한 줄) | (없음) | **For co-productions, production services and distribution, get in touch.** | 어떤 문의를 받는지 알려 행동 유도. "co-production"은 문의 종류(대상의 언어)라 역할 표기 통일(U8)과 충돌하지 않음 — 걸리면 "For projects, production services and distribution, get in touch." **Designy 확인(새 줄)** | 선택 |
| 열 제목 | Contact (섹션 제목 Contact 아래 다시 Contact) | **Phone & Email** | 같은 제목 중복 | 선택 |
| Address · US Office · 사무실 사진 alt · 지도 title | (현재) | (유지) | 연락처 그대로(4-1) | — |

### 2-8. 역할 "Production Service" 의견 (카테고리 변경 없음)

- **업계 독자에게는 오해 없이 전달된다.** 해외 제작자·세일즈사에게 "production service(s)"는 "해외 작품의 현지 제작을 대행·지원했다"는 뜻으로 굳어 있어, "우리가 제작했다"로 읽히지 않는다. 같은 사이트 MC Global도 "Seoul Production Service"(사용자 확정)를 써서 사이트 안 용어가 맞는다 → **단수 그대로 유지 권장.**
- **흐려지는 곳은 라벨이 아니라 팝업 아래쪽**이다. 역할은 "Production Service"인데 Key Crew에 맑은시네마 쪽 사람이 "Executive Producer"·"Producer"로 해외 제작진과 나란히 나오면 범위가 커 보인다 → 2-9의 "(Korea)" 표기로 맞춘다.
- 4편의 실제 범위(한국 촬영 대행 / 캐스팅 / 후반 등)가 같다면, ABOUT이나 팝업에 "Production Service (Korea)"처럼 한 단어를 더할 수 있다. 범위가 작품마다 다를 수 있어 지금은 제안하지 않음(6장 Q1).

### 2-9. Full credits·Key Crew 직함 영문 (틀리거나 어색한 것만)

기준: 업계 영어 크레딧 관행(미국·영국·유럽 배급사 공개 크레딧, IMDb 직함), 같은 사이트 안 일관성. KMDb 원문은 `2026-12-01-films-data-draft.md` 2-1~2-10.
작품 약칭: RtS = Return to Seoul, AoL = Archaeology of Love, ALB = A Living Being, VAN = Vanishing, IAH = #jesuislà, WAA = Warm After All, HR = Han River.

**(가) 의미·위계 오류, 범위 오인 — 필수·권장**

| # | 작품(위치) | KMDb 원문 | 현재 | 제안 | 이유 | 우선순위 |
|---|---|---|---|---|---|---|
| C1 | ALB Full credits · Marketing & Distribution (하민호) | 마케팅(홍보)-배급/마케팅총괄 | Distribution & Marketing | **Head of Distribution & Marketing** | "총괄"이 빠져 바로 아래 줄(C2)보다 낮아 보임 | 필수 |
| C2 | ALB 같은 곳 (김진웅) | 기타스탭-배급책임 | Head of Distribution | **Distribution Manager** | "책임"은 실무 책임자. "Head of"는 총괄에 써야 위계가 맞음 | 필수 |
| C3 | IAH Key Crew (남윤석·하민호) | 기획 / 제작부-총괄프로듀서(키스톤필름코리아) | Executive Producer | **Executive Producer (Korea)** | Production Service 작품. 같은 작품 Full credits에 이미 "Producer (Korea)"(이정석)가 있어 형식도 맞음. 원 크레딧 표기 확인(6장 Q3) | 필수(확인) |
| C4 | VAN Key Crew (남윤석) | 제작자 | Producer (Alexis DANTEC와 같은 줄) | **Producer (Korea)** 로 줄 분리 | 위와 같은 이유. 프랑스 원 크레딧 직함 확인(6장 Q2) | 권장(확인) |
| C5 | RtS·ALB·WAA·HR Full credits · Production | 제작부-제작실장 | Production Manager | **Production Supervisor** | 한국 크레딧 영문 관행(IMDb 한국 영화: 제작실장 = production supervisor, 제작부장 = production manager). RtS는 Key Crew의 Production Manager(Rémi VEYRIÉ·K. Jonathan PARK, 사용자 확정)와 같은 직함이 겹쳐 혼란. 제작부장 "Unit Manager"는 영국·유럽식으로 통하므로 유지 | 권장 |
| C6 | WAA·HR Full credits (최성은·김진웅) | 기타스탭-배급진행 | Distribution | **Distribution Coordinator(s)** | 사람 직함인데 회사 줄 라벨("Distribution")과 같은 말 | 권장 |
| C7 | ALB·WAA·HR Full credits · Production | 투자자-제작투자 | Production Investment | **Investors** | 사람 이름 앞에 오는 직함이 아니라 항목 이름처럼 읽힘 | 권장 |
| C8 | HR Full credits (하민호) | 기타스탭-투자진행 및 배급총괄 | Investment & Head of Distribution | **Head of Investment & Distribution** | "Investment &"가 어디에 걸리는지 모호 | 선택 |
| C9 | ALB Full credits · Costume & Make-up | 의상/분장팀-이일화 의상 / 이일화 메이크업 | Costume for LEE Il-hwa / Make-up for LEE Il-hwa | **Costume for LEE Ilhwa / Make-up for LEE Ilhwa** | 사이트 이름 규칙(romanization Q1 붙여 쓰기: MIN Byungkook) 위반. 단, 배우 영문은 Q8(주연급 확인) 대상이라 확인 후 | 권장(확인) |

**(나) 업계 표준 직함·통일 — 권장**

| # | 작품 | KMDb 원문 | 현재 | 제안 | 이유 |
|---|---|---|---|---|---|
| C10 | ALB Music | 음악팀-도움주신 분들 | Thanks | **Special Thanks** | 크레딧 관용구 |
| C11 | AoL Editing | 편집팀-편집실 | Editing Room | **Editing Studio** | "편집실 연정"은 업체 이름. "Room"은 공간을 뜻함 |
| C12 | AoL Sound | 사운드팀-ADR | ADR | **ADR Recording** | 사람 직함으로 쓰려면 기능명 보완 |
| C13 | AoL Sound | 사운드팀-K-SOUND LIBRARY | K-SOUND LIBRARY | **Sound Library (K-Sound Library)** | 직함 칸에 기관 서비스명이 전부 대문자로 들어감 |
| C14 | RtS Art | 미술팀-씨닉 디자인 | Scenic Designer | **Scenic Artist** | 영화 미술부 표준 직함(Scenic Designer는 연극 용어) |
| C15 | RtS Costume & Make-up | 특수분장 | Special Make-up | **Special Effects Make-up** | 표준 표현(SFX Make-up) |
| C16 | RtS Services | 기타스탭-해외스텝무선통신 | Crew Mobile | **Mobile Phones (International Crew)** | "Crew Mobile"은 차량으로 읽힘 |
| C17 | ALB Art | 미술팀-침선 작품제작 및 연출 | Needlework Art & Direction | **Traditional Needlework Design & Styling** | "Direction"은 연출(감독) 직함과 혼동. 침선 = 전통 바느질 |
| C18 | WAA Marketing | 포스터 | Poster | **Poster Design** | ALB "Poster Design"과 통일 |
| C19 | WAA Editing | 편집팀-편집지원 | Editing Assistants | **Assistant Editors** | ALB "Assistant Editors"와 통일, 표준 어순 |
| C20 | ALB·IAH Camera | 촬영팀-스테디캠 | Steadicam | **Steadicam Operator** | 장비명이 아니라 사람 직함으로 |
| C21 | IAH·HR Camera | 촬영팀-지미집/지미짚 | Jimmy Jib | **Jib Operator** | 〃 |
| C22 | IAH Camera | 촬영팀-테크노크레인 | Technocrane | **Technocrane Operator** | 〃 |
| C23 | IAH·HR Lighting | 조명팀-발전차 / 기타스탭-발전기 | Generator | **Generator Operator** | 〃, RtS "Generator Operator"와 통일 |
| C24 | HR Lighting | 기타스탭-조명크레인 | Lighting Crane | **Lighting Crane Operator** | 〃 |
| C25 | IAH·WAA Camera | 스틸 / 스틸-스틸사진 | Stills | **Stills Photographer** | 〃 |
| C26 | RtS·AoL·IAH·WAA·HR Directing | 연출부 / 연출부-연출팀 | Directing Team | **Assistant Directors** | "Team" 직역. 영어 크레딧은 직함(복수)으로 씀 |
| C27 | 전 작품 Production | 제작부 / 제작부-제작팀 | Production Team | **Production Department** | 〃 |
| C28 | ALB·IAH·WAA·HR Camera | 촬영팀 | Camera Team | **Camera Crew** | 〃 |
| C29 | AoL·ALB·IAH·WAA·HR Lighting | 조명팀 | Lighting Team | **Lighting Crew** | 〃 |
| C30 | RtS·AoL·IAH Costume | 의상팀 | Costume Team | **Costume Department** | 〃 |
| C31 | RtS·IAH·WAA Make-up | 분장팀 | Make-up Team | **Make-up Department** | 〃 |
| C32 | AoL·HR Editing | 편집팀 | Editing Team | **Editorial Department** | 〃 |
| C33 | RtS·IAH Stunts | 무술팀 | Stunt Team | **Stunt Performers** | 〃(표준 직함) |
| C34 | IAH Production | 제작부-제작회계팀 | Accounting Team | **Accounting Department** | 〃 |
| C35 | RtS Camera | 촬영팀-드론촬영팀 | Drone Team | **Drone Crew** | 〃 |

**(다) 다듬기 — 선택**

| # | 작품 | KMDb 원문 | 현재 | 제안 | 이유 |
|---|---|---|---|---|---|
| C36 | WAA·HR Art | 미술팀-미술팀장 | Art Team Leader / Art Team Leaders | Art Department Lead(s) | "Team Leader" 직역. HR VFX의 "Compositing Lead"와 형식 맞춤 |
| C37 | HR Costume & Make-up | 의상/분장팀-분장의상 팀장 | Make-up & Costume Team Leader | Make-up & Costume Lead | 〃 |
| C38 | RtS Sound | 사운드팀-붐오퍼레이터 지원 | Boom Operator Assistant | Sound Assistant | 표준 직함 |
| C39 | RtS Services | 기타스탭-방역택시 | Quarantine Taxi | COVID-19 Quarantine Transport | 맥락 보완 |
| C40 | RtS Services | 기타스탭-특수 보조출연 | Special Extras | Specialty Extras | 관용 표현 |
| C41 | AoL Additional | 기타스탭-보조출연 본부장 | Extras Director | Head of Extras | "Director"는 감독 직함과 혼동 |
| C42 | RtS Directing | 각색-한국어 윤색 | Korean Adaptation | Korean Dialogue Adaptation | 윤색 = 대사 다듬기. 각본 각색과 구분 |
| C43 | ALB Additional | 기타스탭-발음 지도 | Japanese Coaching | Japanese Dialogue Coach | 사람 직함으로 |
| C44 | IAH Production | 제작부-프랑스어 지도 | French Coaching | French Language Coaches | 〃 |
| C45 | ALB Music | 음악팀-악보 | Score Preparation | Music Copyist | 표준 직함(현재도 뜻은 통함) |
| C46 | AoL·ALB Support | 기타스탭-제작지원(기관) | Production Support | Supported by | 기관 목록이라 직함보다 "Supported by"가 자연스러움 |

**합계: 직함 46건(필수 3 · 권장 31 · 선택 12 — C8은 선택)** — C9은 2개 직함, C36은 단수·복수 2개라 라벨 기준으로는 48개.

**직함 외 구조 메모(Programmy 참고, 선택)**
- 부서 이름: ALB만 "Post-production"(Colorist·Trailer)을 쓰고 다른 작품은 "Color" → ALB Colorist를 "Color"로, Trailer를 "Marketing & Distribution"으로. HR의 "Special Effects"는 Art 아래가 아니라 IAH처럼 "Special Effects" 부서로. RtS만 "Lighting & Grip"(그립 인원이 있어서 맞음 — 유지).
- 같은 직함 서수 표기: "First Assistant Director"(풀어 씀)와 "1st Assistant Camera"(숫자)가 섞임. 둘 다 업계에서 쓰는 형식이라 오류는 아님. 통일하려면 "First Assistant Director / 1st Assistant Camera" 현행 유지 권장(가장 흔한 조합).
- HR: Casting 신준호가 Key Crew("Casting")와 Full credits("Casting Director")에 둘 다 나옴 → Full credits 쪽 삭제(구현 기록의 "Key Crew에 올린 역할을 뺀 나머지" 규칙).
- Key Crew 라벨은 "Director of Photography"만 사람 직함이고 나머지(Screenplay·Editing·Music·Sound)는 기능 이름. Losange 형식에 맞추려면 "Cinematography"(선택, 사용자 취향).

### 2-10. 영화제·수상 영문 표기 형식 (범위는 Planny, 여기서는 형식만)

현재 형식 `연도 | 회차 공식 영문명 — 부문 · 수상`은 13편 전체에서 **일관되게 지켜지고 있다**. 아래만 손보면 된다.

| # | 위치 | 현재 | 제안 | 이유 | 우선순위 |
|---|---|---|---|---|---|
| F1 | 형식 규칙(films.json `_readme`) | 규칙 문장 없음 | `연도 · Nth 공식 영문명 — 부문 · 수상(여러 개는 쉼표)` 한 줄로 적어 두기 | 다음 작품 추가 때 형식 유지 | 권장 |
| F2 | AoL "11th Wildflower Film Awards" | 11th Wildflower Film Awards | 11th Wildflower Film Awards **Korea** | 공식 영문명 | 권장(확인) |
| F3 | RtS "95th Academy Awards — International Feature Film · Shortlisted" | (현재) | 95th Academy Awards — International Feature Film **(Cambodia)** · Shortlisted | 출품 국가를 밝히면 해외 독자가 사실관계를 바로 확인(D4 문구 유지 결정과 충돌 없는 보완) | 선택 |
| F4 | RtS "75th Festival de Cannes" | 75th Festival de Cannes | (유지) | 영화제 공식 표기. 영어 목록 안의 불어지만 칸이 영문 사이트에서도 쓰는 이름 | — |
| F5 | 수상명 공식 영문 확인 | Maverick Award(서울독립영화제 독불장군상) · Actor Award(전주 배우상) · Best New Actor(들꽃 신인배우상) · Narrative Feature Audience Award(햄튼) · Film Forum Choice(서울국제사랑영화제 부문) | 각 영화제 공식 영문 보도자료·카탈로그로 대조 | KOBIS 한국어에서 옮긴 이름이라 공식명과 다를 수 있음 | 권장(확인) |
| F6 | 수상자 이름 | 없음(예: "Best New Actor"만) | (유지) | 배우 이름을 수상 줄에 붙이지 않는 현재 방식이 셀럽 과시 금지 원칙과 맞음 | — |

---

## 3. 반복 용어 통일표

| 개념 | 통일 표현 | 쓰지 않을 표현 | 비고 |
|---|---|---|---|
| 회사 이름 | **MereCinema**(국문 병기 시 MereCinema (맑은시네마)) | Mere Cinema, MERECINEMA(본문), MC(본문) | 법인명은 © "MereCinema, Inc."만 |
| 회사 정체 | **Seoul-based film company** | film production company(제작만 하는 것처럼 읽힘), studio | title만 "Korean Film Production & Distribution"(검색어) |
| 맑은시네마 역할 | **Production / Distribution / Production Service** | Co-production, Co-presenter, Production Services(복수), Line Production | U8 확정. MC Global "Seoul Production Service"와 같은 단수 |
| 해외 작품 한국 쪽 직함 | **… (Korea)** 예: Producer (Korea), Executive Producer (Korea) | Korean Producer, Local Producer | 이미 IAH "Producer (Korea)"가 있음 |
| 해외 작품의 한국 배급 | **Distribution (Korea)** | Korean Distribution | 회사 줄 |
| 외부 OTT | **Watch MC Films**(메뉴, 확정) | Watch MereCinema | 5장 대안 참고 |
| 영상 종류 | **Trailer / Teaser / Behind the Scenes** | BTS, Making | 확정 |
| 크레딧 블록 | **Key Crew / Full credits / Companies / Cast / Directed by** | Staff, All credits | |
| 팀 직함 | **… Department / … Crew / 직함 복수형** | … Team | 2-9 C26~C35 |
| 총괄·책임 | **Head of … / … Manager / … Coordinator** | … & Marketing(총괄 누락), Team Leader | 2-9 C1·C2·C6·C36 |
| 연도 | 제작연도(카드·팝업 같음) | 개봉연도와 혼용 | U13 확정 |
| 이름 | 한국인 성 먼저·성 대문자·이름 붙여 씀(LEE Wanmin) / 해외 이름 먼저·성 대문자(Davy CHOU) | LEE Il-hwa(하이픈) | romanization 1-0 확정 |

---

## 4. SEO — title / meta description

| 항목 | 제안 | 길이 | 근거 |
|---|---|---|---|
| title | **MereCinema (맑은시네마) — Korean Film Production & Distribution** | 약 60자 | "MereCinema"·"맑은시네마"·"Korean film production" 세 검색어를 한 줄에. "Production Service"는 description에 |
| meta description A안(권장) | **Korean film company MereCinema (맑은시네마), based in Seoul — production, distribution and production services since 2014. Return to Seoul, Archaeology of Love and more.** | 약 160자 | 대표작 제목이 검색어 역할(작품명으로 들어오는 프로그래머·기자) |
| meta description B안(작품명 없이) | **Korean film company MereCinema (맑은시네마), based in Seoul — production, distribution and production services since 2014. Posters, trailers and full credits of our films.** | 약 165자 | Return to Seoul 제목을 검색 결과 맨 앞에 내걸지 않으려면(0번 4와 연결, 6장 Q5) |
| og:title | MereCinema (맑은시네마) — Films (유지) | | |
| og:description | **Seoul-based film company — production, distribution and production services since 2014. Posters, trailers and full credits.** | 약 125자 | |
| h1 (선택) | 지금 h1 = 슬로건(회사명 없음). 화면은 그대로 두고 h1 안에 화면에 안 보이는 "MereCinema — " 글자를 넣는 방법이 있음 | | 구조 변경이라 **Programmy·Designy 확인**, 효과는 작음(첫 화면 문장 A안이 회사명을 담으면 충분) |
| 구조화 데이터 | Organization·Movie 목록 이미 있음 — 유지 | | |

---

## 5. 바꾸지 않은 것(확정 문구)과 대안 제안

| 확정 문구(근거) | 대안 제안(참고만) |
|---|---|
| 슬로건 "CINÉMATOGRAPHE, INNER VITAL MOVEMENT"(U6) | 바꾸지 않음. 뜻은 ABOUT 3문단 첫 문장("For us, cinema is an inner vital movement.")에서 풀어 줌 |
| 역할 3종 Production / Distribution / Production Service(U8) | "Production Services"(복수)가 영어 관용에 조금 더 가깝지만, MC Global 단수와 맞추려면 현행 유지가 낫다 |
| Return to Seoul 역할 = Production(U8·U12) | 역할은 유지, 회사 줄만 보완(2-5) |
| Return to Seoul Key Crew: Producer / Associate Producer / Production Manager(7-0) | 없음 |
| 메뉴 FILMS · CONTACT · WATCH MC FILMS ↗(U9·D4) | "Watch MC Films"는 해외 방문자가 MereCinema와 같은 브랜드인지 모를 수 있음 → 대안 "Watch Our Films ↗" 또는 "Watch on MC Films ↗" |
| 차기작 영문 제목 Housewife Mr. YANG(U11) | 없음 |
| BEHIND THE SCENES 라벨(D6) | 없음 |
| 이름 규칙·Title Case 제목·출처 표시 안 함(U5·D2·D3·D15) | 없음 |
| Return to Seoul 칸·오스카 문구 유지(D4) | 출품 국가 "(Cambodia)" 보완만(2-10 F3, 선택) |
| Contact 정보·© 문구 | 없음(문의 안내 한 줄만 선택 제안) |
| 팝업 Cast 목록(배우 이름) | 크레딧 사실 정보라 유지. 단 title·description·og·ABOUT·수상 줄에는 배우 이름을 넣지 않음(mcglobal 셀럽 원칙과 같음) — 이번 제안도 지킴 |

---

## 6. 확인 필요 사항 (사용자)

| # | 질문 | 걸린 제안 | 답이 없을 때 |
|---|---|---|---|
| Q1 | Production Service 4편(Vanishing, #jesuislà, T.A.N.K 2, Cities of Last Things)에서 맑은시네마가 한 일이 무엇인지(한국 촬영 대행 / 캐스팅 / 후반 등), 4편이 같은지 | 2-8 | 라벨만 유지, 설명 추가 안 함 |
| Q2 | Vanishing 남윤석 — 프랑스 원 크레딧 직함(Producer? Line Producer? Korean Producer?) | C4 | "Producer (Korea)"로 분리 |
| Q3 | #jesuislà 남윤석·하민호 — 원 크레딧 직함(KMDb는 기획 / 총괄프로듀서, 소속 키스톤필름코리아) | C3 | "Executive Producer (Korea)" |
| Q4 | Return to Seoul 회사 줄에 Aurora Films·Vandertastic·Frakas Productions(공식 배급사 크레딧)를 함께 적을지 — D3(KOBIS 기준)의 예외 | 0번 4, 2-5 | **현재대로 두면 단독 제작사로 읽힐 위험이 남음** |
| Q5 | meta description에 Return to Seoul 제목을 넣을지(A안) / 빼고 쓸지(B안) | 4장 | A안 |
| Q6 | ABOUT의 "blockchain" 삭제 여부, "AI"를 남길지(관련 작품·사업이 있으면 남김) | 2-6 3문단 | 제안문(VR to AI, blockchain 삭제) |
| Q7 | 전업주부 양과장 진행 단계(개발 / 제작 중 / 공개 일정 확정) | 2-3 | Coming soon 유지 |
| Q8 | 수상·부문 공식 영문명(Maverick Award, Actor Award, Best New Actor, Narrative Feature Audience Award, Film Forum Choice, Wildflower Film Awards Korea) | 2-10 F2·F5 | 현재 표기 유지, 확인되는 대로 교체 |
| Q9 | 한국 크레딧 "기획"을 "Executive Producer"로 옮기는 기준(U3-c 미정). Han River는 손병옥이 Producer와 Executive Producer에 둘 다 나옴 | 2-9 외 | 현행(Executive Producer) 유지 |
| Q10 | 이일화 영문 표기(주연급 영문 확인 Q8과 함께) | C9 | "LEE Ilhwa"(규칙 적용) |
| Q11 | 타이틀 서체: ALB(민병국) "Title Design" / HR(어랑 김세종) "Title Calligraphy" — 둘 다 손글씨면 "Title Calligraphy"로 통일 | 직함 통일 | 현행 유지 |
| Q12 | ALB Key Crew Screenplay에 하민호(원문 "각색")가 함께 들어감 — "Screenplay"로 둘지 "Adaptation"으로 나눌지 | Key Crew | 현행 유지 |

---

## 반영 순서 제안 (승인 후 Programmy)
1. head(title·description·og) → 첫 화면 문장 → ABOUT(Designy 캡처 확인)
2. `data/films.json`: 직함 C1~C35 + `company_labels`에 "Distribution (Korea)" 추가 + (승인 시) Return to Seoul 회사 줄 → `python3 tools/build.py && python3 tools/check.py`
3. 선택 항목(C36~C46, Contact 한 줄, Full credits 개수 표기)은 사용자가 고른 것만
