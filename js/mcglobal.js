/* MC Global (mcglobal.html) — 필터·헤더·영상 팝업
   카드 마크업은 tools/build.py(grid 템플릿)가 정적 HTML로 만든다. 이 파일은 그 위에 동작만 붙인다.
   JS가 없으면: 필터 숨김·전체 표시, 카드를 누르면 YouTube로 이동. */
(function () {
  "use strict";
  document.documentElement.classList.remove("no-js");

  var grid = document.getElementById("grid");
  var cards = Array.prototype.slice.call(grid.querySelectorAll(".card"));
  var reduce = matchMedia("(prefers-reduced-motion: reduce)");

  /* 헤더: 스크롤하면 배경 */
  var nav = document.getElementById("navbar");
  function onScroll() { nav.classList.toggle("scrolled", scrollY > 50); }
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* 브랜드 띠: 줄이 바뀐 첫 항목은 앞의 점(·)을 숨긴다 */
  var brands = Array.prototype.slice.call(document.querySelectorAll(".clients-list li"));
  function markRows() {
    brands.forEach(function (li) { li.classList.remove("row-start"); });
    brands.forEach(function (li, i) {
      if (i && li.offsetTop > brands[i - 1].offsetTop) li.classList.add("row-start");
    });
  }
  var rowTimer;
  addEventListener("resize", function () { clearTimeout(rowTimer); rowTimer = setTimeout(markRows, 100); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(markRows);
  markRows();

  /* 필터 */
  var chips = document.querySelectorAll(".chip");
  Array.prototype.forEach.call(chips, function (c) {
    c.addEventListener("click", function () {
      Array.prototype.forEach.call(chips, function (x) { x.setAttribute("aria-pressed", String(x === c)); });
      var f = c.dataset.f;
      Array.prototype.forEach.call(grid.children, function (li) { li.hidden = !(f === "all" || li.dataset.cat === f); });
      if (!reduce.matches) { grid.classList.remove("fade"); void grid.offsetWidth; grid.classList.add("fade"); }
    });
  });

  /* 팝업 */
  var dlg = document.getElementById("player");
  var body = document.getElementById("p-body");
  var media = document.getElementById("p-media");
  var cur = null, opener = null;

  function visible() { return cards.filter(function (a) { return !a.parentElement.hidden; }); }
  function text(a, cls) { var el = a.querySelector("." + cls); return el ? el.textContent : ""; }
  function set(id, v) { document.getElementById(id).textContent = v; }

  /* 자동 자막 끄기(사용자 12-02): cc_load_policy=0 + 재생 직후 자막 모듈 해제. 시청자가 CC 버튼으로 다시 켤 수는 있음 */
  function captionsOff(f) {
    function send(func, args) {
      if (f.contentWindow) f.contentWindow.postMessage(JSON.stringify({ event: "command", func: func, args: args || [] }), "*");
    }
    if (f.contentWindow) f.contentWindow.postMessage(JSON.stringify({ event: "listening", id: 1 }), "*");
    [800, 2000, 4000].forEach(function (ms) {
      setTimeout(function () { send("unloadModule", ["captions"]); send("unloadModule", ["cc"]); }, ms);
    });
  }

  function show(a) {
    cur = a;
    var d = a.dataset, title = text(a, "card-title"), list = visible();
    body.classList.toggle("vertical", d.format === "vertical");
    media.textContent = "";
    if (d.yt) {
      var f = document.createElement("iframe");
      f.src = "https://www.youtube-nocookie.com/embed/" + d.yt + "?autoplay=1&rel=0&playsinline=1&cc_load_policy=0&enablejsapi=1&origin=" +
              encodeURIComponent(location.origin) + (d.start ? "&start=" + d.start : "");
      f.title = title + " — video";
      f.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture";
      f.allowFullscreen = true;
      f.addEventListener("load", function () { captionsOff(f); });
      media.appendChild(f);
    } else {
      var img = document.createElement("img");
      img.src = a.getAttribute("href");
      img.alt = title;
      media.appendChild(img);
      if (d.soon) {   /* 영상 공개 전 작품: 사진 위에 Coming soon */
        var s = document.createElement("span");
        s.className = "soon";
        s.textContent = "Coming soon";
        media.appendChild(s);
      }
    }
    set("p-title", title);
    var note = text(a, "card-note"), dop = d.dop ? "DOP: " + d.dop : "";
    set("p-note", note && dop ? note + " (" + dop + ")" : note || dop);   /* 예: Directed by Hanki GOH (DOP: Jan METTLER) */
    set("p-credits", d.credits || "");
    set("p-meta", text(a, "card-meta"));
    set("p-count", (list.indexOf(a) + 1) + " / " + list.length);
  }
  function step(n) { var l = visible(); show(l[(l.indexOf(cur) + n + l.length) % l.length]); }

  grid.addEventListener("click", function (e) {
    var a = e.target.closest(".card");
    if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;   /* 새 탭 열기는 그대로 */
    e.preventDefault();
    opener = a;
    show(a);
    dlg.showModal();
  });
  dlg.querySelector(".p-close").addEventListener("click", function () { dlg.close(); });
  dlg.querySelector(".p-prev").addEventListener("click", function () { step(-1); });
  dlg.querySelector(".p-next").addEventListener("click", function () { step(1); });
  dlg.addEventListener("click", function (e) {   /* 어두운 배경 클릭 닫기는 데스크톱만 */
    if (e.target === dlg && matchMedia("(min-width: 769px)").matches) dlg.close();
  });
  dlg.addEventListener("keydown", function (e) {
    if (e.key === "ArrowLeft") step(-1);
    if (e.key === "ArrowRight") step(1);
  });
  dlg.addEventListener("close", function () {   /* iframe 제거 = 소리 정지 */
    if (dlg.open) return;                       /* 닫자마자 다시 연 경우(close 이벤트가 늦게 도착) */
    media.textContent = "";
    if (opener) opener.focus();
  });
})();
