/* 공용 팝업 플레이어 (F-P3) — <dialog> + 클릭할 때만 youtube-nocookie iframe(닫거나 넘기면 제거 = 소리 정지)
   지금은 films.html만 쓴다. mcglobal.html은 같은 동작을 js/mcglobal.js 안에 따로 가지고 있고(사용자 12-01: mcglobal은 그대로),
   나중에 mcglobal을 이 파일로 옮기는 작업이 남아 있다(docs/STATUS.md 다음 할 일).
   버튼 마크업 = partials/player-controls.html, 뼈대 CSS = css/player.css.

   사용:  var p = MCPlayer({
            dialog, media,                // <dialog>, 영상·이미지 자리
            list: function () {…},        // 이전/다음 이동 순서(항목 배열)
            mediaOf: function (item) {…}, // → {youtube, start, title} 또는 {image: {src, srcset, sizes, alt}}
            render: function (item) {…},  // 페이지가 정보 영역을 채움
            hashOf: function (item) {…}   // (선택) 열 때 주소를 #값으로(방문 기록 없음), 닫으면 원래 주소
          });
          p.open(item, 누른요소, 키보드로열었나);
          마우스·터치로 열면 <dialog tabindex="-1"> 자체에 초점(✕에 포커스 링이 뜨지 않게), 키보드로 열면 첫 버튼(✕)에 초점.

   자동 재생 보장(2026-12-02, 사용자 요청: 열 때·‹ ›로 넘길 때 바로 재생)
   - iframe은 autoplay=1 + enablejsapi=1. YouTube IFrame API(https://www.youtube.com/iframe_api)는 영상 팝업을 처음 열 때만 불러온다
     (페이지를 처음 열 때 YouTube 요청 0개).
   - API가 준비되면 playVideo(). PLAY_WAIT ms 안에 재생(1)·버퍼링(3)이 아니면 브라우저가 소리 있는 자동 재생을 막은 것으로 보고
     음소거 후 다시 재생 + 영상 아래에 "Sound on" 버튼(.p-unmute)을 보인다. 누르면 소리 켬.
   - 상태는 <dialog data-yt-state="…" data-yt-muted="0|1">로도 남긴다(tools/check.py --autoplay-test가 읽음).
   - API를 못 불러와도(차단·오프라인) autoplay=1 기본 동작은 그대로. */
(function () {
  "use strict";

  var PLAY_WAIT = 1200;
  var apiWaiters = null;          /* null = 아직 안 불러옴, 배열 = 불러오는 중, true = 준비됨 */

  function withApi(fn) {
    if (apiWaiters === true) return fn();
    if (apiWaiters) return apiWaiters.push(fn);
    apiWaiters = [fn];
    var prev = window.onYouTubeIframeAPIReady;
    window.onYouTubeIframeAPIReady = function () {
      if (prev) prev();
      var w = apiWaiters;
      apiWaiters = true;
      w.forEach(function (f) { f(); });
    };
    var s = document.createElement("script");
    s.src = "https://www.youtube.com/iframe_api";
    s.async = true;
    document.head.appendChild(s);
  }

  window.MCPlayer = function (o) {
    var dlg = o.dialog, media = o.media, cur = null, opener = null, savedHash = null;
    var desktop = matchMedia("(min-width: 769px)");
    var yt = null, frame = null, timer = 0, poll = 0;

    /* "Sound on" 버튼: 영상 바로 아래(플레이어 위가 아니라 정보 영역 쪽). 음소거로 재생될 때만 보임 */
    var unmute = document.createElement("button");
    unmute.type = "button";
    unmute.className = "p-unmute";
    unmute.hidden = true;
    unmute.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/></svg><span>Sound on</span>';
    media.insertAdjacentElement("afterend", unmute);
    unmute.addEventListener("click", function () {
      if (yt && yt.unMute) { yt.unMute(); yt.setVolume(100); yt.playVideo(); }
      setMuted(false);
    });

    function setState(s) { if (s === null) delete dlg.dataset.ytState; else dlg.dataset.ytState = s; }
    function setMuted(m) {
      unmute.hidden = !m;
      if (m === null) delete dlg.dataset.ytMuted; else dlg.dataset.ytMuted = m ? "1" : "0";
      clearInterval(poll);
      if (m) poll = setInterval(function () {    /* YouTube 화면 안에서 소리를 켜도 버튼을 숨김 */
        if (yt && yt.isMuted && !yt.isMuted()) setMuted(false);
      }, 500);
    }

    var slideTimer = null;
    var SLIDE_MS = 4500;                         /* 스틸 한 장 머무는 시간(크로스디졸브 1.5초는 CSS) */

    /* 스틸 슬라이드쇼(사용자 12-02): 영상 없는 작품. 다음 장을 미리 불러 둔 뒤 크로스디졸브 */
    function playStills(m) {
      var box = document.createElement("div");
      box.className = "p-stills";
      box.setAttribute("role", "img");
      box.setAttribute("aria-label", m.title);
      var imgs = m.stills.map(function (src, i) {
        var img = document.createElement("img");
        img.alt = "";
        img.decoding = "async";
        if (i < 2) img.src = src; else img.dataset.src = src;
        box.appendChild(img);
        return img;
      });
      imgs[0].className = "on";
      media.appendChild(box);
      var i = 0;
      slideTimer = setInterval(function () {
        var next = (i + 1) % imgs.length, after = imgs[(next + 1) % imgs.length];
        if (after.dataset.src) { after.src = after.dataset.src; delete after.dataset.src; }
        imgs[i].className = "";
        imgs[next].className = "on";
        i = next;
      }, SLIDE_MS);
    }

    function stopYT() {                          /* iframe을 지우기 전·후 정리(소리 정지는 iframe 제거로) */
      clearInterval(slideTimer);
      slideTimer = null;
      clearTimeout(timer);
      clearInterval(poll);
      yt = null;
      frame = null;
      setState(null);
      setMuted(null);
    }

    /* 자동 자막 끄기(사용자 12-02): cc_load_policy=0 + 자막 모듈 해제. 시청자가 CC 버튼으로 다시 켤 수는 있음 */
    function captionsOff(p) {
      try { p.unloadModule("captions"); p.unloadModule("cc"); } catch (e) { /* 모듈 없음 */ }
    }

    function attachYT(f) {
      withApi(function () { setTimeout(function () {   /* 팝업이 보인 뒤에 연결(닫힌 dialog 안 iframe에 붙이면 onReady가 안 옴) */
        if (f !== frame || !f.isConnected) return;   /* 그새 닫거나 넘김 */
        var p = new YT.Player(f, {
          events: {
            onReady: function () {
              if (f !== frame) return;
              yt = p;
              captionsOff(p);
              setState(String(p.getPlayerState()));   /* autoplay=1로 이미 재생 중이면 상태 변화 이벤트가 안 옴 → 지금 상태를 직접 읽음 */
              p.playVideo();
              timer = setTimeout(function () {
                if (f !== frame) return;
                var st = p.getPlayerState();
                setState(String(st));
                if (st !== 1 && st !== 3) {           /* 소리 있는 자동 재생이 막힘 → 음소거로 재생 */
                  p.mute();
                  p.playVideo();
                  setMuted(true);
                } else {
                  setMuted(p.isMuted());
                }
              }, PLAY_WAIT);
            },
            onStateChange: function (e) {
              if (e.data === 1) captionsOff(p);   /* 재생 시작 때 자막 모듈이 다시 붙는 경우 대비 */
              if (f === frame) setState(String(e.data));
            }
          }
        });
      }, 0); });
    }

    function fillMedia(item) {
      stopYT();
      media.textContent = "";
      var m = o.mediaOf(item);
      if (m.youtube) {
        var f = document.createElement("iframe");
        f.src = "https://www.youtube-nocookie.com/embed/" + m.youtube + "?autoplay=1&rel=0&playsinline=1&cc_load_policy=0&enablejsapi=1&origin=" +
                encodeURIComponent(location.origin) + (m.start ? "&start=" + m.start : "");
        f.title = m.title;
        f.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture";
        f.allowFullscreen = true;
        media.appendChild(f);
        frame = f;
        setState("loading");
        attachYT(f);
      } else if (m.stills) {
        playStills(m);
      } else if (m.image) {
        var img = document.createElement("img");
        img.src = m.image.src;
        if (m.image.srcset) { img.srcset = m.image.srcset; img.sizes = m.image.sizes || "100vw"; }
        img.alt = m.image.alt || "";
        media.appendChild(img);
      }
    }

    function show(item) {
      cur = item;
      fillMedia(item);
      o.render(item);
      dlg.scrollTop = 0;                         /* 작품을 바꾸면 맨 위부터 */
      if (o.hashOf) history.replaceState(null, "", "#" + o.hashOf(item));
    }

    function step(n) {
      var l = o.list();
      show(l[(l.indexOf(cur) + n + l.length) % l.length]);
    }

    function open(item, from, keyboard) {
      opener = from || null;
      if (o.hashOf && !dlg.open) savedHash = location.hash;
      show(item);
      if (!dlg.open) {
        dlg.showModal();
        if (!keyboard && dlg.hasAttribute("tabindex")) dlg.focus();
      }
    }

    dlg.querySelector(".p-close").addEventListener("click", function () { dlg.close(); });
    dlg.querySelector(".p-prev").addEventListener("click", function () { step(-1); });
    dlg.querySelector(".p-next").addEventListener("click", function () { step(1); });
    dlg.addEventListener("click", function (e) {   /* 빈 곳 클릭 닫기는 데스크톱만(휴대폰은 실수로 닫히지 않게) */
      if (e.target === dlg && desktop.matches) dlg.close();
    });
    dlg.addEventListener("keydown", function (e) {
      if (e.altKey || e.ctrlKey || e.metaKey) return;
      if (e.key === "ArrowLeft") { e.preventDefault(); step(-1); }
      if (e.key === "ArrowRight") { e.preventDefault(); step(1); }
    });
    dlg.addEventListener("close", function () {
      if (dlg.open) return;                       /* 닫자마자 다시 연 경우(close 이벤트가 늦게 도착) */
      stopYT();
      media.textContent = "";                     /* iframe 제거 = 소리 정지 */
      if (o.hashOf) history.replaceState(null, "", location.pathname + location.search + (savedHash || ""));
      if (o.onClose) o.onClose(cur);
      if (opener) opener.focus();
    });

    return { open: open, step: step, current: function () { return cur; } };
  };
})();
