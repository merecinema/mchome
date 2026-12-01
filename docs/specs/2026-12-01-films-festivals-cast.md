# Films 팝업 — 주요 영화제·수상 목록 / 주연 영문 이름 (사용자 확인용 초안)
상태: **초안**(Planny, 2026-12-01). 사용자 확인 전 — data/films.json에 반영하지 않음
관련: `docs/specs/2026-12-01-films-redesign.md` 7-0(U10 영화제, Q8 주연급 영문) · `docs/specs/2026-12-01-films-romanization.md` 1-00·4장 · `docs/specs/2026-12-01-films-data-draft.md` · `data/films.json`(현재값)
표기: ★ = 사용자가 봐야 할 줄. "공식" = KOBIS·KMDb·공식 배급사/제작사·영화제 페이지. "보조" = 그 밖의 공개 자료.

---

## 1. 작품별 주요 영화제·수상 (U10: 주요 영화제·수상만, 작품당 최대 5개)

**고르는 기준:** ① 수상(주요 영화제 경쟁상·비평가상) 및 칸·오스카 같은 최상위 선정 → ② 주요 국제영화제 공식 선정(경쟁 우선) → ③ 국내 주요 영화제 수상·경쟁 → ④ 그 밖의 상영. 같은 단계 안에서는 영화제 지명도 순. (화면 표시 순서는 지금처럼 최신 → 과거. 아래 번호는 "남길 우선순위"다.)

### 1-0. 영문 표기 통일안

| 항목 | 규칙 | 예 |
|---|---|---|
| 영화제 | `회차 서수 + 공식 영문명`(약칭 금지) | 75th Cannes Film Festival / 19th Busan International Film Festival |
| 부문 | 영화제가 쓰는 영문 부문명 그대로, 앞에 ` — ` | — Un Certain Regard |
| 수상 | 줄 끝에 ` · 상 이름`, 여러 상은 쉼표 | · Special Jury Prize |
| 수상자 | 배우·감독 개인상은 괄호로 이름(★ Q-F1) | · Best Actor Prize (OK Jayeon) |
| 회차를 모를 때 | 서수 없이 공식명만 | Luchon TV Festival |
| 연도 | 문구에 넣지 않음(별도 연도 칸 — 디자인 명세) | |

★ 칸 표기: 공식명은 "Festival de Cannes"(현재 데이터·Losange 표기). 요청 예시대로 **"Cannes Film Festival"** 추천 — 다른 영화제가 모두 영어 이름이라 맞춤.

### 1-1. 작품별 표

**Return to Seoul** — 데이터 34개 → **5개**

| # | 연도 | 남길 것 (통일 표기) | 근거 |
|---|---|---|---|
| 1 | 2022 | 75th Cannes Film Festival — Un Certain Regard | 사용자 결정 유지. Losange 공식 |
| 2 | 2022 | 95th Academy Awards — International Feature Film · Shortlist | 사용자 결정 유지(문구 형식만 통일 ★) |
| 3 | 2022 | 23rd Tokyo FILMeX — Competition · Special Jury Prize | KOBIS·KMDb ★ 아래 메모 |
| 4 | 2022 | 48th Los Angeles Film Critics Association Awards · New Generation Award (Davy CHOU, PARK Jimin) | KMDb(신인상 2명) |
| 5 | 2022 | 60th New York Film Festival — Main Slate | KOBIS |

- 대체 후보(5번 자리): 22nd Belfast Film Festival — International Competition · Best Film Award (KOBIS) — 수상이지만 영화제 규모가 작아 NYFF 아래로 둠.
- **추가 후보(데이터에 없음, 공식 확인):** 2022 Asia Pacific Screen Awards · Best New Performer (Park Ji-min) — [APSA 공식](https://asiapacificscreenawards.com/?p=21638). 넣는다면 5번(NYFF) 대신 추천.
- 뺄 것(29개): Cartagena, Vesoul, Belgrade, Palm Springs, Torino, Singapore, IFFI, Films from the South, Tallinn, Marrakech, Cork, Stockholm, Seville, Hawaii, Belfast(대체 후보), London Korean, Leeds, Golden Horse(Windows on Asia), Denver, Hong Kong Asian, Morelia, Viennale, Adelaide, Chicago, Hamptons(관객상), Rio, Melbourne, New Horizons, New Zealand
- ★ FILMeX: 공식 사이트 수상 목록이 Return to Seoul을 Special Jury Prize로 적은 것으로 검색되나 사이트 접속 실패로 직접 못 봄. 한국 기사 하나는 같은 상을 〈다음 소희〉로 보도 — 공동 수상인지 사용자 확인.

**Archaeology of Love** — 데이터 9개 → **5개**

| # | 연도 | 남길 것 | 근거 |
|---|---|---|---|
| 1 | 2022 | 23rd Jeonju International Film Festival — Korean Competition · Best Actor Prize (OK Jayeon) | 전주 공식 뉴스 "Best Actor Prize" ★ |
| 2 | 2023 | 46th Göteborg Film Festival — Ingmar Bergman Competition | 예테보리 공식 프로그램 |
| 3 | 2022 | 48th Seoul Independent Film Festival — Feature Competition · (독불장군상 영문 ★), Independent Star Award (Kiyoon) | KOBIS·KMDb |
| 4 | 2022 | 33rd Singapore International Film Festival — Asian Feature Film Competition | KOBIS(공식 페이지 못 찾음) |
| 5 | 2024 | 11th Wildflower Film Awards · Best New Actor (Kiyoon) | KOBIS·KMDb |

- 뺄 것(4개): 1st Namdo Film Festival, 13th Gwangju Women's Film Festival, 23rd Jeju Women's Film Festival, 24th Seoul International Women's Film Festival
- ★ 전주: 현재 데이터 "Actor Award, Special Mention" → 공식 표기 "Best Actor Prize"로. "Special Mention"(이완민)은 KMDb에만 있고 공식 뉴스에 없음 → 뺄지 확인.
- ★ 서울독립영화제 독불장군상: 현재 데이터 "Maverick Award". 영화제 수상 목록에 "Determination Award"라는 줄이 있다는 검색 결과가 있으나 페이지가 지금 404라 확인 못 함.

**나머지 11편**

| 작품 | 남길 것 | 뺄 것 | 메모 |
|---|---|---|---|
| A Living Being | 2017 · 18th Jeonju International Film Festival — Korean Cinemascape | — | 1개 |
| Metaverse – VR | (없음) | — | 기록 없음 |
| Vanishing | 2021 · 31st Noir in Festival — Competition | — | 1개 |
| #jesuislà – #iamhere | 2019 · 24th Busan International Film Festival — World Cinema | — | 1개 |
| T.A.N.K 2 | (데이터 없음) | — | **추가 후보 3개**(제작사 Empreinte Digitale 공식, 시즌 2): 2018 · Luchon TV Festival · Special Jury Mention for Digital Series Directing / 2018 · La Rochelle TV Fiction Festival — Competition / 2018 · COLCOA French Film Festival — Competition. 회차 미확인 |
| Cities of Last Things | 2018 · 43rd Toronto International Film Festival — Platform · Platform Prize | — | 참고(공식 미확인, 후보 아님): 55th Golden Horse Awards 여우조연상(Ding Ning) — Focus Taiwan 보도만 확인 |
| Warm After All | ① 2015 · 15th Jeonbuk Independent Film Festival · Grand Prize ② 2015 · 11th Jeju Film Festival · Audience Award ③ 2015 · 16th Jeonju International Film Festival | — | 3개 그대로. 제주는 KMDb만 |
| Han River | 2014 · 19th Busan International Film Festival — Korean Cinema Today – Panorama | — | 부문명 안의 "–"는 BIFF 표기 |
| A Day, Seoul | (없음) | — | 기록 없음 |
| Bekdu: Under the Water | 2023 · 20th Seoul International Agape Film Festival — Film Forum Choice | — | ★ "주요 영화제"로 볼지 — 유일한 기록이라 남기기 추천 |
| L'Enfant et le Poulpe | (없음) | — | Festival Tous Courts 페이지에 작품은 있으나 연도·부문 표기 없음 → 넣지 않음 |

**남길 수 합계:** Return to Seoul 5 · Archaeology of Love 5 · Warm After All 3 · A Living Being·Vanishing·#iamhere·Cities·Han River·Bekdu 각 1 · Metaverse·T.A.N.K 2·A Day, Seoul·L'Enfant 0 (T.A.N.K 2는 추가 후보 승인 시 3)

---

## 2. 주연급 출연자 영문 이름 (Q8)

규칙(romanization 4장): 한국인 = 성 먼저·성 대문자·이름 붙여 쓰기, 철자는 공식 그대로 / 해외 = 이름 먼저·성 대문자 / 중화권 = 해외 규칙. 출연자는 7-0 D3대로 **KOBIS 우선**, KOBIS 영문이 없으면 KMDb·배급사·영화제.
"영문(안)" 칸이 데이터에 넣을 값이다.

| 작품 | 한글 | 영문(안) | 구분 | 근거 (원표기) |
|---|---|---|---|---|
| Return to Seoul | 박지민 | ★ **PARK Jimin** | 공식 | KMDb "Park Jimin" · Losange "PARK Ji-Min" · mk2 "Ji-Min Park" · APSA "Park Ji-min". KOBIS 영문 없음. 대안: 프랑스 국적 → 해외 규칙 "Ji-Min PARK" |
| | 오광록 | OH Kwangrok | 공식 | Losange "OH Kwang-Rok" · KMDb "Oh Kwang-rok" 일치. KOBIS만 "OH Gwang-rok" |
| | 김선영 | KIM Sunyoung | 공식 | KOBIS "KIM Sunyoung" · Losange · KMDb 모두 일치 |
| | (한국화) | ★ Guka HAN | 공식 | Losange·mk2 출연 3번째. KOBIS 출연 목록에 없어 데이터에도 없음 — 주연급으로 넣을지 |
| Archaeology of Love | 옥자연 | OK Jayeon | 공식 | KOBIS "OK Ja-yeon" · 전주 "OK Jayeon" · 예테보리 "Ok Ja-Yeon". KMDb "Ook Ja Yeon"은 오기로 보임 |
| | 기윤 | ★ **Kiyoon** | 공식 | 예명(성 없음). KMDb·예테보리 "Kiyoon" / KOBIS "Gi-yun" / 전주·서울독립 "HAN Kiyoon"(본명 표기로 보임, 검색 요약) |
| A Living Being | 이일화 | LEE Ilhwa | 공식 | KOBIS·KMDb "Lee Il-hwa" 일치 |
| | 양동근 | ★ YANG Dongkeun | 공식 | 이 작품에 연결된 KOBIS 인물·KMDb 모두 "Dong-keun". KOBIS에 본인 인증 "YANG Dong-geun" 계정이 따로 있으나 필모 1편뿐(같은 사람인지 불명) |
| | 하용수 | ★ HAH Yeongsoo | 공식 | KOBIS·KMDb 모두 "HAH Yeong-soo". 한글 '용'과 발음이 다름(Yong) — 공식 2곳 일치라 그대로 추천, 대안 HA Yongsoo(초안) |
| Metaverse – VR | — | **미확인** | 미확인 | KOBIS 출연 미등록, KMDb 미등록 |
| Vanishing | 유연석 | YOO Yeonseok | 공식 | KOBIS "YOO Yeon-seok". KMDb "An Yeon-seok"은 오타가 아니라 **본명(안연석)** 표기로 보임 → 예명 사용 |
| | 올가 쿠릴렌코 | Olga KURYLENKO | 공식 | KMDb "Olga Kurylenko"(본인 라틴 표기) |
| | 예지원 | ★ YEA Jiwon | 공식 | KOBIS·KMDb "Yea Ji-won" 일치. 언론은 흔히 "Ye Ji-won"(보조) |
| #jesuislà – #iamhere | 알랭 샤바 | Alain CHABAT | 공식 | Gaumont "Alain CHABAT" · KMDb 일치 |
| | 배두나 | BAE Doona | 공식 | Gaumont "Doona BAE" · KOBIS "BAE Doo-na" · KMDb "Bae Doo-na" |
| | (블랑쉬 가르딘) | ★ Blanche GARDIN | 공식 | Gaumont·KMDb 출연. KOBIS 출연 목록에 없어 데이터에 없음 — 넣을지 |
| T.A.N.K 2 | (한글 없음) | Alban LENOIR | 공식 | 제작사 Empreinte Digitale 출연 첫 번째(시리즈 전체 기준, 시즌 구분 없음). 한글 없음 → 영문만(Q4) |
| Cities of Last Things | 리홍기 | ★ Hong-Chi LEE | 보조 | KMDb "Li Hongqi"(병음) / Box Office Mojo "Hong-Chi Lee"(대만식). 대만 배우라 대만식 추천, 대안 Hongqi LI |
| | 고첩 | Jack KAO | 공식 | KMDb "Jack Kao"(현재 데이터 그대로) |
| | 루이제 그린버그 | Louise GRINBERG | 보조 | KMDb 영문 없음. 해외 영화제 소개 페이지 표기 |
| Warm After All | 이선 | ★ LEE Sun | 공식 | KOBIS "LEE Sun" / KMDb "Lee Seon" — 출연은 KOBIS 우선(D3) |
| | 임학순 | IM Haksun | 공식 | KMDb "Im Haksun"(KOBIS 영문 없음). 성 Im은 Q2 공식 철자 유지 |
| Han River | 봉만대 | BONG Mandae | 공식 | KOBIS "BONG Man-dae" · KMDb 일치 |
| | 기태영 | KI Taeyoung | 공식 | KOBIS "KI Tae-young" · KMDb 일치 |
| | 김정팔 | ★ KIM Jeongpal | **미확인(초안)** | KOBIS 영문 없음. KMDb는 이 배역을 "김정석 Kim Jung-suk"으로 적음(이름 자체가 다름). HanCinema "Kim Jung-pal"(보조) |
| | 김희정 | ★ KIM Huijeong | 공식 | KOBIS "KIM Hui-jeong" / KMDb "Kim Hee-jeong" — KOBIS 우선 |
| A Day, Seoul | 백수장 | ★ PAIK Soojang | 공식 | KOBIS "PAIK Soo-jang". KMDb(Warm After All) "Paik Sou-jang" — 같은 사람, 사이트 전체 하나로 |
| | 이상희 | LEE Sanghee | 공식 | KOBIS "Lee Sang-hee"(작품에 연결된 인물). KOBIS에 이상희가 2명 연결돼 있으나 영문 철자는 같음 |
| Bekdu: Under the Water | 이소민 | LEE Somin | 공식 | KOBIS "LEE somin"(작품에 연결, 주연 양이 역) |
| | (기윤·손승범·임형준 등) | ★ 미확인 | 미확인 | 사용자 폴더 캐릭터 포스터 파일 이름에만 있음. KOBIS 출연 1명 — 출연진 확인 필요 |
| L'Enfant et le Poulpe | (한글 미확인) | ★ LIM Yusung / KANG Seungho / JUNG Minjung | 공식(영화제) | Festival Tous Courts "Yusung Lim, Kang Seungho, Minjung Jung" — 순서가 섞여 있어 성 판단은 추정. 한글 이름은 지어내지 않음 |

**확인 현황:** 공식 26명 · 보조 2명(리홍기, 루이제 그린버그) · 미확인 1명(김정팔 — 초안) + Metaverse(출연 자체 미확인)·Bekdu 추가 출연진

---

## 3. 사용자 확인 필요

| # | 질문 | Planny 추천 |
|---|---|---|
| Q-F1 | 개인상에 수상자 이름을 괄호로 붙일까? (Best Actor Prize (OK Jayeon)) | 붙임 — 작품상과 구분됨 |
| Q-F2 | Return to Seoul 5번: NYFF / Belfast Best Film / APSA Best New Performer(추가 후보) 중 | APSA를 넣으면 APSA, 아니면 NYFF |
| Q-F3 | 칸 표기 "Cannes Film Festival"(요청 예시) / "Festival de Cannes"(공식명) | Cannes Film Festival |
| Q-F4 | 전주 "Special Mention" 빼기, "Actor Award" → "Best Actor Prize" | 그대로 진행 |
| Q-F5 | 서울독립영화제 독불장군상 영문 "Maverick Award" 유지? | 공식 확인 전까지 유지, 영화제에 확인 |
| Q-F6 | FILMeX Special Jury Prize 공동 수상 여부 | 유지(KOBIS·KMDb·공식 목록 검색 결과 일치) |
| Q-F7 | T.A.N.K 2 영화제 3개 추가 / Bekdu 사랑영화제 유지 | 둘 다 추천 |
| Q-C1 | 박지민 = PARK Jimin(한국 이름 규칙) / Ji-Min PARK(해외 규칙) | PARK Jimin |
| Q-C2 | 기윤 = Kiyoon(예명) / HAN Kiyoon / Gi-yun(KOBIS) | Kiyoon |
| Q-C3 | 공식끼리 다른 이름(양동근 keun/geun, 하용수 Yeong, 예지원 Yea, 이선 Sun/Seon, 김희정 Hui/Hee, 백수장 Soo/Sou) | 표의 추천안 |
| Q-C4 | 김정팔(KOBIS) / 김정석(KMDb) 어느 이름이 맞는지, 영문 | 한글은 D3대로 김정팔, 영문은 본인 표기 받기 |
| Q-C5 | KOBIS 출연에 없는 Guka HAN(한국화)·Blanche GARDIN을 주연급에 넣을지 | 넣지 않음(D3 KOBIS 기준) — 원하면 추가 |
| Q-C6 | Bekdu 추가 출연진, L'Enfant 출연자 한글 이름 | 사용자 자료로 확인 |

Marketty 검토: 영화제 영문 표기는 7-0 "카피" 결정대로 확정 전 Marketty 검토 대상.

## 4. 이번에 확인한 출처 (2026-12-01)

- KOBIS 인물 상세(영문명): 작품 상세의 출연 링크를 따라 확인 — 리턴 투 서울·사랑의 고고학·천화·짐작보다 따뜻하게·한강블루스·어떤날, 서울·백두 대간. 유연석·예지원·배두나·봉만대·기태영은 인물 검색으로 확인
- KMDb 영문 크레딧: F/57659, K/28776, K/16511, F/55386, F/49492, F/50293, K/14695, K/15527
- [Les Films du Losange — Retour à Séoul](https://www.filmsdulosange.com/en/film/retour-a-seoul/) · [mk2 films — Return to Seoul](https://www.mk2films.com/en/film/return-to-seoul/) · [APSA 2022](https://asiapacificscreenawards.com/?p=21638)
- [Göteborg Film Festival — Archaeology of Love](https://program.goteborgfilmfestival.se/en/program/archaeology-of-love) · [JEONJU IFF 2022 수상 뉴스](https://www.jeonjufest.kr/Community/news/view.asp?idx=7409)
- [Gaumont — #iamhere](https://gaumont.com/en/movie/iamhere) · [Empreinte Digitale — T.A.N.K](https://www.empreintedigitale.net/en/tank) · [Festival Tous Courts — L'Enfant et le Poulpe](https://festivaltouscourts.com/film/lenfant-et-le-poulpe/) · [Palm Springs IFF 2019 — Cities of Last Things](https://psfilmfest.org/2019-ps-film-festival/film-finder/cities-of-last-things)
- 접속 실패·미확인: TIFF(403), UniFrance(403), FILMeX(접속 거부), 서울독립영화제 수상 페이지(404), SGIFF 작품 페이지(못 찾음), 금마장 공식 사이트(못 찾음 — [Focus Taiwan](https://focustaiwan.tw/culture/201811170014) 보도만)
