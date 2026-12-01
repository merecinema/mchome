# Films 크레딧 영문 병기 — 로마자 초안 · 원문 대조
상태: **초안** (Planny) — 1장 사용자 확인 전. 공개 데이터 아님
작성일: 2026-12-01 / 작성: Planny
관련 문서: `docs/specs/2026-12-01-films-data-draft.md`(이하 "데이터 초안" — **이 작업에서 수정하지 않음**), `docs/specs/2026-12-01-films-redesign.md` 7-0(사용자 결정), 4-4(Key Crew 직함)
대상: 크레딧 **스태프** 이름(사람). 출연자 이름 병기는 범위 밖(1-0 Q8)

반영한 사용자 결정 (7-0)
- 크레딧 이름 = 영문·한글 병기. 한국인 = **성 먼저·성 대문자**(LEE Wanmin 이완민), 해외 = **이름 먼저·성 대문자**(Davy CHOU).
- 공식 영문 미확인 이름 = **국립국어원 로마자 표기법으로 초안** → 주요 스태프만 사용자 확인(1장).
- '조나단박/조나단 박' = Bekdu 감독 K.Jonathan PARK와 같은 사람 → 영문 하나로 통일.
- 스태프 출처 = KMDb(+ 해외 작품은 공식 배급사 크레딧 보완). 작품 정보·출연자 = KOBIS 기준.

**Programmy에게:** 구현에 바로 쓸 값은 3장 "영문(표시안)" 칸이다. 단 1장에서 ★ 표시한 이름은 사용자 답이 오면 바뀔 수 있다. 1-0의 Q1(하이픈)·Q2(성씨) 답에 따라 공식 표기 이름이 한꺼번에 바뀔 수 있으니, 바꾸기 쉬운 형식(사람별 `{"en","ko"}` — F-P1)으로 넣어 두면 된다.

---

## 1. 사용자 확인 목록 (주요 스태프)

### 1-00. 사용자 결정 (2026-12-01) — 아래 표의 추천과 다르면 이것이 우선

Q1 붙여 쓰기 · Q2 공식 성 철자 그대로 · Q3~Q7 추천대로 · **Q8 출연자는 주연급만 영문 병기** · 1-1 출처 충돌은 모두 추천안 · Return to Seoul Producer 라벨 = 해외 크레딧 기준(Producer: Charlotte VINCENT, Katia KHAZAK / Associate Producer: HA Minho / Production Manager: Rémi VEYRIÉ, K. Jonathan PARK). 1-3 Key Crew ★ 줄은 별도 확인 전까지 추천안으로 적용.

### 1-0. 먼저 정할 규칙 (답 하나로 여러 이름이 함께 바뀜)

| # | 질문 | Planny 추천 (결정 아님) |
|---|---|---|
| **Q1** | **하이픈**: 이름 음절을 붙여 쓸까? (LEE Wanmin, MIN Byungkook) — 붙여 쓰면 현재 사이트 감독 표기 4개가 바뀜(MIN Byung-Kook → MIN Byungkook, LEE Sang-Min → LEE Sangmin, LEE Moo-Young → LEE Mooyoung, MAENG Ju-Hyun → MAENG Juhyun) | **붙여 쓰기.** 사용자 예시(LEE Wanmin)와 같고, 국어원 표기법 원칙도 "이름은 붙여 씀(붙임표 허용)"이다 |
| **Q2** | **공식 표기의 성 철자**: KMDb 영문명 중 4-4 관용 표와 다른 성(Jeong 정, Choe 최, Gim 김, Bak·Pak 박, Sin 신, O 오, Gwak 곽, Gang 강, Jo 조, Im 임, Yi 이, Seon 선, Eom 엄, Byeon 변, Paik 백, Her 허, Ju 주, Yu 유, Sim 심, Go 고, An 안)을 **그대로** 둘까, 관용(JUNG, CHOI, KIM, PARK…)으로 **바꿀까**? | **그대로**(공식 표기 존중). 단 같은 페이지에 CHOI와 CHOE, JUNG과 JEONG이 함께 보인다. 통일을 원하면 '바꾸기' — 이 경우 공식 표기 약 55명(Jeong 13명 포함)이 바뀜 |
| **Q3** | **서양식 이름을 쓰는 한국인**: K. Jonathan PARK(조나단 박), Steve M. CHOE(최민영 — KMDb 영문명이 "Steve M. Choe")는 성 먼저 규칙의 예외로 **이름 먼저**를 유지할까? | **예외로 이름 먼저 유지**(본인 표기로 보임. 현재 사이트도 K.Jonathan PARK) |
| **Q4** | **한글 표기가 없는 해외 스태프**: 출처에 라틴 문자로만 있는 사람(KMDb의 Bertrand Prévot·Marion Bernard·Jeremy Tondeur·Barbara Juniot, Les Films du Losange 보완분 Laure Badufle·Dounia Sichov 등 11명)은 **영문만** 쓸까, 한글을 새로 만들까(외래어 표기법 초안)? | **영문만**. 한글을 지어내면 근거 없는 표기가 생김 |
| **Q5** | **원어 철자를 못 찾은 해외 스태프 14명**(온야 못젝, 포레스트 엣슬러, 카니타 티쓰, 이안 케를록 — 리턴 투 서울 / 가엘 프랑소와, 나탈리 시젤, 파스칼 시젤, 에밀리 세르바 — 사랑의 고고학 / 쥴리앙, 아리나, 파스칼 — #아이엠히어 / 쿠리하라 마리 — 천화 / 교녕, 장지에 — 한강블루스): 한글만 표시할까, 원어 철자를 받아 넣을까? (모두 Key Crew 아님) | **한글만 표시**하고 원어 철자를 알면 받아 넣기. 한글에서 원어를 거꾸로 추측하지 않음 |
| **Q6** | **중화권 이름 순서**: 호위딩 = "Wi Ding HO"(규칙대로 이름 먼저) / "HO Wi Ding"(성 먼저 — 중화권 영화제 관행). 호지흔도 같음 | **Wi Ding HO** — 현재 사이트·KMDb가 "Wi Ding Ho" 순서 |
| **Q7** | **같은 사람으로 본 이름**(작품이 달라도 한글 이름·업무가 겹쳐 같은 영문을 씀): 하민호, 남윤석, 방한솔, 이용국, 신동한, 강동건, 이충연, 김주영, 최치열, 진현정, 손진우, 손리창, 김진웅, 최성은, 김상혁, 이진보, 맹주현(천화 현장기록 = A Day, Seoul 감독), 손창환. 다른 사람이 섞여 있으면 알려 주기 | 이대로(모두 맑은시네마·키스톤 계열 작품에서 같은 업무) |
| **Q8** | **출연자 이름도 병기할까?** (데이터 초안 D13⑤. 이번 표는 스태프만) | 하려면 주연급만 KMDb 영문으로 별도 작업. KMDb 영문 출연명에는 오류가 보임(배니싱 유연석 = "An Yeon-seok") |

### 1-1. 출처끼리 영문이 다른 이름 (데이터 초안 D13②)

| 한글 (작품) | 추천 | 대안 | 근거 |
|---|---|---|---|
| ★ 신보경 (리턴 투 서울 미술) | **SHIN Bokoung** | SHIN Bokyung | 공식 배급사 Les Films du Losange "SHIN Bo-Koung"과 AlloCiné "Bo Koung Shin"이 **서로 같다** → 엔딩 크레딧(본인 표기)일 가능성. KMDb "Shin Bo-kyung"은 표준 로마자로 바꾼 값으로 보임 |
| ★ 이충연 (리턴 투 서울·사랑의 고고학 의상) | **LEE Chungyeon** | YI Choongyun | KMDb 두 작품에서 "Lee Chungyeon"으로 같음. Losange "YI Choong-Yu"는 AlloCiné "Choong-Yun Yi"와 비교하면 끝 글자가 빠진 것으로 보여 신뢰도가 낮다. 엔딩 크레딧 표기를 따르려면 대안 |
| ★ 강동건 (리턴 투 서울·사랑의 고고학 조명) | **KANG Donggeon** | KANG Donggun | KMDb 두 작품 "Kang Dong-geon". AlloCiné "Kang Dong-Gun"은 공식 아님(보조 출처) |
| ★ 남윤석 (사랑의 고고학·천화·배니싱·#아이엠히어 제작) | **NAM Yunseok** | NAM Yoonseok | KMDb 네 작품 "Nam Yun-seok"(공식). IMDb Pro·Filmstarts·프랑스 TV 편성표의 배니싱·#아이엠히어 크레딧은 "Yoon-Seok Nam"(공식 아님이지만 해외 제작사 크레딧에서 온 값으로 보임). **본인에게 물을 수 있으면 그 답이 가장 확실** |
| 하민호 | **HA Minho** | — | KMDb "Ha Min-ho", AlloCiné "Min-Ho Ha", 현재 사이트 "HA Minho" — 철자가 모두 같아 충돌 없음 |
| 최치열 | **CHOI Chiyoul** | — | KMDb "CHOI CHI YOUL", Losange "CHOI Chi-Youl" — 철자 같음 |
| ★ 조나단박 / 조나단 박 | **K. Jonathan PARK** | K.Jonathan PARK | 사용자 결정(Bekdu 감독과 같은 사람). AlloCiné "K. Jonathan Park", mcglobal 연락처 "K. Jonathan PARK"는 **점 뒤 띄어 씀**, 현재 films만 붙여 씀(기획서 U5 질문 중 미답 부분) |
| Jeremy Tondeur (리턴 투 서울 키 그립) | **Jeremy TONDEUR** | Jérémy TONDEUR | KMDb 원문은 악센트 없음, AlloCiné는 "Jérémy" |
| ★ 에릭 라티고 (#아이엠히어 감독) | **Éric LARTIGAU** | Eric LARTIGAU | 현재 사이트 "Éric"(프랑스어 원 철자). KMDb 영문 "Eric"은 악센트를 뺀 값 |
| ★ 에드아르드 웨일 / 에도우아드 웨일 (#아이엠히어) | 영문 **Edouard WEIL**, 한글은 **에드아르드 웨일**로 하나만 | 한글 "에도우아드 웨일" | KMDb 한글 페이지가 제작자 칸과 프로듀서 칸에 서로 다른 한글을 썼고, 영문은 "Edouard Weil" 하나 → 같은 사람. 한글은 사람 하나에 하나만 쓰는 것이 맞아 먼저 나온 제작자 칸 표기를 추천 |

### 1-2. 기존 사이트와 다른 감독 영문 (데이터 초안 D13③)

| 작품 | 한글 | 추천 | 현재 사이트 | KMDb 영문 | 근거 |
|---|---|---|---|---|---|
| Archaeology of Love | 이완민 | **LEE Wanmin** | LEE Wanmin | Lee Wan-min | 사용자 예시 그대로. 바뀌지 않음 |
| ★ A Living Being | 민병국 | **MIN Byungkook** | MIN Byung-Kook | Min Byung-kook | 철자는 KMDb·사이트가 같고 하이픈만 Q1에 따라 정리. (HanCinema "Min Byeong-kook", AsianWiki "Min Byung-Guk"처럼 다른 철자도 있으나 공식 아님) |
| ★ Warm After All | 이상민 | **LEE Sangmin** | LEE Sang-Min | **LEE Sangmin** | KMDb 영문이 이미 추천 형식과 같음 |
| ★ Han River | 이무영 | **LEE Mooyoung** | LEE Moo-Young | Lee Moo-young | 철자 같음, 하이픈만 정리(Q1) |
| ★ A Day, Seoul | 맹주현 | **MAENG Juhyun** | MAENG Ju-Hyun | 미등록 | 사이트 철자 유지, 하이픈만 정리(Q1) |
| Metaverse – VR | 하민호 | **HA Minho** | HA Minho | Ha Min-ho | 바뀌지 않음 |
| ★ Bekdu | 조나단 박 | **K. Jonathan PARK** | K.Jonathan PARK | 미등록 | 1-1 참고(점 뒤 띄어쓰기) |
| ★ #iamhere | 에릭 라티고 | **Éric LARTIGAU** | Éric Lartigau | Eric Lartigau | 1-1 참고 |
| ★ Cities of Last Things | 호위딩 | **Wi Ding HO** | Wi Ding Ho | Wi Ding Ho | Q6 |
| Return to Seoul | 데이비 추 | **Davy CHOU** | Davy Chou | Davy Chou | Losange "Davy CHOU" |
| Vanishing | 드니 데르쿠르 | **Denis DERCOURT** | Denis Dercourt | Denis Dercourt | 성 대문자만 |
| T.A.N.K 2 | (미등록) | **Samuel BODIN** | Samuel Bodin | 미등록 | 성 대문자만. 한글 없음(Q4) |
| L'Enfant et le Poulpe | (미등록) | **Nils BOUVYER** | Nils Bouvyer | 미등록 | 성 대문자만. 한글 없음(Q4) |

### 1-3. 작품별 Key Crew 확인표

- 범위: 감독 + 기획서 4-4 Key Crew 직함(각본·제작/프로듀서·기획·공동제작·촬영·조명·미술·편집·음악·사운드·의상·분장·VFX·캐스팅)에 해당하는 **사람**만. 회사·업체는 뺌.
- **★ = 사용자가 봐야 할 줄**(초안·출처 충돌·공식 아닌 출처·규칙 예외). ★ 없는 줄은 공식 표기를 규칙(성 대문자·붙여 쓰기·순서)대로만 바꾼 것 — 훑어보기만 하면 됨.
- 근거 칸: "공식 KMDb" = KMDb 영문 크레딧, "공식 Losange" = 배급사 Les Films du Losange, "보조" = 공식 아닌 공개 크레딧(AlloCiné·Filmstarts 등), "초안" = 국어원 로마자 표기법으로 Planny가 만든 값.

**Return to Seoul**

| 직함 | 한글 | 영문(안) | 근거 |
|---|---|---|---|
| 감독·각본·제작자 | 데이비 추 | Davy CHOU | 공식 Losange·KMDb |
| 각색(한국어 윤색) | 임나무 | LIM Namoo | 공식 KMDb "Namoo LIM"(순서만 바꿈) |
| ★ 각본 협력 | (한글 없음) | Laure BADUFLE | 공식 Losange(KMDb 없음, 7-0 D7·D14 보완) — Q4 |
| ★ 제작자 | 샬롯 뱅상 | Charlotte VINCENT | 보조 — AlloCiné "Producteur", Cineuropa·IMDb Pro도 같은 철자(검색 확인) |
| 제작자 | 하민호 | HA Minho | 공식 KMDb |
| ★ 프로듀서 | 레미 베리에 | Rémi VEYRIÉ | 보조 — AlloCiné. **해외 크레딧 직함은 'Directeur de production'(Production Manager)** → 2-2 ④ |
| ★ 프로듀서 | 조나단박 | K. Jonathan PARK | 사용자 결정 + AlloCiné. 해외 직함 역시 'Directeur de production' |
| 촬영 | 토마스 파벨 | Thomas FAVEL | 공식 Losange |
| ★ 조명 | (한글 없음) | Bertrand PRÉVOT | KMDb 원문이 라틴 문자 — Q4 |
| ★ 조명 | 강동건 | KANG Donggeon | 1-1 |
| ★ 미술 | 신보경 | SHIN Bokoung | 1-1 |
| 미술 | 최치열 | CHOI Chiyoul | 공식 KMDb·Losange |
| ★ 편집 | (한글 없음) | Dounia SICHOV | 공식 Losange — Q4 |
| ★ 음악 | (한글 없음) | Jérémie ARCACHE, Christophe MUSSET | 공식 Losange — Q4 |
| ★ 사운드 | 디아크 | (표시 안 함) | KMDb 동시녹음 — 업체명으로 보임. 사람 이름이면 알려 주기 |
| ★ 사운드·믹싱 | (한글 없음) | Dirk BOMBEY (Sound), Vincent VILLA (Mixing) | 공식 Losange — Q4 |
| ★ 의상 | 이충연 | LEE Chungyeon | 1-1 |
| ★ 의상 | (한글 없음) | Claire DUBIEN | 공식 Losange — Q4 |
| 분장 | 김주영 | KIM Juyoung | 공식 KMDb "Kim Ju-young" |

**Archaeology of Love**

| 직함 | 한글 | 영문(안) | 근거 |
|---|---|---|---|
| 감독·각본·공동제작 | 이완민 | LEE Wanmin | 공식 KMDb + 현재 사이트 |
| 제작 | 하민호 | HA Minho | 공식 KMDb |
| ★ 제작 | 남윤석 | NAM Yunseok | 1-1 |
| 프로듀서 | 방한솔 | BANG Hansol | 공식 KMDb |
| 촬영 | 김지현 | KIM Jihyun | 공식 KMDb "Jihyun Kim" |
| ★ 조명 | 강동건 | KANG Donggeon | 1-1 |
| 편집 | 이연정 | LEE Yeonjung | 공식 KMDb "Lee Yeon Jung" |
| 음악 | 이민휘 | LEE Minhwi | 공식 KMDb "Minhwi Lee" |
| 사운드(동시녹음) | 고수복 | GO Subok | 공식 KMDb (성 Go — Q2) |
| 사운드(믹싱) | 홍성준 | HONG Seongjun | 공식 KMDb "Hong seongjun" |
| ★ 의상 | 이충연 | LEE Chungyeon | 1-1 |
| 분장 | 김주영 | KIM Juyoung | 공식 KMDb |

**A Living Being**

| 직함 | 한글 | 영문(안) | 근거 |
|---|---|---|---|
| ★ 감독·각본 | 민병국 | MIN Byungkook | 1-2 |
| 각색·제작자·프로듀서 | 하민호 | HA Minho | 공식 KMDb |
| ★ 제작자 | 남윤석 | NAM Yunseok | 1-1 |
| 촬영 | 추경엽 | CHOO Kyoungyeob | 공식 KMDb "CHOO Kyoung-yeob" |
| 미술 | 이희정 | LEE Heejeong | 공식 KMDb "Lee hee jeong" |
| ★ 편집 | 최민영 | Steve M. CHOE | 공식 KMDb "Steve M. Choe" — Q3(이름 먼저 예외) |
| 음악 | 이병훈 | LEE Byunghoon | 공식 KMDb |
| 사운드(현장녹음) | 정종호 · 곽기남 | JEONG Jongho · GWAK Ginam | 공식 KMDb (성 Gwak — Q2) |
| 사운드 | 이인규 · 성윤용 | LEE Ingyu · SUNG Yoonyong | 공식 KMDb |
| 의상 | 정진주 | JEONG Jinju | 공식 KMDb |
| 분장 | 장은정 | JANG Eunjung | 공식 KMDb |
| VFX | 김상혁 | KIM Sanghyeuk | 공식 KMDb "Kim Sang hyeuk" |

**Vanishing**

| 직함 | 한글 | 영문(안) | 근거 |
|---|---|---|---|
| 감독 | 드니 데르쿠르 | Denis DERCOURT | 공식 KMDb·현재 사이트 |
| 제작자 | 알렉시스 단텍 | Alexis DANTEC | 공식 KMDb |
| ★ 제작자 | 남윤석 | NAM Yunseok | 1-1 |
| 촬영 | 악셀 코스네프로이 | Axel COSNEFROY | 공식 KMDb |
| ★ 사운드 | 자비에 드레이퍼스 | Xavier DREYFUSS | 보조 — Filmstarts(독일) "Ton-Designer". KMDb 영문 없음 |

**#jesuislà – #iamhere**

| 직함 | 한글 | 영문(안) | 근거 |
|---|---|---|---|
| ★ 감독·각본 | 에릭 라티고 | Éric LARTIGAU | 1-1 |
| 각본 | 토마스 비더게인 | Thomas BIDEGAIN | 공식 KMDb |
| ★ 제작자·프로듀서 | 에드아르드 웨일 | Edouard WEIL | 1-1 (한글 둘 중 하나) |
| ★ 제작자 | 앨리스 지라드 | Alice GIRARD | 보조 — 프랑스 TV 편성표 크레딧, 검색 요약(Unifrance·Academie) |
| ★ 기획·총괄프로듀서 | 남윤석 | NAM Yunseok | 1-1 |
| 총괄프로듀서 | 하민호 | HA Minho | 공식 KMDb |
| ★ 제작부-프로듀서 | 이정석 | LEE Jeongseok | 초안 (키스톤필름코리아 소속 프로듀서 — Key Crew에 넣을지는 U3-c) |
| ★ 촬영 | 로랑 탕기 | Laurent TANGY | 보조 — 검색 요약(Unifrance "Directeur de la photo") |
| 미술감독 | 최치열 | CHOI Chiyoul | 공식 KMDb |
| 의상실장 | 김하경 · 이혜란 | KIM Hakyung · YI Hyeran | 공식 KMDb (성 Yi — Q2) |
| 분장실장 | 이정숙 · 한은경 | YI Jeongsuk · HAN Eunkyoung | 공식 KMDb ("Eun-kyoung Han" 순서만 바꿈) |
| ★ 캐스팅 디렉터 | 신재연 | SHIN Jaeyeon | 초안 |

**Cities of Last Things**

| 직함 | 한글 | 영문(안) | 근거 |
|---|---|---|---|
| ★ 감독·각본·제작자 | 호위딩 | Wi Ding HO | 공식 KMDb "Wi Ding Ho" — Q6 |
| ★ 제작자 | 호지흔 | Chih Hsin HU | **보조 + 추정** — Cineuropa·Box Office Mojo 제작자 목록의 "Chih Hsin Hu"(胡智欣으로 보임)가 한자음 '호지흔'과 맞아 짝지음. 원 크레딧 확인 필요 |
| 기획 | 마이클 호간 · 존 페노티 | Michael HOGAN · John PENOTTI | 공식 KMDb (해외 출처 직함은 Executive Producer) |
| 촬영 | 장 루이 비알라드 | Jean-Louis VIALARD | 공식 KMDb |

**Warm After All**

| 직함 | 한글 | 영문(안) | 근거 |
|---|---|---|---|
| ★ 감독·각본·제작투자 | 이상민 | LEE Sangmin | 1-2 |
| ★ 프로듀서 | 이인수 | LEE Insu | 초안 |
| 제작투자 | 이성준 | LEE Seongjun | 공식 KMDb "Lee seong-jun" |
| ★ 제작투자 | 구성우 | KOO Seongu | 초안 |
| 촬영 | 김문일 | KIM Munil | 공식 KMDb |
| 조명 | 김희태 · 조상원 | KIM Huitae · JO Sangwon | 공식 KMDb (성 Jo — Q2) |
| 미술 | 홍재선 | HONG Jaeseon | 공식 KMDb |
| 편집 | 박영삼 | PARK Yeongsam | 공식 KMDb |
| ★ 음악 | 한성은 | HAN Seongeun | 초안 |
| 음악 | 정유리 | JEONG Yuri | 공식 KMDb |
| 사운드 | 이진희 · 김용주 | LEE Jinhee · KIM Yongju | 공식 KMDb |
| 의상 | 신지영 | SIN Jiyeong | 공식 KMDb (성 Sin — Q2) |
| 분장 | 박혜선 | PARK Hyeseon | 공식 KMDb |
| VFX | 우제현 | WOO Jehyeon | 공식 KMDb |

**Han River**

| 직함 | 한글 | 영문(안) | 근거 |
|---|---|---|---|
| ★ 감독·각본·기획 | 이무영 | LEE Mooyoung | 1-2 |
| 각본 | 한창성 | HAN Changseong | 공식 KMDb |
| ★ 제작자·기획 | 손병옥 | SON Byeoungohk | 공식 KMDb "Son Byeoung Ohk" — 붙여 쓰면 읽기 어려움. Q1 예외로 "SON Byeoung-ohk"를 허용할지 |
| 공동제작 | 임희철 | IM Heechul | 공식 KMDb "HEE CHUL IM"(순서만 바꿈) |
| 제작투자 | 하민호 | HA Minho | 공식 KMDb |
| ★ 제작투자 | 손창환 | SON Changhwan | 초안 |
| 촬영 | 김용흥 | KIM Yongheung | 공식 KMDb |
| 조명 | 이선영 | LEE Sunyoung | 공식 KMDb |
| 미술 | 정현철 | JEONG Hyeoncheol | 공식 KMDb |
| 편집 | 김상범 · 김재범 | KIM Sangbum · KIM Jaebeom | 공식 KMDb |
| 음악 | 장영규 | JANG Younggyu | 공식 KMDb |
| 사운드 | 정인호 · 이승철 | JEONG Inho · LEE Seungchul | 공식 KMDb |
| 의상·분장 | 최문희 | CHOE Munhui | 공식 KMDb (성 Choe — Q2) |
| VFX | 조용석 | JO Yongseok | 공식 KMDb |
| 캐스팅 | 신준호 | SIN Junho | 공식 KMDb |

**크레딧 없는 5편**(Metaverse – VR, T.A.N.K 2, A Day, Seoul, Bekdu, L'Enfant et le Poulpe)은 감독만 — 1-2 표.

**확인 목록 규모:** 1-0 규칙 질문 8개 + 1-1 출처 충돌 10줄(★ 7) + 1-2 감독 13줄(★ 7) + 1-3 Key Crew 104명분(작품별 줄 기준, ★ 37줄). ★가 아닌 줄은 공식 표기를 규칙대로만 바꾼 것.

---

## 2. 원문 대조 결과 (데이터 초안 D2)

### 2-1. 대조 방법과 범위 (2026-12-01)

| 대상 | 대조한 페이지 | 결과 |
|---|---|---|
| 스태프 한글 이름·직함 | KMDb `/credit` 8편(리턴 투 서울, 사랑의 고고학, 천화, 배니싱, #아이엠히어, 행복도시, 짐작보다 따뜻하게, 한강블루스) | **이름 옮겨 적기 오류 0건** |
| 출연 한글 이름·배역 | KMDb `/credit` 8편 | **오류 0건** |
| 출연(KOBIS 기준) | KOBIS 모바일 상세 9편(위 8편 중 KOBIS 미등록인 행복도시를 뺀 7편 + 어떤날, 서울·백두 대간. 행복도시는 KOBIS 미등록, 메타버스는 출연 미등록) | **오류 0건** |
| 스태프 영문 이름 | KMDb 영문 `/eng/…/credit` 8편(위와 같은 작품) | **철자 오류 0건**, 한글↔영문 짝 1건 의심(아래 ①) |
| 해외 배급사 크레딧 | Les Films du Losange(리턴 투 서울) | 데이터 초안 표기와 같음 |

- 방법: 데이터 초안의 표를 그대로 붙여 넣고 원 페이지와 **한 글자씩 비교해 다른 것만** 보고하게 했다(페이지를 받아 작은 모델이 비교하는 도구). 긴 목록을 그대로 다시 옮겨 적게 하는 방식은 도구가 거부했다.
- **비교의 신뢰도 점검:** 천화 출연 목록에 일부러 틀린 이름 1개(송현희 → "송현이")를 넣어 보냈고, **도구가 그 1개를 정확히 찾았다**. 반대로 짐작보다 따뜻하게에서는 목록에 있는 이름(각본·손형석·조세희)을 "빠졌다"고 잘못 보고한 일이 1번 있었다(직접 확인 결과 목록에 있음 — 정정 대상 아님).
- 대조하지 않은 것: KMDb 영문 출연명(스태프만 대상), KMDb 상세 페이지의 수상·노트, 회사명 표기, 사랑의 고고학 "풀 크레딧 이미지"(엔딩 크레딧 스캔).

### 2-2. 정정·주석 목록 (데이터 초안은 고치지 않음 — 구현 때 이 표를 따를 것)

옮겨 적기 오류는 없었다. 아래는 **데이터 초안의 메모가 틀렸거나**(①~④) **원 출처 자체에 문제가 있는 것**(⑤~⑨)이다.

| # | 데이터 초안 위치 | 초안 내용 | 정정 / 확인 결과 | 근거 |
|---|---|---|---|---|
| ① | 2-E 리턴 투 서울 조명지원 | 김지연 = Kim Jiyeong | **짝은 순서상 맞지만 발음이 다름**(지연 ≠ 지영). 한글 페이지 "김지연", 영문 페이지 "Kim Jiyeong". 어느 쪽이 맞는지 원문만으로 판단 불가 → 3장은 한글 기준 초안 **KIM Jiyeon**(공식 영문 보류) | KMDb 한글·영문 크레딧(조명지원 10명이 같은 순서) |
| ② | 0-1 표, 2-1 출연 머리말 | KMDb 출연 "더보기 뒤 미수집분 있음" | **틀림.** 크레딧 페이지 출연 44명이 모두 보이고 숨은 출연은 없음(초안에 44명 다 있음). "더보기"는 상단 요약 줄의 펼침 버튼 | KMDb F/57659/credit |
| ③ | 2-1 출연, 4장 D3 | 허진(KOBIS) / 허옥숙(KMDb) **≠** | **같은 사람**(허진 = 예명, 허옥숙 = 본명). 같은 할머니 역. 7-0 D3대로 **KOBIS "허진"** 사용 | Losange 출연 "HUR Ouk-Sook", German Films "Heo Jin", AsianWiki·HanCinema 별칭 "허옥숙" |
| ④ | 2-1 Key Crew | Producer 후보 = 레미 베리에, 조나단박(KMDb "프로듀서") | 해외 크레딧에서 두 사람의 직함은 **Directeur de production**(Production Manager)이다. 해외 크레딧의 Producer는 Charlotte Vincent·Katia Khazak(Aurora Films — Katia Khazak은 KMDb에 없음), 하민호는 Producteur associé. Key Crew "Producer" 라벨에 넣을지 다시 정해야 함(U3-c, Programmy가 임의로 정하지 말 것) | AlloCiné 리턴 투 서울 크레딧, Cineuropa(검색 요약) |
| ⑤ | 2-E 리턴 투 서울 이충연 | Losange "YI Choong-Yu" — 이충연인지 미확인 | Losange 원문은 실제로 "YI Choong-Yu"(초안이 맞게 옮김). AlloCiné "Choong-Yun Yi"(Chef costumier)와 비교하면 **Losange 쪽 끝 글자 누락**으로 보임. 같은 작품·같은 직함이므로 이충연과 **같은 사람으로 봄** | Losange, AlloCiné |
| ⑥ | 2-E 한강블루스 추출 메모 | 영문 페이지 "Producer-공동제작"에 Son Byeoung Ohk·HEE CHUL IM 두 명 | **추출 오류 아님 — 원 출처끼리 다름.** 영문 페이지는 손병옥을 제작자·공동제작·제작투자·기획 모두에 적었고, 한글 페이지 공동제작은 임희철 한 명. 7-0 D3 원칙에 따라 **한글 페이지 기준(공동제작 = 임희철)** | KMDb K/15527 한글·영문 크레딧 |
| ⑦ | 2-E #아이엠히어 | 김대림 = Kim Dea-rim | 원문 그대로 맞음. 다만 "Dea"는 "Dae"(대)의 오기 가능성 → 공식 표기로 두되(KIM Dearim) 메모 | KMDb F/49492 영문 |
| ⑧ | 2-6 #아이엠히어 통역 | 이나무 | 원문 그대로 맞음. 리턴 투 서울의 번역 담당 **임나무**(Namoo LIM)와 이름이 한 글자만 다르고 업무(통역·번역)가 같아 **원문 오기 가능성** — 사용자 확인 전까지 별개 인물로 초안(LEE Namu) | KMDb 두 작품 크레딧 |
| ⑨ | 2-1 촬영퍼스트 | 원석박 | 원문 그대로 맞음. 한국식 순서로 보면 **"박원석"을 이름+성 순으로 적은 것**으로 보임 → 초안 PARK Wonseok, 확인 필요 | KMDb F/57659 |

참고(정정 아님)
- 사랑의 고고학 배역 "찬구(KOBIS)/창구(KMDb)", 한강블루스 "김정팔(KOBIS)/김정석(KMDb)", 짐작보다 따뜻하게 "임종화(KOBIS)/임종환(KMDb)"은 **원 출처끼리 다른 것**이 맞다(초안 표기 정확). 7-0 D3대로 KOBIS 값을 쓴다.
- 배니싱 KMDb 영문 출연명이 유연석을 "An Yeon-seok"으로 적었다(KMDb 쪽 오류로 보임) — 출연 병기(Q8) 때 KMDb 영문 출연명을 그대로 쓰면 안 되는 예.
- 짐작보다 따뜻하게 KOBIS 출연 24명은 이영일·김혁래를 배역별로 두 번씩 적어 실제 22명이다(초안 표 내용과 모순 없음).
- 이번에 새로 찾은 영문(모두 공식 아닌 보조 출처 — 1-3 ★): Charlotte VINCENT, Rémi VEYRIÉ, Camille FLEURY, K. Jonathan PARK(리턴 투 서울 크레딧), Alice GIRARD, Laurent TANGY, Xavier DREYFUSS, Chih Hsin HU(추정).
- 해외 작품 중 KMDb에 없는 다른 주요 스태프(데이터에 넣지 않음, 7-0 D7·D14 보완 범위를 넓힐 때 참고): 리턴 투 서울 Katia Khazak(Producer), Yannig Willmann(Colorist), Pascale Guegan(분장) — AlloCiné / 배니싱 Valentin Feron(편집), Jérome Lemonnier(음악), Marion Doussot(각본 협력) — Filmstarts / #아이엠히어 Sidonie Dumas(제작), Evgueni·Sacha Galperine(음악) — 프랑스 TV 편성표·검색 요약. 모두 공식 배급사 크레딧이 아니어서 넣으려면 사용자 결정 필요.

---

## 3. 전체 이름 한영 대응표 (작품별, 스태프)

### 구분 기호

| 기호 | 뜻 | 사용자 확인 |
|---|---|---|
| **K** | 공식 — 그 작품 KMDb 영문 크레딧 | 규칙(순서·대소문자·붙여 쓰기)대로만 정리 |
| **K\*** | 공식 — **다른 작품**의 KMDb 영문(같은 사람으로 봄, Q7) | Q7 |
| **L** | 공식 — 배급사 Les Films du Losange 크레딧 | — |
| **O** | 출처 원문이 라틴 문자(한글 없음) — 철자 그대로 | Q4 |
| **U** | 사용자 결정(7-0) | — |
| **S** | 현재 사이트 표기(감독) | 1-2 |
| **A** | 보조 출처(공식 아님 — AlloCiné·Filmstarts·검색 요약) | 1-3 ★ |
| **R** | **초안** — 국어원 로마자 표기법 + 관용 성씨(4장) | 주요 스태프만 1-3 ★, 나머지는 확인 목록에서 뺌 |
| **?** | 원어 철자 미확인(해외 인물) 또는 업체로 보임 — 로마자를 만들지 않음 | Q5 |

- "출처 원표기" 칸은 출처 철자를 그대로 옮긴 것(대소문자·하이픈 포함). 비어 있으면(—) 출처 영문 없음.
- 같은 사람이 한 작품에서 여러 직함이면 한 줄로 합쳤다. 회사·업체 이름은 표에서 뺐다(영문 변환 안 함).
- 표시안은 1-0 Q1 "붙여 쓰기", Q2 "공식 성 철자 그대로", Q3 "예외 유지", Q6 "이름 먼저"를 가정한 값이다.

### 3-1. Return to Seoul (KMDb F/57659 + Losange)

| 한글 | 영문(표시안) | 구분 | 출처 원표기 | 직함(KMDb·Losange) |
|---|---|---|---|---|
| 데이비 추 | Davy CHOU | L | Davy CHOU (Losange) · Davy Chou (KMDb) | 감독·각본·제작자 |
| 임나무 | LIM Namoo | K | Namoo LIM | 각색-한국어 윤색, 시나리오 번역 |
| 샬롯 뱅상 | Charlotte VINCENT | A | Charlotte Vincent (AlloCiné) | 제작자 |
| 하민호 | HA Minho | K | Ha Min-ho | 제작자 |
| 레미 베리에 | Rémi VEYRIÉ | A | Rémi Veyrié (AlloCiné, Directeur de production) | 프로듀서 |
| 조나단박 | K. Jonathan PARK | U | K. Jonathan Park (AlloCiné, Directeur de production) | 프로듀서 |
| 토마스 파벨 | Thomas FAVEL | L | Thomas FAVEL | 촬영 |
| (한글 없음) | Bertrand PRÉVOT | O | Bertrand Prévot | 조명 |
| 강동건 | KANG Donggeon | K | Kang Dong-geon (AlloCiné: Kang Dong-Gun) | 조명 |
| 신보경 | SHIN Bokoung | L | SHIN Bo-Koung (Losange) · Bo Koung Shin (AlloCiné) · Shin Bo-kyung (KMDb) | 미술, 프로덕션 디자이너 |
| 최치열 | CHOI Chiyoul | K | CHOI CHI YOUL (KMDb) · CHOI Chi-Youl (Losange) | 미술, 프로덕션 디자이너 |
| 김자윤 | KIM Jayun | R | — | 소품 |
| 이충연 | LEE Chungyeon | K | Lee Chungyeon (KMDb) · YI Choong-Yu (Losange) · Choong-Yun Yi (AlloCiné) | 의상-의상실장 |
| 김주영 | KIM Juyoung | K | Kim Ju-young | 분장-분장실장 |
| 홍기천 | HONG Gicheon | K | Hong Gi-cheon | 특수분장 |
| 디아크 | (표시 안 함 — 업체로 보임) | ? | — | 동시녹음 |
| 정윤헌 | JUNG Yoonheon | K | Jung yoon heon | 무술감독 |
| 카미유 플루어리 | Camille FLEURY | A | Camille Fleury (AlloCiné, 1er assistant réalisateur) | 조감독 |
| (한글 없음) | Marion BERNARD | O | Marion Bernard | 스크립터 |
| 이진규 | LEE Jingyu | R | — | 연출부 |
| 신동한 | SHIN Donghan | K | Donghan Shin | 연출부, 제작부-프로덕션 코디 |
| 이세리 | LEE Seri | K | Lee Seri | 연출부 |
| 정서진 | JUNG Seojin | R | — | 연출부 |
| 방한솔 | BANG Hansol | K | Bang Hansol | 제작실장 |
| 김휘환 | KIM Hwihwan | K | Kim Hwi-hwan | 제작부장 |
| 이용국 | LEE Yongguk | K | Lee Yongguk | 제작부장 |
| 이승연 | LEE Seungyeon | K | Lee Seungyeon | 제작팀, 제작부 |
| 김경정 | KIM Gyeongjeong | K | Kim Gyeongjeong | 제작부부장 |
| 양하은 | YANG Haeun | R | — | 제작부 |
| 황정현 | HWANG Jeonghyeon | R | — | 제작부 |
| 이주현 | LEE Juhyeon | R | — | 제작지원 |
| 김현수 | KIM Hyeonsu | R | — | 제작지원 |
| 김광휘 | KIM Gwanghwi | R | — | 제작지원 |
| 김미지 | KIM Miji | R | — | 제작지원 |
| 서민석 | SEO Minseok | K | Seo Min-seok | 제작지원 |
| 이왕탁 | LEE Wangtak | R | — | 제작지원 |
| 이경섭 | LEE Gyeongseop | R | — | 제작지원 |
| 이정우 | LEE Jeongwoo | K | Lee Jeongwoo | 제작지원 |
| 임헌무 | LIM Heonmu | R | — | 제작지원 |
| 이기철 | LEE Gicheol | R | — | 제작지원 |
| 이승진 | LEE Seungjin | R | — | 제작지원 |
| 장성덕 | JANG Seongdeok | R | — | 제작지원 |
| 김진석 | KIM Jinseok | R | — | 제작지원 |
| 원석박 | PARK Wonseok | R | — (원문 순서 이름+성으로 보임 — 2-2 ⑨) | 촬영퍼스트 |
| 온야 못젝 | (원어 미확인) | ? | — | 촬영세컨드 |
| 유근욱 | YOO Geunuk | R | — | 데이터매니져 |
| 김태진 | KIM Taejin | R | — | 드론촬영감독 |
| 박학규 | PARK Hakgyu | R | — | 드론촬영팀 |
| 김영래 | KIM Yeongrae | R | — | B캠 퍼스트 |
| 장소영 | JANG Soyeong | R | — | B캠 퍼스트 |
| 금동인 | KEUM Dongin | R | — | B캠 세컨드 |
| 박세혁 | PARK Sehyeok | R | — | B캠 세컨드 |
| 이정빈 | LEE Jungbin | K | Lee Jungbin | 조명팀-퍼스트 |
| 윤재국 | YOON Jaekoog | K | Jae Koog Yoon | 조명팀-세컨드 |
| 이기천 | LEE Gicheon | R | — | 발전차기사 |
| (한글 없음) | Jeremy TONDEUR | O | Jeremy Tondeur (AlloCiné: Jérémy) | 키 그립 |
| 포레스트 엣슬러 | (원어 미확인) | ? | — | 그립 퍼스트 |
| 임재현 | IM Jaehyeon | K | Im Jaehyeon | 조명지원 |
| 김송근 | KIM Songgeun | K | Kim Song-geun | 조명지원 |
| 김남조 | GIM Namjo | K | Gim Namjo | 조명지원 |
| 김효신 | KIM Hyoshin | K | Kim Hyoshin | 조명지원 |
| 조현재 | JO Hyunjae | K | Jo Hyun Jae | 조명지원 |
| 송창호 | SONG Changho | K | Song Chang-ho | 조명지원 |
| 한진형 | HAN Jinhyeong | K | Han Jinhyeong | 조명지원 |
| 이정원 | LEE Jeongwon | K | Lee Jeongwon | 조명지원 |
| 김지연 | KIM Jiyeon | R | (영문 페이지 짝 "Kim Jiyeong" — 발음 불일치로 보류, 2-2 ①) | 조명지원 |
| 선동주 | SEON Dongju | K | Seon Dongju | 조명지원 |
| 강동훈 | KANG Donghun | R | — | 세트데코1(원문 "세트테코") |
| 김수현 | KIM Suhyeon | R | — | 세트데코2 |
| 카니타 티쓰 | (원어 미확인) | ? | — | 세트데코3 |
| 진현정 | JIN Hyeonjeong | K\* | Jin Hyeonjeong (#아이엠히어 KMDb) | 아트디렉터 |
| 손민정 | SON Minjeong | R | — | 씨닉 디자인 |
| 박정원 | PARK Jeongwon | R | — | 그래픽 디자이너 |
| 김도훈 | KIM Dohun | K | Kim Dohun | 미술팀 |
| 류채림 | RYU Chaerim | K | Ryu Chaerim | 미술팀 |
| 김예지 | KIM Yeji | K | Kim Yeji | 미술팀 |
| 조수연 | CHO Suyeon | R | — | 분장팀 |
| 최현지 | CHOI Hyeonji | R | — | 분장팀 |
| 김수정 | KIM Sujeong | R | — | 의상팀 |
| (한글 없음) | Barbara JUNIOT | O | Barbara Juniot | 붐오퍼레이터 |
| 오병택 | O Byeongtaek | K | O Byeongtaek | 붐오퍼레이터 지원 |
| 최민혁 | CHOE Minhyeok | K | Choe Minhyeok | 무술팀 |
| 이성민 | LEE Seongmin | K | Lee Seongmin | 무술팀 |
| 임정혜 | LIM Jeonghye | R | — | 예술 자문 |
| 박선옥 | PARK Seonok | R | — | 캐스팅 매니저 |
| 이종민 | LEE Jongmin | R | — | 보조출연 팀장1 |
| 박명재 | PARK Myeongjae | R | — | 보조출연 팀장2 |
| 이안 케를록 | (원어 미확인) | ? | — | 추가 보조출연 지원1 |
| 김민주 | KIM Minju | R | — | 추가 보조출연 지원2 |
| 이진보 | LEE Jinbo | K | Lee Jinbo | 사투리 자문 |
| 정병윤 | JUNG Byeongyun | R | — | 카메라 차량 기사 |
| 김영동 | KIM Yeongdong | R | — | 음향 그립 차량 기사 |
| 최재훈 | CHOI Jaehun | R | — | 해외스텝 차량기사1 |
| 박태선 | PARK Taeseon | R | — | 해외스텝 차량기사2 |
| 유승현 | YOO Seunghyeon | R | — | 차량 팀장 |
| 김지혁 | KIM Jihyeok | R | — | 회계팀장 |
| 남태영 | NAM Taeyeong | R | — | 제작회계1 |
| 김봄이 | KIM Bomi | R | — | 제작회계2 |
| 박준용 | PARK Junyong | R | — | 그립 장비(밀감) |
| 손진우 | SON Jinu | K | Son Jin-u | 데이터매니지먼트(파라블럼) |
| 민정식 | MIN Jeongsik | K | MIN JEONGSIK | 카메라 장비(한넥스트) |
| 차원호 | CHA Wonho | R | — | 카메라 장비(블링캠) |
| (한글 없음) | Laure BADUFLE | L | Laure Badufle | 각본 협력 (Losange) |
| (한글 없음) | Dounia SICHOV | L | Dounia SICHOV | 편집 (Losange) |
| (한글 없음) | Jérémie ARCACHE | L | Jérémie ARCACHE | 음악 (Losange) |
| (한글 없음) | Christophe MUSSET | L | Christophe MUSSET | 음악 (Losange) |
| (한글 없음) | Dirk BOMBEY | L | Dirk BOMBEY | 사운드 (Losange) |
| (한글 없음) | Vincent VILLA | L | Vincent VILLA | 믹싱 (Losange) |
| (한글 없음) | Claire DUBIEN | L | Claire DUBIEN | 의상 (Losange) |

### 3-2. Archaeology of Love (KMDb K/28776)

| 한글 | 영문(표시안) | 구분 | 출처 원표기 | 직함(KMDb) |
|---|---|---|---|---|
| 이완민 | LEE Wanmin | K | Lee Wan-min (사이트 LEE Wanmin) | 감독·각본·제작자-공동제작·영문 번역/자막 |
| 하민호 | HA Minho | K | Ha Min-ho | 제작자-제작 |
| 남윤석 | NAM Yunseok | K | Nam Yun-seok | 제작자-제작 |
| 방한솔 | BANG Hansol | K | Bang Hansol | 프로듀서 |
| 김지현 | KIM Jihyun | K | Jihyun Kim | 촬영 |
| 강동건 | KANG Donggeon | K | Kang Dong-geon | 조명 |
| 이연정 | LEE Yeonjung | K | Lee Yeon Jung | 편집 |
| 이민휘 | LEE Minhwi | K | Minhwi Lee | 음악 |
| 이충연 | LEE Chungyeon | K | Lee Chungyeon | 의상 |
| 김주영 | KIM Juyoung | K | Kim Ju-young | 분장/헤어 |
| 고수복 | GO Subok | K | Go Subok | 동시녹음 |
| 홍성준 | HONG Seongjun | K | Hong seongjun | 사운드-믹싱, 사운드 슈퍼바이저 |
| 강지원 | GANG Jiwon | K | Gang Ji-won | 조감독 |
| 김형희 | KIM Hyeonghui | K | Kim Hyeong-hui | DI Colorist |
| 임학수 | IM Haksoo | K | Im Hak Soo | DI Colorist |
| 변여빈 | BYEON Yeobin | K | BYEON Yeobin | 스크립터 |
| 김서진 | KIM Seojin | R | — | 연출팀 |
| 진혜인 | JIN Hyein | R | — | 연출팀 |
| 이용국 | LEE Yongguk | K | Lee Yongguk | 제작부장 |
| 황정현 | HWANG Jeonghyeon | R | — | 제작팀 |
| 백승오 | BAEK Seungo | R | — | 제작팀 |
| 양하은 | YANG Haeun | R | — | 제작팀 |
| 홍수지 | HONG Suji | R | — | 제작팀(프리) |
| 신동한 | SHIN Donghan | K | Donghan Shin | 제작팀(후반) |
| 김창석 | KIM Changseok | K | Kim Changseok | 촬영 1st |
| 손리창 | SON Richang | K | Son Richang | 촬영 2nd |
| 이종혁 | LEE Jonghyeok | K | Lee Jonghyeok | 촬영 3rd |
| 장세은 | JANG Seeun | R | — | 촬영 4th |
| 김수웅 | KIM Suung | K | Kim Su-ung | 조명1st |
| 김엘림 | KIM Ellim | R | — | 조명팀 |
| 진양원 | JIN Yangwon | R | — | 조명팀 |
| 이정민 | LEE Jeongmin | K | Lee Jeongmin | 의상팀 |
| 장지현 | JANG Jihyeon | R | — | 분장지원 |
| 김민아 | KIM Mina | R | — | 분장지원 |
| 서동실 | SEO Dongsil | K | Seo Dong-sil | 편집팀 |
| 이은혜 | LEE Eunhye | R | — | 붐 오퍼레이터 |
| 박효경 | PARK Hyokyung | K | Park Hyokyung | 다이알로그 에디터 |
| 박초롱 | PARK Chorong | K | Park Chorong | 사운드 디자이너 |
| 정진영 | JEONG Jinyeong | K | Jeong Jinyeong | 스튜디오 매니저 |
| 안경진 | AHN Gyeongjin | R | — | ADR |
| 진준혁 | JIN Junhyeok | R | — | ADR |
| 조한림 | CHO Hanrim | R | — | ADR |
| 이상혁 | LEE Sanghyuk | K | Lee Sanghyuk | Re-recording Mixer |
| 손민곤 | SON Mingon | K | Son Mingon | Sound Mixing |
| 김한슬 | KIM Hanseul | K | Kim Hanseul | Sound Mixing |
| 김정연 | KIM Jeongyeon | K | Kim Jeongyeon | K-SOUND LIBRARY |
| 이슬비 | LEE Seulbee | K | Lee Seulbee | K-SOUND LIBRARY |
| 김규이 | KIM Gyui | K | Kim Gyui | K-SOUND LIBRARY |
| 김준형 | KIM Joonhyung | K | KIM JOONHYUNG | DI Assistant |
| 가엘 프랑소와 | (원어 미확인) | ? | — | 불문 번역 |
| 김진래 | KIM Jinrae | K | Kim Jinrae | 보조출연 본부장 |
| 김은지 | KIM Eunji | K | Kim Eunji | 보조출연 팀장 |
| 나탈리 시젤 | (원어 미확인) | ? | — | 라인프로듀서(키스톤 필름즈) |
| 파스칼 시젤 | (원어 미확인) | ? | — | 라인프로듀서(키스톤 필름즈) |
| 손목인 | SON Mokin | R | — | 프로덕션 코디네이터(키스톤 필름즈) |
| 에밀리 세르바 | (원어 미확인) | ? | — | 프로덕션 어시스턴트(키스톤 필름즈) |
| 한인철 | HAN Incheol | K | Han Incheol | 제작지원(영화진흥위원회) |
| 김지형 | KIM Jihyeong | R | — | 제작지원(영화진흥위원회) |
| 신도원 | SHIN Dowon | R | — | 제작지원(영화진흥위원회) |
| 윤혜숙 | YOON Hyesuk | R | — | 제작지원((재)성남문화재단) |
| 심상원 | SIM Sangwon | K | Sim Sangwon | 제작지원(전주후반제작지원) |
| 이근철 | LEE Geuncheol | K | Lee Geuncheol | 로케이션지원((사)서울영상위원회) |
| 정재희 | JUNG Jaehui | K | Jung Jaehui | 로케이션지원((사)서울영상위원회) |
| 서영일 | SEO Yeongil | R | — | 로케이션지원(한국문화유산협회) |
| 이길호 | LEE Gilho | R | — | 로케이션지원(한국문화유산협회) |
| 조창호 | CHO Changho | K | Cho Chang-ho | 익산로케이션 지원 |
| 최한규 | CHOI Hangyu | R | — | 강원로케이션 지원 |

### 3-3. A Living Being (KMDb K/16511)

| 한글 | 영문(표시안) | 구분 | 출처 원표기 | 직함(KMDb) |
|---|---|---|---|---|
| 민병국 | MIN Byungkook | K | Min Byung-kook (사이트 MIN Byung-Kook) | 감독·각본·타이틀서체 |
| 하민호 | HA Minho | K | Ha Min-ho | 각색·제작자·제작투자·프로듀서·배급/마케팅총괄 |
| 남윤석 | NAM Yunseok | K | Nam Yun-seok | 제작자·제작투자 |
| 김태균 | KIM Taekyun | K | Kim Tae-kyun | 제작투자 |
| 추경엽 | CHOO Kyoungyeob | K | CHOO Kyoung-yeob | 촬영 |
| 최민영 | Steve M. CHOE | K | Steve M. Choe | 편집 |
| 이병훈 | LEE Byunghoon | K | Lee Byung-hoon | 음악·작곡/피아노 |
| 이희정 | LEE Heejeong | K | Lee hee jeong | 미술 |
| 정진주 | JEONG Jinju | K | Jeong Jin-ju | 의상 |
| 장은정 | JANG Eunjung | K | Jang Eun Jung | 분장/헤어 |
| 정종호 | JEONG Jongho | K | Jeong Jong-ho | 현장녹음 |
| 곽기남 | GWAK Ginam | K | Gwak Gi-nam | 현장녹음 |
| 이인규 | LEE Ingyu | K | Lee In-gyu | 사운드, Re-recording Mixer |
| 성윤용 | SUNG Yoonyong | K | SUNG YOON YONG | 사운드 |
| 김상혁 | KIM Sanghyeuk | K | Kim Sang hyeuk | 특수효과·시각효과(윈윈픽쳐스) |
| 한혜미 | HAN Hyemi | R | — | 조감독 |
| 김정호 | KIM Jungho | K | Kim Jung-Ho | 색보정 |
| 맹주현 | MAENG Juhyun | S | (사이트 A Day, Seoul 감독 MAENG Ju-Hyun — 같은 사람으로 봄, Q7) | 스크립터-현장기록(맹필름) |
| 최성은 | CHOI Sungeun | K\* | Choi Sung-eun (짐작보다 따뜻하게 KMDb) | 스크립터 |
| 박정환 | PARK Jeonghwan | K | Park Jeong-hwan | 연출지원 |
| 이찬남 | LEE Channam | K | Lee Channam | 제작실장 |
| 방성민 | BANG Seongmin | K | Bang Seong-min | 제작부장 |
| 김유화 | KIM Yuhwa | R | — | 제작부 |
| 신소연 | SHIN Soyeon | R | — | 제주로케이션 코디네이터, 침선 작품제작 및 연출 |
| 문숙희 | MOON Sukhui | R | — | 제작지원 |
| 변지수 | BYUN Jisu | K | Byun Ji-su | 촬영팀 |
| 최왕훈 | CHOE Wanghun | K | Choe Wanghun | 촬영팀 |
| 임해준 | IM Haejun | K | Im Haejun | 스테디캠 |
| 박슬기 | BAK Seulgi | K | Bak Seulgi | 조명팀 |
| 김규태 | KIM Gyutae | K | Kim Gyutae | 조명팀 |
| 신승수 | SHIN Seungsoo | K | Shin Seung-soo | 조명지원 |
| 이주연 | LEE Juyeon | R | — | 미술팀 |
| 이지은 | LEE Jieun | K | Lee Jieun | 미술팀 |
| 최정익 | CHOI Jeongik | R | — | 사고차량 개조 및 복원(AUTO RECON) |
| 호진영 | HO Jinyeong | R | — | 이일화 의상 |
| 강수민 | KANG Sumin | R | — | 이일화 메이크업 |
| 임지현 | LIM Jihyeon | R | — | 이일화 메이크업 |
| 서예림 | SEO Yerim | R | — | 이일화 메이크업 |
| 정선영 | JUNG Seonyoung | K | Jung Seon-young | 편집어시스턴트 |
| 김현서 | KIM Hyeonseo | K | Kim Hyeonseo | 편집어시스턴트 |
| 지유정 | JI Yujeong | K | Ji Yu-jeong | 편집어시스턴트 |
| 강혜인 | KANG Hyein | K | Kang Hyein | 바이올린 |
| 정재진 | JUNG Jaejin | R | — | 바이올린 |
| 홍성원 | HONG Seongwon | K | Hong Seongwon | 비올라 |
| 민영애 | MIN Yeongae | R | — | 첼로 |
| 임종덕 | IM Jongdeok | K | Im Jongdeok | 기타 |
| 김진환 | KIM Jinhwan | K | Kim Jin-hwan | 악보 |
| 김희재 | KIM Heejae | K | Kim Hee-jae | 녹음(CS뮤직) |
| 허성우 | HEO Seongu | R | — | 음악팀-도움주신 분들 |
| 김봄이 | KIM Bomi | R | — | 음악팀-도움주신 분들 |
| 이호준 | YI Hojun | K | Yi Ho-jun | Re-recording Mixer/ADR Mixer |
| 정지수 | JEONG Jisu | K | Jeong Ji-su | Foley Artist |
| 오소라 | OH Sora | R | — | Sound Designer |
| 노혜미 | NOH Hyemi | K | Noh Hyemi | Foley Editor |
| 이지혜 | LEE Jihye | K | Lee Ji Hye | Dialogue Editor |
| 하태선 | HA Taeseon | R | — | 홍보총괄(토브) |
| 하근호 | HA Geunho | R | — | 온라인마케팅총괄, 제작후원 |
| 김혜빈 | KIM Hyebin | R | — | 온라인마케팅책임 |
| 이다인 | LEE Dain | R | — | 포스터디자인 |
| 박광민 | PARK Gwangmin | R | — | 예고편 |
| 이장호 | LEE Jangho | K | Lee Jang-ho | 제작후원 |
| 김재구 | KIM Jaegu | R | — | 제작후원 |
| 손창환 | SON Changhwan | R | — | 제작후원 |
| 김연아 | KIM Yeona | R | — | 제작후원 |
| 오미정 | OH Mijeong | R | — | 제작후원 |
| 최치규 | CHOI Chigyu | R | — | 제작후원 |
| 백종기 | BAEK Jonggi | R | — | 제작후원 |
| 최무진 | CHOI Mujin | R | — | 제작후원 |
| 진태옥 | JIN Taeok | R | — | 제작후원 |
| 이승준 | LEE Seungjun | R | — | 제작후원 |
| 권대헌 | KWON Daeheon | R | — | 제작후원 |
| 남상호 | NAM Sangho | R | — | 제작후원 |
| 김승환 | KIM Seunghwan | R | — | 제작후원 |
| 임영광 | LIM Yeonggwang | R | — | 제작후원 |
| 윤승형 | YOON Seunghyeong | R | — | 제작후원 |
| 최동욱 | CHOI Donguk | R | — | 제작후원 |
| 성준민 | SUNG Junmin | R | — | 데이터 매니저 |
| 손진우 | SON Jinu | K | Son Jin-u | 데이터 관리(롤세이브) |
| 배진겸 | BAE Jingyeom | R | — | 일본어 번역 |
| 황경금 | HWANG Gyeonggeum | R | — | 일본어 발음 지도 |
| 배시은 | BAE Sieun | R | — | 일본어 자문 |
| 쿠리하라 마리 | (원어 미확인) | ? | — | 일본어 자문 |
| 강민경 | KANG Mingyeong | R | — | 영어번역 |
| 장의선 | JANG Uiseon | R | — | 영어번역 |
| 유홍재 | YU Hongjae | K | Yu Hongjae | 그립팀 |
| 한덕녕 | HAN Deoknyeong | R | — | 촬영장비(SSFilm) |
| 변재민 | BYUN Jaemin | R | — | 촬영장비(SSFilm) |
| 김진웅 | KIM Jinwoong | K | Kim Jinwoong | 배급책임 |
| 채희승 | CHAE Huiseung | K | Chae Hui-seung | 해외배급총괄(미로비전) |
| 김동현 | KIM Donghyeon | K | Kim Donghyeon | 해외배급책임(미로비전) |
| 임하리 | IM Hari | K | Im Hari | 해외배급책임(미로비전) |
| 여관웅 | YEO Gwanwoong | K | Yeo Gwan-woong | 총괄기획팀 팀장((사)제주영상위원회) |
| 김희석 | KIM Heeseok | K | Kim Heeseok | 총괄기획팀 과장((사)제주영상위원회) |
| 장수환 | JANG Suhwan | R | — | 총괄기획팀((사)제주영상위원회) |
| 심규홍 | SHIM Gyuhong | R | — | 영상산업팀 매니저(경기영상위원회) |
| 민지연 | MIN Jiyeon | R | — | 영상산업팀 매니저(경기영상위원회) |
| 이선유 | LEE Seonyu | R | — | 영상산업팀 매니저(경기영상위원회) |

### 3-4. Vanishing (KMDb F/55386)

| 한글 | 영문(표시안) | 구분 | 출처 원표기 | 직함(KMDb) |
|---|---|---|---|---|
| 드니 데르쿠르 | Denis DERCOURT | K | Denis Dercourt | 감독 |
| 알렉시스 단텍 | Alexis DANTEC | K | Alexis Dantec | 제작자 |
| 남윤석 | NAM Yunseok | K | Nam Yun-seok (Filmstarts·IMDb Pro: Yoon-Seok Nam) | 제작자 |
| 악셀 코스네프로이 | Axel COSNEFROY | K | Axel Cosnefroy | 촬영 |
| 자비에 드레이퍼스 | Xavier DREYFUSS | A | Xavier Dreyfuss (Filmstarts, Ton-Designer) | 사운드(음향) |

### 3-5. #jesuislà – #iamhere (KMDb F/49492)

| 한글 | 영문(표시안) | 구분 | 출처 원표기 | 직함(KMDb) |
|---|---|---|---|---|
| 에릭 라티고 | Éric LARTIGAU | S | Éric Lartigau (사이트) · Eric Lartigau (KMDb) | 감독·각본 |
| 토마스 비더게인 | Thomas BIDEGAIN | K | Thomas Bidegain | 각본 |
| 에드아르드 웨일 (= 에도우아드 웨일) | Edouard WEIL | K | Edouard Weil | 제작자·프로듀서 |
| 앨리스 지라드 | Alice GIRARD | A | Alice Girard (프랑스 TV 편성표 크레딧) | 제작자 |
| 남윤석 | NAM Yunseok | K | Nam Yun-seok | 기획·총괄프로듀서 |
| 로랑 탕기 | Laurent TANGY | A | Laurent Tangy (검색 요약 — Unifrance) | 촬영 |
| 박진호 | PARK Jinho | K | Park Jin-ho | 스틸 |
| 임성철 | LIM Sungchol | K | Lim Sung-Chol | 연출부 |
| 조나단 박 | K. Jonathan PARK | U | — | 연출부 |
| 김도형 | KIM Dohyeong | R | — | 연출부 |
| 하민호 | HA Minho | K | Ha Min-ho | 총괄프로듀서 |
| 이정석 | LEE Jeongseok | R | — | 제작부-프로듀서 |
| 신재연 | SHIN Jaeyeon | R | — | 캐스팅 디렉터 |
| 김자금 | KIM Jageum | R | — | 캐스팅 실장 |
| 박선옥 | PARK Seonok | R | — | 캐스팅 실장 |
| 현소연 | HYUN Soyeon | R | — | 캐스팅 팀장 |
| 이진보 | LEE Jinbo | K\* | Lee Jinbo (리턴 투 서울 KMDb) | 보조출연 팀장 |
| 박명재 | PARK Myeongjae | R | — | 보조출연 팀장 |
| 서현기 | SEO Hyeongi | R | — | 보조출연 팀장 |
| 김영환 | KIM Yeonghwan | R | — | 통역 |
| 파스칼 | (원어 미확인) | ? | — | 통역 |
| 장소영 | JANG Soyeong | R | — | 통역 |
| 이나무 | LEE Namu | R | — (임나무와 동일인 여부 확인 — 2-2 ⑧) | 통역 |
| 한이은 | HAN Ieun | R | — | 통역 |
| 김지나 | KIM Jina | R | — | 통역 |
| 정은재 | JUNG Eunjae | R | — | 제작회계 |
| 최소망 | CHOI Somang | R | — | 제작회계팀 |
| 조항진 | CHO Hangjin | R | — | 제작회계팀 |
| 강민석 | KANG Minseok | R | — | 제작회계팀 |
| 김태영 | KIM Taeyeong | R | — | 로케이션 |
| 이용국 | LEE Yongguk | K\* | Lee Yongguk (리턴 투 서울·사랑의 고고학 KMDb) | 로케이션 |
| 최현기 | CHOI Hyeongi | R | — | 로케이션 |
| 오종환 | OH Jonghwan | R | — | 라인프로듀서 |
| 최대형 | CHOI Daehyeong | R | — | 제작부장 |
| 오형주 | OH Hyeongju | R | — | 제작부장 |
| 방한솔 | BANG Hansol | K | Bang Hansol | 제작부 |
| 배명선 | BAE Myeongsun | K | Bae Myeong Sun | 제작부 |
| 김채림 | KIM Chaerim | K | KIM CHAE RIM | 제작부 |
| 최민석 | CHOI Minseok | K | Choi Minseok | 제작부 |
| 김상윤 | KIM Sangyun | R | — | 제작부 |
| 최영묵 | CHOE Yeongmuk | K | Choe Yeongmuk | 제작부 |
| 서경배 | SEO Gyungbae | K | Gyungbae SEO | 제작부 |
| 한동석 | HAN Dongseok | R | — | 제작부 |
| 한상배 | HAN Sangbae | R | — | 제작부 |
| 최봉석 | CHOI Bongseok | R | — | 장비경비팀 |
| 박복순 | PARK Boksun | R | — | 장비경비팀 |
| 유승현 | YOO Seunghyeon | R | — | 운전 |
| 김성우 | KIM Seongu | R | — | 운전 |
| 이상준 | LEE Sangjun | R | — | 운전 |
| 쥴리앙 | (원어 미확인) | ? | — | 운전 |
| 이광훈 | LEE Gwanghun | R | — | 운전 |
| 강희명 | KANG Huimyeong | R | — | 운전 |
| 김종협 | KIM Jonghyeop | R | — | 운전 |
| 최재훈 | CHOI Jaehun | R | — | 운전 |
| 박성희 | PARK Seonghui | R | — | 운전 |
| 김승연 | KIM Seungyeon | R | — | 운전 |
| 한장혁 | HAN Janghyeok | R | — | 운전 |
| 아리나 | (원어 미확인) | ? | — | 운전 |
| 이슬아 | LEE Seula | R | — | 프랑스어 지도 |
| 송창용 | SONG Changyong | R | — | 프랑스어 지도 |
| 이한림 | LEE Hanrim | R | — | 프랑스어 지도 |
| 허윤주 | HER Yoonjoo | K | Yoonjoo Her | 촬영팀 |
| 김동주 | KIM Dongju | K | Kim Dong-ju | 스테디캠 |
| 김대림 | KIM Dearim | K | Kim Dea-rim (2-2 ⑦) | 스테디캠 |
| 차동훈 | CHA Donghun | K | Cha Donghun | 스테디캠 조수 |
| 송민호 | SONG Minho | K | Song Min-ho | 지미집 |
| 김희석 | KIM Heeseok | K | Kim Hee-seok | 테크노크레인 |
| 이덕용 | LEE Deokyong | K | Lee Deokyong | 조명팀 |
| 강의화 | KANG Uihwa | R | — | 조명팀 |
| 정경호 | JUNG Gyeongho | R | — | 조명팀 |
| 김성준 | KIM Seongjun | K | Kim Seong-Jun | 조명팀 |
| 제갈창규 | JEGAL Changgyu | R | — | 조명팀 |
| 구본학 | KOO Bonhak | R | — | 조명팀 |
| 정익중 | JEONG Ikjung | K | Jeong Ik-jung | 조명팀 |
| 안진혁 | AHN Jinhyeok | R | — | 조명팀 |
| 류수욱 | RYU Suuk | R | — | 조명팀 |
| 김가은 | KIM Gaeun | R | — | 조명팀 |
| 김정현 | KIM Jeonghyeon | R | — | 조명팀 |
| 조유현 | CHO Yuhyeon | R | — | 조명팀 |
| 김일수 | KIM Ilsoo | K | Kim Il-soo | 발전차 |
| 최치열 | CHOI Chiyoul | K | CHOI CHI YOUL | 미술감독 |
| 신별나 | SHIN Byeulna | K | Shin Byeul Na | 미술팀 |
| 진현정 | JIN Hyeonjeong | K | Jin Hyeonjeong | 미술팀 |
| 복기웅 | BOK Giung | R | — | 미술팀 |
| 윤지혜 | YOON Jihye | K | Yoon Jihye | 미술팀 |
| 김하경 | KIM Hakyung | K | Kim Ha-kyung | 의상실장 |
| 이혜란 | YI Hyeran | K | Yi Hye-ran | 의상실장 |
| 김소라 | KIM Sora | K | Kim So-ra | 의상팀 |
| 정다영 | JEONG Dayeong | K | Jeong Dayeong | 의상팀 |
| 공병환 | KONG Byeonghwan | R | — | 의상팀 |
| 이정숙 | YI Jeongsuk | K | Yi Jeong-suk | 분장실장 |
| 한은경 | HAN Eunkyoung | K | Eun-kyoung Han | 분장실장 |
| 김선미 | KIM Seonmi | R | — | 분장팀 |
| 이희경 | LEE Huigyeong | K | Lee Hui-gyeong | 분장팀 |
| 김혜연 | KIM Hyeyeon | R | — | 분장팀 |
| 현유승 | HYUN Yuseung | R | — | 분장팀 |
| 박철용 | PARK Choulyoung | K | Park choul young | 특수효과팀 |
| 유현석 | YU Hyeonseok | K | Yu Hyeonseok | 특수효과팀 |
| 홍의정 | HONG Uijeong | K | Hong Ui-jeong | 무술팀 |
| 김승필 | KIM Seungpil | K | Kim Seung-pil | 무술팀 |
| 김수현 | KIM Suhyeon | R | — | 소품팀 |
| 최은경 | CHOI Eungyeong | R | — | 소품팀 |
| 이주현 | LEE Juhyeon | K | Lee Juhyeon | 소품팀 |
| 유장용 | YU Jangyong | K | Yu Jangyong | 소품팀 |
| 김나영 | KIM Nayeong | R | — | 요리고문 |

### 3-6. Cities of Last Things (KMDb F/50293)

| 한글 | 영문(표시안) | 구분 | 출처 원표기 | 직함(KMDb) |
|---|---|---|---|---|
| 호위딩 | Wi Ding HO | K | Wi Ding Ho | 감독·각본·제작자 |
| 호지흔 | Chih Hsin HU | A | Chih Hsin Hu (Cineuropa·Box Office Mojo 제작자 — 한자음 대응 추정) | 제작자 |
| 마이클 호간 | Michael HOGAN | K | Michael Hogan | 기획 |
| 존 페노티 | John PENOTTI | K | John Penotti | 기획 |
| 장 루이 비알라드 | Jean-Louis VIALARD | K | Jean-Louis Vialard | 촬영 |

### 3-7. Warm After All (KMDb K/14695)

| 한글 | 영문(표시안) | 구분 | 출처 원표기 | 직함(KMDb) |
|---|---|---|---|---|
| 이상민 | LEE Sangmin | K | LEE Sangmin (사이트 LEE Sang-Min) | 감독·각본·제작투자 |
| 이성준 | LEE Seongjun | K | Lee seong-jun | 제작투자 |
| 구성우 | KOO Seongu | R | — | 제작투자 |
| 이인수 | LEE Insu | R | — | 프로듀서 |
| 김문일 | KIM Munil | K | Kim Mun-il | 촬영 |
| 김희태 | KIM Huitae | K | Kim Huitae | 조명 |
| 조상원 | JO Sangwon | K | Jo Sangwon | 조명 |
| 박영삼 | PARK Yeongsam | K | Park Yeongsam | 편집 |
| 한성은 | HAN Seongeun | R | — | 음악-감독/작곡/편곡 |
| 정유리 | JEONG Yuri | K | Jeong Yuri | 음악-감독/작곡/편곡 |
| 홍재선 | HONG Jaeseon | K | Hong Jae-seon | 프로덕션디자인 |
| 신지영 | SIN Jiyeong | K | Sin Jiyeong | 의상 |
| 박혜선 | PARK Hyeseon | K | Park Hye-seon | 분장/헤어 |
| 이진희 | LEE Jinhee | K | Lee Jin Hee | 동시녹음 |
| 김용주 | KIM Yongju | K | Kim Yong-ju | Supervising Sound Editor |
| 우제현 | WOO Jehyeon | K | Woo Jehyeon | VFX Supervisor |
| 김지은 | KIM Jieun | K | Kim Ji-eun | 조감독 |
| 조유빈 | CHO Yubin | R | — | 스틸사진 |
| 오병걸 | O Byeonggeol | K | O Byeong-geol | Technical Supervisor |
| 최정곤 | CHOI Jeonggon | K | Choi jeong-gon | Digital Cinema Supervisor |
| 한재준 | HAN Jaejun | K | Han Jae-jun | Digital Colorist |
| 김다운 | KIM Daun | R | — | 스크립터 |
| 이훈 | LEE Hun | R | — | 연출팀 |
| 백수장 | PAIK Soujang | K | Paik Sou-jang | 연출팀지원 |
| 김혁래 | KIM Hyeokrae | R | — | 제작실장 |
| 이영일 | LEE Youngil | K | LEE YOUNG-IL | 제작팀 |
| 주정애 | JU Jeongae | K | Ju Jeong-ae | 제작팀 |
| 손형석 | SON Hyeongseok | R | — | 제작팀지원 |
| 부은주 | BOO Eunjoo | K | Boo Eun Joo | 촬영팀 |
| 김용현 | KIM Yonghyeon | K | Kim Yong-hyeon | 촬영팀 |
| 홍승인 | HONG Seungin | K | Hong Seung-in | 촬영팀 |
| 송현창 | SONG Hyeonchang | K | Song Hyeon-chang | 촬영팀지원 |
| 한규석 | HAN Gyuseok | K | Han Gyu-seok | 조명팀 |
| 엄기성 | EOM Giseong | K | Eom Giseong | 조명팀 |
| 조세희 | CHO Sehui | R | — | 미술팀장 |
| 김연희 | KIM Yeonhui | K | Kim Yeonhui | 미술팀 |
| 김단비 | KIM Danbi | R | — | 미술팀 |
| 이유리 | LEE Yuri | R | — | 분장팀 |
| 김춘자 | KIM Chunja | R | — | 편집지원 |
| 문원립 | MOON Wonleep | K | Moon Won-leep | 편집지원 |
| 김정환 | KIM Jeonghwan | R | — | 편집지원 |
| 서승현 | SEO Seunghyeon | K | Seo Seung-hyeon | 편집지원 |
| 배신희 | BAE Sinhui | K | Bae Sinhui | String |
| 박중권 | PARK Junggwon | R | — | Guitar |
| 손용덕 | SON Yongdeok | K | Son Yong-deok | Recording & Mix Engineer |
| 서영준 | SEO Yeongjun | K | Seo Yeong-jun | Dialog Mixer |
| 박인해 | PAK Inhae | K | Pak Inhae | Sound Effects Mixer |
| 이민섭 | LEE Minseop | K | Lee Minseop | Foley Editor |
| 안기성 | AHN Giseong | K | Ahn gi-seong | Foley Artist |
| 김기탁 | KIM Gitak | K | Kim gi-tak | Technical Engineer |
| 서대호 | SEO Daeho | K | Seo Dae Ho | 포스터 |
| 김양희 | KIM Yanghui | R | — | 헤어컨셉 |
| 김동령 | KIM Dongryeong | K | Kim Dongryeong | 그립 |
| 한상욱 | HAN Sanguk | K | Han Sang-uk | 촬영장비 |
| 하민호 | HA Minho | K | Ha Min-ho | 배급총괄 |
| 최성은 | CHOI Sungeun | K | Choi Sung-eun | 배급진행 |
| 김진웅 | KIM Jinwoong | K | Kim Jinwoong | 배급진행 |
| 최은경 | CHOI Eungyeong | R | — | 로고디자인 |
| 이재호 | LEE Jaeho | R | — | 영문번역 |
| 한주형 | HAN Juhyeong | R | — | 영문번역감수 |
| 김진주 | KIM Jinju | R | — | 행정지원 |
| 심재희 | SHIM Jaehui | R | — | 차량협조 |
| 류원 | RYU Won | R | — | 차량협조 |
| 임형주 | LIM Hyeongju | R | — | 차량협조 |
| 김기남 | KIM Ginam | R | — | 차량협조 |

### 3-8. Han River (KMDb K/15527)

| 한글 | 영문(표시안) | 구분 | 출처 원표기 | 직함(KMDb 한글 페이지) |
|---|---|---|---|---|
| 이무영 | LEE Mooyoung | K | Lee Moo-young (사이트 LEE Moo-Young) | 감독·각본·기획·자막번역 |
| 한창성 | HAN Changseong | K | Han Chang-seong | 각본 |
| 손병옥 | SON Byeoungohk | K | Son Byeoung Ohk | 제작자·제작투자·기획 |
| 임희철 | IM Heechul | K | HEE CHUL IM | 제작자-공동제작 |
| 하민호 | HA Minho | K | Ha Min-ho | 제작투자·메인예고편·투자진행 및 배급총괄 |
| 손창환 | SON Changhwan | R | — | 제작투자 |
| 김용흥 | KIM Yongheung | K | Kim Yong-heung | 촬영 |
| 이선영 | LEE Sunyoung | K | Lee Sun Young | 조명 |
| 김상범 | KIM Sangbum | K | Kim Sang-bum | 편집 |
| 김재범 | KIM Jaebeom | K | Kim Jae-beom | 편집 |
| 장영규 | JANG Younggyu | K | Jang Young-gyu | 음악, Music Recording |
| 정현철 | JEONG Hyeoncheol | K | Jeong Hyeon-cheol | 미술 |
| 최문희 | CHOE Munhui | K | Choe Munhui | 의상·분장(무늬나라) |
| 정인호 | JEONG Inho | K | Jeong In-ho | 동시녹음 |
| 이승철 | LEE Seungchul | K | Lee Seung-chul | 사운드(WaveLab) |
| 박경수 | PARK Gyeongsu | K | Park Gyeong-su | 특수효과(DEMOLITION) |
| 조용석 | JO Yongseok | K | Jo Yong-seok | 시각효과(4th Creative Party) |
| 정한비치 | JEONG Hanbichi | K | Jeong Hanbichi | 조감독 |
| 김환옥 | KIM Hwanok | R | — | Digital Colorist |
| 김영민 | KIM Yeongmin | R | — | Lab Assistant |
| 김승희 | KIM Seunghui | K | Kim Seung-hui | 색보정 Producer |
| 유순미 | YU Sunmi | K | Yu Sun-mi | 마케팅(메가폰) |
| 박세현 | PARK Sehyeon | K | Park Se-hyeon | 마케팅(메가폰) |
| 윤준희 | YOON Junhee | K | Yoon Jun Hee | 마케팅(메가폰) |
| 한욱 | HAN Wook | K | Han wook | 온라인마케팅 |
| 강재은 | KANG Jaeeun | K | Kang Jae Eun | 온라인마케팅 |
| 장성은 | JANG Seongeun | R | — | 광고디자인 |
| 김상혁 | KIM Sanghyeuk | K\* | Kim Sang hyeuk (천화 KMDb) | 홍보영상 |
| 김초윤 | KIM Choyun | R | — | 스크립터 |
| 이건석 | LEE Geonseok | R | — | 연출팀 |
| 이성배 | LEE Seongbae | R | — | 연출팀 |
| 서준하 | SEO Joonha | K | Seo Joon-ha | 제작실장 |
| 강경아 | KANG Gyeonga | R | — | 제작부장, 편집팀 |
| 김윤정 | KIM Yunjeong | R | — | 제작팀 |
| 임창욱 | LIM Changuk | K | Lim Chang-uk | 촬영팀 |
| 이찬우 | YI Chanwoo | K | Yi Chan Woo | 촬영팀 |
| 조웅희 | CHO Woonghee | K | Cho Woong Hee | 촬영지원 |
| 조유란 | CHO Yuran | R | — | 데이터매니저 |
| 진용만 | JIN Yongman | K | Jin Yong-man | 항공촬영 |
| 우태식 | WOO Taesik | R | — | 항공촬영 |
| 김창현 | KIM Changhyeon | K | Kim chang-hyeon | 포커스플러 |
| 신진우 | SIN Jinu | K | Sin Jin-u | 지미짚 |
| 우효제 | WOO Hyoje | R | — | 조명퍼스트 |
| 김찬희 | KIM Chanhee | K | Kim Chan-hee | 조명팀 |
| 박경환 | PARK Kyunghwan | K | Park Kyung Hwan | 미술팀장 |
| 김경호 | KIM Gyeongho | K | Kim Gyeong-ho | 미술팀장 |
| 정성목 | JEONG Sungmok | K | Jeong Sung Mok | 미술팀 |
| 정원태 | JUNG Wontae | R | — | 미술팀 |
| 교녕 | (원어 미확인) | ? | — (중화권 이름으로 보임) | 미술팀 |
| 장지에 | (원어 미확인) | ? | — (중화권 이름으로 보임) | 미술팀 |
| 황수연 | HWANG Suyeon | R | — | 미술팀 |
| 강송옥 | KANG Songok | K | Kang Song-ok | 분장의상 팀장 |
| 안지영 | AN Jiyoung | K | An Ji Young | 분장의상 |
| 이서하 | LEE Seoha | R | — | 분장의상 |
| 이전형 | LEE Jeonhyeong | K | Lee Jeon-hyeong | Chief VFX Supervisor |
| 박송이 | PARK Songi | K | Park Song-i | Compositing Lead |
| 김형기 | KIM Hyungki | K | Kim Hyungki | Modeling Lead |
| 김민범 | KIM Minbeom | K | Kim Min-beom | Compositing Artist |
| 김예향 | KIM Yehyang | K | Kim Ye-hyang | Compositing Artist |
| 안선경 | AN Sunkyung | K | An Sun Kyung | Compositing Artist |
| 박근화 | PARK Geunhwa | K | Park Geun-hwa | Project Management Lead |
| 진소정 | JIN Sojeong | K | Jin So-jeong | 편집팀 |
| 최재준 | CHOE Jaejun | K | Choe Jae-jun | 편집팀 |
| 정원준 | JEONG Wonjun | K | Jeong Wonjun | 편집팀 |
| 강민우 | KANG Minwoo | K | Kang Min-woo | 붐 오퍼레이터 |
| 남지은 | NAM Jieun | K | Nam ji-eun | Re-Recording Mixer/Sound Effect Designer |
| 송윤재 | SONG Yoonjae | K | Song Yoon-Jae | Sound Coordinator |
| 정지영 | JEONG Jiyeong | K | Jeong Ji-yeong | Sound Effect Supervisor |
| 봉만대 | BONG Mandae | K | Bong Man-dae | 티저예고편 |
| 신준호 | SIN Junho | K | Sin Junho | 캐스팅디렉터 |
| 이상훈 | LEE Sanghun | K | Lee Sang-hun | 키그립 |
| 최동민 | CHOI Dongmin | K | Choi Dong Min | 그립 |
| 손리창 | SON Richang | K | Son Richang | 그립 |
| 강대희 | GANG Daehui | K | Gang Dae-hui | 조명장비 |
| 김영욱 | KIM Youngwook | K | Kim Young-wook | 발전기 |
| 이기준 | LEE Gijun | K | Lee Gijun | 조명크레인 |
| 김진웅 | KIM Jinwoong | K | Kim Jinwoong | 배급진행 |
| 김세종 | KIM Sejong | R | — (원문 "어랑 김세종" — '어랑'은 호로 보임) | 타이틀서체 |
| 신지현 | SHIN Jihyeon | R | — | 뮤직비디오 |
| 안태규 | AHN Taegyu | R | — | 캐스팅지원 |
| 박성일 | PARK Seongil | R | — | 캐스팅지원 |
| 노치형 | NOH Chihyeong | R | — | 캐스팅지원 |
| 정석원 | JUNG Seokwon | R | — | 촬영버스 |
| 류인종 | RYU Injong | R | — | 보험(동부화재) |
| 문경란 | MOON Gyeongran | R | — | 웨딩드레스 |

### 3-9. 크레딧 없는 5편 (감독만)

| 작품 | 한글 | 영문(표시안) | 구분 | 출처 원표기 |
|---|---|---|---|---|
| Metaverse – VR | 하민호 | HA Minho | K\* | Ha Min-ho (다른 작품 KMDb) · 사이트 HA Minho |
| T.A.N.K 2 | (한글 없음) | Samuel BODIN | S | Samuel Bodin (사이트, Empreinte Digitale) |
| A Day, Seoul | 맹주현 | MAENG Juhyun | S | MAENG Ju-Hyun (사이트) |
| Bekdu: Under the Water | 조나단 박 | K. Jonathan PARK | U | K.Jonathan PARK (사이트) |
| L'Enfant et le Poulpe | (한글 없음) | Nils BOUVYER | S | Nils Bouvyer (사이트) |

### 3-10. 집계 (작품별 줄 기준 — 같은 사람이 여러 작품에 나오면 작품마다 셈)

| 구분 | 3-1 | 3-2 | 3-3 | 3-4 | 3-5 | 3-6 | 3-7 | 3-8 | 3-9 | 합계 |
|---|---|---|---|---|---|---|---|---|---|---|
| 공식(K·K\*·L·O·U·S) | 53 | 41 | 49 | 4 | 43 | 4 | 42 | 60 | 5 | **301** |
| 보조 A | 3 | 0 | 0 | 1 | 2 | 1 | 0 | 0 | 0 | **7** |
| 초안 R | 48 | 22 | 47 | 0 | 57 | 0 | 23 | 23 | 0 | **220** |
| 원어 미확인·업체 ? | 5 | 4 | 1 | 0 | 3 | 0 | 0 | 2 | 0 | **15** |
| 합계 | 109 | 67 | 97 | 5 | 105 | 5 | 65 | 85 | 5 | **543** |

- 공식 301줄 = KMDb 영문(K) 273 + 다른 작품 KMDb(K\*) 6 + Losange(L) 10 + 라틴 원문(O) 4 + 사용자 결정(U) 3 + 현재 사이트(S) 5.
- 사람 수로 세면 더 적다(하민호 7줄, 남윤석 4줄 등 여러 작품에 나오는 사람이 있음). 초안 R 220줄 중 Key Crew는 6줄(이인수·구성우·한성은·손창환·이정석·신재연)뿐이고 나머지 214줄은 일반 스태프 — 확인 목록에서 뺐다.

---

## 4. 표기 규칙

### 4-1. 순서·대소문자 (7-0 사용자 결정)
- 한국인: **성 먼저, 성은 전부 대문자** — LEE Wanmin.
- 해외: **이름 먼저, 성만 대문자** — Davy CHOU, Jean-Louis VIALARD. 원 철자의 악센트·하이픈·대소문자는 그대로(PRÉVOT, Jean-Louis).
- 예외(1-0 Q3·Q6 답에 따름): 서양식 이름을 쓰는 한국인은 이름 먼저(K. Jonathan PARK, Steve M. CHOE). 중화권 이름은 해외 규칙(Wi Ding HO).

### 4-2. 하이픈 (한 줄 규칙)
**한국인 이름은 음절을 하이픈·띄어쓰기 없이 붙이고 첫 글자만 대문자로 쓴다(LEE Wanmin, MIN Byungkook) — 공식 표기도 철자는 그대로 두고 하이픈·띄어쓰기·대소문자·순서만 이 규칙으로 바꾼다.**
- 현재 사이트 관행 확인(films.html 감독 7명): 붙여 씀 2명(LEE Wanmin, HA Minho) / 하이픈 4명(MIN Byung-Kook, LEE Sang-Min, LEE Moo-Young, MAENG Ju-Hyun) / K.Jonathan PARK 1명 — **섞여 있어** 사용자 예시(LEE Wanmin) 쪽으로 통일. mcglobal은 이름 먼저(Hanki GOH) 방식이라 비교 대상 아님.
- 정리 예: "Jae Koog Yoon" → YOON Jaekoog, "CHOI CHI YOUL" → CHOI Chiyoul, "Lee hee jeong" → LEE Heejeong, "HEE CHUL IM" → IM Heechul, "Steve M. Choe" → Steve M. CHOE(Q3 예외).
- 국어원 표기법도 "이름은 붙여 쓰는 것을 원칙으로 하되 음절 사이에 붙임표(-)를 쓰는 것을 허용"한다. 붙이면 음절 경계가 헷갈리는 이름(예: PARK Songi 박송이, SON Byeoungohk 손병옥, BAEK Seungo 백승오, PARK Seonok 박선옥, KANG Gyeonga 강경아)도 이번 초안은 규칙대로 붙였다 — 예외를 둘지는 1-0 Q1과 함께 결정.

### 4-3. 어느 표기를 쓰나 (우선순위)
1. 사용자 결정(7-0) — 조나단 박 = K. Jonathan PARK.
2. 공식 표기 — 해외 작품은 배급사 크레딧(Les Films du Losange), 그 밖은 KMDb 영문 크레딧. 공식끼리 다르면 1-1 표로 사용자 확인.
3. 같은 사람의 다른 작품 KMDb 영문(K\*) — 한 사람은 사이트 전체에서 영문 하나.
4. 현재 사이트 표기(감독) — 1-2.
5. 보조 출처(AlloCiné·Filmstarts·Cineuropa 등) — **공식이라고 쓰지 않음**, 사용자 확인 후 사용.
6. 위에 없으면 **국어원 로마자 표기법 초안**(4-4). 해외 인물은 초안을 만들지 않음(원어 미확인 → Q5).
- 한글과 공식 영문의 발음이 어긋나면(김지연 ↔ Kim Jiyeong) 영문을 쓰지 않고 한글 기준 초안 + 메모.
- 회사·업체(디아크, 판다미디어, 4th Creative Party 등)는 영문으로 옮기지 않음.

### 4-4. 초안 만드는 법 (국립국어원 「국어의 로마자 표기법」 인명 규정)
- 이름은 음절별로 표기법대로 옮기고 붙여 씀. **이름 안의 소리 변화는 반영하지 않음**(김혁래 → Hyeokrae, 한덕녕 → Deoknyeong, 조한림 → Hanrim). 단 ㄹㄹ은 ll(김엘림 → Ellim).
- 모음: ㅓ eo, ㅡ eu, ㅕ yeo, ㅢ ui, ㅚ oe, ㅟ wi, ㅐ ae, ㅔ e. 자음 첫소리: ㄱ g, ㄷ d, ㅂ b, ㄹ r(받침 ㄹ 뒤는 l), 받침: ㄱ k, ㄹ l, ㅂ p.
- **성은 관용 표기**(사용자 지시). 이번 초안에 쓴 성:

| 성 | 표기 | 성 | 표기 | 성 | 표기 | 성 | 표기 |
|---|---|---|---|---|---|---|---|
| 김 | KIM | 이 | LEE | 박 | PARK | 최 | CHOI |
| 정 | JUNG | 조 | CHO | 강 | KANG | 윤 | YOON |
| 장 | JANG | 임 | LIM | 한 | HAN | 오 | OH |
| 서 | SEO | 신 | SHIN | 권 | KWON | 황 | HWANG |
| 안 | AHN | 송 | SONG | 유 | YOO | 류 | RYU |
| 홍 | HONG | 양 | YANG | 손 | SON | 배 | BAE |
| 백 | BAEK | 허 | HEO | 남 | NAM | 심 | SHIM |
| 노 | NOH | 하 | HA | 성 | SUNG | 차 | CHA |
| 구 | KOO | 민 | MIN | 진 | JIN | 변 | BYUN |
| 금 | KEUM | 맹 | MAENG | 문 | MOON | 우 | WOO |
| 현 | HYUN | 공 | KONG | 복 | BOK | 호 | HO |
| 제갈 | JEGAL | | | | | | |

- 공식 표기의 성은 출처 철자 그대로(Q2 "그대로" 가정) — 그래서 같은 성이 공식은 Jeong·Choe·Jo·Im·Yu·Sin·Sim·Gang, 초안은 JUNG·CHOI·CHO·LIM·YOO·SHIN·SHIM·KANG으로 섞인다. Q2에서 "바꾸기"를 고르면 공식 쪽도 위 표로 통일.

### 4-5. 데이터 메모 (Programmy)
- 사람별 `{"en": "…", "ko": "…"}`(F-P1). 한글 없는 해외 스태프는 `ko` 없이 `en`만, 원어 미확인 인물은 `en` 없이 `ko`만(Q4·Q5 답 전까지).
- 같은 한글 이름이라도 작품이 다르면 다른 사람일 수 있다. 3장에서 같은 영문을 준 경우는 1-0 Q7 목록뿐이다.
- 집계(3-10) 줄 수는 표를 다시 세어 맞춘 값이다. 이름을 고치면 집계도 함께 고친다.
