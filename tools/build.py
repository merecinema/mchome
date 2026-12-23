#!/usr/bin/env python3
"""MChome(merecinema.net) 공통 부분·작품 목록 동기화 (표준 라이브러리만, Python 3.8+)

루트 HTML의 표시 주석 사이를 원본 파일로 다시 채운다. 표시 주석 사이는 직접 고치지 않는다.

    <!-- @partial head -->         … partials/head.html (charset·viewport·파비콘)
    <!-- /@partial -->
    <!-- @partial copyright -->…<!-- /@partial -->   (한 줄 안에 있으면 한 줄로 채움)
    <!-- @works grid -->           … data/works.json → 작품 카드 목록 HTML (썸네일 그리드, 2026-11-30 개편)
    <!-- /@works -->
    <!-- @works brands -->         … data/works.json brand_order → 브랜드 이름 띠
    <!-- /@works -->
    (개편 전 화면의 legacy 템플릿: git 태그 mcglobal-legacy-2026-11-30)
    <!-- @films sections-a|next-a|count|popups|meta --> … data/films.json → films.html(2026-12-02 A안) 형식 구획·차기작·편수·팝업 내용·공유 이미지/구조화 데이터
    <!-- /@films -->                   (이전 디자인: docs/backup/films-legacy-2026-12-01, git 태그 films-legacy-2026-12-01)
    <!-- @films sections-c|next-c|frame --> … C안(보관: docs/backup/films-option-c-2026-12-02) 되살릴 때 쓰는 템플릿
    <!-- @company contact|footer -->   … data/company.json → films Contact 3칸 / index 푸터 주소 한 줄
    <!-- /@company -->

시안(docs/mockup/, 배포 제외) — MOCKUP_PAGES (2026-12-02 A안 채택 후 비어 있음. C안을 다시 보려면 docs/backup/films-option-c-2026-12-02/README.md)
- 원본 docs/mockup/src/<이름>.html은 사이트 루트에 있는 것처럼 쓴 페이지(경로 = 루트 기준, 위 표시 주석을 똑같이 채움).
  고른 안은 이 파일을 films.html로 옮기면 그대로 사이트가 된다(시안 CSS·JS 경로만 css/·js/로).
- build가 원본을 채운 뒤 보기 파일 docs/mockup/films-?.html을 만든다: 상대 경로 앞에 ../../, <html data-root="../../">(JS가 이미지 경로에 씀),
  제목 앞 [시안 …], noindex, 시안 사이 이동 띠. 보기 파일은 직접 고치지 않는다.

그 밖에 하는 일
- 로컬 CSS·JS 링크의 ?v= 값을 파일 내용 해시(앞 8자리)로 맞춘다(캐시 버스팅 — 손으로 올리지 않는다).
- IMAGE_VARIANTS의 원본 이미지에서 폭별 축소본(JPEG)을 만든다(축소본이 없을 때만, macOS sips).
  films 포스터(images/films/<id>.jpg → 400·800)와 차기작 이미지(→ 640·1280)는 films.json에서 자동 등록.
- films 공유 이미지(images/films/og-<해시>.jpg, 1200×630 포스터 모음)를 films.json 앞쪽 포스터 5장으로 만든다(없을 때만, 헤드리스 Chrome).
  포스터가 바뀌면 해시가 바뀌어 새 파일을 만든다 — 옛 파일은 check.py가 '미사용 이미지'로 알려 준다.
- data/youtube.json(자동 생성 캐시)에 없는 YouTube ID가 있으면 oEmbed(업로드 채널·공개 여부)와
  maxresdefault 썸네일 유무를 받아 적는다(네트워크 필요, 실패하면 경고만). 전체 재확인은 check.py --youtube.
  works.json·films.json 두 파일의 영상이 같은 캐시를 쓴다.

몇 번 실행해도 결과가 같다(바뀐 파일만 다시 씀).

사용법:
    python3 tools/build.py           # 동기화
    python3 tools/build.py --check   # 쓰지 않고, 바뀔 파일이 있으면 목록 출력 후 exit 1 (네트워크·이미지 생성 없음)
    python3 tools/build.py --poster <id> "<원본 경로>" [--trim 위,아래]
        포스터 원본(저장소 밖, 읽기만) → sRGB 변환(ICC 기준) → 1000:1360으로 자르기 → images/films/<id>.jpg(1000×1360)
        (예외: films.json에서 그 작품에 poster_ratio가 있으면 그 비율 — T.A.N.K 2 = [16, 9] 가로 → 1000×562)
        + 중간본 images/_src/films/<id>.jpg(git 제외). --trim = 원본 px 기준 위·아래에서 자를 양(합 = 남는 높이 차),
        없으면 가운데 기준. 출력 마지막 줄을 films.json의 poster_source에 붙인다. 교체 후 <id>-400/-800.jpg를 지우고 build.
    python3 tools/build.py --video-still   # 첫 화면 배경 영상의 정지 이미지(images/films/intro-still.jpg) 다시 만들기(qlmanage)
    python3 tools/build.py --wordmark      # films 헤더 워드마크(images/mc_wordmark_white.png)를 슬로건 포함 로고에서 다시 잘라 만들기
        (알파 기준 행 스캔 → 워드마크↔슬로건 사이 가장 넓은 투명 띠 위쪽만, 사방 4px, Lanczos 480px, 흰색+알파 PNG — 원본은 읽기만)
"""
import datetime
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTIALS = ROOT / "partials"
WORKS_FILE = ROOT / "data" / "works.json"
FILMS_FILE = ROOT / "data" / "films.json"
COMPANY_FILE = ROOT / "data" / "company.json"
YT_CACHE = ROOT / "data" / "youtube.json"

# 빌드 대상 페이지와 반드시 있어야 하는 표시 주석(check.py가 확인)
PAGES = {
    "index.html":      ["head", "company"],
    "films.html":      ["head", "films-menu", "films-intro", "copyright", "films", "company", "office", "player-controls"],
    "financing.html":  ["head"],
    "mcglobal.html":   ["head", "copyright", "works"],
}

# 시안 원본(사이트 루트 기준 경로로 쓴 페이지) → 보기 파일 docs/mockup/<이름>.html. 배포 제외(docs/)
# 2026-12-02 A안 채택 → films.html. B·A 보기 파일은 지움, C안은 docs/backup/films-option-c-2026-12-02(되살리면 여기에 다시 등록)
# 예: "docs/mockup/src/films-c.html": ["head", "films-menu", "films-intro", "copyright", "films", "company", "office", "player-controls"]
MOCKUP_PAGES = {}
MOCKUP_LABELS = {}            # 예: {"films-c": "C · Index"} — 보기 파일 제목·비교 띠 이름
ALL_PAGES = dict(PAGES, **MOCKUP_PAGES)

# 원본 → 폭별 축소본(파일명-<폭>.jpg). 원본 자체가 가장 큰 웹용 버전을 겸한다.
IMAGE_VARIANTS = {
    "images/chanel-kv-2026.jpg": (1280, 640),
    "images/jk-exclusifs.jpg": (1280, 640),
    "images/kia-ev-day-2025-infinite.jpg": (1280, 640),   # 2025 KIA EV Day Infinite 썸네일(원본 PNG 2862×1222 → 양옆 잘라 16:9)
    "images/kia-pv5.jpg": (1280, 640),          # KIA PV5 썸네일(원본 PNG → 양옆 잘라 16:9)
    "images/kia-ev4-edge.jpg": (1280, 640),     # KIA EV4 Your Edge 썸네일
    "images/kia-ev4-features.jpg": (1280, 640), # KIA EV4 Features 썸네일
    "images/YSL-Beauty_Rose.jpg": (1280, 640),  # YSL Beauty Cushion 키비주얼(영상 공개 전 — Coming soon)
    # 사무실 사진 — mcglobal Contact는 축소본만 쓴다. 원본(4032px·6~7MB)은 12-08 정리로 삭제(git 기록에 남음).
    # 원본이 없으면 build는 축소본 만들기를 건너뛴다. 사진을 바꿀 때만 원본을 다시 넣는다.
    "images/Office01.jpg": (1600, 800),
    "images/Office02.jpg": (1600, 800),
    "images/Office03.jpg": (1600, 800),
}
JPEG_QUALITY = 80

OUR_CHANNEL = "https://www.youtube.com/@Logosha_Seoul"
CATEGORIES = ("seoul", "worldwide", "casting")
FORMATS = ("landscape", "vertical")

# 카드 썸네일이 화면에서 차지하는 폭(css/mcglobal.css 그리드: 휴대폰 2열, 그 밖 3열, 최대 1400px)
CARD_SIZES = "(max-width: 768px) 50vw, (max-width: 1400px) 33vw, 450px"

PARTIAL_RE = re.compile(r"<!-- @partial ([\w-]+) -->(.*?)<!-- /@partial -->", re.S)
WORKS_RE = re.compile(r"<!-- @works ([\w-]+) -->(.*?)<!-- /@works -->", re.S)
DATA_RE = re.compile(r"<!-- @(films|company) ([\w-]+) -->(.*?)<!-- /@\1 -->", re.S)   # films.json·company.json 블록

# ---- films (2026-12-01 개편, 기획서 docs/specs/2026-12-01-films-redesign.md 8장·디자인 명세) ----
FILMS_CHANNEL = "https://www.youtube.com/@MereCinema_Seoul"
SITE = "https://merecinema.net"
POSTER_RATIO = (1000, 1360)          # 그리드 칸·포스터 파일 비율(디자인 명세 3장) — CSS --poster-ratio, check 비율 검사가 같은 값
POSTER_WIDTH = 1000                  # images/films/<id>.jpg 폭(웹 원본)
POSTER_VARIANTS = (800, 400)
NEXT_VARIANTS = (1280, 640)
POSTER_SRC_MAX = 2000                # 중간본(images/_src/films) 최대 폭
FILM_KINDS = {"trailer": "Trailer", "teaser": "Teaser", "bts": "Behind the Scenes"}
STILLS_DIR = "images/films/stills"   # 영상 없는 작품의 스틸 슬라이드쇼(films.json stills = 장 수) — <id>-01.jpg …, 1280px


def stills_paths(f):
    return ["%s/%s-%02d.jpg" % (STILLS_DIR, f["id"], i) for i in range(1, int(f.get("stills", 0)) + 1)]
OG_SIZE = (1200, 630)
OG_LAYOUT = "og-v2 5 posters 199x270 gap 24 #000"   # 바꾸면 공유 이미지 파일 이름(해시)이 바뀌어 다시 만든다
INTRO_STILL = "images/films/intro-still.jpg"
INTRO_VIDEO = "videos/Nature_Water_2K.mp4"
# films 헤더 워드마크(12-23, docs/specs/2026-12-23-films-header-logo.md 4절): 슬로건 포함 로고에서 워드마크만 잘라 냄
WORDMARK_SRC = "images/mc_logo_white.png"
WORDMARK_OUT = "images/mc_wordmark_white.png"
WORDMARK_PAD = 4          # 원본 기준 사방 투명 여백(px)
WORDMARK_WIDTH = 480      # 출력 폭(표시 최대 160px × 3)
SRGB_ICC = "/System/Library/ColorSync/Profiles/sRGB Profile.icc"
GENERIC_CMYK_ICC = "/System/Library/ColorSync/Profiles/Generic CMYK Profile.icc"
VER_RE = re.compile(r'((?:href|src)=")((?![a-z]+:|//)[^"?#]+\.(?:css|js))(?:\?v=[^"]*)?(")')


# ---------------- 작품 데이터 ----------------
def load_works():
    data = json.loads(WORKS_FILE.read_text(encoding="utf-8"))
    works = data["works"]
    for w in works:
        w.setdefault("id", w.get("youtube"))
    return works


def esc(s):
    return html.escape(s, quote=False)


def attr(s):
    return html.escape(str(s), quote=True)


def load_brand_order():
    return json.loads(WORKS_FILE.read_text(encoding="utf-8")).get("brand_order", [])


def card_thumb(w, cache):
    """카드 썸네일 <img> 속성. thumb 지정 → 우리 이미지 축소본, 아니면 YouTube 썸네일(maxres 있으면 srcset)"""
    if w.get("thumb"):
        t = w["thumb"]
        ws = IMAGE_VARIANTS.get(t, ())
        src = variant_path(t, min(ws)) if ws else t
        srcset = ", ".join("%s %dw" % (variant_path(t, x), x) for x in sorted(ws))
        size = (1280, 720)
    else:
        base = "https://i.ytimg.com/vi/%s/" % w["youtube"]
        src = base + "hqdefault.jpg"
        if cache.get(w["youtube"], {}).get("maxres", True):
            srcset, size = "%shqdefault.jpg 480w, %smaxresdefault.jpg 1280w" % (base, base), (1280, 720)
        else:
            srcset, size = "", (480, 360)
    a = 'src="%s"' % attr(src)
    if srcset:
        a += ' srcset="%s" sizes="%s"' % (attr(srcset), CARD_SIZES)
    if w.get("thumb_zoom"):
        a += ' style="--z:%s"' % w["thumb_zoom"]
    return '<img %s alt="" loading="lazy" decoding="async" width="%d" height="%d">' % (a, size[0], size[1])


def render_works_grid(works, ind):
    """작품 카드(썸네일 그리드). 누르면 js/mcglobal.js가 팝업으로 재생, JS가 없으면 YouTube로 이동."""
    cache = load_cache()["videos"]
    out = []
    for w in works:
        if w.get("youtube"):
            href = "https://www.youtube.com/watch?v=" + w["youtube"]
            data = ' data-yt="%s"' % attr(w["youtube"])
        else:   # 영상 없는 작품: 누르면 사진 팝업(popup_image가 있으면 그 사진)
            href, data = w.get("popup_image") or w["thumb"], ""
        if w.get("coming_soon"):
            data += ' data-soon="1"'
        if w.get("dop"):
            data += ' data-dop="%s"' % attr(w["dop"])
        data += ' data-credits="%s"' % attr(w["credits"])
        if w["format"] == "vertical":
            data += ' data-format="vertical"'
        if w.get("start"):
            data += ' data-start="%d"' % w["start"]
        lines = ['<li id="w-%s" data-cat="%s">' % (attr(w["id"]), w["category"]),
                 '  <a class="card" href="%s"%s>' % (attr(href), data),
                 '    <span class="thumb">%s<span class="icon" aria-hidden="true"></span></span>' % card_thumb(w, cache),
                 '    <span class="card-text">',
                 '      <span class="card-title">%s</span>' % esc(w["title"]),
                 '      <span class="card-meta">%s</span>' % esc(w["location"])]
        if w.get("note"):
            lines.append('      <span class="card-note">%s</span>' % esc(w["note"]))
        lines += ['    </span>', '  </a>', '</li>']
        out.append("\n".join(ind + l for l in lines))
    return "\n".join(out)


def render_brands(works, ind):
    """브랜드 이름 띠 — brand_order(글로벌 인지도 순)"""
    return "\n".join('%s<li>%s</li>' % (ind, esc(b)) for b in load_brand_order())


WORK_TEMPLATES = {"grid": render_works_grid, "brands": render_brands}


# ---------------- films 데이터 (data/films.json) ----------------
_DATA = {}


def load_films_data():
    if "films" not in _DATA:
        _DATA["films"] = json.loads(FILMS_FILE.read_text(encoding="utf-8"))
    return _DATA["films"]


def load_films():
    return load_films_data()["films"]


def load_company():
    if "company" not in _DATA:
        _DATA["company"] = json.loads(COMPANY_FILE.read_text(encoding="utf-8"))
    return _DATA["company"]


HANGUL = re.compile(r"[가-힣ㄱ-ㅎ]")


def ko(s):
    """한글이 들어 있으면 lang="ko"로 감싼다(화면 읽기 발음·한글 글꼴 — F-P7)"""
    return '<span lang="ko">%s</span>' % esc(s) if HANGUL.search(s) else esc(s)


def poster_path(fid, width=None):
    p = "images/films/%s.jpg" % fid
    return variant_path(p, width) if width else p


def has_poster(f):
    return (ROOT / poster_path(f["id"])).is_file()


def poster_ratio(f):
    """작품 포스터 비율(폭, 높이). 기본 1000:1360 세로, films.json poster_ratio가 있으면 그 값(T.A.N.K 2 = 16:9 가로)"""
    r = f.get("poster_ratio")
    return tuple(r) if r else POSTER_RATIO


def is_wide(f):
    rw, rh = poster_ratio(f)
    return rw > rh


def jpeg_size(path):
    """JPEG 폭·높이(SOF 마커) — <img width height>를 실제 파일 크기로"""
    data = Path(path).read_bytes()
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        m = data[i + 1]
        if m in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            return int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big")
        if m in (0xD8, 0x01) or 0xD0 <= m <= 0xD7:
            i += 2
            continue
        i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
    return None


def film_variants():
    """films.json에서 자동 등록하는 축소본: 포스터 → 800·400, 차기작 이미지 → 1280·640"""
    out = {}
    if not FILMS_FILE.is_file():
        return out
    data = load_films_data()
    for f in data["films"]:
        out[poster_path(f["id"])] = POSTER_VARIANTS
    for n in data.get("next", []):
        out[n["image"]] = NEXT_VARIANTS
    return out


def image_variants():
    v = dict(IMAGE_VARIANTS)
    v.update(film_variants())
    return v


def role_text(f):
    labels = load_films_data()["role_labels"]
    return ", ".join(labels[r] for r in f["mc_roles"])


def name_html(p):
    """사람·회사 한 명 = 영문(흰색) + 한글(흐리게, lang=ko). 한 사람은 줄바꿈 안 함(.nm). 소속은 괄호로 뒤에"""
    if isinstance(p, str):
        p = {"en": p, "ko": ""}
    en, kr = p.get("en", ""), p.get("ko", "")
    if en and kr:
        s = '<span class="nm">%s <span class="ko" lang="ko">%s</span></span>' % (esc(en), esc(kr))
    elif kr:
        s = '<span class="nm" lang="ko">%s</span>' % esc(kr)
    else:
        s = '<span class="nm">%s</span>' % esc(en)
    if p.get("org"):
        s += ' <span class="org">(%s)</span>' % ko(p["org"])
    return s


def names_html(ps):
    return ", ".join(name_html(p) for p in ps)


def person_text(p):
    return p.get("en") or p.get("ko", "")


HANGUL_TAIL = re.compile(r"^(.*?[^\s])\s+([^\sA-Za-z]*[\uac00-\ud7a3].*)$")


def label_html(label):
    """역할·부서·회사 라벨. "Image 촬영"처럼 외국어 뒤 한국어가 이어지면 한국어를 이름과 같은 .ko로(사용자 12-02: 슬래시 없이)"""
    m = HANGUL_TAIL.match(label)
    if m and re.search(r"[A-Za-zÀ-ÿ]", m.group(1)):
        return '%s <span class="ko" lang="ko">%s</span>' % (esc(m.group(1)), esc(m.group(2)))
    return esc(label)


def dl_row(label, value_html, cls=""):
    return '<div class="cr-row%s"><dt>%s</dt><dd>%s</dd></div>' % ((" " + cls) if cls else "", label_html(label), value_html)


def film_href(f):
    v = f.get("video")
    if v:
        return "https://www.youtube.com/watch?v=" + v["youtube"] + ("&t=%ds" % v["start"] if v.get("start") else "")
    if has_poster(f):
        return poster_path(f["id"])
    return "#" + f["id"]


def film_link_data(f):
    """작품 링크의 data 속성(js/films.js가 팝업에 씀). 포스터가 없으면 data-noposter"""
    data = ' data-film="%s"' % attr(f["id"])
    v = f.get("video")
    if v:
        data += ' data-yt="%s" data-kind="%s"' % (attr(v["youtube"]), attr(v.get("kind", "trailer")))
        if v.get("start"):
            data += ' data-start="%d"' % v["start"]
    elif f.get("stills"):   # 영상 대신 스틸 크로스디졸브(사용자 12-02)
        data += ' data-stills="%s"' % attr(",".join(stills_paths(f)))
    if not has_poster(f):
        data += ' data-noposter="1"'
    elif is_wide(f):
        data += ' data-wide="1"'
    return data


def poster_html(f, sizes, lazy=True):
    """포스터 칸. 포스터 파일이 아직 없는 작품은 같은 칸에 제목 글자(디자인 명세 4-5 대체 칸) — 링크 이름과 겹치지 않게 aria-hidden.
    가로 포스터(poster_ratio)는 .poster-wide 칸.
    2026-12-02: 지금 13편 모두 포스터가 있어 css/films.css에 .poster-none·.pn-title·.pn-ko 규칙이 없다(미사용 CSS 정리).
    포스터 없는 작품이 생기면 A안 명세 3-2 "T.A.N.K 2 포스터 대체 칸" 값으로 다시 넣는다(check 경고: 포스터 없음)."""
    if not has_poster(f):
        return ('<span class="poster poster-none" aria-hidden="true"><span class="pn-title">%s</span><span class="pn-ko">%s</span></span>'
                % (esc(f["title"]), ko(f["title_ko"])))
    fid = f["id"]
    w, h = jpeg_size(ROOT / poster_path(fid)) or POSTER_RATIO
    srcset = ", ".join("%s %dw" % (poster_path(fid, x), x) for x in sorted(POSTER_VARIANTS)) + ", %s %dw" % (poster_path(fid), w)
    return ('<span class="poster%s"><img src="%s" srcset="%s" sizes="%s" alt=""%s decoding="async" width="%d" height="%d"></span>'
            % (" poster-wide" if is_wide(f) else "", poster_path(fid, min(POSTER_VARIANTS)), srcset, sizes, ' loading="lazy"' if lazy else "", w, h))


def meta_text(f):
    return role_text(f) if not f.get("year") else "%d · %s" % (f["year"], role_text(f))


# ---- 형식 구획(Features → Shorts, 사용자 12-02 정정 — Series 구획 없앰) — films.html = A안(2026-12-02 채택), C안 템플릿은 보관본 되살리기용 ----
# docs/specs/2026-12-02-films-design-options.md. 구획 = 형식, 역할은 카드·팝업 설명 줄. Short Film·Series는 팝업 정보 줄에만
SECTION_SIZES = {
    "a-big": "(max-width: 599px) calc(50vw - 22px), (max-width: 768px) calc(100vw - 48px), (max-width: 1024px) 40vw, 536px",
    "a": "(max-width: 599px) calc(50vw - 22px), (max-width: 768px) calc(50vw - 36px), (max-width: 1024px) 24vw, 312px",
    # 가로 포스터(T.A.N.K 2, 원본 폭 1000px) — 표시 폭 최대: A 648px · C 액자 432px(각 안 CSS와 같게)
    "a-wide": "(max-width: 768px) calc(100vw - 32px), (max-width: 1024px) 50vw, 648px",
}
NEXT_SIZES = {"a": "(max-width: 768px) calc(100vw - 32px), 480px", "c": "(max-width: 768px) 120px, 160px"}
FRAME_SIZES = "(max-width: 1024px) 296px, 432px"
SECTION_NO = ("I", "II", "III", "IV", "V")   # A안 구획 번호(장식)
NEXT_LABEL = "Ongoing Project"                # 차기작 라벨(사용자 12-02 — 이전 "Coming soon")
BLANK_GIF = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=="   # <picture>에서 이 화면 폭엔 안 받게


def film_sections():
    """[(form, 구획 제목, [작품…])] — data/films.json sections 순서"""
    data = load_films_data()
    by = {f["id"]: f for f in data["films"]}
    return [(s["form"], s["title"], [by[x] for x in s["films"]]) for s in data.get("sections", [])]


def film_card(f, variant, sizes):
    """A안 카드: 포스터 + 영문 제목(.film-title — js가 팝업 제목으로 읽음) + 한글 + 연도 · 역할"""
    L = ['<li id="%s">' % attr(f["id"]),
         '  <a class="film" href="%s"%s>' % (attr(film_href(f)), film_link_data(f)),
         '    ' + poster_html(f, sizes)]
    if variant == "a":   # 구획마다 01부터 — 번호는 CSS 카운터
        L.append('    <span class="film-line"><span class="film-title">%s</span></span>' % esc(f["title"]))
    else:
        L.append('    <span class="film-title">%s</span>' % esc(f["title"]))
    L.append('    <span class="film-ko" lang="ko">%s</span>' % esc(f["title_ko"]))
    L.append('    <span class="film-meta">%s</span>' % esc(meta_text(f)))
    return L + ['  </a>', '</li>']


def film_row(f):
    """C안 목록 한 줄: (휴대폰 작은 포스터) 번호(CSS 카운터)·연도·제목(+ 한글)·역할 전부(색 점 + 글자)·감독"""
    labels = load_films_data()["role_labels"]
    fid = f["id"]
    if has_poster(f):
        W, H = jpeg_size(ROOT / poster_path(fid)) or POSTER_RATIO      # 축소본은 build 뒤쪽에서 만들어지므로 원본 크기로 계산
        w, h = min(POSTER_VARIANTS), round(min(POSTER_VARIANTS) * H / W)
        small = ('<picture class="row-poster%s"><source media="(min-width: 769px)" srcset="%s"><img src="%s" alt="" loading="lazy" decoding="async" width="%d" height="%d"></picture>'
                 % (" poster-wide" if is_wide(f) else "", BLANK_GIF, poster_path(fid, min(POSTER_VARIANTS)), w, h))
    else:
        small = '<span class="row-poster poster-none" aria-hidden="true"><span class="pn-title">%s</span></span>' % esc(f["title"])
    sub = '<span class="film-ko" lang="ko">%s</span>' % esc(f["title_ko"])
    roles = "".join('<span class="role role-%s">%s</span>' % (r, esc(labels[r])) for r in f["mc_roles"])
    den = ", ".join(p.get("en") for p in f["director"] if p.get("en"))
    dko = ", ".join(p.get("ko") for p in f["director"] if p.get("ko"))
    d = ('<span class="dir-en">%s</span>' % esc(den) if den else "") + ('<span class="dir-ko" lang="ko">%s</span>' % esc(dko) if dko else "")
    return ['<li id="%s">' % attr(fid),
            '  <a class="film row" href="%s"%s>' % (attr(film_href(f)), film_link_data(f)),
            '    ' + small,
            '    <span class="row-no" aria-hidden="true"></span>',
            '    <span class="row-year">%s</span>' % (f.get("year") or ""),
            '    <span class="row-title"><span class="film-title">%s</span><span class="row-sub">%s</span></span>' % (esc(f["title"]), sub),
            '    <span class="row-roles">%s</span>' % roles,
            '    <span class="row-dir">%s</span>' % d,
            '  </a>',
            '</li>']


def render_films_sections(variant, ind):
    """형식 구획 3개(사용자 12-02). 작품마다 카드 하나(id = 앵커). 목록 = data-film-list(팝업 ‹ › 범위·n / N)"""
    out = []
    for si, (role, name, films) in enumerate(film_sections()):
        sid = "sec-" + role
        n = len(films)
        count = {"a": str(n), "c": "(%02d)" % n}[variant]
        title = ('<h3 class="sec-title" id="%s-title"><span class="sec-name">%s</span> <span class="sec-n" aria-hidden="true">%s</span><span class="vh">, %d film%s</span></h3>'
                 % (sid, esc(name), count, n, "" if n == 1 else "s"))
        L = ['<section class="sec sec-%s" id="%s" aria-labelledby="%s-title">' % (role, sid, sid)]
        if variant == "a":
            L += ['  <div class="sec-head"><span class="sec-no" aria-hidden="true">%s</span>%s</div>' % (SECTION_NO[si], title)]
        else:
            L += ['  ' + title]
        L.append('  <ul class="sec-list" data-film-list style="--poster-ratio: %d / %d">' % POSTER_RATIO)
        for i, f in enumerate(films):
            if variant == "c":
                lines = film_row(f)
            else:
                key = variant + "-wide" if is_wide(f) else ("a-big" if variant == "a" and i == 0 else variant)
                lines = film_card(f, variant, SECTION_SIZES[key])
            L += ['    ' + l for l in lines]
        L += ['  </ul>', '</section>']
        out.append("\n".join(ind + l for l in L))
    return "\n".join(out)


def render_films_next_v(variant, ind):
    """차기작(명세 각 안 '차기작'). 순서 = 라벨 → 영문 → 한글. 팝업 대상 아님"""
    out = []
    for n in load_films_data().get("next", []):
        img = n["image"]
        w, h = jpeg_size(ROOT / img) or (1920, 1080)
        srcset = ", ".join("%s %dw" % (variant_path(img, x), x) for x in sorted(NEXT_VARIANTS))
        lines = ['<div class="next-item" id="%s">' % attr(n["id"]),
                 '  <img src="%s" srcset="%s" sizes="%s" alt="%s: %s — teaser artwork" loading="lazy" decoding="async" width="%d" height="%d">'
                 % (variant_path(img, min(NEXT_VARIANTS)), srcset, NEXT_SIZES[variant], NEXT_LABEL, attr(n["title"]), w, h),
                 '  <div class="next-text">',
                 '    <p class="next-label">%s</p>' % NEXT_LABEL,
                 '    <p class="next-en">%s</p>' % esc(n["title"]),
                 '    <p class="next-ko" lang="ko">%s</p>' % esc(n["title_ko"]),
                 '  </div>',
                 '</div>']
        out.append("\n".join(ind + l for l in lines))
    return "\n".join(out)


def render_films_frame(ind):
    """C안 오른쪽 고정 액자(>768만, 휴대폰은 파일을 안 받음). 처음 = 첫 구획 첫 작품. js가 올린 줄의 포스터로 바꿈"""
    f = film_sections()[0][2][0]
    fid = f["id"]
    w, h = jpeg_size(ROOT / poster_path(fid)) or POSTER_RATIO
    srcset = "%s 800w, %s %dw" % (poster_path(fid, 800), poster_path(fid), w)
    lines = ['<div class="frame" id="frame" aria-hidden="true">',
             '  <picture><source media="(max-width: 768px)" srcset="%s"><img class="frame-img" src="%s" srcset="%s" sizes="%s" alt="" loading="lazy" decoding="async" width="%d" height="%d"></picture>'
             % (BLANK_GIF, poster_path(fid, 800), srcset, FRAME_SIZES, w, h),
             '  <span class="frame-none" hidden><span class="pn-title"></span><span class="pn-ko" lang="ko"></span></span>',
             '</div>']
    return "\n".join(ind + l for l in lines)


def render_films_count(ind):
    return str(len(load_films()))


def facts_html(f):
    parts = []
    if f.get("year"):
        parts.append(str(f["year"]))
    if f.get("runtime"):
        parts.append("%d min" % f["runtime"])
    if f.get("countries"):
        parts.append(esc(" / ".join(f["countries"])))   # 제작국가 여러 개 = 한 항목 안에서 " / "(사용자 12-02)
    if f.get("genre"):
        parts.append(esc(f["genre"]))
    fmt = f.get("format")
    parts += [esc(x) for x in ([fmt] if isinstance(fmt, str) else fmt or [])]
    # 항목 하나는 줄바꿈하지 않고(.fact) 항목 사이에서만 꺾임. 구분 ·은 화면 읽기에서 숨기고 숨은 쉼표로 구분(디자인 검수 #2)
    out = ['<span class="fact">%s</span>' % parts[0]] if parts else []
    out += ['<span class="fact"><span class="sep" aria-hidden="true">·</span><span class="vh">, </span>%s</span>' % x for x in parts[1:]]
    return " ".join(out)


def festival_html(x):
    text = esc(x["event"]) + (" — " + esc(x["section"]) if x.get("section") else "")
    if x.get("award"):   # 휴대폰에서는 수상이 다음 줄(구분 기호 숨김) — 디자인 검수 #5
        text += '<span class="fa"><span class="fa-sep"> · </span>%s</span>' % esc(x["award"])
    return '<li><span class="fy">%d</span><span class="fe">%s</span></li>' % (x["year"], text)


def credit_count(f):
    return sum(len(e["names"]) for d in f.get("full_credits", []) for e in d["entries"])


def render_film_popup(f, n, total):
    """팝업 안 작품 한 편(F-P2: 정적 HTML, JS는 hidden만 푼다). 데이터 없는 블록은 제목째 만들지 않음."""
    data = load_films_data()
    fid = f["id"]
    L = ['<article class="fp" id="fp-%s" hidden>' % attr(fid)]
    v = f.get("video")
    if v and v.get("kind", "trailer") != "trailer":
        L.append('  <p class="fp-kind">%s</p>' % esc(FILM_KINDS[v["kind"]]))
    elif not v and f.get("stills"):
        L.append('  <p class="fp-kind">Stills</p>')
    L.append('  <div class="fp-head"><h2 class="fp-title" id="t-%s">%s</h2><p class="p-count">%d / %d</p></div>'
             % (attr(fid), esc(f["title"]), n, total))
    sub = '<span lang="ko">%s</span>' % esc(f["title_ko"])
    if f.get("title_original"):
        sub += '<span class="fp-orig"> · <span lang="%s">%s</span></span>' % (attr(f.get("title_original_lang", "")), esc(f["title_original"]))
    L.append('  <p class="fp-sub">%s</p>' % sub)
    facts = facts_html(f)
    if facts:
        L.append('  <p class="fp-facts">%s</p>' % facts)
    # 팝업 역할 줄(MereCinema — …)은 사용자 결정(12-02)으로 표시 안 함 — 카드 설명 줄·Companies·크레딧에 이미 나옴
    if f.get("festivals"):
        fs = sorted(f["festivals"], key=lambda x: -x["year"])        # 최신 → 과거(같은 해는 입력 순서)
        L.append('  <section class="fp-block"><h3 class="fp-label">Festivals &amp; Awards</h3><ul class="fest">')
        L += ['    ' + festival_html(x) for x in fs]
        L.append('  </ul></section>')
    rows = [dl_row("Directed by", names_html(f["director"]), "dir")]
    if f.get("cast"):
        rows.append(dl_row("Cast", names_html(f["cast"])))
    L.append('  <section class="fp-block"><dl class="cr">')
    L += ['    ' + r for r in rows]
    L.append('  </dl></section>')
    if f.get("key_crew"):
        order = data["key_crew_roles"]
        kc = sorted(f["key_crew"], key=lambda e: order.index(e["role"]))
        L.append('  <section class="fp-block"><h3 class="fp-label">Key Crew</h3><dl class="cr cr-key">')
        L += ['    ' + dl_row(e["role"], names_html(e["names"])) for e in kc]
        L.append('  </dl></section>')
    comps = f.get("companies") or {}
    if any(comps.values()):
        L.append('  <section class="fp-block"><h3 class="fp-label">Companies</h3><dl class="cr">')
        L += ['    ' + dl_row(lbl, names_html(comps[k])) for k, lbl in data["company_labels"].items() if comps.get(k)]
        L.append('  </dl></section>')
    if f.get("full_credits"):
        L.append('  <details class="fc"><summary><span>Full credits</span><span class="fc-n"> · %d</span><span class="fc-i" aria-hidden="true"></span></summary>'
                 % credit_count(f))
        L.append('    <div class="fc-body">')
        for d in f["full_credits"]:
            L.append('      <section class="fc-dept"><h4>%s</h4><dl>' % label_html(d["dept"]))
            L += ['        <div><dt>%s</dt><dd>%s</dd></div>' % (label_html(e["role"]), names_html(e["names"])) for e in d["entries"]]
            L.append('      </dl></section>')
        L.append('    </div>')
        L.append('  </details>')
    L.append('</article>')
    return "\n".join(L)


def render_films_popups(ind):
    films = load_films()
    return "\n".join("\n".join(ind + l if l else l for l in render_film_popup(f, i, len(films)).split("\n"))
                     for i, f in enumerate(films, 1))


def og_first_row():
    return [f for f in load_films() if has_poster(f)][:5]


def og_path():
    """공유 이미지 파일 이름 = 첫 줄 포스터 5장 내용 + 배치 버전의 해시 → 포스터가 바뀌면 이름이 바뀜"""
    h = hashlib.sha1(OG_LAYOUT.encode())
    for f in og_first_row():
        h.update((ROOT / poster_path(f["id"])).read_bytes())
    return "images/films/og-%s.jpg" % h.hexdigest()[:8]


def structured_data():
    c, films = load_company(), load_films()
    hq = c["hq"]
    org = {"@type": "Organization", "name": c["legal_name"], "alternateName": [c["name"], c["name_ko"]], "url": c["url"],
           "email": c["email"], "telephone": c["phone"].replace(" ", ""),
           "address": {"@type": "PostalAddress", "streetAddress": "%s, %s, %s" % (hq["street"], hq["unit"], hq["building"]),
                       "addressLocality": "%s, %s" % (hq["district"], hq["city"]), "postalCode": hq["postal"], "addressCountry": "KR"}}
    if c.get("social"):
        org["sameAs"] = [s["url"] for s in c["social"]]
    items = []
    for i, f in enumerate(films, 1):
        m = {"@type": "Movie", "name": f["title"], "alternateName": f["title_ko"], "url": "%s/films#%s" % (SITE, f["id"]),
             "director": [{"@type": "Person", "name": person_text(p)} for p in f["director"]]}
        if f.get("year"):
            m["dateCreated"] = str(f["year"])
        if has_poster(f):
            m["image"] = "%s/%s" % (SITE, poster_path(f["id"]))
        items.append({"@type": "ListItem", "position": i, "item": m})
    data = {"@context": "https://schema.org", "@graph": [org, {"@type": "ItemList", "name": "MereCinema films", "itemListElement": items}]}
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def render_films_meta(ind):
    lines = []
    if og_first_row():
        lines += ['<meta property="og:image" content="%s/%s">' % (SITE, og_path()),
                  '<meta property="og:image:width" content="%d">' % OG_SIZE[0],
                  '<meta property="og:image:height" content="%d">' % OG_SIZE[1]]
    lines.append('<script type="application/ld+json">%s</script>' % structured_data())
    return "\n".join(ind + l for l in lines)


def render_company_contact(ind):
    c = load_company()
    hq, us = c["hq"], c["us_office"]
    tel = "tel:" + re.sub(r"[^\d+]", "", c["phone"])
    cols = [("Address", "%s, %s<br>%s, %s<br>%s, %s, %s" % (hq["street"], esc(hq["unit"]), hq["building"], hq["district"], hq["city"], hq["postal"], hq["country"])),
            ("Contact", '<a href="%s">%s</a><br><a href="mailto:%s">%s</a>' % (tel, esc(c["phone"]), attr(c["email"]), esc(c["email"]))),
            ("US Office", "%s<br>%s, %s %s" % (esc(us["street"]), esc(us["city"]), esc(us["region"]), esc(us["postal"])))]
    return "\n".join('%s<div class="contact-col"><h3 class="c-label">%s</h3><p class="c-val">%s</p></div>' % (ind, a, b) for a, b in cols)


def render_company_follow(ind):
    """films Contact 아래 공식 채널(Follow) — Designy·Marketty 12-02: 아이콘+글자, 새 탭, rel=me"""
    items = ['<li><a href="%s" target="_blank" rel="noopener noreferrer me"><span class="fi fi-%s" aria-hidden="true"></span>%s<span class="vh"> (opens in a new tab)</span></a></li>'
             % (attr(s["url"]), s["icon"], esc(s["name"])) for s in load_company().get("social", [])]
    lines = ['<div class="follow">', '  <h3 class="c-label">Follow</h3>', '  <ul class="follow-list">'] + ["    " + i for i in items] + ['  </ul>', '</div>']
    return "\n".join(ind + l for l in lines)


def render_company_footer(ind):
    """index.html 푸터 주소 한 줄 — 2026-12-01 전 글자 그대로(공개 화면 불변)"""
    c = load_company()
    hq, us = c["hq"], c["us_office"]
    return ("@%s %s&nbsp;&nbsp;HQ %s, %s, %s, %s, %s / US Office %s, %s, %s %s"
            % (c["name"], c["name_ko"], hq["unit"], hq["street"], hq["district"], hq["city"], hq["country"],
               us["street"], us["city"], us["region"], us["postal"]))


DATA_TEMPLATES = {
    ("films", "popups"): render_films_popups, ("films", "meta"): render_films_meta,
    ("company", "contact"): render_company_contact, ("company", "follow"): render_company_follow, ("company", "footer"): render_company_footer,
    ("films", "frame"): render_films_frame, ("films", "count"): render_films_count,
}
for _v in "ac":
    DATA_TEMPLATES[("films", "sections-" + _v)] = (lambda v: lambda ind: render_films_sections(v, ind))(_v)
    DATA_TEMPLATES[("films", "next-" + _v)] = (lambda v: lambda ind: render_films_next_v(v, ind))(_v)


# ---------------- 표시 주석 채우기 ----------------
def indent_of(text, pos):
    start = text.rfind("\n", 0, pos) + 1
    m = re.match(r"[ \t]*", text[start:pos])
    return m.group(0) if m and m.end() == pos - start else ""


def fill(text, works):
    def part(m):
        name, body = m.group(1), m.group(2)
        src = (PARTIALS / (name + ".html")).read_text(encoding="utf-8").rstrip("\n")
        if body.startswith("\n"):                      # 여러 줄 블록
            ind = indent_of(text, m.start())
            inner = "\n".join((ind + l) if l else l for l in src.split("\n"))
            return "<!-- @partial %s -->\n%s\n%s<!-- /@partial -->" % (name, inner, ind)
        return "<!-- @partial %s -->%s<!-- /@partial -->" % (name, src.strip())

    def work(m):
        name = m.group(1)
        ind = indent_of(text, m.start())
        return "<!-- @works %s -->\n%s\n%s<!-- /@works -->" % (name, WORK_TEMPLATES[name](works, ind), ind)

    def data(m):   # films.json·company.json 블록 — 여러 줄이면 들여쓰기 맞춤, 한 줄이면 한 줄로
        kind, name, body = m.group(1), m.group(2), m.group(3)
        fn = DATA_TEMPLATES[(kind, name)]
        if body.startswith("\n"):
            ind = indent_of(text, m.start())
            return "<!-- @%s %s -->\n%s\n%s<!-- /@%s -->" % (kind, name, fn(ind), ind, kind)
        return "<!-- @%s %s -->%s<!-- /@%s -->" % (kind, name, fn(""), kind)

    text = PARTIAL_RE.sub(part, text)
    text = WORKS_RE.sub(work, text)
    if DATA_RE.search(text):          # mcglobal.html 등 이 블록이 없는 페이지는 결과가 이전과 같다
        text = DATA_RE.sub(data, text)
    return text


def file_hash(rel):
    p = ROOT / rel
    return hashlib.sha1(p.read_bytes()).hexdigest()[:8] if p.is_file() else None


def versions(text):
    def rep(m):
        h = file_hash(m.group(2))
        return m.group(0) if h is None else "%s%s?v=%s%s" % (m.group(1), m.group(2), h, m.group(3))
    return VER_RE.sub(rep, text)


def build_page(name, works):
    text = (ROOT / name).read_text(encoding="utf-8")
    return text, versions(fill(text, works))


# ---------------- 시안 보기 파일 (docs/mockup/<이름>.html) ----------------
def mockup_out(name):
    return "docs/mockup/" + Path(name).name


def rebase(text, prefix):
    """루트 기준 상대 경로(href·src·poster·srcset) 앞에 prefix. #·/·스킴·data:·../ 로 시작하면 그대로"""
    def one(u):
        if not u or u.startswith(("#", "/", "../")) or re.match(r"[a-z][a-z0-9+.-]*:", u):
            return u
        return prefix + u

    def srcset(m):
        v = m.group(2)
        if v.startswith("data:"):
            return m.group(0)
        return m.group(1) + ", ".join(one(x.strip()) for x in v.split(",")) + m.group(3)
    text = re.sub(r'(\s(?:href|src|poster)=")([^"]*)(")', lambda m: m.group(1) + one(m.group(2)) + m.group(3), text)
    return re.sub(r'(\ssrcset=")([^"]*)(")', srcset, text)


def mockup_switch(current):
    links = []
    for stem, label in MOCKUP_LABELS.items():
        cur = ' aria-current="page"' if stem == current else ""
        links.append('<a href="%s.html"%s>%s</a>' % (stem, cur, label))
    links.append('<a href="../../films.html">지금 films</a>')
    return ('<!-- 시안 비교 띠: 보기 파일에만(build가 넣음). 원본 src·films.html에는 없음 -->\n'
            '<style>.mk-switch{position:fixed;left:12px;bottom:12px;z-index:90;display:flex;gap:2px;padding:3px;border-radius:999px;'
            'background:rgba(40,40,40,.88);font:500 11px/1 -apple-system,BlinkMacSystemFont,sans-serif;letter-spacing:0;text-transform:none}'
            '.mk-switch a{display:block;padding:9px 11px;border-radius:999px;color:#fff;text-decoration:none;white-space:nowrap}'
            '.mk-switch a[aria-current]{background:#fff;color:#000}.mk-switch a:focus-visible{outline:2px solid #fff;outline-offset:1px}'
            '@media (max-width:599px){.mk-switch{left:8px;bottom:8px}.mk-switch a{padding:8px 8px}}</style>\n'
            '<nav class="mk-switch" aria-label="Design options">%s</nav>\n' % "".join(links))


def build_mockup(name, built):
    """채운 시안 원본 → 보기 파일 텍스트(경로 ../../, data-root, 제목 [시안], noindex, 비교 띠)"""
    stem = Path(name).stem
    t = rebase(built, "../../")
    t = t.replace('<html lang="en"', '<html lang="en" data-root="../../"', 1)
    t = re.sub(r"<title>", "<title>[시안 %s] " % MOCKUP_LABELS[stem], t, count=1)
    t = t.replace("<head>\n", '<head>\n    <!-- 자동 생성(tools/build.py) — 원본 %s. 직접 고치지 않는다. -->\n    <meta name="robots" content="noindex">\n' % name, 1)
    return t.replace("</body>", mockup_switch(stem) + "</body>", 1)


def mockup_jobs(works):
    """[(보기 파일 경로, 새 텍스트)] — 바뀐 것만"""
    jobs = []
    for name in MOCKUP_PAGES:
        _, built = build_page(name, works)
        out = ROOT / mockup_out(name)
        new = build_mockup(name, built)
        if not out.is_file() or out.read_text(encoding="utf-8") != new:
            jobs.append((mockup_out(name), new))
    return jobs


# ---------------- 이미지 축소본 ----------------
def variant_path(src, width):
    p = Path(src)
    return str(p.with_name("%s-%d%s" % (p.stem, width, p.suffix)))


def image_jobs():
    jobs = []
    for src, widths in image_variants().items():
        s = ROOT / src
        for w in widths:
            d = ROOT / variant_path(src, w)
            if s.is_file() and not d.is_file():   # 원본을 바꾸면 축소본을 지우고 build(git은 수정 시각을 보존하지 않음)
                jobs.append((s, d, w))
    return jobs


def make_variants(jobs):
    for s, d, w in jobs:
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", str(JPEG_QUALITY),
                        "--resampleWidth", str(w), str(s), "--out", str(d)], check=True, capture_output=True)
        print("이미지  %s (%d KB)" % (d.relative_to(ROOT), d.stat().st_size // 1024))


# ---------------- YouTube 캐시 ----------------
def http_get(url, timeout=10):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (site-build)"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""


def youtube_meta(vid):
    """oEmbed: 200 = 공개·삽입 가능, 401 = 삽입 금지, 404 = 비공개·삭제. maxres: 1280×720 썸네일 유무"""
    st, body = http_get("https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=" + vid)
    meta = {"status": st, "checked": datetime.date.today().isoformat()}
    if st == 200:
        j = json.loads(body.decode("utf-8"))
        meta.update(author_url=j.get("author_url"), title=j.get("title"))
    mst, img = http_get("https://i.ytimg.com/vi/%s/maxresdefault.jpg" % vid)
    meta["maxres"] = mst == 200 and len(img) > 5000
    return meta


def load_cache():
    if YT_CACHE.is_file():
        return json.loads(YT_CACHE.read_text(encoding="utf-8"))
    return {"_readme": "tools/build.py·check.py --youtube가 만드는 캐시. 직접 고치지 않는다.", "videos": {}}


def save_cache(cache):
    YT_CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def all_video_ids(works):
    """works.json·films.json 두 파일의 YouTube ID(캐시 공용 — F-P1)"""
    ids = [w["youtube"] for w in works if w.get("youtube")]
    if FILMS_FILE.is_file():
        ids += [f["video"]["youtube"] for f in load_films() if f.get("video")]
    return ids


def missing_ids(works, cache):
    return [v for v in all_video_ids(works) if v not in cache["videos"]]


def update_cache(ids, cache):
    for vid in ids:
        try:
            cache["videos"][vid] = youtube_meta(vid)
            m = cache["videos"][vid]
            print("YouTube %s %s %s" % (vid, m["status"], m.get("author_url", "")))
        except Exception as e:  # 오프라인 등
            print("경고: YouTube %s 확인 실패(%s) — 다음 build 때 다시 시도" % (vid, e))
    save_cache(cache)


# ---------------- films 이미지: 포스터 변환·공유 이미지·첫 화면 정지 이미지 ----------------
def sips(*args):
    r = subprocess.run(["sips"] + [str(a) for a in args], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("sips 실패: %s\n%s" % (" ".join(str(a) for a in args), r.stderr))
    return r.stdout


def sips_info(path):
    out = sips("-g", "pixelWidth", "-g", "pixelHeight", "-g", "space", "-g", "profile", path)
    info = dict(re.findall(r"^\s+(\w+): (.*)$", out, re.M))
    return int(info["pixelWidth"]), int(info["pixelHeight"]), info.get("space", ""), info.get("profile", "")


def make_poster(fid, src, trim=None):
    """원본(저장소 밖, 읽기만) → sRGB → POSTER_RATIO로 자르기 → 중간본(_src)·웹 원본(images/films). 기록 한 줄 출력"""
    import tempfile
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", fid):
        raise SystemExit("id는 소문자·숫자·하이픈만: %r" % fid)
    src = Path(src)
    if not src.is_file():
        raise SystemExit("원본 없음: %s" % src)
    W, H, space, profile = sips_info(src)
    film = next((f for f in load_films() if f["id"] == fid), {}) if FILMS_FILE.is_file() else {}
    rw, rh = poster_ratio(film)              # 기본 1000:1360, poster_ratio 있는 작품은 그 비율(T.A.N.K 2 가로 16:9)
    tmp = Path(tempfile.mkdtemp(prefix="mc-poster-"))
    a = tmp / "a.tiff"
    color = []
    if not profile or profile.startswith("<") or profile == "(null)":
        color = ["-E", GENERIC_CMYK_ICC if space == "CMYK" else SRGB_ICC]   # 프로필 없는 파일: CMYK는 Generic CMYK, RGB는 sRGB로 보고 변환
    sips("-s", "format", "tiff", *color, "-m", SRGB_ICC, src, "--out", a)
    target_h = round(W * rh / rw)
    note = []
    if H > target_h:                       # 세로가 김: 위아래 자르기(디자인 명세 3-1 ①②)
        cut = H - target_h
        t, b = (trim if trim else (cut // 2, cut - cut // 2))
        if t + b != cut:
            raise SystemExit("--trim 위+아래 = %d이어야 함(원본 %d×%d → 높이 %d)" % (cut, W, H, target_h))
        if t == cut // 2 and b == cut - cut // 2:
            sips("-c", target_h, W, a, "--out", a)
            note.append("가운데 기준 위 %d·아래 %dpx 잘라" % (t, b))
        else:   # sips --cropOffset은 0이나 이미지 끝에 닿는 값에서 무시됨 → 위아래 1px 덧대고 오프셋 +1
            sips("-p", H + 2, W, "--padColor", "000000", a, "--out", a)
            sips("--cropOffset", t + 1, 1, "-c", target_h, W, a, "--out", a)
            note.append("위 %d·아래 %dpx 잘라" % (t, b))
    elif H < target_h:                     # 가로가 넓음: 양옆 가운데 자르기(③)
        target_w = round(H * rw / rh)
        sips("-c", H, target_w, a, "--out", a)
        note.append("양옆 %dpx 잘라" % (W - target_w))
        W = target_w
    mid_w = min(W, POSTER_SRC_MAX)
    mid = ROOT / "images" / "_src" / "films" / ("%s.jpg" % fid)
    mid.parent.mkdir(parents=True, exist_ok=True)
    sips("-s", "format", "jpeg", "-s", "formatOptions", "90", "-z", round(mid_w * rh / rw), mid_w, a, "--out", mid)
    web = ROOT / poster_path(fid)
    web.parent.mkdir(parents=True, exist_ok=True)
    sips("-s", "format", "jpeg", "-s", "formatOptions", str(JPEG_QUALITY), "-z", rh * POSTER_WIDTH // rw, POSTER_WIDTH, a, "--out", web)
    for x in POSTER_VARIANTS:                     # 옛 축소본은 지워 다음 build가 새로 만들게
        old = ROOT / poster_path(fid, x)
        if old.is_file():
            old.unlink()
    shutil.rmtree(tmp, ignore_errors=True)
    name = src.name.replace("‎", "")
    rel = str(src).split("@포스터/", 1)[-1] if "@포스터/" in str(src) else name
    rec = "@포스터/%s · %d×%d %s%s" % (rel, sips_info(src)[0], H, profile or space,
                                     "" if profile.startswith("sRGB") else " → sRGB")
    if note:
        rec += " · " + " ".join(note) + " %d:%d" % (rw, rh)
    if name != src.name:
        rec += " (원본 이름에 U+200E)"
    print("포스터  %s (%d KB) · 중간본 %s" % (web.relative_to(ROOT), web.stat().st_size // 1024, mid.relative_to(ROOT)))
    print(rec)


def make_video_still():
    """첫 화면 배경 영상의 정지 이미지(영상 poster·휴대폰·움직임 줄이기용) — qlmanage 썸네일, 위아래 검은 띠 제거"""
    import tempfile
    tmp = Path(tempfile.mkdtemp(prefix="mc-still-"))
    subprocess.run(["qlmanage", "-t", "-s", "1920", "-o", str(tmp), str(ROOT / INTRO_VIDEO)], check=True, capture_output=True)
    png = next(tmp.glob("*.png"))
    w, h, _, _ = sips_info(png)
    out = ROOT / INTRO_STILL
    out.parent.mkdir(parents=True, exist_ok=True)
    sips("-c", round(w * 1000 / 1920), w, png, "--out", png)        # 1920×1080 → 1920×1000(레터박스 띠 제거)
    sips("-s", "format", "jpeg", "-s", "formatOptions", "45", "--resampleWidth", 1600, png, "--out", out)   # 목표 150KB 이하(명세 9장) — 50% 검정 덮개 아래라 품질 45로 충분
    shutil.rmtree(tmp, ignore_errors=True)
    print("이미지  %s (%d KB)" % (out.relative_to(ROOT), out.stat().st_size // 1024))


def og_job():
    if not FILMS_FILE.is_file() or not og_first_row():
        return None
    p = ROOT / og_path()
    return None if p.is_file() else p


def make_og(dest):
    """films.json 앞쪽 포스터 5장을 1200×630 검정 바탕에 가로로 — 헤드리스 Chrome 캡처 → JPEG"""
    import tempfile
    import check   # Chrome 제어 코드는 check.py에 있음(check가 build를 불러오므로 여기서 늦게 불러옴)
    tmp = Path(tempfile.mkdtemp(prefix="mc-og-"))
    imgs = "".join('<img src="%s">' % (ROOT / poster_path(f["id"])).as_uri() for f in og_first_row())
    page = tmp / "og.html"
    page.write_text('<!doctype html><meta charset="utf-8"><style>html,body{margin:0;width:%dpx;height:%dpx;background:#000;'
                    'display:flex;align-items:center;justify-content:center;gap:24px}img{width:199px;height:270px;object-fit:cover;'
                    'display:block}</style>%s' % (OG_SIZE[0], OG_SIZE[1], imgs), encoding="utf-8")
    png = tmp / "og.png"
    check.render_png(page.as_uri(), OG_SIZE[0], OG_SIZE[1], png)
    sips("-s", "format", "jpeg", "-s", "formatOptions", "82", png, "--out", dest)
    shutil.rmtree(tmp, ignore_errors=True)
    print("이미지  %s (%d KB)" % (dest.relative_to(ROOT), dest.stat().st_size // 1024))


# ---------------- films 헤더 워드마크 (--wordmark) ----------------
def png_read(path):
    """8비트·비월 PNG(회색·RGB·회색+알파·RGBA) → (폭, 높이, 채널 수, 필터 해제한 행 목록)"""
    data = Path(path).read_bytes()
    pos, idat = 8, b""
    while pos < len(data):
        ln = int.from_bytes(data[pos:pos + 4], "big")
        typ, chunk = data[pos + 4:pos + 8], data[pos + 8:pos + 8 + ln]
        if typ == b"IHDR":
            w, h = int.from_bytes(chunk[0:4], "big"), int.from_bytes(chunk[4:8], "big")
            depth, ctype, interlace = chunk[8], chunk[9], chunk[12]
        elif typ == b"IDAT":
            idat += chunk
        pos += 12 + ln
    if depth != 8 or interlace or ctype not in (0, 2, 4, 6):
        raise SystemExit("지원하지 않는 PNG 형식: %s (8비트·비월만)" % path)
    bpp = {0: 1, 2: 3, 4: 2, 6: 4}[ctype]
    raw = zlib.decompress(idat)
    stride = w * bpp
    rows, prev = [], bytearray(stride)
    for y in range(h):
        f = raw[y * (stride + 1)]
        cur = bytearray(raw[y * (stride + 1) + 1:(y + 1) * (stride + 1)])
        for i in range(stride):
            a = cur[i - bpp] if i >= bpp else 0
            b = prev[i]
            c = prev[i - bpp] if i >= bpp else 0
            if f == 1:
                cur[i] = (cur[i] + a) & 255
            elif f == 2:
                cur[i] = (cur[i] + b) & 255
            elif f == 3:
                cur[i] = (cur[i] + ((a + b) >> 1)) & 255
            elif f == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                cur[i] = (cur[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        rows.append(bytes(cur))
        prev = cur
    return w, h, bpp, rows


def png_write_gray_alpha(path, w, h, alpha):
    """흰색(#FFFFFF) + 알파 PNG(회색+알파, 8비트). alpha = 행 목록(bytes). 행마다 Up/None 중 작은 필터"""
    out, prev = bytearray(), bytes(w * 2)
    for row in alpha:
        line = bytes(v for a in row for v in (255, a))
        up = bytes((line[i] - prev[i]) & 255 for i in range(len(line)))
        out += b"\x02" + up if sum(min(v, 256 - v) for v in up) < sum(min(v, 256 - v) for v in line) else b"\x00" + line
        prev = line

    def chunk(typ, body):
        return len(body).to_bytes(4, "big") + typ + body + zlib.crc32(typ + body).to_bytes(4, "big")
    ihdr = w.to_bytes(4, "big") + h.to_bytes(4, "big") + bytes([8, 4, 0, 0, 0])
    Path(path).write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(out), 9)) + chunk(b"IEND", b""))


def lanczos_weights(n_in, n_out, a=3):
    """1차원 Lanczos(a=3) 축소 가중치: 출력 칸마다 (시작 위치, 가중치 목록)"""
    import math
    scale = n_in / n_out
    support = a * max(scale, 1.0)
    res = []
    for o in range(n_out):
        center = (o + 0.5) * scale
        lo, hi = max(0, int(math.floor(center - support))), min(n_in, int(math.ceil(center + support)))
        ws = []
        for i in range(lo, hi):
            x = (i + 0.5 - center) / max(scale, 1.0)
            if x == 0:
                v = 1.0
            elif abs(x) < a:
                px = math.pi * x
                v = a * math.sin(px) * math.sin(px / a) / (px * px)
            else:
                v = 0.0
            ws.append(v)
        s = sum(ws) or 1.0
        res.append((lo, [v / s for v in ws]))
    return res


def make_wordmark():
    """슬로건 포함 로고 → 워드마크만: 알파 > 0 행의 덩어리 중 가장 넓은 투명 띠(워드마크↔슬로건) 위쪽만 남기고,
    그 부분의 알파 경계 상자 + 사방 WORDMARK_PAD → Lanczos로 폭 WORDMARK_WIDTH. 글자색은 흰색 고정(알파만 축소)"""
    w, h, bpp, rows = png_read(ROOT / WORDMARK_SRC)
    if bpp not in (2, 4):
        raise SystemExit("알파가 없는 PNG: " + WORDMARK_SRC)
    alpha = [row[bpp - 1::bpp] for row in rows]
    colors = set()
    for row in rows:
        for x in range(w):
            if row[x * bpp + bpp - 1]:
                colors.add(bytes(row[x * bpp:x * bpp + bpp - 1]))
    filled = [any(r) for r in alpha]
    runs, y = [], 0                     # 알파 > 0 행이 이어진 구간 [시작, 끝)
    while y < h:
        if filled[y]:
            s = y
            while y < h and filled[y]:
                y += 1
            runs.append((s, y))
        else:
            y += 1
    print("원본 %s %d×%d, 불투명 픽셀 색 %s" % (WORDMARK_SRC, w, h, ", ".join(sorted("#" + c.hex().upper() for c in colors)) or "없음"))
    for s, e in runs:
        xs = [x for yy in range(s, e) for x in range(w) if alpha[yy][x]]
        print("  글자 행 덩어리 y %d–%d (높이 %d), x %d–%d" % (s, e - 1, e - s, min(xs), max(xs)))
    if len(runs) < 2:
        raise SystemExit("워드마크와 슬로건 사이 투명 띠를 찾지 못함")
    gaps = [(runs[i + 1][0] - runs[i][1], i) for i in range(len(runs) - 1)]
    gap, gi = max(gaps)
    top, bottom = runs[0][0], runs[gi][1]
    print("  자르는 띠: y %d–%d (투명 %d행) 위쪽만" % (runs[gi][1], runs[gi + 1][0] - 1, gap))
    xs = [x for yy in range(top, bottom) for x in range(w) if alpha[yy][x]]
    left, right = min(xs), max(xs) + 1
    print("  워드마크 경계 상자: x %d–%d, y %d–%d (%d×%d)" % (left, right - 1, top, bottom - 1, right - left, bottom - top))
    for s, e in runs[gi + 1:]:
        print("  슬로건 행 높이: %dpx (y %d–%d)" % (e - s, s, e - 1))
    x0, y0 = max(0, left - WORDMARK_PAD), max(0, top - WORDMARK_PAD)
    x1, y1 = min(w, right + WORDMARK_PAD), min(h, bottom + WORDMARK_PAD)
    cw, ch = x1 - x0, y1 - y0
    ow, oh = WORDMARK_WIDTH, max(1, round(ch * WORDMARK_WIDTH / cw))
    crop = [[alpha[yy][xx] for xx in range(x0, x1)] for yy in range(y0, y1)]
    wx, wy = lanczos_weights(cw, ow), lanczos_weights(ch, oh)
    horiz = [[sum(v * r[lo + k] for k, v in enumerate(ws)) for lo, ws in wx] for r in crop]
    out = []
    for lo, ws in wy:
        out.append(bytes(min(255, max(0, round(sum(v * horiz[lo + k][x] for k, v in enumerate(ws))))) for x in range(ow)))
    dest = ROOT / WORDMARK_OUT
    png_write_gray_alpha(dest, ow, oh, out)
    print("  자른 크기(원본 기준, 여백 포함): %d×%d → 출력 %d×%d, 비율 %.2f:1, %d바이트(%.1f KB)"
          % (cw, ch, ow, oh, ow / oh, dest.stat().st_size, dest.stat().st_size / 1024))
    ratio = ow / oh
    if not 5 <= ratio <= 7.5:
        print("  주의: 비율이 5:1~7.5:1 밖 — 명세 3절 높이 다시 계산 필요(Designy)")
    return 0


# ---------------- 실행 ----------------
def main(argv):
    if "--wordmark" in argv:
        return make_wordmark()
    if "--poster" in argv:
        i = argv.index("--poster")
        trim = None
        if "--trim" in argv:
            trim = tuple(int(x) for x in argv[argv.index("--trim") + 1].split(","))
        make_poster(argv[i + 1], argv[i + 2], trim)
        return 0
    if "--video-still" in argv:
        make_video_still()
        return 0
    check = "--check" in argv
    works = load_works()
    changed = []
    for name in ALL_PAGES:
        old, new = build_page(name, works)
        if old != new:
            changed.append(name)
            if not check:
                (ROOT / name).write_text(new, encoding="utf-8")
    for out, new in mockup_jobs(works):    # 원본을 쓴 뒤에 만든다(위에서 채운 결과 기준)
        changed.append(out)
        if not check:
            (ROOT / out).write_text(new, encoding="utf-8")
    jobs = image_jobs()
    og = og_job()
    still = None if (ROOT / INTRO_STILL).is_file() else ROOT / INTRO_STILL
    cache = load_cache()
    miss = missing_ids(works, cache)
    if check:
        for n in changed:
            print("갱신 필요: " + n)
        for s, d, w in jobs:
            print("갱신 필요: " + str(d.relative_to(ROOT)))
        for p in (og, still):
            if p:
                print("갱신 필요: " + str(p.relative_to(ROOT)))
        for vid in miss:
            print("갱신 필요: data/youtube.json에 %s 없음" % vid)
        return 1 if (changed or jobs or miss or og or still) else 0
    make_variants(jobs)
    if still:
        make_video_still()
    if og:
        make_og(og)
    if miss:
        update_cache(miss, cache)
    for n in changed:
        print("갱신  " + n)
    if not (changed or jobs or miss or og or still):
        print("변경 없음")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
