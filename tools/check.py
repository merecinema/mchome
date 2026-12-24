#!/usr/bin/env python3
"""MChome(merecinema.net) 커밋 전 점검 (표준 라이브러리만, Python 3.8+)

    python3 tools/check.py                  # 전체 점검(오프라인). 오류 0건이면 exit 0
    python3 tools/check.py --youtube        # 작품 영상 전부 다시 확인(oEmbed 채널·공개 여부, maxres 썸네일) → data/youtube.json 갱신
    python3 tools/check.py --live [URL]     # 공개 주소에서 배포 제외 경로 404·공개 페이지 200 확인 (기본 https://merecinema.net)
    python3 tools/check.py --shots DIR      # 헤드리스 Chrome으로 전 페이지 전체 높이 캡처 (기본 1440·390)
          [--widths 1440,390] [--pages mcglobal,index] [--root 다른_폴더(예: 변경 전 사본)]
          [--eager]                         # 지연 로딩 이미지(포스터 등)도 모두 불러온 뒤 캡처(검수용 — 전후 비교에는 쓰지 않음)
    python3 tools/check.py --compare A B    # 두 캡처 폴더를 행 단위로 비교해 달라진 구간 출력(--shots PNG끼리만)
    python3 tools/check.py --same-dom DIR   # DIR(변경 전 사본)과 지금 페이지를 주석·?v=·공백 빼고 비교 → 다른 줄 출력

점검 항목(기본)
  1. 없는 로컬 파일 링크(href·src·srcset·CSS url())   6. 미사용 CSS 클래스(어느 페이지·JS에도 없는 것)
  2. 없는 #id 앵커                                   7. 작품 데이터(data/works.json) 형식·개수·채널(캐시 기준)
  3. 중복 id                                          8. 배포 제외 목록(functions/_middleware.js ↔ _routes.json ↔ 루트 폴더)
  4. 표시 주석 영역이 원본과 불일치(build.py --check)    9. 영상 파일: videos/ 허용 목록 밖 파일, mcglobal의 자체 영상
  5. 필수 표시 주석 누락(build.PAGES)                  경고(실패 아님): 파일 이름 공백, 미사용 이미지, 채널 업로드 대기 작품
 10. films 데이터(data/films.json) 형식·영상 채널(@MereCinema_Seoul)·포스터 파일(이름 규칙·크기·비율·sRGB)·구조화 데이터·페이지 크기
 11. mcglobal 보호(films 공개·mcglobal 팝업 전환 전까지): css/mcglobal.css·js/mcglobal.js가 HEAD와 바이트 동일,
     data/works.json이 HEAD와 같으면 mcglobal.html과 그 build 결과도 HEAD와 바이트 동일. 의도한 mcglobal 작업이면 --allow-mcglobal(경고로)
 12. 금지 스타일(디자인 명세 0장): 2px 이상 한쪽 테두리(border-top/bottom/left/right/inline/block), inset 그림자 2px 이상
     css/films.css(A안)·시안 CSS(docs/mockup/)는 1px 한쪽 선·inset 그림자도 오류(시안 명세 2-4)
 시안(build.MOCKUP_PAGES): 원본 docs/mockup/src/*.html을 루트 페이지처럼 1~6번 점검, 보기 파일 docs/mockup/*.html이 build 결과와 같은지(4번)

    python3 tools/check.py --allow-mcglobal  # 11번을 경고로(mcglobal을 일부러 고치는 작업일 때만)
    python3 tools/check.py --view-shots DIR [--pages films.html] [--sizes 1440x900,390x844] [--film archaeology-of-love]
          # 화면 단위 캡처: 첫 화면(-1intro) · #films(-2films) · 그 아래 한 화면씩(-3films…) · #about(-6about, 있으면) · 팝업(-9popup) · 전체 길이(-full)
          # --pages 기본 = films.html(시안이 등록돼 있으면 시안 보기 파일)
    python3 tools/check.py --autoplay-test [--policy no-user-gesture-required|user-gesture-required|document-user-activation-required]
          # films 팝업 자동 재생 확인(네트워크 필요): 실제 마우스 클릭·Enter·‹ ›·→ 입력으로 열고 YouTube 상태(<dialog data-yt-state>)를 읽음.
          # 페이지를 처음 열 때 YouTube 요청 0개, 영상 없는 작품(A Day, Seoul)은 iframe 없음도 확인
    python3 tools/check.py --popup-shots DIR [--films id,id] [--sizes 1440x900,390x844] [--credits] [--page docs/mockup/films-a.html]
          # films 팝업 화면 캡처(--page = 다른 페이지의 같은 팝업 — 시안 팝업이 films.html과 같은지 --compare로)(작품마다 열어서 첫 화면, --credits면 정보 영역(-info)·Key Crew(-crew)·Full credits 펼친 위치(-credits)도(있는 작품만)). YouTube는 막고 자리만
    python3 tools/check.py --menu-test [--shots DIR]
          # films 헤더 메뉴(12-10 In Development · 599 이하 메뉴 버튼): 1440·1024·768·600·599·390·360·320에서 가로 넘침 0·로고·메뉴 4개 도달,
          # 599 이하는 버튼 열기·닫기(버튼·Esc·링크)·Tab 순서·inert·스크롤 잠금, JS 없을 때 4개 모두 보임. --shots DIR = 닫힘·열림 캡처
"""
import base64
import html
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
import zlib
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
LIVE_BASE = "https://merecinema.net"

# 공개되는 루트 항목. 이 밖의 루트 파일·폴더는 배포 제외 목록(PRIVATE)에 있어야 한다.
PUBLIC_TOP = {"index.html", "films.html", "financing.html", "mcglobal.html",
              "navera8d336375db73d1fa65da898d41e508f.html",   # 네이버 사이트 소유 확인
              "css", "js", "images", "videos",
              "onlinetheatre",                                 # 온라인 상영관 시안 사본(12-23) — 원본 SHOOBIDOOBI/docs/mockup, SHOOBIDOOBI/tools/publish_mockups.py로만 갱신(12-24 COMEMC에서 이름 바꿈)
              "_routes.json"}                                  # Pages 설정 파일(공개 안 됨)
IGNORE_TOP = {".git", ".DS_Store", "__pycache__"}
ALLOWED_VIDEOS = {"Nature_Water_2K.mp4"}   # 사용자 결정(11-30): 이후 영상 파일 추가 금지 — 영상은 YouTube
LIVE_PRIVATE_SAMPLES = ["/docs/STATUS.md", "/docs/specs/2026-11-30-mcglobal-redesign.md", "/data/works.json",
                        "/data/films.json", "/data/company.json",
                        "/tools/build.py", "/partials/head.html", "/functions/_middleware.js",
                        "/README.md", "/.gitignore", "/.gitattributes"]


def pages():
    return [ROOT / n for n in build.ALL_PAGES]   # 시안 원본(docs/mockup/src)도 루트 페이지처럼 점검


def read(p):
    return Path(p).read_text(encoding="utf-8")


def strip_comments(t):
    return re.sub(r"<!--.*?-->", "", t, flags=re.S)


def strip_scripts(t):
    return re.sub(r"(<script\b[^>]*>).*?(</script>)", r"\1\2", t, flags=re.S | re.I)


def local_ref(u):
    u = u.strip()
    if not u or u.startswith(("#", "data:", "mailto:", "tel:", "javascript:", "//")) or re.match(r"[a-z]+:", u):
        return None
    return unquote(u.split("#")[0].split("?")[0])


def html_refs(t):
    t = strip_scripts(strip_comments(t))
    refs = re.findall(r'\s(?:href|src|poster)="([^"]*)"', t)
    for s in re.findall(r'\ssrcset="([^"]*)"', t):
        if s.startswith("data:"):      # <picture>의 빈 이미지(쉼표가 들어 있어 나누지 않음)
            continue
        refs += [x.strip().split(" ")[0] for x in s.split(",") if x.strip()]
    return refs


def css_files():
    seen = []
    for p in pages():
        for r in html_refs(read(p)):
            lr = local_ref(r)
            if lr and lr.endswith(".css") and (ROOT / lr).is_file() and lr not in seen:
                seen.append(lr)
    return seen


PROTECTED = ["css/mcglobal.css", "js/mcglobal.js"]   # 11번: films 작업이 mcglobal을 건드리지 않게
STYLE_FREE = ("scenaverse/",)                                       # 12번 제외(별도 앱)
STYLE_STRICT = ("docs/mockup/", "css/films.css")                   # 12번: 1px 한쪽 선도 금지(시안 명세 2-4, A안 채택 후 films.css)


def js_sources():
    out = []
    for p in pages():   # application/ld+json(구조화 데이터)은 JS가 아니므로 미사용 CSS 판정에서 뺀다
        out += [b for a, b in re.findall(r"<script\b([^>]*)>(.*?)</script>", read(p), flags=re.S | re.I) if "ld+json" not in a]
        for r in re.findall(r'<script\b[^>]*\ssrc="([^"]+)"', read(p)):
            lr = local_ref(r)
            if lr and (ROOT / lr).is_file():
                out.append(read(ROOT / lr))
    return out


def css_classes(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    names = set()
    for prelude in re.findall(r"([^{}]+)\{", css):
        if prelude.strip().startswith("@"):
            continue
        names |= set(re.findall(r"\.([A-Za-z_][\w-]*)", prelude))
    return names


def private_list():
    js = read(ROOT / "functions" / "_middleware.js")
    m = re.search(r"const PRIVATE = \[(.*?)\];", js, re.S)
    return re.findall(r'"([^"]+)"', m.group(1)) if m else []


def routes_list():
    return json.loads(read(ROOT / "_routes.json")).get("include", [])


def git_head(rel):
    r = subprocess.run(["git", "-C", str(ROOT), "show", "HEAD:" + rel], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def og_local(t):
    m = re.search(r'property="og:image" content="%s/([^"]+)"' % re.escape(build.SITE), t)
    return m.group(1) if m else None


FORMS = ("feature", "short", "series")


def check_films(err, warn, cache, seen_yt, page):
    """10. data/films.json — 형식(오류) · 영상 채널 · 포스터 파일 · 구조화 데이터 · 페이지 크기"""
    data = json.loads(read(build.FILMS_FILE))
    films = data.get("films", [])
    roles, kroles, clabels = data.get("role_labels", {}), data.get("key_crew_roles", []), data.get("company_labels", {})
    ids, kinds, novideo = set(), {}, 0

    def person_ok(p, tag, what):
        if isinstance(p, str):
            ok = bool(p.strip())
        else:
            ok = isinstance(p, dict) and set(p) <= {"en", "ko", "org"} and bool((p.get("en") or "").strip() or (p.get("ko") or "").strip())
        if not ok:
            err("%s: %s 이름 형식·빈 값 %r" % (tag, what, p))

    for i, f in enumerate(films, 1):
        tag = "10 films %d(%s)" % (i, f.get("title", "?"))
        fid = f.get("id", "")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", fid):
            err("%s: id 형식 %r(소문자·숫자·하이픈)" % (tag, fid))
        if fid in ids:
            err("%s: id 중복 %s" % (tag, fid))
        ids.add(fid)
        for k in ("title", "title_ko"):
            if not f.get(k):
                err("%s: %s 없음" % (tag, k))
        if f.get("year") is None:
            warn("films %s: 연도(year) 없음 — 카드에 역할만 표시(사용자 확인 대기)" % fid)
        elif not isinstance(f["year"], int):
            err("%s: year는 정수" % tag)
        if f.get("runtime") is not None and not isinstance(f["runtime"], int):
            err("%s: runtime은 정수(분)" % tag)
        if f.get("form") not in FORMS:
            err("%s: form %r(feature·short·series)" % (tag, f.get("form")))
        pr = f.get("poster_ratio")
        if pr is not None and not (isinstance(pr, list) and len(pr) == 2 and all(isinstance(x, int) and x > 0 for x in pr)):
            err("%s: poster_ratio는 [폭, 높이] 정수" % tag)
        if not f.get("mc_roles") or any(r not in roles for r in f["mc_roles"]):
            err("%s: mc_roles %r — role_labels 키(%s)" % (tag, f.get("mc_roles"), ", ".join(roles)))
        if not f.get("director"):
            err("%s: director 없음" % tag)
        for blk in ("director", "cast"):
            for p in f.get(blk, []):
                person_ok(p, tag, blk)
        for e in f.get("key_crew", []):
            if e.get("role") not in kroles:
                err("%s: key_crew 역할 %r는 key_crew_roles에 없음" % (tag, e.get("role")))
            if not e.get("names"):
                err("%s: key_crew %s 이름 없음" % (tag, e.get("role")))
            for p in e.get("names", []):
                person_ok(p, tag, e.get("role"))
        for k, v in (f.get("companies") or {}).items():
            if k not in clabels:
                err("%s: companies 키 %r(company_labels: %s)" % (tag, k, ", ".join(clabels)))
            for p in v:
                person_ok(p, tag, "companies." + k)
        if len(f.get("festivals", [])) > 5:
            warn("films %s: 영화제 %d개 — 작품당 최대 5개(사용자 결정 U10)" % (fid, len(f["festivals"])))
        fmt = f.get("format")
        if fmt is not None and not (isinstance(fmt, str) or (isinstance(fmt, list) and all(isinstance(x, str) and x for x in fmt))):
            err("%s: format은 문자열 또는 문자열 목록" % tag)
        for x in f.get("festivals", []):
            if not isinstance(x.get("year"), int) or not x.get("event") or set(x) - {"year", "event", "section", "award"}:
                err("%s: festivals 형식 %r" % (tag, x))
        for d in f.get("full_credits", []):
            if not d.get("dept") or not d.get("entries"):
                err("%s: full_credits 부서 형식 %r" % (tag, d.get("dept")))
            for e in d.get("entries", []):
                if not e.get("role") or not e.get("names"):
                    err("%s: full_credits %s 항목 형식" % (tag, d.get("dept")))
                for p in e.get("names", []):
                    person_ok(p, tag, e.get("role"))
        v = f.get("video")
        if v:
            yt = v.get("youtube", "")
            kinds[v.get("kind")] = kinds.get(v.get("kind"), 0) + 1
            if not re.fullmatch(r"[\w-]{11}", yt):
                err("%s: YouTube ID 형식 %r" % (tag, yt))
            if v.get("kind") not in build.FILM_KINDS:
                err("%s: video.kind %r(trailer·teaser·bts)" % (tag, v.get("kind")))
            if v.get("start") is not None and not isinstance(v["start"], int):
                err("%s: video.start는 정수(초)" % tag)
            if yt in seen_yt:
                warn("works.json·films.json에 같은 YouTube ID: %s" % yt)
            meta = cache.get(yt)
            if meta is None:
                warn("YouTube 캐시에 없음(build.py 실행): %s" % yt)
            elif meta.get("status") != 200:
                err("%s: YouTube %s 재생 불가(oEmbed %s, %s 확인)" % (tag, yt, meta.get("status"), meta.get("checked")))
            elif meta.get("author_url") != build.FILMS_CHANNEL and not v.get("pending"):
                err("%s: %s 는 다른 채널(%s) — films 영상은 @MereCinema_Seoul" % (tag, yt, meta.get("author_url")))
        else:
            novideo += 1
        # 포스터
        pp = ROOT / build.poster_path(fid)
        if not pp.is_file():
            if not v:
                err("%s: 영상도 포스터도 없음(팝업 자리가 빔)" % tag)
            else:
                warn("포스터 없음(대체 칸으로 표시 — 받으면 build.py --poster): %s" % build.poster_path(fid))
            continue
        size = build.jpeg_size(pp)
        if not size:
            err("%s: 포스터가 JPEG가 아님 %s" % (tag, build.poster_path(fid)))
            continue
        w, h = size
        if w < 600:
            err("%s: 포스터 폭 %dpx(600 미만)" % (tag, w))
        elif w < 1000:
            warn("포스터 폭 1000px 미만: %s %dpx" % (build.poster_path(fid), w))
        rw, rh = build.poster_ratio(f)          # 기본 1000:1360, poster_ratio 있는 작품(T.A.N.K 2 16:9)은 그 비율
        if abs((h / w) / (rh / rw) - 1) > 0.03:
            warn("포스터 비율이 %d:%d에서 3%% 넘게 벗어남: %s %d×%d" % (rw, rh, build.poster_path(fid), w, h))
        prof = subprocess.run(["sips", "-g", "profile", str(pp)], capture_output=True, text=True).stdout
        if "sRGB" not in prof:
            err("%s: 포스터가 sRGB가 아님(%s) — build.py --poster로 다시 변환" % (tag, prof.strip().split(": ")[-1]))
        if not f.get("poster_source"):
            warn("poster_source 없음(원본 기록): %s" % fid)
    # 구획(sections): 형식 순서·작품마다 자기 form 구획에 정확히 한 번
    secs = data.get("sections", [])
    placed = {}
    for s in secs:
        if s.get("form") not in FORMS or not s.get("title") or not s.get("films"):
            err("10 films sections 형식 %r" % {k: s.get(k) for k in ("form", "title")})
            continue
        for x in s["films"]:
            placed.setdefault(x, []).append(s["form"])
    byid = {f.get("id"): f for f in films}
    for x, fs in placed.items():
        if x not in byid:
            err("10 films sections: 없는 작품 id %s" % x)
        elif len(fs) > 1:
            err("10 films sections: %s가 %d번 들어 있음(작품마다 한 번)" % (x, len(fs)))
        elif fs[0] != byid[x].get("form"):
            err("10 films sections: %s(form %s)가 %s 구획에 있음" % (x, byid[x].get("form"), fs[0]))
    if secs:
        for x in byid:
            if x not in placed:
                err("10 films sections: %s가 어느 구획에도 없음(시안에 안 나옴)" % x)
    print("films %d편 — 영상 %d (%s), 영상 없음 %d, 포스터 %d"
          % (len(films), len(films) - novideo, " · ".join("%s %d" % kv for kv in sorted(kinds.items())), novideo,
             sum(1 for f in films if (ROOT / build.poster_path(f.get("id", ""))).is_file())))
    # 구조화 데이터·페이지 크기
    for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S):
        try:
            json.loads(blob)
        except ValueError as e:
            err("10 films.html 구조화 데이터가 JSON이 아님: %s" % e)
    if page:
        raw = page.encode("utf-8")
        gz = len(zlib.compress(raw, 9))
        print("films.html %d KB (압축 약 %d KB)" % (len(raw) // 1024, gz // 1024))
        if gz > 100 * 1024:
            warn("films.html 압축 크기 100KB 초과 — F-P2 전환 기준(Full credits를 열 때 불러오기) 검토")


def run_checks(allow_mcglobal=False):
    errors, warns = [], []
    err = errors.append
    warn = warns.append
    all_html = {p.name: read(p) for p in pages()}
    ids_by_page = {}
    for name, t in all_html.items():
        ids = re.findall(r'\sid="([^"]+)"', strip_scripts(strip_comments(t)))
        ids_by_page[name] = set(ids)
        for d in sorted(set(i for i in ids if ids.count(i) > 1)):
            err("3 중복 id: %s #%s" % (name, d))

    # 1·2. 링크·앵커
    for name, t in all_html.items():
        for r in html_refs(t):
            if r.startswith("#") and len(r) > 1 and r[1:] not in ids_by_page[name]:
                err("2 없는 앵커: %s %s" % (name, r))
            lr = local_ref(r)
            if lr is None:
                continue
            path, _, frag = (r.split("?")[0]).partition("#")
            target = ROOT / lr
            if not target.exists() and not (ROOT / (lr + ".html")).exists():
                err("1 없는 파일: %s → %s" % (name, r))
            elif frag and target.suffix == ".html" and target.name in ids_by_page and frag not in ids_by_page[target.name]:
                err("2 없는 앵커: %s → %s" % (name, r))
    for c in css_files():
        for u in re.findall(r"url\(\s*['\"]?([^'\")]+)", read(ROOT / c)):
            lr = local_ref(u)
            if lr and not (ROOT / c).parent.joinpath(lr).exists():
                err("1 없는 파일: %s → %s" % (c, u))
    for name, t in all_html.items():
        og = og_local(t)
        if og and not (ROOT / og).is_file():
            err("1 없는 파일(og:image): %s → %s (python3 tools/build.py 실행)" % (name, og))

    # 4·5. 표시 주석
    works = build.load_works()
    for name in build.ALL_PAGES:
        old, new = build.build_page(name, works)
        if old != new:
            err("4 표시 주석 영역·?v=가 원본과 다름(python3 tools/build.py 실행): " + name)
        t = all_html[Path(name).name]
        have = set(re.findall(r"<!-- @partial ([\w-]+) -->", t)) | ({"works"} if build.WORKS_RE.search(t) else set())
        have |= {m.group(1) for m in build.DATA_RE.finditer(t)}
        for need in build.ALL_PAGES[name]:
            if need not in have:
                err("5 필수 표시 주석 없음: %s @%s" % (name, need))
    for out, _ in build.mockup_jobs(works):
        err("4 시안 보기 파일이 원본 build 결과와 다름(python3 tools/build.py 실행): " + out)
    for s, d, w in build.image_jobs():
        err("4 이미지 축소본 없음(python3 tools/build.py 실행): " + str(d.relative_to(ROOT)))
    if build.og_job():
        err("4 films 공유 이미지 없음(python3 tools/build.py 실행): " + str(build.og_job().relative_to(ROOT)))

    # 6. 미사용 CSS 클래스
    used = set()
    for t in all_html.values():
        for cl in re.findall(r'\sclass="([^"]*)"', strip_comments(t)):
            used |= set(cl.split())
    for src in js_sources():
        used |= set(re.findall(r"[A-Za-z_][\w-]*", src))
    for c in css_files():
        unused = sorted(css_classes(read(ROOT / c)) - used)
        if c.startswith("scenaverse/"):     # 별도 앱(대본 리더) — 이번 범위 밖이라 개수만 경고
            if unused:
                warn("미사용 CSS 클래스 %d개(별도 앱, 정리 보류): %s" % (len(unused), c))
            continue
        for cls in unused:
            err("6 미사용 CSS 클래스: %s .%s" % (c, cls))

    # 7. 작품 데이터
    cache = build.load_cache()["videos"]
    seen_id, seen_yt, counts, heroes = set(), set(), {k: 0 for k in build.CATEGORIES}, 0
    for i, w in enumerate(works, 1):
        tag = "7 작품 %d(%s)" % (i, w.get("title", "?"))
        for k in ("title", "brand", "credits", "location", "category", "format"):
            if not w.get(k):
                err("%s: %s 없음" % (tag, k))
        if w.get("category") not in build.CATEGORIES:
            err("%s: category 값 %r" % (tag, w.get("category")))
        else:
            counts[w["category"]] += 1
        if w.get("format") not in build.FORMATS:
            err("%s: format 값 %r" % (tag, w.get("format")))
        if not w.get("id"):
            err("%s: id 없음(영상 없는 작품은 id 직접 지정 — 카드 주소 #w-<id>)" % tag)
        elif w["id"] in seen_id:
            err("%s: id 중복 %s" % (tag, w["id"]))
        seen_id.add(w["id"])
        yt = w.get("youtube")
        if yt:
            if not re.fullmatch(r"[\w-]{11}", yt):
                err("%s: YouTube ID 형식 %r" % (tag, yt))
            if yt in seen_yt:
                err("%s: YouTube ID 중복 %s" % (tag, yt))
            seen_yt.add(yt)
            meta = cache.get(yt)
            if meta is None:
                warn("YouTube 캐시에 없음(build.py 실행): %s" % yt)
            elif meta.get("status") != 200:
                err("%s: YouTube %s 재생 불가(oEmbed %s, %s 확인)" % (tag, yt, meta.get("status"), meta.get("checked")))
            elif meta.get("author_url") != build.OUR_CHANNEL and not w.get("pending"):
                err("%s: %s 는 다른 채널(%s) — 채널 업로드 대기면 pending: true" % (tag, yt, meta.get("author_url")))
            elif meta.get("author_url") == build.OUR_CHANNEL and w.get("pending"):
                warn("채널 업로드 대기 해제 가능(이미 @Logosha_Seoul): %s" % yt)
            if w.get("pending"):
                warn("채널 업로드 대기: %s %s" % (yt, w["title"]))
        elif not w.get("thumb"):
            err("%s: youtube도 thumb도 없음" % tag)
        if w.get("popup_image") and not (ROOT / w["popup_image"]).is_file():
            err("%s: popup_image 파일 없음 %s" % (tag, w["popup_image"]))
        if w.get("thumb") and not (ROOT / w["thumb"]).is_file():
            err("%s: thumb 파일 없음 %s" % (tag, w["thumb"]))
        if w.get("start") is not None and not isinstance(w["start"], int):
            err("%s: start는 정수(초)" % tag)
        heroes += bool(w.get("hero"))
    order = build.load_brand_order()
    for b in sorted({w.get("brand") for w in works if w.get("brand")} - set(order)):
        err("7 brand_order에 없는 브랜드(브랜드 띠에 안 나옴): %s" % b)
    for b in sorted(set(order) - {w.get("brand") for w in works}):
        warn("brand_order에만 있고 작품이 없는 브랜드: %s" % b)
    if heroes != 1:
        err("7 hero 작품은 1개여야 함(지금 %d)" % heroes)
    print("작품 %d개 — %s" % (len(works), " · ".join("%s %d" % (k, v) for k, v in counts.items())))

    # 8. 배포 제외 목록
    priv = private_list()
    want_routes = set()
    for p in priv:
        want_routes |= {p.rstrip("/"), p + "*"} if p.endswith("/") else {p}
    if want_routes != set(routes_list()):
        err("8 _routes.json include ≠ functions/_middleware.js PRIVATE: 없음 %s / 남음 %s"
            % (sorted(want_routes - set(routes_list())), sorted(set(routes_list()) - want_routes)))
    priv_top = {p.strip("/") for p in priv}
    for entry in sorted(os.listdir(ROOT)):
        if entry in IGNORE_TOP or entry in PUBLIC_TOP:
            continue
        if entry not in priv_top:
            err("8 루트 항목이 공개 목록에도 배포 제외 목록에도 없음: %s" % entry)

    # 9. 영상 파일
    for f in sorted((ROOT / "videos").iterdir()) if (ROOT / "videos").is_dir() else []:
        if f.name not in ALLOWED_VIDEOS and f.name != ".DS_Store":
            err("9 허용 목록 밖 영상 파일(영상은 YouTube): videos/" + f.name)
    if re.search(r"<video\b|\.mp4\b|\.mov\b|\.webm\b", strip_comments(all_html["mcglobal.html"]), re.I):
        err("9 mcglobal.html에 자체 영상 참조")

    # 경고: 파일 이름 공백, 미사용 이미지
    refs = set()
    for t in all_html.values():
        refs |= {local_ref(r) for r in html_refs(t)}
    for c in css_files():
        refs |= {local_ref(u) for u in re.findall(r"url\(\s*['\"]?([^'\")]+)", read(ROOT / c))}
    refs |= {w["thumb"] for w in works if w.get("thumb")}
    refs |= {og_local(t) for t in all_html.values()}
    all_variants = build.image_variants()
    variants = {build.variant_path(s, x) for s, ws in all_variants.items() for x in ws}
    js_all = "\n".join(js_sources())
    waiting = []   # 아직 어떤 페이지도 안 쓰는 축소본(개편 템플릿에서 사용 예정)
    image_files = [f for f in sorted((ROOT / "images").iterdir())]
    if (ROOT / "images" / "films").is_dir():
        image_files += sorted((ROOT / "images" / "films").iterdir())
    for f in image_files:
        rel = str(f.relative_to(ROOT))
        if f.name == ".DS_Store" or f.is_dir():
            continue   # images/_src/ = 받은 원본(PNG 등) 보관, git 제외 / images/films/는 위에서 따로 훑음
        if " " in f.name:
            warn("파일 이름에 공백: " + rel)
        if rel.startswith("images/films/") and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*\.jpg", f.name):
            err("10 images/films/ 파일 이름 규칙 밖([a-z0-9-] + .jpg): " + rel)
        if rel in variants:
            if rel not in refs:
                waiting.append(rel)
        elif rel in all_variants:
            continue   # 축소본의 원본(build 재료)
        elif rel not in refs and f.name not in js_all:
            warn("미사용 이미지: " + rel)
    if waiting:
        warn("축소본 %d개는 개편 템플릿에서 사용 예정(현재 페이지 미사용)" % len(waiting))

    # 10. films 데이터
    if build.FILMS_FILE.is_file():
        check_films(err, warn, cache, seen_yt, all_html.get("films.html", ""))

    # 11. mcglobal 보호
    report = warn if allow_mcglobal else err
    for rel in PROTECTED:
        head = git_head(rel)
        if head is None:
            warn("11 HEAD에서 %s를 읽지 못함(git 없음?) — mcglobal 보호 검사 건너뜀" % rel)
        elif (ROOT / rel).read_bytes() != head:
            report("11 mcglobal 보호: %s가 HEAD와 다름(films 작업에서 mcglobal 파일은 고치지 않는다 — 의도한 작업이면 --allow-mcglobal)" % rel)
    works_head = git_head("data/works.json")
    if works_head is not None and works_head == build.WORKS_FILE.read_bytes():
        head = git_head("mcglobal.html")
        _, built = build.build_page("mcglobal.html", works)
        if head is not None and (ROOT / "mcglobal.html").read_bytes() != head:
            report("11 mcglobal 보호: mcglobal.html이 HEAD와 다름(works.json은 그대로)")
        if head is not None and built.encode("utf-8") != head:
            report("11 mcglobal 보호: build.py가 만드는 mcglobal.html이 HEAD와 바이트 단위로 다름(build 변경이 mcglobal 생성에 영향)")
    elif works_head is not None:
        warn("11 data/works.json이 HEAD와 달라 mcglobal.html 바이트 비교는 건너뜀(작품 데이터 변경 — mcglobal 작업)")

    # 12. 금지 스타일(한쪽 강조선)
    for c in css_files():
        if c.startswith(STYLE_FREE):
            continue
        css = re.sub(r"/\*.*?\*/", "", read(ROOT / c), flags=re.S)
        strict = c.startswith(STYLE_STRICT)
        for m in re.finditer(r"border-(?:top|bottom|left|right|inline(?:-start|-end)?|block(?:-start|-end)?)(?:-width)?\s*:\s*([^;}]+)", css):
            px = [float(x) for x in re.findall(r"([\d.]+)px", m.group(1))]
            if strict and not re.fullmatch(r"\s*(0(px)?|none)\s*", m.group(1)):
                err("12 금지 스타일(시안 — 1px 포함 한쪽 선): %s %s" % (c, m.group(0).strip()))
            elif any(x >= 2 for x in px) or re.search(r"\b(thick|medium)\b", m.group(1)):
                err("12 금지 스타일(한쪽 강조선): %s %s" % (c, m.group(0).strip()))
        for m in re.finditer(r"box-shadow\s*:\s*([^;}]*inset[^;}]*)", css):
            nums = [float(x) for x in re.findall(r"(-?[\d.]+)px", m.group(1))]
            if strict:
                err("12 금지 스타일(시안 — inset 그림자): %s %s" % (c, m.group(0).strip()))
            elif nums[:2] and any(abs(x) >= 2 for x in nums[:2]):
                err("12 금지 스타일(inset 그림자 강조선): %s %s" % (c, m.group(0).strip()))

    for w_ in warns:
        print("경고  " + w_)
    for e in errors:
        print("오류  " + e)
    print("오류 %d건, 경고 %d건" % (len(errors), len(warns)))
    return 1 if errors else 0


# ---------------- YouTube 전체 재확인 (--youtube) ----------------
def youtube_all():
    works = build.load_works()
    cache = build.load_cache()
    ids = build.all_video_ids(works)          # works.json + films.json(캐시 공용)
    build.update_cache(ids, cache)
    cache["videos"] = {k: v for k, v in cache["videos"].items() if k in ids}   # 목록에서 빠진 ID 정리
    build.save_cache(cache)
    nomax = [k for k in ids if not cache["videos"].get(k, {}).get("maxres")]
    print("maxresdefault 없음(hqdefault 사용): %d개 %s" % (len(nomax), " ".join(nomax)))
    return run_checks()


# ---------------- 공개 주소 확인 (--live) ----------------
def live(base):
    bad = 0

    def get(path):
        req = urllib.request.Request(base + path, headers={"User-Agent": "Mozilla/5.0 (site-check)"})
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                return r.status, dict(r.headers), r.read(400)
        except urllib.error.HTTPError as e:
            return e.code, dict(e.headers), b""

    for p in LIVE_PRIVATE_SAMPLES:
        st, hd, body = get(p)
        ok = st == 404
        bad += not ok
        print("%s %s → %s%s" % ("통과" if ok else "실패", p, st, " (차단 함수)" if hd.get("X-MC-Blocked") else ""))
    for n in build.PAGES:   # Pages는 .html 주소를 확장자 없는 주소로 308 이동시킨다 → 최종 주소로 요청
        path = "/" if n == "index.html" else "/" + n[:-5]
        st, hd, body = get(path)
        ok = st == 200 and b"<html" in body.lower()
        bad += not ok
        print("%s %s → %s" % ("통과" if ok else "실패", path, st))
    st, hd, body = get("/__no_such_page__")
    print("참고 없는 주소 /__no_such_page__ → %s (200이면 Pages 기본 동작: 404.html이 없어 index.html을 돌려줌)" % st)
    print("실패 %d건" % bad)
    return 1 if bad else 0


# ---------------- 캡처 (--shots, Chrome DevTools 프로토콜) ----------------
class Cdp:
    """Chrome DevTools 프로토콜용 아주 작은 웹소켓 클라이언트(표준 라이브러리)"""
    def __init__(self, ws_url):
        u = re.match(r"ws://([^:/]+):(\d+)(/.*)", ws_url)
        self.s = socket.create_connection((u.group(1), int(u.group(2))), timeout=60)
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall(("GET %s HTTP/1.1\r\nHost: %s:%s\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                        "Sec-WebSocket-Key: %s\r\nSec-WebSocket-Version: 13\r\n\r\n"
                        % (u.group(3), u.group(1), u.group(2), key)).encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.s.recv(4096)
        self.rest = buf.split(b"\r\n\r\n", 1)[1]
        self.n = 0
        self.events = []

    def _recv(self, n):
        while len(self.rest) < n:
            chunk = self.s.recv(1 << 20)
            if not chunk:
                raise RuntimeError("연결 끊김")
            self.rest += chunk
        out, self.rest = self.rest[:n], self.rest[n:]
        return out

    def _message(self):
        data = b""
        while True:
            h = self._recv(2)
            ln = h[1] & 0x7f
            if ln == 126:
                ln = int.from_bytes(self._recv(2), "big")
            elif ln == 127:
                ln = int.from_bytes(self._recv(8), "big")
            data += self._recv(ln)
            if h[0] & 0x80:            # FIN
                return json.loads(data)

    def call(self, method, params=None, session=None):
        self.n += 1
        msg = {"id": self.n, "method": method, "params": params or {}}
        if session:
            msg["sessionId"] = session
        data = json.dumps(msg).encode()
        mask = os.urandom(4)
        ln = len(data)
        head = bytes([0x81]) + (bytes([0x80 | ln]) if ln < 126 else
                                bytes([0x80 | 126]) + ln.to_bytes(2, "big") if ln < 65536 else
                                bytes([0x80 | 127]) + ln.to_bytes(8, "big"))
        self.s.sendall(head + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))
        while True:
            m = self._message()
            if m.get("id") == self.n:
                if "error" in m:
                    raise RuntimeError("%s: %s" % (method, m["error"]))
                return m.get("result", {})
            self.events.append(m)


class _Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


# 캡처를 매번 같게: 애니메이션·전환·커서 깜박임 멈춤, 영상은 첫 프레임에서 정지,
# 외부 iframe(YouTube·지도 — 요청도 차단)은 자리만 두고 숨김(로딩 시점에 따라 결과가 달라짐)
FREEZE_JS = r"""(async () => {
  const s = document.createElement('style');
  s.textContent = '*,*::before,*::after{animation-duration:0s!important;animation-delay:0s!important;transition-duration:0s!important;transition-delay:0s!important;caret-color:transparent!important}iframe{visibility:hidden!important}';
  document.head.appendChild(s);
  for (const v of document.querySelectorAll('video')) { v.removeAttribute('autoplay'); v.pause(); try { v.currentTime = 0; } catch (e) {} }
  if (document.fonts) await document.fonts.ready;
  await new Promise(r => setTimeout(r, 600));
  return Math.max(document.documentElement.scrollHeight, document.body ? document.body.scrollHeight : 0);
})()"""
EAGER_JS = r"""(async () => {
  const imgs = [...document.images];
  for (const i of imgs) i.loading = 'eager';
  await Promise.all(imgs.map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
  return imgs.filter(i => !i.naturalWidth).length;
})()"""
BLOCKED = ["*youtube.com*", "*youtube-nocookie.com*", "*ytimg.com*", "*googlevideo.com*", "*maps.google.com*", "*google.com/maps*"]


def launch_chrome(extra=()):
    """헤드리스 Chrome + DevTools 연결 → (프로세스, Cdp)"""
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    dbg = sock.getsockname()[1]
    sock.close()
    prof = tempfile.mkdtemp(prefix="mc-chrome-")
    chrome = subprocess.Popen([CHROME, "--headless=new", "--remote-debugging-port=%d" % dbg, "--user-data-dir=" + prof,
                               "--no-first-run", "--no-default-browser-check", "--hide-scrollbars", "--mute-audio",
                               "--allow-file-access-from-files", *extra, "about:blank"],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ws = None
    for _ in range(100):
        try:
            with urllib.request.urlopen("http://127.0.0.1:%d/json/version" % dbg, timeout=2) as r:
                ws = json.loads(r.read())["webSocketDebuggerUrl"]
            break
        except Exception:
            time.sleep(0.2)
    return chrome, Cdp(ws)


def render_png(url, w, h, out):
    """url을 w×h 화면으로 열어 PNG 저장(build.py의 films 공유 이미지 생성용)"""
    chrome, cdp = launch_chrome()
    try:
        tid = cdp.call("Target.createTarget", {"url": "about:blank"})["targetId"]
        sid = cdp.call("Target.attachToTarget", {"targetId": tid, "flatten": True})["sessionId"]
        cdp.call("Emulation.setDeviceMetricsOverride", {"width": w, "height": h, "deviceScaleFactor": 1, "mobile": False}, sid)
        cdp.call("Page.enable", {}, sid)
        cdp.call("Page.navigate", {"url": url}, sid)
        t0 = time.time()
        while time.time() - t0 < 20 and not any(e.get("method") == "Page.loadEventFired" for e in cdp.events):
            cdp.call("Runtime.evaluate", {"expression": "1"}, sid)
            time.sleep(0.2)
        time.sleep(0.3)
        shot = cdp.call("Page.captureScreenshot", {"format": "png", "clip": {"x": 0, "y": 0, "width": w, "height": h, "scale": 1}}, sid)
        Path(out).write_bytes(base64.b64decode(shot["data"]))
    finally:
        chrome.kill()


def shots(outdir, widths, only, root, eager=False):
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    root = Path(root)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(_Quiet, directory=str(root)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_address[1]
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    dbg = sock.getsockname()[1]
    sock.close()
    prof = tempfile.mkdtemp(prefix="mc-chrome-")
    chrome = subprocess.Popen([CHROME, "--headless=new", "--remote-debugging-port=%d" % dbg, "--user-data-dir=" + prof,
                               "--no-first-run", "--no-default-browser-check", "--hide-scrollbars", "--mute-audio",
                               "--autoplay-policy=user-gesture-required", "about:blank"],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        ws = None
        for _ in range(100):
            try:
                with urllib.request.urlopen("http://127.0.0.1:%d/json/version" % dbg, timeout=2) as r:
                    ws = json.loads(r.read())["webSocketDebuggerUrl"]
                break
            except Exception:
                time.sleep(0.2)
        cdp = Cdp(ws)
        names = only or [p.stem for p in pages()]
        for n in names:
            page = n if n.endswith(".html") else n + ".html"
            for w in widths:
                tid = cdp.call("Target.createTarget", {"url": "about:blank"})["targetId"]
                sid = cdp.call("Target.attachToTarget", {"targetId": tid, "flatten": True})["sessionId"]
                mobile = w < 768
                cdp.call("Emulation.setDeviceMetricsOverride",
                         {"width": w, "height": 844 if mobile else 900, "deviceScaleFactor": 1, "mobile": mobile}, sid)
                cdp.call("Network.enable", {}, sid)
                cdp.call("Network.setBlockedURLs", {"urls": BLOCKED}, sid)
                cdp.call("Page.enable", {}, sid)
                cdp.call("Page.navigate", {"url": "http://127.0.0.1:%d/%s" % (port, page)}, sid)
                t0 = time.time()
                while time.time() - t0 < 20 and not any(e.get("method") == "Page.loadEventFired" and e.get("sessionId") == sid for e in cdp.events):
                    cdp.call("Runtime.evaluate", {"expression": "1"}, sid)
                    time.sleep(0.2)
                cdp.events = []
                if eager:
                    cdp.call("Runtime.evaluate", {"expression": EAGER_JS, "awaitPromise": True, "returnByValue": True}, sid)
                h = cdp.call("Runtime.evaluate", {"expression": FREEZE_JS, "awaitPromise": True, "returnByValue": True}, sid)["result"]["value"]
                shot = cdp.call("Page.captureScreenshot", {"format": "png", "captureBeyondViewport": True,
                                                            "clip": {"x": 0, "y": 0, "width": w, "height": h, "scale": 1}}, sid)
                fn = out / ("%s-%d.png" % (Path(page).stem, w))
                fn.write_bytes(base64.b64decode(shot["data"]))
                cdp.call("Target.closeTarget", {"targetId": tid})
                print("%-12s %5d × %d" % (Path(page).stem, w, h))
    finally:
        chrome.kill()
        srv.shutdown()


POPUP_JS = r"""(async (id, mode) => {
  const s = document.createElement('style');
  s.textContent = '*,*::before,*::after{animation-duration:0s!important;transition-duration:0s!important}';
  document.head.appendChild(s);
  for (const v of document.querySelectorAll('video')) { v.pause(); }
  document.querySelector('a.film[data-film="' + id + '"]').dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true, detail: 1}));   // 마우스 클릭처럼(키보드 열기와 초점이 다름)
  const dlg = document.getElementById('player');
  const art = document.getElementById('fp-' + id);
  for (const img of document.querySelectorAll('#p-media img')) { if (!img.complete) await new Promise(r => { img.onload = img.onerror = r; }); }
  if (document.fonts) await document.fonts.ready;
  const top = el => el.getBoundingClientRect().top - dlg.getBoundingClientRect().top + dlg.scrollTop;
  const media = document.getElementById('p-media');
  const below = innerWidth <= 768 && document.getElementById('p-body').classList.contains('has-video') ? 56 + media.offsetHeight + 16 : 72;
  if (mode === 'info') {
    const b = art.querySelector('.fp-block');
    if (b) dlg.scrollTop = top(b) - below;
  }
  if (mode === 'crew') {
    const k = art.querySelector('.cr-key');
    if (k) dlg.scrollTop = top(k.parentElement) - below;
  }
  if (mode === 'credits') {
    const d = art.querySelector('details');
    if (d) { d.open = true; await new Promise(r => setTimeout(r, 100)); dlg.scrollTop = top(d) - below; }
  }
  await new Promise(r => setTimeout(r, 400));
  return dlg.open;
})"""


def popup_shots(outdir, ids, sizes, credits, page="films.html"):
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(_Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_address[1]
    chrome, cdp = launch_chrome()
    try:
        for fid in ids:
            for w, h in sizes:
                tid = cdp.call("Target.createTarget", {"url": "about:blank"})["targetId"]
                sid = cdp.call("Target.attachToTarget", {"targetId": tid, "flatten": True})["sessionId"]
                mobile = w < 768 or h < 500
                cdp.call("Emulation.setDeviceMetricsOverride", {"width": w, "height": h, "deviceScaleFactor": 1, "mobile": mobile}, sid)
                cdp.call("Network.enable", {}, sid)
                cdp.call("Network.setBlockedURLs", {"urls": BLOCKED}, sid)
                cdp.call("Page.enable", {}, sid)
                cdp.events = []
                cdp.call("Page.navigate", {"url": "http://127.0.0.1:%d/%s" % (port, page)}, sid)
                t0 = time.time()
                while time.time() - t0 < 20 and not any(e.get("method") == "Page.loadEventFired" and e.get("sessionId") == sid for e in cdp.events):
                    cdp.call("Runtime.evaluate", {"expression": "1"}, sid)
                    time.sleep(0.2)
                art = cdp.call("Runtime.evaluate", {"expression": "[!!document.querySelector('#fp-%s .cr-key'), !!document.querySelector('#fp-%s details')]" % (fid, fid),
                                                    "returnByValue": True}, sid)["result"]["value"]
                modes = ["top"] + (["info"] + (["crew"] if art[0] else []) + (["credits"] if art[1] else []) if credits else [])
                for mode in modes:
                    cdp.call("Runtime.evaluate", {"expression": "(%s)(%s, %s)" % (POPUP_JS, json.dumps(fid), json.dumps(mode)),
                                                  "awaitPromise": True, "returnByValue": True}, sid)
                    shot = cdp.call("Page.captureScreenshot", {"format": "png"}, sid)
                    fn = out / ("popup-%s-%dx%d%s.png" % (fid, w, h, "" if mode == "top" else "-" + mode))
                    fn.write_bytes(base64.b64decode(shot["data"]))
                    print(fn.name)
                cdp.call("Target.closeTarget", {"targetId": tid})
    finally:
        chrome.kill()
        srv.shutdown()


# ---------------- 화면 단위 캡처 (--view-shots) ----------------
OPTION_JS = r"""(async (mode, arg) => {
  if (mode === 'freeze') {
    const s = document.createElement('style');
    s.textContent = '*,*::before,*::after{animation-duration:0s!important;transition-duration:0s!important;scroll-behavior:auto!important}iframe{visibility:hidden!important}';
    document.head.appendChild(s);
    for (const v of document.querySelectorAll('video')) { v.pause(); try { v.currentTime = 0; } catch (e) {} }
    for (const i of document.images) i.loading = 'eager';
    await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
    if (document.fonts) await document.fonts.ready;
    await new Promise(r => setTimeout(r, 500));
    return document.documentElement.scrollHeight;
  }
  if (mode === 'scroll') {
    const y = typeof arg === 'number' ? arg : document.querySelector(arg).getBoundingClientRect().top + scrollY - parseFloat(getComputedStyle(document.querySelector(arg)).scrollMarginTop || 0);
    window.scrollTo(0, y);
    dispatchEvent(new Event('scroll'));
    await new Promise(r => setTimeout(r, 300));
    const intro = document.getElementById('intro');
    return [scrollY, intro ? intro.getBoundingClientRect().bottom : null];
  }
  if (mode === 'has') return !!document.querySelector(arg);
  if (mode === 'popup') {
    const a = [...document.querySelectorAll('a.film[data-film="' + arg + '"]')].pop();
    a.dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true, detail: 1}));
    for (const img of document.querySelectorAll('#p-media img')) { if (!img.complete) await new Promise(r => { img.onload = img.onerror = r; }); }
    await new Promise(r => setTimeout(r, 400));
    const art = document.getElementById('fp-' + arg);
    return art.querySelector('.p-count').textContent;
  }
})"""


def view_shots(outdir, sizes, film, pages_=None):
    """페이지마다: 첫 화면 / #films로 이동 / 그 뒤 한 화면씩 / #about / 팝업(film — 마지막 카드) / 전체 길이"""
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(_Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_address[1]
    chrome, cdp = launch_chrome()

    def ev(sid, mode, arg=None):
        return cdp.call("Runtime.evaluate", {"expression": "(%s)(%s, %s)" % (OPTION_JS, json.dumps(mode), json.dumps(arg)),
                                             "awaitPromise": True, "returnByValue": True}, sid)["result"].get("value")

    def snap(sid, name, w=None, h=None):
        p = {"format": "png"}
        if w:
            p.update(captureBeyondViewport=True, clip={"x": 0, "y": 0, "width": w, "height": h, "scale": 1})
        (out / name).write_bytes(base64.b64decode(cdp.call("Page.captureScreenshot", p, sid)["data"]))
        print(name)

    try:
        for page in pages_ or [build.mockup_out(n) for n in build.MOCKUP_PAGES] or ["films.html"]:
            stem = Path(page).stem
            for w, h in sizes:
                tid = cdp.call("Target.createTarget", {"url": "about:blank"})["targetId"]
                sid = cdp.call("Target.attachToTarget", {"targetId": tid, "flatten": True})["sessionId"]
                cdp.call("Emulation.setDeviceMetricsOverride", {"width": w, "height": h, "deviceScaleFactor": 1, "mobile": w < 768}, sid)
                cdp.call("Network.enable", {}, sid)
                cdp.call("Network.setBlockedURLs", {"urls": BLOCKED}, sid)
                cdp.call("Page.enable", {}, sid)
                cdp.events = []
                cdp.call("Page.navigate", {"url": "http://127.0.0.1:%d/%s" % (port, page)}, sid)
                t0 = time.time()
                while time.time() - t0 < 20 and not any(e.get("method") == "Page.loadEventFired" and e.get("sessionId") == sid for e in cdp.events):
                    cdp.call("Runtime.evaluate", {"expression": "1"}, sid)
                    time.sleep(0.2)
                full = ev(sid, "freeze")
                tag = "%s-%dx%d" % (stem, w, h)
                ev(sid, "scroll", 0)
                snap(sid, tag + "-1intro.png")
                y, _ = ev(sid, "scroll", "#films")
                snap(sid, tag + "-2films.png")
                for k in range(3, 6):
                    y2, _ = ev(sid, "scroll", y + (k - 2) * h)
                    if y2 == y:
                        break
                    snap(sid, tag + "-%dfilms.png" % k)
                    y = y2 - (k - 2) * h
                if ev(sid, "has", "#about"):
                    ev(sid, "scroll", "#about")
                    snap(sid, tag + "-6about.png")
                ev(sid, "scroll", 0)
                snap(sid, tag + "-full.png", w, full)
                count = ev(sid, "popup", film)
                snap(sid, tag + "-9popup.png")
                print("  팝업 %s n / N = %s" % (film, count))
                cdp.call("Target.closeTarget", {"targetId": tid})
    finally:
        chrome.kill()
        srv.shutdown()


# ---------------- films 헤더 메뉴 (--menu-test) ----------------
MENU_WIDTHS = [1440, 1024, 768, 600, 599, 390, 360, 320]
MENU_STATE_JS = r"""(() => { const nav = document.getElementById('navbar'), btn = nav.querySelector('.menu-btn'), r = (e) => e.getBoundingClientRect();
  const links = [...nav.querySelectorAll('.menu a')].map(a => { const b = r(a), s = getComputedStyle(a);
    const vis = b.width > 0 && b.height > 0 && b.left >= -0.5 && b.right <= innerWidth + 0.5 && b.top >= -0.5 && b.bottom <= innerHeight + 0.5 && getComputedStyle(nav.querySelector('.menu')).visibility !== 'hidden';
    return {text: a.textContent.replace(/\s*\(opens in a new tab\)/, '').trim(), href: a.getAttribute('href'), target: a.target, vis, h: Math.round(b.height), font: s.fontSize}; });
  const lg = r(nav.querySelector('.logo img'));
  return {wide: document.documentElement.scrollWidth - innerWidth, btn: btn ? getComputedStyle(btn).display !== 'none' : false,
    btnBox: btn ? [Math.round(r(btn).width), Math.round(r(btn).height), Math.round(innerWidth - r(btn).right)] : null,
    expanded: btn ? btn.getAttribute('aria-expanded') : null, open: nav.classList.contains('is-open'),
    logo: lg.left >= 0 && lg.right <= innerWidth && lg.width > 0, links,
    mainInert: document.querySelector('main').inert, lock: getComputedStyle(document.documentElement).overflow}; })()"""


def menu_test(out=None):
    srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(_Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = "http://127.0.0.1:%d/films.html" % srv.server_address[1]
    chrome, cdp = launch_chrome()
    res = []
    want = [["Films", "#films", ""], ["In Development", "https://scenaversepro.com/merecinema/", ""], ["Contact", "#contact", ""],
            ["Watch MC Films", "https://comemc.net", "_blank"]]
    if out:
        Path(out).mkdir(parents=True, exist_ok=True)

    def ok(c, m, extra=None):
        res.append(bool(c))
        print(("통과 " if c else "실패 ") + m + ("" if c or extra is None else " — " + json.dumps(extra, ensure_ascii=False)[:500]))

    def open_tab(w, js=True):
        tid = cdp.call("Target.createTarget", {"url": "about:blank"})["targetId"]
        sid = cdp.call("Target.attachToTarget", {"targetId": tid, "flatten": True})["sessionId"]
        cdp.call("Emulation.setDeviceMetricsOverride", {"width": w, "height": 800, "deviceScaleFactor": 1, "mobile": w < 768}, sid)
        cdp.call("Network.enable", {}, sid)
        cdp.call("Network.setBlockedURLs", {"urls": BLOCKED}, sid)
        if not js:
            cdp.call("Emulation.setScriptExecutionDisabled", {"value": True}, sid)
        cdp.call("Page.enable", {}, sid)
        cdp.events = []
        cdp.call("Page.navigate", {"url": url}, sid)
        t0 = time.time()
        while time.time() - t0 < 20 and not any(e.get("method") == "Page.loadEventFired" and e.get("sessionId") == sid for e in cdp.events):
            cdp.call("Runtime.evaluate", {"expression": "1"}, sid)
            time.sleep(0.2)
        cdp.call("Page.bringToFront", {}, sid)
        return tid, sid

    def ev(sid, expr):
        return cdp.call("Runtime.evaluate", {"expression": expr, "awaitPromise": True, "returnByValue": True}, sid)["result"].get("value")

    def key(sid, k, code, vk, shift=False):
        for typ in ("keyDown", "keyUp"):
            cdp.call("Input.dispatchKeyEvent", {"type": typ, "key": k, "code": code, "windowsVirtualKeyCode": vk, "modifiers": 8 if shift else 0}, sid)

    def snap(sid, w, name, freeze=True):
        if out:
            if freeze:
                ev(sid, FREEZE_JS)
            d = cdp.call("Page.captureScreenshot", {"format": "png"}, sid)   # 보이는 화면 그대로(스크롤 위치 포함)
            (Path(out) / name).write_bytes(base64.b64decode(d["data"]))

    try:
        for w in MENU_WIDTHS:
            tid, sid = open_tab(w)
            s = ev(sid, MENU_STATE_JS)
            mobile = w <= 599
            ok(s["wide"] == 0 and s["logo"], "%d 가로 넘침 0 · 로고 전체 보임" % w, s)
            ok([[l["text"], l["href"], l["target"]] for l in s["links"]] == want, "%d 메뉴 순서·링크·창(In Development 같은 창)" % w, s["links"])
            snap(sid, w, "menu-%d-top.png" % w)
            if not mobile:
                ok(not s["btn"] and all(l["vis"] for l in s["links"]), "%d 한 줄 메뉴 4개 보임 · 버튼 없음" % w, s)
                ev(sid, "window.scrollTo(0, innerHeight * 1.2)")
                time.sleep(0.4)
                snap(sid, w, "menu-%d-scrolled.png" % w)
                cdp.call("Target.closeTarget", {"targetId": tid})
                continue
            ok(s["btn"] and s["btnBox"][:2] == [44, 44] and s["expanded"] == "false" and not any(l["vis"] for l in s["links"]),
               "%d 메뉴 버튼 44×44 · 닫힘(메뉴 숨김) · 오른쪽 여백 %s" % (w, s["btnBox"] and s["btnBox"][2]), s)
            ev(sid, "document.querySelector('.menu-btn').click()")
            time.sleep(0.4)
            s = ev(sid, MENU_STATE_JS)
            ok(s["open"] and s["expanded"] == "true" and all(l["vis"] and l["h"] >= 56 for l in s["links"]) and s["mainInert"] and s["lock"] == "hidden" and s["wide"] == 0,
               "%d 열기: 4개 보임(줄 56px 이상, 글자 %s) · main inert · 스크롤 잠금 · 넘침 0" % (w, s["links"][1]["font"]), s)
            snap(sid, w, "menu-%d-open.png" % w)
            ev(sid, "document.querySelector('.menu-btn').focus()")
            seq = []
            for _ in range(5):
                key(sid, "Tab", "Tab", 9)
                seq.append(ev(sid, "document.activeElement.className || document.activeElement.textContent.trim().slice(0, 20)"))
            ok(seq[:4] == ["Films", "In Development", "Contact", "Watch MC Films (open"] and ev(sid, "document.activeElement === document.body || !!document.activeElement.closest('#navbar')"),
               "%d Tab: 버튼 → 메뉴 4개 → 그다음은 브라우저(뒤 페이지는 inert라 못 들어감)" % w, seq)
            key(sid, "Escape", "Escape", 27)
            time.sleep(0.3)
            s = ev(sid, MENU_STATE_JS)
            ok(not s["open"] and s["expanded"] == "false" and not s["mainInert"] and s["lock"] != "hidden" and ev(sid, "document.activeElement.className") == "menu-btn",
               "%d Esc로 닫힘 · 초점 버튼 · inert·잠금 풀림" % w, s)
            ev(sid, "document.querySelector('.menu-btn').click()")
            time.sleep(0.3)
            ev(sid, "document.querySelector('.menu a[href=\"#contact\"]').click()")
            time.sleep(3.0)   # 부드러운 스크롤 + 지연 이미지 자리
            s = ev(sid, MENU_STATE_JS)
            y = ev(sid, "[Math.round(document.getElementById('contact').getBoundingClientRect().top), Math.round(scrollY + innerHeight) >= document.documentElement.scrollHeight - 1]")
            ok(not s["open"] and (abs(y[0] - 64) <= 2 or (y[1] and 0 <= y[0] < 800)), "%d 메뉴판 Contact → 닫히고 #contact로 이동(위 %s, 페이지 끝 %s)" % (w, y[0], y[1]), s)
            snap(sid, w, "menu-%d-scrolled.png" % w)
            ev(sid, "document.querySelector('.menu-btn').click()")
            time.sleep(0.4)
            snap(sid, w, "menu-%d-scrolled-open.png" % w)
            cdp.call("Emulation.setDeviceMetricsOverride", {"width": 700, "height": 800, "deviceScaleFactor": 1, "mobile": True}, sid)
            time.sleep(0.4)
            s = ev(sid, MENU_STATE_JS)
            ok(not s["open"] and not s["mainInert"] and not s["btn"] and all(l["vis"] for l in s["links"]), "%d 열린 채 700으로 넓어지면 닫히고 한 줄 메뉴" % w, s)
            cdp.call("Target.closeTarget", {"targetId": tid})
            # JS 없음
            tid, sid = open_tab(w, js=False)
            s = ev(sid, MENU_STATE_JS)
            ok(not s["btn"] and all(l["vis"] for l in s["links"]) and s["wide"] == 0, "%d JS 없음: 버튼 없이 메뉴 4개 모두 보임 · 넘침 0" % w, s)
            snap(sid, w, "menu-%d-nojs.png" % w, freeze=False)   # 스크립트가 꺼져 있어 멈춤 스크립트도 못 돌림
            cdp.call("Target.closeTarget", {"targetId": tid})
    finally:
        chrome.kill()
        srv.shutdown()
    print("menu-test: 통과 %d · 실패 %d" % (res.count(True), res.count(False)) + (" · 캡처 → %s" % out if out else ""))
    return 1 if res.count(False) else 0


# ---------------- 자동 재생 확인 (--autoplay-test) ----------------
YT_HOSTS = ("youtube.com", "youtube-nocookie.com", "ytimg.com", "googlevideo.com")


def autoplay_test(policy=None):
    srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(_Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_address[1]
    chrome, cdp = launch_chrome(["--autoplay-policy=" + policy] if policy else [])
    bad = 0
    try:
        tid = cdp.call("Target.createTarget", {"url": "about:blank"})["targetId"]
        sid = cdp.call("Target.attachToTarget", {"targetId": tid, "flatten": True})["sessionId"]
        cdp.call("Emulation.setDeviceMetricsOverride", {"width": 1440, "height": 900, "deviceScaleFactor": 1, "mobile": False}, sid)
        cdp.call("Network.enable", {}, sid)
        cdp.call("Page.enable", {}, sid)
        cdp.events = []

        def js(expr):
            return cdp.call("Runtime.evaluate", {"expression": expr, "returnByValue": True, "awaitPromise": True}, sid)["result"].get("value")

        def yt_requests():
            return [e["params"]["request"]["url"] for e in cdp.events
                    if e.get("method") == "Network.requestWillBeSent" and any(h in e["params"]["request"]["url"] for h in YT_HOSTS)]

        def wait(sec):            # 자주 묻지 않는다(0.1초마다 물으면 헤드리스에서 영상 버퍼링이 멈추는 일이 있었음)
            time.sleep(sec)
            js("1")

        def click(selector):
            js("document.querySelector(%s).scrollIntoView({block:'center',behavior:'instant'})" % json.dumps(selector))
            wait(0.4)
            r = js("(()=>{const b=document.querySelector(%s).getBoundingClientRect();return [b.x+b.width/2,b.y+b.height/2]})()" % json.dumps(selector))
            for typ in ("mouseMoved", "mousePressed", "mouseReleased"):
                cdp.call("Input.dispatchMouseEvent", {"type": typ, "x": r[0], "y": r[1], "button": "left", "clickCount": 1}, sid)

        def key(name, code, vk, text=None):
            p = {"type": "keyDown", "key": name, "code": code, "windowsVirtualKeyCode": vk}   # nativeVirtualKeyCode는 넣지 않음(macOS에서는 다른 키)
            if text:
                p["text"] = text
            cdp.call("Input.dispatchKeyEvent", p, sid)
            cdp.call("Input.dispatchKeyEvent", {"type": "keyUp", "key": name, "code": code, "windowsVirtualKeyCode": vk}, sid)

        def state():
            return js("(()=>{const d=document.getElementById('player');return {open:d.open,hash:location.hash,state:d.dataset.ytState||'',"
                      "muted:d.dataset.ytMuted||'',iframes:d.querySelectorAll('iframe').length,sound:!d.querySelector('.p-unmute').hidden}})()")

        def until_playing(label, sec=20):
            nonlocal bad
            t0 = time.time()
            s = state()
            while time.time() - t0 < sec:
                s = state()
                if s["state"] == "1" and s["muted"] in ("0", "1"):
                    break
                time.sleep(0.5)
            ok = s["state"] == "1"
            bad += not ok
            if not ok:
                print("  (참고) YT=%s 열림=%s iframe=%s" % (js("typeof YT !== 'undefined' && YT.loaded"), s["open"], s["iframes"]))
            print("%s %-34s %s  state=%s(1=재생) 음소거=%s Sound on 버튼=%s %.1f초"
                  % ("통과" if ok else "실패", label, s["hash"], s["state"] or "-", {"1": "예", "0": "아니오"}.get(s["muted"], "-"),
                     "보임" if s["sound"] else "숨김", time.time() - t0))

        cdp.call("Page.navigate", {"url": "http://127.0.0.1:%d/films.html" % port}, sid)
        wait(4)
        n = len(yt_requests())
        bad += n > 0
        print("%s 페이지 처음 열 때 YouTube 요청 %d개" % ("통과" if n == 0 else "실패", n))
        cdp.call("Network.disable", {}, sid)   # 영상 스트리밍 이벤트가 DevTools 연결에 쌓이면 재생이 멈춤 — 처음 요청 수만 센다
        cdp.events = []
        print("자동 재생 정책: %s" % (policy or "Chrome 기본"))

        js("document.querySelector('a.film[data-film=\"vanishing\"]').focus()")
        key("Enter", "Enter", 13, "\r")
        until_playing("키보드(Enter)로 열기")
        key("Escape", "Escape", 27)
        wait(0.5)

        click('a.film[data-film="return-to-seoul"]')
        until_playing("포스터 클릭으로 열기")
        click(".p-next")
        until_playing("› 버튼으로 넘기기")
        key("ArrowRight", "ArrowRight", 39)
        until_playing("→ 키로 넘기기")
        key("Escape", "Escape", 27)
        wait(0.5)
        s = state()
        ok = not s["open"] and s["iframes"] == 0
        bad += not ok
        print("%s 닫으면 iframe 제거(소리 정지)  열림=%s iframe=%d" % ("통과" if ok else "실패", s["open"], s["iframes"]))

        click('a.film[data-film="a-day-seoul"]')
        wait(1.5)
        s = state()
        ok = s["open"] and s["iframes"] == 0 and not s["state"] and not s["sound"]
        bad += not ok
        print("%s 영상 없는 작품(A Day, Seoul): iframe=%d state=%s" % ("통과" if ok else "실패", s["iframes"], s["state"] or "-"))
    finally:
        chrome.kill()
        srv.shutdown()
    print("실패 %d건" % bad)
    return 1 if bad else 0


# ---------------- 비교 (--compare) ----------------
def png_rows(path):
    """PNG를 읽어 (폭, 높이, 필터 적용 상태의 행 목록)을 돌려준다. 같은 인코더(Chrome) 출력끼리 행 단위 비교용."""
    data = Path(path).read_bytes()
    pos, idat = 8, b""
    while pos < len(data):
        ln = int.from_bytes(data[pos:pos + 4], "big")
        typ = data[pos + 4:pos + 8]
        chunk = data[pos + 8:pos + 8 + ln]
        if typ == b"IHDR":
            w, h, depth, ctype = int.from_bytes(chunk[0:4], "big"), int.from_bytes(chunk[4:8], "big"), chunk[8], chunk[9]
        elif typ == b"IDAT":
            idat += chunk
        pos += 12 + ln
    bpp = {2: 3, 6: 4, 0: 1, 4: 2}[ctype] * depth // 8
    stride = w * bpp + 1
    raw = zlib.decompress(idat)
    return w, h, [raw[i * stride:(i + 1) * stride] for i in range(h)]


def compare(a, b):
    a, b = Path(a), Path(b)
    diff = 0
    for fa in sorted(a.glob("*.png")):
        fb = b / fa.name
        if not fb.exists():
            print("%-22s B에 없음" % fa.name)
            diff += 1
            continue
        if fa.read_bytes() == fb.read_bytes():
            print("%-22s 같음" % fa.name)
            continue
        wa, ha, ra = png_rows(fa)
        wb, hb, rb = png_rows(fb)
        if (wa, ha) == (wb, hb) and ra == rb:
            print("%-22s 같음(픽셀)" % fa.name)
            continue
        diff += 1
        if ha == hb:
            bands, start, prev = [], None, None
            for i in range(ha):
                if ra[i] != rb[i]:
                    if start is None or i - prev > 24:
                        if start is not None:
                            bands.append((start, prev))
                        start = i
                    prev = i
            bands.append((start, prev))
            print("%-22s 높이 같음(%d), 다른 구간(y): %s" % (fa.name, ha, ", ".join("%d-%d" % x for x in bands)))
        else:
            top = next((i for i in range(min(ha, hb)) if ra[i] != rb[i]), min(ha, hb))
            print("%-22s 높이 %d → %d, 위에서 %d행까지 같음" % (fa.name, ha, hb, top))
    print("다른 캡처 %d개" % diff)
    return 1 if diff else 0


# ---------------- 마크업 비교 (--same-dom) ----------------
def normalize(t):
    t = strip_comments(t)
    t = re.sub(r"\?v=[\w.-]+", "", t)
    t = html.unescape(t)
    t = re.sub(r">\s+<", ">\n<", t)
    return [l.strip() for l in t.split("\n") if l.strip()]


def same_dom(other):
    import difflib
    diff = 0
    for p in pages():
        q = Path(other) / p.name
        a, b = normalize(read(q)), normalize(read(p))
        d = [l for l in difflib.unified_diff(a, b, "before/" + p.name, "now/" + p.name, n=0, lineterm="") if not l.startswith("@@")]
        if d:
            diff += 1
            print("\n".join(d))
        else:
            print("같음  " + p.name)
    return 1 if diff else 0


def main(argv):
    def opt(name, default=None):
        return argv[argv.index(name) + 1] if name in argv and argv.index(name) + 1 < len(argv) else default
    if "--menu-test" in argv:
        return menu_test(opt("--shots"))
    if "--youtube" in argv:
        return youtube_all()
    if "--live" in argv:
        u = opt("--live")
        return live((u if u and u.startswith("http") else LIVE_BASE).rstrip("/"))
    if "--shots" in argv:
        widths = [int(x) for x in opt("--widths", "1440,390").split(",")]
        only = [x for x in opt("--pages", "").split(",") if x]
        shots(opt("--shots"), widths, only, opt("--root", str(ROOT)), "--eager" in argv)
        return 0
    if "--popup-shots" in argv:
        ids = [x for x in opt("--films", "archaeology-of-love,a-day-seoul,tank-2").split(",") if x]
        sizes = [tuple(int(v) for v in s.split("x")) for s in opt("--sizes", "1440x900,390x844").split(",")]
        popup_shots(opt("--popup-shots"), ids, sizes, "--credits" in argv, opt("--page", "films.html"))
        return 0
    if "--autoplay-test" in argv:
        return autoplay_test(opt("--policy"))
    if "--view-shots" in argv:
        sizes = [tuple(int(v) for v in s.split("x")) for s in opt("--sizes", "1440x900,390x844").split(",")]
        view_shots(opt("--view-shots"), sizes, opt("--film", "archaeology-of-love"), [x for x in opt("--pages", "").split(",") if x])
        return 0
    if "--compare" in argv:
        i = argv.index("--compare")
        return compare(argv[i + 1], argv[i + 2])
    if "--same-dom" in argv:
        return same_dom(opt("--same-dom"))
    return run_checks("--allow-mcglobal" in argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
