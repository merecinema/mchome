# MC Global 작품 정렬 순서 검토
상태: **제안완료** → (사용자 승인) → (Programmy 반영: `data/works.json` 순서만 바꿈)
작성: Marketty, 2026-11-30
관련: `docs/specs/2026-11-30-mcglobal-redesign.md`(확정 "작품 순서 현재 그대로" — 이 제안이 승인되면 바뀜), `data/works.json`(38편), 시안 `docs/mockup/mcglobal-redesign.html`

---

## 한 쪽 요약 (사람용)

**결론: "처음 두 줄은 손으로 고르고, 그 뒤는 서울 1편 + 해외 2편씩 한 줄로 섞기."**
지금처럼 Seoul → Casting → Worldwide로 묶어 두면, 한국 에이전시는 Worldwide 작품을 보려고 12편을 지나야 하고, 해외 프로듀서는 "한국 브랜드 해외 촬영"을 하는 회사라는 걸 맨 아래에서야 압니다.

**All 첫 두 줄(PC 3열 기준)**

| 줄 | 1칸 | 2칸 | 3칸 |
|---|---|---|---|
| 1줄 | JUNGKOOK x CHANEL BEAUTY (Seoul, 2026) | HERMÈS TWILLY (Seoul) | HYUNDAI TUCSON (Almeria, Spain, 2026) |
| 2줄 | BIBIGO (Seoul, 2026) | SAMSUNG Galaxy AI (Casting · Spain) | 2025 KIA EV Day (California) |

→ 6편 안에 **세 서비스 모두 + 2026 신작 3편 모두 + 럭셔리 2곳 + 한국 대기업 3곳(Hyundai·Samsung·Kia)**이 들어갑니다. 카드 아래 촬영지(Seoul / Spain / California)만 봐도 "서울 촬영도, 해외 촬영도 한다"가 읽힙니다.

**4가지 원칙 비교**

| 원칙 | 첫 화면 인상 | 판정 |
|---|---|---|
| (a) 분류별 묶음 (지금) | 서울 럭셔리만 12편 → 해외 촬영 서비스가 안 보임 | 비권장 |
| (b) 인지도 순 | 강한 브랜드 먼저. 다만 Samsung·Kia가 몰려 한 브랜드 회사처럼 보임 | 일부 채택(첫 두 줄) |
| (c) 최신순 | 연도 정보가 데이터에 없어 정확히 못 정렬 | 비권장(신작 3편만 앞에) |
| (d) 섞어 배치 | 세 서비스가 고루 보임, 필터를 안 눌러도 전체 그림 | **권장(첫 두 줄은 (b)로 고름)** |

**필터별 특이사항**

| 필터 | 결과(All 순서를 그대로 따름) |
|---|---|
| Seoul (12) | 첫 줄 Chanel · Hermès · Bibigo, 둘째 줄 Dior · Range Rover · Ralph Lauren. Boucheron 2편·Nike 2편은 떨어뜨림 |
| Worldwide (24) | Hyundai → Kia → Samsung → Asiana… Samsung과 다른 브랜드를 번갈아. 시리즈(Bespoke 2·Ultra Unfolds 3·Vision AI 3)는 맨 뒤에 한 줄씩 묶음 |
| Casting (2) | Samsung Galaxy AI → Centrum (그대로) |

**같은 캠페인 여러 편:** 대표 1편은 앞쪽, 나머지는 뒤쪽에 묶어 둠(숨기지 않음). 쇼츠(세로) 5편은 뒤쪽에 모여 줄이 가지런함.

**필터별 별도 순서는 필요 없음** — All 한 줄 목록의 부분집합만으로 세 필터 모두 좋은 순서가 되도록 짰습니다(4장에서 확인). 작업은 `works.json` 순서 바꾸기 하나.

**질문 2개 (기본안 있음)**
1. 이 순서로 바꿔도 될까요? (기본: 예 — 지금 확정된 "현재 순서 그대로"를 바꾸는 것)
2. 2줄 첫 칸: **Bibigo**(2026 신작, 기본) / Dior(브랜드 힘)

---

## 1. 누가, 첫 몇 초에 무엇을 봐야 하나

카드에 보이는 정보: 썸네일 + 제목 + 촬영지(Casting은 "Casting · 지역") + 감독. **분류 이름은 카드에 안 나옴** → 촬영지가 서비스 구분 역할을 함.

| 방문자 | 페이지 비중 | 첫 화면에서 확인하고 싶은 것 | 그걸 보여 주는 작품 |
|---|---|---|---|
| 해외 프로덕션·에이전시 프로듀서 (1순위) | Seoul 12 | "글로벌 럭셔리·해외 감독 작업을 서울에서 문제없이 했나", "지금도 활발한가" | Chanel×Jungkook(2026), Hermès, Dior, Range Rover(감독 Boo George) |
| 한국 브랜드·에이전시 PD (2순위) | Worldwide 24 | "우리 같은 대기업 캠페인을 해외에서 여러 나라로 진행했나" | Hyundai(Spain, 2026), Kia EV Day(California), Samsung S25(Hawaii), Asiana(Paris) |
| 한국 배우가 필요한 해외 제작사 (3순위) | Casting 2 | "한국 배우 캐스팅도 하나" | Samsung Galaxy AI(Stink Films US) |

- 첫 화면(Chanel KV) 바로 아래 그리드 첫 줄이 사실상 "두 번째 첫인상". 여기에 1·2순위가 모두 자기 얘기를 찾을 수 있어야 함.
- 휴대폰(2열)에서는 첫 4편(Chanel · Hermès / Hyundai · Bibigo)이 먼저 보임 → 1순위(서울 럭셔리) 우선 + 2순위 신호 1편 + 신작 표시로 균형.

## 2. All 배치 원칙 비교

| 원칙 | 장점 | 단점 | 벤치마킹 관행(기획서 3-1 조사 기록) |
|---|---|---|---|
| (a) 분류별 묶음 — 지금 Seoul → Casting → Worldwide | 정리돼 보임, 관리 쉬움 | All 첫 4줄이 전부 서울 → 해외 촬영(작품 수 2/3)이 스크롤 끝에서야 나옴. 필터가 이미 묶음 역할을 하므로 All까지 묶을 이유 약함 | 분류는 필터·메뉴로 나누고 목록은 섞는 쪽이 일반적(37th Degree: Selected Work + 필터) |
| (b) 인지도·임팩트 순 | 첫 줄 신뢰도 최고 | 그대로 하면 Samsung 14편·Kia 5편이 앞에 몰림 → "삼성 외주사" 인상. 인지도 판단이 주관적 | 대표작을 맨 앞에(Truenorth Showcase, Mid Atlantic 필모그래피, Pegasus 슬라이드) |
| (c) 최신순 | "지금도 일함" 신호 | `works.json`에 연도 없음(제목에 연도 있는 건 KIA EV Day·COS SS26·Galaxy S24/S25 정도) → 정확한 정렬 불가 | 최근 작품 강조(Film Afrika "최근 작품") — 순서 원칙이라기보다 앞쪽 몇 편 |
| (d) 섞어 배치 | 필터를 안 눌러도 서비스 3개가 다 보임. 같은 브랜드 연속 방지 | 규칙 없이 섞으면 관리 어려움 → 규칙을 정해야 함 | — |

**권장 = (d) + (b) + (c)의 조합, 규칙은 3줄:**
1. **첫 두 줄(6편)은 손으로 고른다** — 세 서비스 모두, 2026 신작 3편, 브랜드 힘.
2. **셋째 줄부터 한 줄 = 서울 1편 + 해외 2편**(작품 수 비율 12:24와 같음). 서울 칸 위치는 줄마다 바꿔 같은 세로줄에 같은 브랜드가 쌓이지 않게.
3. **같은 브랜드는 붙이지 않는다. 같은 캠페인 여러 편은 대표 1편만 앞에, 나머지는 뒤에 한 줄로 묶는다.**

새 작품이 생기면: 강한 작품이면 첫 두 줄 후보, 아니면 규칙 2에 맞춰 중간에 넣으면 됨.

## 3. 필터 안의 순서 원칙

| 기준 | Seoul | Worldwide | Casting |
|---|---|---|---|
| 1. 인지도 | 럭셔리·글로벌 브랜드 먼저(Chanel·Hermès·Dior) | 대표 캠페인 먼저(Hyundai·Kia EV Day·Galaxy S25) | Samsung(Stink Films US) → Centrum |
| 2. 최신 | 2026 신작(Chanel·Bibigo) 첫 줄 | 2026 Hyundai 첫 칸 | — |
| 3. 다양성 | 업종을 섞음(뷰티·패션·자동차·식품·스포츠) | **촬영지**를 섞음 — 앞 6편이 Spain·California·Hawaii·Paris·Madrid·California | — |
| 4. 같은 브랜드 연속 피하기 | Boucheron 2편, Nike 2편 떨어뜨림 | Samsung 13편 vs 다른 브랜드 11편 → 앞쪽 15편은 번갈아, 뒤쪽은 시리즈 묶음 | — |

Worldwide에서 Samsung이 13편으로 절반이 넘어 연속을 완전히 없앨 수는 없음. 그래서 **연속은 "같은 시리즈"일 때만 허용**하고 맨 뒤로 보냄 — 같은 캠페인이 붙어 있으면 "한 캠페인 여러 편"으로 읽혀 자연스러움.

## 4. 권장 순서 (All — 이 목록 하나로 세 필터 모두 결정)

PC 3열 기준 줄 번호. "지금" = 현재 `works.json` 위치.

| # | 줄 | 작품 | 분류 | 촬영지 | 지금 | 이유 |
|---|---|---|---|---|---|---|
| 1 | 1 | JUNGKOOK x CHANEL BEAUTY | Seoul | Seoul | 1 | 2026, 첫 화면 KV와 이어짐, 최고 인지도 |
| 2 | 1 | HERMÈS TWILLY - EAU POIVRÉE | Seoul | Seoul | 4 | 럭셔리 2번째, 해외 감독·Publicis 크레딧 |
| 3 | 1 | HYUNDAI TUCSON - The Empowered | Worldwide | Almeria, Spain | 15 | 2026, 2순위 방문자 첫 줄에서 바로 확인 |
| 4 | 2 | BIBIGO - Korea Everywhere | Seoul | Seoul | 2 | 2026, 해외 에이전시(Rethink)의 서울 촬영 |
| 5 | 2 | SAMSUNG - Galaxy AI | Casting | Spain | 13 | 세 번째 서비스를 첫 두 줄에 |
| 6 | 2 | 2025 KIA EV Day - Infinite Possibilities | Worldwide | California | 21 | Kia 대표, 미국 촬영 |
| 7 | 3 | SAMSUNG Galaxy S25 Ultra - BTS of 'We Are Ocean' | Worldwide | Hawaii | 31 | Samsung 해외 촬영 대표(제품 인지도) |
| 8 | 3 | DIOR - #CHINUP | Seoul | Seoul | 8 | 럭셔리 |
| 9 | 3 | ASIANA AIRLINES - Today Paris | Worldwide | Paris | 32 | 유럽, 비(非)삼성·기아 |
| 10 | 4 | RANGE ROVER - EVOQUE | Seoul | Seoul | 3 | 글로벌 자동차, 감독 Boo GEORGE |
| 11 | 4 | SAMSUNG PRIVACY - The Vault | Worldwide | Madrid | 16 | |
| 12 | 4 | KIA Tasman - Break the original | Worldwide | California | 20 | |
| 13 | 5 | SAMSUNG VISION AI - Click to Search | Worldwide | Georgia | 25 | Vision AI 대표 1편 |
| 14 | 5 | RALPH LAUREN - Polo EST.67 | Seoul | Seoul | 7 | |
| 15 | 5 | SHINSEGAE POIRET - Journey to find myself | Worldwide | Poland & Swiss | 19 | |
| 16 | 6 | BOUCHERON - Quatre | Seoul | Seoul | 5 | Boucheron 대표 |
| 17 | 6 | SAMSUNG PRIVACY - Security and Privacy Dashboard | Worldwide | Barcelona | 17 | |
| 18 | 6 | CENTRUM - Double up | Casting | South Africa | 14 | 캐스팅 2번째 |
| 19 | 7 | KIA EV9 - The first experience | Worldwide | Romania | 24 | |
| 20 | 7 | NIKE SNKRS - NEWS STAND | Seoul | Seoul | 10 | Nike 대표 |
| 21 | 7 | SAMSUNG Galaxy S24 - One UI 6 | Worldwide | Argentina | 18 | 채널 업로드 대기 — 앞쪽에 두지 않음 |
| 22 | 8 | SAMYANG - Buldak Rider | Worldwide | Chicago | 29 | |
| 23 | 8 | SAMSUNG Members | Worldwide | Poland | 30 | |
| 24 | 8 | COS - Spring Summer 2026 | Seoul | Seoul | 9 | |
| 25 | 9 | MALTO - Woonyoung MV | Worldwide | Vietnam | 33 | |
| 26 | 9 | BUDWEISER - CHEER FOR A BEER | Seoul | Seoul | 12 | |
| 27 | 9 | 2024 KIA EV Day | Worldwide | Spain | 23 | |
| 28 | 10 | SAMSUNG - Bespoke AI Jet Ultra (세로) | Worldwide | Italy | 34 | 시리즈 묶음 |
| 29 | 10 | SAMSUNG - Bespoke AI Jet Ultra (세로) | Worldwide | Romania | 35 | 〃 |
| 30 | 10 | 2025 KIA EV Day - Turning the Tide | Worldwide | California | 22 | EV Day 2025 두 번째 편 — 뒤로 |
| 31 | 11 | SAMSUNG - Ultra Unfolds (세로, `Qn8l7pon2gg`) | Worldwide | Dubai | 36 | 3편이 PC 한 줄 |
| 32 | 11 | SAMSUNG - Ultra Unfolds (세로, `7MuGucq3U4g`) | Worldwide | Dubai | 37 | 〃 |
| 33 | 11 | SAMSUNG - Ultra Unfolds (세로, `rXKxNJEAdjI`) | Worldwide | Dubai | 38 | 〃 |
| 34 | 12 | SAMSUNG VISION AI - Universal Gestures | Worldwide | Georgia | 26 | 3편이 PC 한 줄 |
| 35 | 12 | SAMSUNG VISION AI - Live Translate | Worldwide | Georgia | 27 | 〃 |
| 36 | 12 | SAMSUNG VISION AI - Generative Wallpaper | Worldwide | Georgia | 28 | 〃 |
| 37 | 13 | BOUCHERON - Serpent Bohème | Seoul | Seoul | 6 | 같은 캠페인 두 번째 편 |
| 38 | 13 | NIKE SNKRS - BREAK THE NEWS | Seoul | Seoul | 11 | 같은 캠페인 두 번째 편 |

### 필터를 누르면 이렇게 보임 (위 목록에서 해당 분류만 남긴 결과)

| 필터 | 순서 | 점검 |
|---|---|---|
| **Seoul (12)** | Chanel · Hermès · Bibigo / Dior · Range Rover · Ralph Lauren / Boucheron Quatre · Nike News Stand · COS / Budweiser · Boucheron Serpent Bohème · Nike Break the News | 첫 줄 2026 신작 2 + Hermès. 같은 브랜드 연속 0 |
| **Worldwide (24)** | Hyundai · Kia EV Day 25 · Galaxy S25 / Asiana · Privacy Vault · Tasman / Vision AI Click · Shinsegae · Privacy Dashboard / EV9 · S24 · Samyang / Members · Malto · Kia EV Day 24 / Bespoke · Bespoke · Kia EV Day 25 Tide / Ultra Unfolds ×3 / Vision AI ×3 | 첫 6편 촬영지 Spain·California·Hawaii·Paris·Madrid·California(California만 2번). 앞 15편 Samsung 연속 0(16번부터는 같은 시리즈끼리만 연속). 마지막 두 줄은 시리즈가 **PC 한 줄씩 정확히 맞음**(All에서도 11·12줄로 맞음) |
| **Casting (2)** | Samsung Galaxy AI · Centrum | 변경 없음 |

→ **필터별로 따로 순서를 둘 필요 없음.** 데이터에 순서 필드를 추가하지 않고 `works.json` 순서만 바꾸면 됨(팝업 ←→ 이전/다음도 같은 순서를 따름).

## 5. 같은 캠페인 여러 편 — 묶을지, 흩을지, 숨길지

| 방식 | 장점 | 단점 | 판정 |
|---|---|---|---|
| 앞쪽에 전부 묶음 | 캠페인 규모가 보임 | 첫 화면을 한 브랜드가 차지 | 비권장 |
| 전부 흩음 | 다양해 보임 | 비슷한 썸네일이 계속 다시 나와 반복처럼 보임, 같은 제목 카드가 흩어져 헷갈림 | 비권장 |
| 대표 1편만 두고 나머지 삭제 | 가장 깔끔 | 작품 수 줄어듦, 기존 결정(전체 노출)과 다름 | 비권장 |
| **대표 1편은 앞, 나머지는 뒤에 묶음** | 앞은 다양, 뒤는 "한 캠페인 여러 편"으로 자연스럽게 읽힘. 쇼츠 5편이 모여 줄이 가지런함 | 없음(규칙만 지키면 됨) | **권장** |

| 캠페인 | 대표(앞) | 나머지(뒤) |
|---|---|---|
| Samsung Vision AI ×4 | Click to Search (13) | 나머지 3편 한 줄 (34–36) |
| Kia EV Day ×3 | 2025 Infinite Possibilities (6) | 2024 (27), 2025 Turning the Tide (30) |
| Samsung Privacy ×2 | The Vault (11) | Dashboard (17) — 2편뿐이라 떨어뜨리기만 |
| Ultra Unfolds ×3 (세로) | — 대표 없이 | 한 줄 (31–33) |
| Bespoke AI Jet Ultra ×2 (세로) | — | 나란히 (28–29) |
| Boucheron ×2, Nike SNKRS ×2 | Quatre (16), News Stand (20) | 마지막 줄 (37–38) |

Ultra Unfolds 3편은 대표를 앞에 두지 않음: 세로 영상이라 가로 칸에서 양옆이 흐린 썸네일이 되고, 지금 제목이 3편 모두 같아 한 편만 앞에 있으면 설명이 약함.

## 6. 함께 바뀌는 것 / 다른 팀 확인

| 항목 | 내용 | 누구 |
|---|---|---|
| 브랜드 이름 띠 | 띠는 `works.json`에서 브랜드가 **처음 나온 순서**로 만들어짐 → CHANEL, HERMÈS, HYUNDAI, BIBIGO, SAMSUNG, KIA, DIOR, ASIANA AIRLINES, LAND ROVER, RALPH LAUREN, SHINSEGAE, BOUCHERON, CENTRUM, NIKE, SAMYANG, COS, MALTO, BUDWEISER 순이 됨(18개). 앞쪽이 강해져 유리. 레이아웃 변화 없음 | Programmy 확인만 |
| 기획서 확정 문구 | "작품 순서 = 현재 그대로"(기획서 요약·1-2·3-1·수용 기준, STATUS 2장) → 승인 시 "Marketty 순서 검토(11-30) 적용"으로 고침 | Programmy |
| 시안 | 시안의 작품 배열도 같은 순서로(시안은 `works.json`을 복사해 둠) | Programmy |
| 레이아웃 | 순서만 바뀜, 칸 크기·줄 수 그대로 → Designy 확인 불필요 | — |

## 7. 확인 필요 사항 (질문 아님 — 기본값으로 진행 가능)

- **Samsung 해외 대표작 선택(7번 Galaxy S25 Ultra BTS):** 제품 인지도로 골랐음. 제목의 "BTS"는 메이킹(Behind the scenes) 영상이라 본편보다 약할 수 있음 → 영상 완성도로 보면 Privacy The Vault(Madrid)가 더 나으면 7번과 11번을 맞바꾸면 됨(다른 순서 영향 없음).
- **COS - Spring Summer 2026:** 제목상 최근작일 수 있음. 2026 작품이면 Seoul 쪽에서 앞당길 후보(예: 14번 Ralph Lauren 자리와 교환).
- **같은 제목 카드 구분(선택, 카피):** Ultra Unfolds 3편 제목이 똑같음. 기획서 변경 이력의 구분명(Subway / Drive by / Rooftop)이 맞다면 "SAMSUNG - Ultra Unfolds (Subway)" 식으로 붙이면 팝업 ←→ 넘길 때도 덜 헷갈림. 영상 실제 제목과 맞는지 확인 후 반영.
- 대기 중 영상(Galaxy S24, 21번)은 브랜드 채널 영상이라 앞쪽에 두지 않았음. 채널 업로드 뒤에도 위치는 그대로 둬도 됨.

## 8. 사용자 질문 (2개)

| # | 질문 | 기본안 | 다른 안 |
|---|---|---|---|
| 1 | 작품 순서를 4장 목록대로 바꿀까요? (지금 확정된 "현재 순서 그대로"를 바꾸는 것) | **예** — 첫 두 줄 고정 + 서울 1·해외 2 섞기 | 아니요 — 지금 순서(분류별 묶음) 유지 |
| 2 | 2줄 첫 칸 | **Bibigo**(2026 신작 3편을 모두 첫 두 줄에) | Dior(브랜드 힘 우선 — 이 경우 Bibigo는 8번으로, 나머지 그대로) |

> **11-30 추가(마케티 검토):** Boucheron Spring Summer 2026 2편 — Awareness는 22번(8줄, 서울 1편 규칙), Consideration은 38번(같은 캠페인 2편째는 뒤로, 세로 쇼츠 앞). 제목은 채널 표기를 살려 괄호(Awareness/Consideration). 가로 38편이 되어 VISION AI 3편·쇼츠 줄 맞춤이 어긋남 — 다음 가로 작품 추가 때 재정렬.

> **11-30 추가(마케티 검토):** YSL Beauty - CUSHION(영상 공개 전, Coming soon) — 25번(9줄 첫 칸, KIA EV4 다음). 1~5줄에 재생 안 되는 카드를 두지 않고 줄마다 서울 1편 유지. 영상 공개되면 COS(8번)와 맞바꿔 3줄로.
> **11-30 사용자 결정:** YSL Beauty - CUSHION을 앞으로(빅브랜드·모델 로제) — COS와 맞바꿔 8번(3줄 가운데), COS는 25번. Coming soon은 팝업에만 표시.
