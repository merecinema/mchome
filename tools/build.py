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

그 밖에 하는 일
- 로컬 CSS·JS 링크의 ?v= 값을 파일 내용 해시(앞 8자리)로 맞춘다(캐시 버스팅 — 손으로 올리지 않는다).
- IMAGE_VARIANTS의 원본 이미지에서 폭별 축소본(JPEG)을 만든다(축소본이 없을 때만, macOS sips).
- data/youtube.json(자동 생성 캐시)에 없는 YouTube ID가 있으면 oEmbed(업로드 채널·공개 여부)와
  maxresdefault 썸네일 유무를 받아 적는다(네트워크 필요, 실패하면 경고만). 전체 재확인은 check.py --youtube.

몇 번 실행해도 결과가 같다(바뀐 파일만 다시 씀).

사용법:
    python3 tools/build.py           # 동기화
    python3 tools/build.py --check   # 쓰지 않고, 바뀔 파일이 있으면 목록 출력 후 exit 1 (네트워크·이미지 생성 없음)
"""
import datetime
import hashlib
import html
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTIALS = ROOT / "partials"
WORKS_FILE = ROOT / "data" / "works.json"
YT_CACHE = ROOT / "data" / "youtube.json"

# 빌드 대상 페이지와 반드시 있어야 하는 표시 주석(check.py가 확인)
PAGES = {
    "index.html":      ["head"],
    "films.html":      ["head", "copyright"],
    "financing.html":  ["head"],
    "mcglobal.html":   ["head", "copyright", "works"],
    "scenaverse.html": ["copyright"],          # 파비콘이 다른 별도 앱이라 head 공용 안 씀
}

# 원본 → 폭별 축소본(파일명-<폭>.jpg). 원본 자체가 가장 큰 웹용 버전을 겸한다.
IMAGE_VARIANTS = {
    "images/chanel-kv-2026.jpg": (1280, 640),
    "images/jk-exclusifs.jpg": (1280, 640),
    "images/kia-ev-day-2025-infinite.jpg": (1280, 640),   # 2025 KIA EV Day Infinite 썸네일(원본 PNG 2862×1222 → 양옆 잘라 16:9)
    "images/kia-pv5.jpg": (1280, 640),          # KIA PV5 썸네일(원본 PNG → 양옆 잘라 16:9)
    "images/kia-ev4-edge.jpg": (1280, 640),     # KIA EV4 Your Edge 썸네일
    "images/kia-ev4-features.jpg": (1280, 640), # KIA EV4 Features 썸네일
    "images/YSL-Beauty_Rose.jpg": (1280, 640),  # YSL Beauty Cushion 키비주얼(영상 공개 전 — Coming soon)
    # 사무실 사진(원본 4032px·6~7MB) — mcglobal Contact는 축소본만 쓴다(원본 직접 사용 금지)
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
        badge = ('<span class="soon">Coming soon</span>' if w.get("coming_soon")
                 else '<span class="icon" aria-hidden="true"></span>')
        lines = ['<li id="w-%s" data-cat="%s">' % (attr(w["id"]), w["category"]),
                 '  <a class="card" href="%s"%s>' % (attr(href), data),
                 '    <span class="thumb">%s%s</span>' % (card_thumb(w, cache), badge),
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

    text = PARTIAL_RE.sub(part, text)
    text = WORKS_RE.sub(work, text)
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


# ---------------- 이미지 축소본 ----------------
def variant_path(src, width):
    p = Path(src)
    return str(p.with_name("%s-%d%s" % (p.stem, width, p.suffix)))


def image_jobs():
    jobs = []
    for src, widths in IMAGE_VARIANTS.items():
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


def missing_ids(works, cache):
    return [w["youtube"] for w in works if w.get("youtube") and w["youtube"] not in cache["videos"]]


def update_cache(ids, cache):
    for vid in ids:
        try:
            cache["videos"][vid] = youtube_meta(vid)
            m = cache["videos"][vid]
            print("YouTube %s %s %s" % (vid, m["status"], m.get("author_url", "")))
        except Exception as e:  # 오프라인 등
            print("경고: YouTube %s 확인 실패(%s) — 다음 build 때 다시 시도" % (vid, e))
    save_cache(cache)


# ---------------- 실행 ----------------
def main(argv):
    check = "--check" in argv
    works = load_works()
    changed = []
    for name in PAGES:
        old, new = build_page(name, works)
        if old != new:
            changed.append(name)
            if not check:
                (ROOT / name).write_text(new, encoding="utf-8")
    jobs = image_jobs()
    cache = load_cache()
    miss = missing_ids(works, cache)
    if check:
        for n in changed:
            print("갱신 필요: " + n)
        for s, d, w in jobs:
            print("갱신 필요: " + str(d.relative_to(ROOT)))
        for vid in miss:
            print("갱신 필요: data/youtube.json에 %s 없음" % vid)
        return 1 if (changed or jobs or miss) else 0
    make_variants(jobs)
    if miss:
        update_cache(miss, cache)
    for n in changed:
        print("갱신  " + n)
    if not (changed or jobs or miss):
        print("변경 없음")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
