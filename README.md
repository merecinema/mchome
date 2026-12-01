# MChome (merecinema.net)

MereCinema 홈페이지. 정적 사이트(HTML/CSS + 짧은 JS). **Cloudflare Pages**(프로젝트 `mchome`)가 GitHub `merecinema/mchome`의 `main`을 저장소 루트 그대로 배포한다(빌드 명령 없음). 공통 부분·작품 목록은 원본 파일에서 `tools/build.py`가 페이지에 채워 넣고, 그 결과 HTML을 그대로 커밋한다.

## 구조
```
MChome/
├── index.html · films.html · financing.html · mcglobal.html · scenaverse.html   # 공개 페이지
├── css/ (style·films·player·film-popup·office·mcglobal) · js/ (films·player·mcglobal) · images/ · videos/ · scenaverse/  # 공개 자원
│   (css/office.css는 옛 films용 — 지금 어느 페이지도 안 씀. mcglobal 보호 대상이라 mcglobal 팝업 전환 때 정리)
├── images/films/          # films 포스터 <id>.jpg(1000×1360 sRGB) + -400/-800 축소본, 차기작·첫 화면 정지 이미지, 공유 이미지 og-<해시>.jpg
├── partials/              # 공통 부분 원본 (배포 제외) — 여기만 고친다
│   ├── head.html          #   charset·viewport·파비콘 (scenaverse 제외 4페이지)
│   ├── copyright.html     #   © 문구 (films·mcglobal·scenaverse)
│   ├── office.html        #   사무실 사진 3장 (지금 films만 — mcglobal은 전환 전까지 자체 마크업)
│   ├── films-menu.html    #   films 메뉴
│   ├── films-intro.html   #   films 첫 화면 슬로건 + 옛 소개 4문단(글자 그대로)
│   └── player-controls.html  # 팝업 ✕ ‹ › 버튼 (지금 films만)
├── data/                  # (배포 제외)
│   ├── works.json         #   MC Global 작품 목록의 유일한 원본 — 순서 = 페이지 순서
│   ├── films.json         #   Films 작품(포스터 그리드·팝업·크레딧)의 유일한 원본 — 순서 = 그리드 순서
│   ├── company.json       #   회사 주소·연락처 원본 → films Contact·index 푸터·films 구조화 데이터
│   └── youtube.json       #   자동 생성 캐시(업로드 채널·공개 여부·maxres 썸네일 유무, works·films 공용). 직접 고치지 않음
├── tools/                 # (배포 제외) build.py · check.py
├── docs/                  # (배포 제외) STATUS.md · specs/ 기획서
├── functions/_middleware.js + _routes.json   # 배포 제외 경로를 공개 주소에서 404로 막음
└── README.md              # (배포 제외)
```

### 배포 제외(비공개) 처리
Cloudflare Pages는 올리지 않을 파일을 고르는 기능이 없어 루트의 모든 파일이 공개된다. 그래서
`_routes.json`의 경로에서만 `functions/_middleware.js`가 실행되어 404를 돌려준다(다른 요청은 함수 호출 없음).
**새 비공개 폴더·파일을 루트에 만들면 두 파일 모두에 추가**한다 — `check.py`가 두 목록과 루트 항목을 대조한다.

## 공통 부분 고치기 (partials → build → check)
페이지의 표시 주석 사이는 build.py가 채우는 영역이라 직접 고치지 않는다.
```html
<!-- @partial head -->…<!-- /@partial -->
<!-- @works grid -->…<!-- /@works -->        (mcglobal.html 작품 카드)
<!-- @works brands -->…<!-- /@works -->      (mcglobal.html 브랜드 띠, brand_order 순)
<!-- @films grid|popups|next|meta -->…<!-- /@films -->   (films.html 그리드·팝업 내용·차기작 띠·공유 이미지/구조화 데이터)
<!-- @company contact|footer -->…<!-- /@company -->       (films Contact 3칸 / index 푸터 주소)
(개편 전 디자인: mcglobal = git 태그 mcglobal-legacy-2026-11-30·docs/backup/mcglobal-legacy-2026-11-30/,
 films = git 태그 films-legacy-2026-12-01·docs/backup/films-legacy-2026-12-01/)
```
1. `partials/` 또는 `data/works.json`을 고친다.
2. `python3 tools/build.py` — 표시 주석 영역, CSS·JS `?v=`(파일 내용 해시, 손으로 올리지 않음), 이미지 축소본, YouTube 캐시를 맞춘다.
3. `python3 tools/check.py` — 오류 0건이어야 한다.

## MC Global 작품 추가
1. 영상을 YouTube **@Logosha_Seoul** 채널에 올린다.
2. `data/works.json`의 `works`에 한 건 추가(원하는 자리에). 필드 설명은 파일 맨 위 `_readme`.
3. `python3 tools/build.py` (새 ID의 채널·썸네일을 YouTube에서 확인해 캐시에 적음 — 인터넷 필요) → `python3 tools/check.py`.
   다른 채널 영상이면 오류. 임시로 브랜드 채널 영상을 쓸 때만 `"pending": true`(경고로 표시).

## Films 작품 추가·수정 (films.html)
1. 영상은 YouTube **@MereCinema_Seoul** 채널에 올린다(다른 채널이면 check 오류). 영상이 없으면 `video`를 빼면 된다(팝업에 포스터 크게).
2. 포스터: `python3 tools/build.py --poster <id> "<원본 경로>" [--trim 위,아래]` — 원본(저장소 밖)은 읽기만 하고,
   sRGB 변환 + 1000:1360으로 자른 `images/films/<id>.jpg`를 만든다. 출력 마지막 줄을 `poster_source`에 붙인다.
   비율이 다른 원본은 디자인 명세 3-1 규칙(제목·빌링 글자가 잘리지 않게)으로 `--trim` 값을 정한다.
   예외: films.json에서 그 작품에 `poster_ratio`(예 T.A.N.K 2 `[16, 9]` 가로)가 있으면 그 비율로 자른다(먼저 데이터에 적고 실행).
3. `data/films.json`의 `films`에 한 건 추가(원하는 자리에). 필드 설명은 파일 맨 위 `_readme`.
   이름은 `{"en": "LEE Wanmin", "ko": "이완민"}` — 공식 영문이 없으면 `en`을 `""`로 두면 한글만 보인다(나중에 채움).
4. `python3 tools/build.py && python3 tools/check.py`. 포스터가 아직 없으면 경고(대체 칸 — 제목 글자)로 표시된다.
- 공유 이미지(og:image)는 그리드 첫 줄 5장으로 build가 자동으로 만든다(포스터가 바뀌면 새 파일 이름, 옛 파일은 '미사용 이미지' 경고 → 지움).
- 첫 화면 배경 영상 정지 이미지: `python3 tools/build.py --video-still`.
- 작품 구획(형식 Features → Shorts → Series, 2026-12-02 A안): `films.json`의 `sections`(구획 순서·구획 안 순서)와 작품마다 `form`.
  카드 순서·팝업 ‹ › 범위 = 구획. 작품을 추가하면 `sections`의 해당 구획에도 id를 넣는다(빠지면 check 오류).
- 디자인 시안 방식(배포 제외): 원본 `docs/mockup/src/<이름>.html`(루트 기준 경로) + build `MOCKUP_PAGES` 등록 → 보기 파일 `docs/mockup/<이름>.html`.
  2026-12-02 A안 채택 후 비어 있음. C안 보관본과 되살리는 법: `docs/backup/films-option-c-2026-12-02/README.md`.
- 팝업 = `css/player.css`(뼈대 + 페이지 값 차단) + `css/film-popup.css`(films 문서형) + `js/player.js`·`js/films.js`.
- 팝업 동작은 공용 `js/player.js`·`css/player.css`·`partials/player-controls.html`(지금 films만 사용). mcglobal은 같은 동작을
  `js/mcglobal.js`에 따로 가진 상태 — 전환은 별도 작업. 그때까지 check 11번이 mcglobal 파일·생성 결과가 HEAD와 같은지 본다
  (mcglobal을 일부러 고치는 작업이면 `python3 tools/check.py --allow-mcglobal`).

## 명령
```bash
python3 tools/build.py                 # 동기화
python3 tools/build.py --check         # 쓰지 않고 바뀔 파일만 출력(있으면 exit 1)
python3 tools/check.py                 # 커밋 전 점검(오프라인)
python3 tools/check.py --youtube       # 작품 영상 전부 다시 확인(채널·공개 여부·썸네일) + 점검
python3 tools/check.py --live          # 공개 주소: 배포 제외 경로 404, 공개 페이지 200 (푸시·배포 후)
python3 tools/check.py --shots DIR [--root 변경전_사본] [--widths 1440,390] [--pages mcglobal]
python3 tools/check.py --compare A B   # 캡처 두 벌을 행 단위로 비교
python3 tools/check.py --same-dom DIR  # 변경 전 사본과 마크업 비교(주석·?v=·공백 무시)
python3 tools/check.py --popup-shots DIR [--films id,id] [--sizes 1440x900,390x844] [--credits] [--page docs/mockup/films-a.html]   # films 팝업 캡처(--credits = 정보 영역·Key Crew·Full credits 펼침도)
python3 tools/check.py --view-shots DIR [--pages films.html] [--sizes 1440x900,390x844] [--film id]   # 화면 단위: 첫 화면·작품 구획·#about·팝업·전체 길이
python3 tools/check.py --shots DIR --eager   # 지연 로딩 이미지까지 모두 불러온 전체 길이 캡처(검수용)
python3 tools/check.py --allow-mcglobal   # mcglobal 보호(11번)를 경고로 — mcglobal을 일부러 고칠 때만
```
변경 전 사본 만들기: `git archive HEAD | tar -x -C <빈 폴더>`

## 커밋 전 체크리스트
- `python3 tools/build.py && python3 tools/check.py` 오류 0건
- 화면이 바뀌면 안 되는 작업은 `--shots` 전후 캡처 + `--compare`
- 영상 파일을 저장소에 추가하지 않는다(영상은 YouTube). `videos/`는 `Nature_Water_2K.mp4`만 허용
- 커밋·푸시는 요청받았을 때만. 메시지 `type(scope): 한국어 요약`
