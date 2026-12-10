/* Films (films.html) — 헤더·첫 화면 배경 영상·작품 팝업 연결
   포스터 그리드와 팝업 내용(작품마다 <article hidden>)은 tools/build.py가 data/films.json에서 정적 HTML로 만든다.
   이 파일은 고른 작품의 article만 보이게 하고, 영상/포스터는 공용 js/player.js에 맡긴다.
   JS가 없으면: 포스터를 누르면 YouTube 예고편(영상 없는 작품은 포스터 이미지)으로 이동, 배경은 정지 이미지.
   2026-12-02(A안): 작품 목록 = 형식 구획마다 data-film-list 하나 = 팝업 ‹ › 범위, "n / N"은 여는 순간 그 목록 기준.
   시안 보기 파일(docs/mockup/, build가 만듦)은 <html data-root="../../">로 이미지 경로 앞부분을 알려 준다 — films.html에는 없음. */
(function () {
  "use strict";
  document.documentElement.classList.remove("no-js");

  var reduce = matchMedia("(prefers-reduced-motion: reduce)");
  var desktop = matchMedia("(min-width: 769px)");

  var root = document.documentElement.getAttribute("data-root") || "";

  /* 헤더: 첫 화면 아래 끝이 헤더 아래로 지나가면 바탕(그 전에는 물결 위 투명) */
  var nav = document.getElementById("navbar");
  var intro = document.getElementById("intro");
  function onScroll() { nav.classList.toggle("scrolled", intro.getBoundingClientRect().bottom <= nav.offsetHeight); }
  addEventListener("scroll", onScroll, { passive: true });
  addEventListener("resize", onScroll);
  onScroll();

  /* 휴대폰(599 이하) 메뉴 버튼 — 열면 메뉴판(같은 ul), 뒤 페이지는 스크롤·키보드 막음(inert). 닫기: 버튼·Esc·메뉴 링크·600 이상으로 넓어짐
     명세 docs/specs/2026-12-10-films-menu-in-development.md */
  var menuBtn = nav.querySelector(".menu-btn");
  var narrow = matchMedia("(max-width: 599px)");
  function setMenu(open, focusBtn) {
    if (nav.classList.contains("is-open") === open) return;
    nav.classList.toggle("is-open", open);
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    document.documentElement.classList.toggle("menu-open", open);
    Array.prototype.forEach.call(document.body.children, function (el) {
      if (el !== nav && el.tagName !== "SCRIPT") el.inert = open;
    });
    if (focusBtn) menuBtn.focus();
  }
  if (menuBtn) {
    menuBtn.addEventListener("click", function () { setMenu(!nav.classList.contains("is-open")); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) setMenu(false, true);
    });
    nav.querySelector(".menu").addEventListener("click", function (e) {
      if (e.target.closest("a")) setMenu(false);
    });
    var onNarrow = function () { if (!narrow.matches) setMenu(false); };
    if (narrow.addEventListener) narrow.addEventListener("change", onNarrow); else narrow.addListener(onNarrow);
  }

  /* 첫 화면 배경 영상: PC + 움직임 줄이기 꺼짐일 때만 재생(휴대폰·움직임 줄이기 = 정지 이미지, 영상 안 받음) */
  var video = document.querySelector(".intro-video");
  function syncVideo() {
    if (!video) return;
    if (desktop.matches && !reduce.matches) {
      video.preload = "auto";
      var p = video.play();
      if (p && p.catch) p.catch(function () {});
    } else {
      video.pause();
    }
  }
  syncVideo();
  if (desktop.addEventListener) { desktop.addEventListener("change", syncVideo); reduce.addEventListener("change", syncVideo); }

  /* 작품 팝업 — ‹ ›·n / N = 누른 작품이 든 목록(data-film-list) 안 */
  var lists = Array.prototype.slice.call(document.querySelectorAll("[data-film-list]"));
  var dlg = document.getElementById("player");
  var body = document.getElementById("p-body");
  var links = [];
  var shown = null;

  function scopeOf(a) { return Array.prototype.slice.call(a.closest("[data-film-list]").querySelectorAll("a.film")); }

  function article(a) { return document.getElementById("fp-" + a.dataset.film); }
  function title(a) { return a.querySelector(".film-title").textContent; }

  var player = MCPlayer({
    dialog: dlg,
    media: document.getElementById("p-media"),
    list: function () { return links; },
    hashOf: function (a) { return a.dataset.film; },
    mediaOf: function (a) {
      var d = a.dataset;
      if (d.yt) {
        var kind = { teaser: "teaser", bts: "behind the scenes" }[d.kind] || "trailer";
        return { youtube: d.yt, start: d.start, title: title(a) + " — " + kind };
      }
      if (d.stills) return { stills: d.stills.split(","), title: title(a) + " — stills" };
      if (d.noposter) return {};
      var base = root + "images/films/" + d.film;
      return { image: { src: base + ".jpg", srcset: base + "-800.jpg 800w, " + base + ".jpg 1000w",
                        sizes: "(max-width: 768px) calc(100vw - 32px), 500px", alt: title(a) + " — poster" } };
    },
    render: function (a) {
      if (shown) {
        shown.hidden = true;
        var d = shown.querySelector("details");
        if (d) d.open = false;                       /* 작품을 바꾸면 Full credits 접힘 */
      }
      shown = article(a);
      shown.hidden = false;
      var count = shown.querySelector(".p-count");
      if (count) count.textContent = (links.indexOf(a) + 1) + " / " + links.length;
      dlg.setAttribute("aria-labelledby", "t-" + a.dataset.film);
      var moving = !!(a.dataset.yt || a.dataset.stills);   /* 스틸 슬라이드쇼도 영상과 같은 16:9 칸 */
      body.classList.toggle("has-video", moving);
      body.classList.toggle("is-poster", !moving && !a.dataset.noposter);
      body.classList.toggle("no-media", !a.dataset.yt && !!a.dataset.noposter);
      body.classList.toggle("is-wide", !moving && !!a.dataset.wide);   /* 가로 포스터(T.A.N.K 2) */
    }
  });

  lists.forEach(function (list) {
    list.addEventListener("click", function (e) {
      var a = e.target.closest("a.film");
      if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;   /* 새 탭 열기는 그대로 */
      e.preventDefault();
      links = scopeOf(a);
      player.open(a, a, e.detail === 0);   /* detail 0 = 키보드(Enter)로 누름 */
    });
  });
})();
