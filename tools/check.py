#!/usr/bin/env python3
"""MChome(merecinema.net) 커밋 전 점검 (표준 라이브러리만, Python 3.8+)

    python3 tools/check.py                  # 전체 점검(오프라인). 오류 0건이면 exit 0
    python3 tools/check.py --youtube        # 작품 영상 전부 다시 확인(oEmbed 채널·공개 여부, maxres 썸네일) → data/youtube.json 갱신
    python3 tools/check.py --live [URL]     # 공개 주소에서 배포 제외 경로 404·공개 페이지 200 확인 (기본 https://merecinema.net)
    python3 tools/check.py --shots DIR      # 헤드리스 Chrome으로 전 페이지 전체 높이 캡처 (기본 1440·390)
          [--widths 1440,390] [--pages mcglobal,index] [--root 다른_폴더(예: 변경 전 사본)]
    python3 tools/check.py --compare A B    # 두 캡처 폴더를 행 단위로 비교해 달라진 구간 출력(--shots PNG끼리만)
    python3 tools/check.py --same-dom DIR   # DIR(변경 전 사본)과 지금 페이지를 주석·?v=·공백 빼고 비교 → 다른 줄 출력

점검 항목(기본)
  1. 없는 로컬 파일 링크(href·src·srcset·CSS url())   6. 미사용 CSS 클래스(어느 페이지·JS에도 없는 것)
  2. 없는 #id 앵커                                   7. 작품 데이터(data/works.json) 형식·개수·채널(캐시 기준)
  3. 중복 id                                          8. 배포 제외 목록(functions/_middleware.js ↔ _routes.json ↔ 루트 폴더)
  4. 표시 주석 영역이 원본과 불일치(build.py --check)    9. 영상 파일: videos/ 허용 목록 밖 파일, mcglobal의 자체 영상
  5. 필수 표시 주석 누락(build.PAGES)                  경고(실패 아님): 파일 이름 공백, 미사용 이미지, 채널 업로드 대기 작품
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
PUBLIC_TOP = {"index.html", "films.html", "financing.html", "mcglobal.html", "scenaverse.html",
              "navera8d336375db73d1fa65da898d41e508f.html",   # 네이버 사이트 소유 확인
              "css", "js", "images", "videos", "scenaverse",
              "_routes.json"}                                  # Pages 설정 파일(공개 안 됨)
IGNORE_TOP = {".git", ".DS_Store", "__pycache__"}
ALLOWED_VIDEOS = {"Nature_Water_2K.mp4"}   # 사용자 결정(11-30): 이후 영상 파일 추가 금지 — 영상은 YouTube
LIVE_PRIVATE_SAMPLES = ["/docs/STATUS.md", "/docs/specs/2026-11-30-mcglobal-redesign.md", "/data/works.json",
                        "/tools/build.py", "/partials/head.html", "/functions/_middleware.js",
                        "/README.md", "/.htaccess", "/.gitignore", "/.gitattributes"]


def pages():
    return [ROOT / n for n in build.PAGES]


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


def js_sources():
    out = []
    for p in pages():
        out += re.findall(r"<script\b[^>]*>(.*?)</script>", read(p), flags=re.S | re.I)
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


def run_checks():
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

    # 4·5. 표시 주석
    works = build.load_works()
    for name in build.PAGES:
        old, new = build.build_page(name, works)
        if old != new:
            err("4 표시 주석 영역·?v=가 원본과 다름(python3 tools/build.py 실행): " + name)
        t = all_html[name]
        have = set(re.findall(r"<!-- @partial ([\w-]+) -->", t)) | ({"works"} if build.WORKS_RE.search(t) else set())
        for need in build.PAGES[name]:
            if need not in have:
                err("5 필수 표시 주석 없음: %s @%s" % (name, need))
    for s, d, w in build.image_jobs():
        err("4 이미지 축소본 없음(python3 tools/build.py 실행): " + str(d.relative_to(ROOT)))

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
    variants = {build.variant_path(s, x) for s, ws in build.IMAGE_VARIANTS.items() for x in ws}
    js_all = "\n".join(js_sources())
    waiting = []   # 아직 어떤 페이지도 안 쓰는 축소본(개편 템플릿에서 사용 예정)
    for f in sorted((ROOT / "images").iterdir()):
        rel = "images/" + f.name
        if f.name == ".DS_Store" or f.is_dir():
            continue   # images/_src/ = 받은 원본(PNG 등) 보관, git 제외
        if " " in f.name:
            warn("파일 이름에 공백: " + rel)
        if rel in variants:
            if rel not in refs:
                waiting.append(rel)
        elif rel in build.IMAGE_VARIANTS:
            continue   # 축소본의 원본(build 재료)
        elif rel not in refs and f.name not in js_all:
            warn("미사용 이미지: " + rel)
    if waiting:
        warn("축소본 %d개는 개편 템플릿에서 사용 예정(현재 페이지 미사용)" % len(waiting))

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
    ids = [w["youtube"] for w in works if w.get("youtube")]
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
BLOCKED = ["*youtube.com*", "*youtube-nocookie.com*", "*ytimg.com*", "*googlevideo.com*", "*maps.google.com*", "*google.com/maps*"]


def shots(outdir, widths, only, root):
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
    if "--youtube" in argv:
        return youtube_all()
    if "--live" in argv:
        u = opt("--live")
        return live((u if u and u.startswith("http") else LIVE_BASE).rstrip("/"))
    if "--shots" in argv:
        widths = [int(x) for x in opt("--widths", "1440,390").split(",")]
        only = [x for x in opt("--pages", "").split(",") if x]
        shots(opt("--shots"), widths, only, opt("--root", str(ROOT)))
        return 0
    if "--compare" in argv:
        i = argv.index("--compare")
        return compare(argv[i + 1], argv[i + 2])
    if "--same-dom" in argv:
        return same_dom(opt("--same-dom"))
    return run_checks()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
