# MChome (merecinema.net)

MereCinema 홈페이지. 정적 사이트(HTML/CSS + 짧은 JS). **Cloudflare Pages**(프로젝트 `mchome`)가 GitHub `merecinema/mchome`의 `main`을 저장소 루트 그대로 배포한다(빌드 명령 없음). 공통 부분·작품 목록은 원본 파일에서 `tools/build.py`가 페이지에 채워 넣고, 그 결과 HTML을 그대로 커밋한다.

## 구조
```
MChome/
├── index.html · films.html · financing.html · mcglobal.html · scenaverse.html   # 공개 페이지
├── css/ (style·films·office·mcglobal) · js/ · images/ · videos/ · scenaverse/  # 공개 자원
├── partials/              # 공통 부분 원본 (배포 제외) — 여기만 고친다
│   ├── head.html          #   charset·viewport·파비콘 (scenaverse 제외 4페이지)
│   └── copyright.html     #   © 문구 (films·mcglobal·scenaverse)
├── data/                  # (배포 제외)
│   ├── works.json         #   MC Global 작품 목록의 유일한 원본 — 순서 = 페이지 순서
│   └── youtube.json       #   자동 생성 캐시(업로드 채널·공개 여부·maxres 썸네일 유무). 직접 고치지 않음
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
(개편 전 디자인: git 태그 mcglobal-legacy-2026-11-30, 사본 docs/backup/mcglobal-legacy-2026-11-30/)
```
1. `partials/` 또는 `data/works.json`을 고친다.
2. `python3 tools/build.py` — 표시 주석 영역, CSS·JS `?v=`(파일 내용 해시, 손으로 올리지 않음), 이미지 축소본, YouTube 캐시를 맞춘다.
3. `python3 tools/check.py` — 오류 0건이어야 한다.

## MC Global 작품 추가
1. 영상을 YouTube **@Logosha_Seoul** 채널에 올린다.
2. `data/works.json`의 `works`에 한 건 추가(원하는 자리에). 필드 설명은 파일 맨 위 `_readme`.
3. `python3 tools/build.py` (새 ID의 채널·썸네일을 YouTube에서 확인해 캐시에 적음 — 인터넷 필요) → `python3 tools/check.py`.
   다른 채널 영상이면 오류. 임시로 브랜드 채널 영상을 쓸 때만 `"pending": true`(경고로 표시).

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
```
변경 전 사본 만들기: `git archive HEAD | tar -x -C <빈 폴더>`

## 커밋 전 체크리스트
- `python3 tools/build.py && python3 tools/check.py` 오류 0건
- 화면이 바뀌면 안 되는 작업은 `--shots` 전후 캡처 + `--compare`
- 영상 파일을 저장소에 추가하지 않는다(영상은 YouTube). `videos/`는 `Nature_Water_2K.mp4`만 허용
- 커밋·푸시는 요청받았을 때만. 메시지 `type(scope): 한국어 요약`
