/* app.js – web edition of "Lernen lernen": theme, navigation, search, citation previews, printing. */
(function () {
  "use strict";
  var doc = document.documentElement;

  /* ---------- Theme ---------- */
  var themeBtn = document.querySelector(".theme-toggle");
  function isDark() {
    var t = doc.dataset.theme;
    if (t) return t === "dark";
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  }
  function syncThemeLabel() { if (themeBtn) themeBtn.textContent = isDark() ? "Hell" : "Dunkel"; }
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var next = isDark() ? "light" : "dark";
      doc.dataset.theme = next;
      try { localStorage.setItem("ll-theme", next); } catch (e) {}
      syncThemeLabel();
    });
  }
  syncThemeLabel();

  /* ---------- Sidebar (mobile) ---------- */
  var navBtn = document.querySelector(".nav-toggle");
  function setNav(open) {
    document.body.classList.toggle("nav-open", open);
    if (navBtn) navBtn.setAttribute("aria-expanded", open ? "true" : "false");
  }
  if (navBtn) navBtn.addEventListener("click", function () { setNav(!document.body.classList.contains("nav-open")); });
  document.addEventListener("click", function (e) {
    if (!document.body.classList.contains("nav-open")) return;
    if (e.target.closest(".sidebar") && !e.target.closest("a")) return;
    if (e.target.closest(".nav-toggle")) return;
    setNav(false);
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") setNav(false); });

  /* ---------- Heading anchors + current section in sidebar ---------- */
  var heads = Array.prototype.slice.call(document.querySelectorAll(".chapter h2[id], .chapter h3[id]"));
  heads.forEach(function (h) {
    var a = document.createElement("a");
    a.className = "anchor"; a.href = "#" + h.id; a.textContent = "#";
    a.setAttribute("aria-label", "Link zu diesem Abschnitt");
    h.appendChild(a);
  });
  var secLinks = {};
  Array.prototype.forEach.call(document.querySelectorAll(".toc .sections a"), function (a) {
    secLinks[a.getAttribute("href").slice(1)] = a;
  });
  var h2s = heads.filter(function (h) { return h.tagName === "H2" && secLinks[h.id]; });
  if (h2s.length && "IntersectionObserver" in window) {
    var current = null;
    var obs = new IntersectionObserver(function () {
      var top = null;
      for (var i = 0; i < h2s.length; i++) {
        if (h2s[i].getBoundingClientRect().top < window.innerHeight * 0.3) top = h2s[i]; else break;
      }
      if (current) current.classList.remove("current");
      current = top ? secLinks[top.id] : null;
      if (current) current.classList.add("current");
    }, { rootMargin: "0px 0px -60% 0px", threshold: [0, 1] });
    h2s.forEach(function (h) { obs.observe(h); });
  }

  /* ---------- Search ---------- */
  var input = document.getElementById("search");
  var box = document.getElementById("search-results");
  var index = (window.BOOK_SEARCH || []).map(function (e) {
    return { t: e.t, c: e.c, u: e.u, x: e.x, nt: norm(e.t), nx: norm(e.x) };
  });
  function norm(s) {
    return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/ß/g, "ss");
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function snippet(e, terms) {
    var nx = e.nx, pos = -1;
    for (var i = 0; i < terms.length && pos < 0; i++) pos = nx.indexOf(terms[i]);
    if (pos < 0) return esc(e.x.slice(0, 140)) + (e.x.length > 140 ? " …" : "");
    var start = Math.max(0, pos - 60), end = Math.min(e.x.length, pos + 110);
    var s = esc(e.x.slice(start, end));
    terms.forEach(function (t) {
      if (t.length < 2) return;
      var re = new RegExp("(" + t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "gi");
      s = s.replace(re, "<mark>$1</mark>");
    });
    return (start > 0 ? "… " : "") + s + (end < e.x.length ? " …" : "");
  }
  var selected = -1;
  function render(q) {
    var terms = norm(q).split(/\s+/).filter(Boolean);
    if (!terms.length) { box.hidden = true; box.innerHTML = ""; return; }
    var hits = [];
    index.forEach(function (e) {
      var score = 0;
      for (var i = 0; i < terms.length; i++) {
        var t = terms[i];
        var inT = e.nt.indexOf(t) >= 0, inX = e.nx.indexOf(t) >= 0;
        if (!inT && !inX) return;
        score += (inT ? 10 : 0) + (inX ? Math.min(5, e.nx.split(t).length - 1) : 0);
      }
      hits.push({ e: e, s: score });
    });
    hits.sort(function (a, b) { return b.s - a.s; });
    hits = hits.slice(0, 12);
    selected = -1;
    if (!hits.length) {
      box.innerHTML = '<div class="r-empty">Nichts gefunden.</div>';
    } else {
      box.innerHTML = hits.map(function (h, i) {
        return '<a role="option" id="sr-' + i + '" href="' + h.e.u + '"><span class="r-chapter">' + esc(h.e.c) +
          '</span><span class="r-title">' + esc(h.e.t) + '</span><span class="r-snippet">' + snippet(h.e, terms) + "</span></a>";
      }).join("");
    }
    box.hidden = false;
  }
  if (input && box) {
    var timer;
    input.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(function () { render(input.value); }, 80); });
    input.addEventListener("focus", function () { if (input.value) render(input.value); });
    input.addEventListener("keydown", function (e) {
      var items = box.querySelectorAll("a");
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        if (!items.length) return;
        selected = (selected + (e.key === "ArrowDown" ? 1 : -1) + items.length) % items.length;
        items.forEach(function (a, i) { a.setAttribute("aria-selected", i === selected ? "true" : "false"); });
        items[selected].scrollIntoView({ block: "nearest" });
      } else if (e.key === "Enter") {
        var target = items[selected >= 0 ? selected : 0];
        if (target) { e.preventDefault(); window.location.href = target.href; }
      } else if (e.key === "Escape") {
        box.hidden = true; input.blur();
      }
    });
    document.addEventListener("click", function (e) { if (!e.target.closest(".search")) box.hidden = true; });
    document.addEventListener("keydown", function (e) {
      if (e.key === "/" && document.activeElement !== input && !/input|textarea/i.test(document.activeElement.tagName)) {
        e.preventDefault(); input.focus();
      }
    });
  }

  /* ---------- Citation previews ---------- */
  var refs = window.BOOK_REFS || {};
  var pop = document.querySelector(".cite-pop");
  function showPop(a) {
    var id = (a.getAttribute("href") || "").split("#")[1];
    if (!id || !refs[id] || !pop) return;
    pop.textContent = refs[id];
    pop.hidden = false;
    var r = a.getBoundingClientRect();
    var left = Math.min(window.scrollX + r.left, window.scrollX + document.documentElement.clientWidth - pop.offsetWidth - 12);
    pop.style.left = Math.max(8, left) + "px";
    pop.style.top = (window.scrollY + r.bottom + 6) + "px";
  }
  function hidePop() { if (pop) pop.hidden = true; }
  Array.prototype.forEach.call(document.querySelectorAll('a[href*="#ref-"]'), function (a) {
    a.addEventListener("mouseenter", function () { showPop(a); });
    a.addEventListener("focus", function () { showPop(a); });
    a.addEventListener("mouseleave", hidePop);
    a.addEventListener("blur", hidePop);
  });

  /* ---------- Templates: print buttons ---------- */
  var vorlagen = document.querySelectorAll(".vorlage");
  Array.prototype.forEach.call(vorlagen, function (v) {
    var b = document.createElement("button");
    b.type = "button"; b.className = "print-button"; b.textContent = "Nur diese Vorlage drucken";
    b.addEventListener("click", function () {
      Array.prototype.forEach.call(vorlagen, function (o) { o.classList.toggle("print-skip", o !== v); });
      document.body.classList.add("print-vorlagen");
      window.print();
    });
    v.insertBefore(b, v.firstChild);
  });
  window.addEventListener("afterprint", function () {
    document.body.classList.remove("print-vorlagen");
    Array.prototype.forEach.call(vorlagen, function (o) { o.classList.remove("print-skip"); });
  });
})();
