/* films 시안 C — 목록 줄을 올리거나 Tab으로 가면 오른쪽 고정 액자의 포스터를 즉시 바꾼다 (명세 5-2·5-3). 고르면 js/로 옮긴다.
   - 세 구획 공통 액자 하나. 그 줄은 .is-on(바탕색) — 마우스가 목록을 떠나도 마지막 줄·포스터 유지
   - 처음 = 첫 구획 첫 줄. 포스터 없는 작품은 제목 글자 칸, 가로 포스터(T.A.N.K 2)는 액자도 16:9
   - ≤768은 액자가 없음(CSS) — 파일은 <picture>로 받지 않음. JS가 없으면 액자는 첫 작품 고정 */
(function () {
  "use strict";
  var frame = document.getElementById("frame");
  if (!frame) return;
  var root = document.documentElement.getAttribute("data-root") || "";
  var img = frame.querySelector(".frame-img");
  var none = frame.querySelector(".frame-none");
  var rows = document.querySelectorAll("a.row");
  var on = null;

  function show(a) {
    if (a === on) return;
    if (on) on.classList.remove("is-on");
    on = a;
    a.classList.add("is-on");
    var d = a.dataset;
    frame.classList.toggle("is-wide", !!d.wide);
    if (d.noposter) {
      none.querySelector(".pn-title").textContent = a.querySelector(".film-title").textContent;
      none.querySelector(".pn-ko").textContent = a.querySelector(".film-ko").textContent;
      none.hidden = false;
      img.hidden = true;
      return;
    }
    var base = root + "images/films/" + d.film;
    img.srcset = base + "-800.jpg 800w, " + base + ".jpg 1000w";
    img.src = base + "-800.jpg";
    img.hidden = false;
    none.hidden = true;
  }

  Array.prototype.forEach.call(rows, function (a) {
    a.addEventListener("mouseenter", function () { show(a); });
    a.addEventListener("focus", function () { show(a); });
  });
  if (rows.length) show(rows[0]);
})();
