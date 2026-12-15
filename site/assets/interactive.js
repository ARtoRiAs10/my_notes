/* my_notes interactive layer — fresh implementation of the behaviours
   analysed in LABML_ANALYSIS.md:
   1. Click a code identifier / maths symbol -> dim everything else
      ("lights-off"), glow every occurrence of that name; click again resets.
   2. Click a diagram -> fullscreen modal with zoom.
   3. Manual light/dark toggle (persisted), project search filter,
      copy-code buttons. */
(function () {
  "use strict";
  function collect(selector, keyFn) {
    var map = {};
    document.querySelectorAll(selector).forEach(function (n) {
      var k = keyFn(n);
      if (!k) return;
      (map[k] = map[k] || []).push(n);
    });
    return map;
  }
  function wire(map) {
    Object.keys(map).forEach(function (name) {
      map[name].forEach(function (node) {
        node.addEventListener("click", function (e) {
          e.preventDefault(); e.stopPropagation();
          var on = node.classList.contains("clicked");
          document.querySelectorAll(".clicked").forEach(function (n) { n.classList.remove("clicked"); });
          document.body.classList.remove("lights-off");
          if (!on) {
            map[name].forEach(function (n) { n.classList.add("clicked"); });
            document.body.classList.add("lights-off");
          }
        });
      });
    });
  }
  function initHighlighter() {
    wire(collect(".highlight .n, .highlight .nn, .highlight .nc, .highlight .nf",
      function (n) { return n.textContent.trim(); }));
    wire(collect(".coloredeq, [data-eq]", function (n) {
      return n.getAttribute("data-eq-name") || n.getAttribute("data-eq") || n.textContent.trim();
    }));
  }
  function initModal() {
    var modal = document.getElementById("modal");
    if (!modal) return;
    var img = modal.querySelector("img"), cap = modal.querySelector("p");
    document.querySelectorAll("div.docs img, p>img").forEach(function (im) {
      im.addEventListener("click", function () {
        img.src = im.src; cap.textContent = im.alt || "";
        modal.classList.add("open");
      });
    });
    modal.addEventListener("click", function () { modal.classList.remove("open"); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") modal.classList.remove("open");
    });
  }
  function initTheme() {
    var saved = localStorage.getItem("mynotes-theme");
    if (saved) document.body.setAttribute("data-theme", saved);
    var btn = document.getElementById("themeBtn");
    if (!btn) return;
    btn.addEventListener("click", function () {
      var cur = document.body.getAttribute("data-theme");
      var dark = window.matchMedia("(prefers-color-scheme: dark)").matches;
      var next = (cur === "light" || (!cur && dark)) ? "light" : "dark";
      if (cur === "dark") next = "light";
      document.body.setAttribute("data-theme", next);
      localStorage.setItem("mynotes-theme", next);
    });
  }
  function initSearch() {
    var q = document.getElementById("q");
    if (!q) return;
    q.addEventListener("input", function () {
      var v = q.value.toLowerCase();
      document.querySelectorAll("[data-search]").forEach(function (el) {
        el.style.display = el.getAttribute("data-search").includes(v) ? "" : "none";
      });
    });
  }
  function initCopy() {
    document.querySelectorAll(".code-head [data-copy]").forEach(function (b) {
      b.addEventListener("click", function () {
        var pre = b.closest(".code").querySelector("pre");
        if (!pre) return;
        navigator.clipboard && navigator.clipboard.writeText(pre.innerText.replace(/^\s*\d+\s+/gm, ""));
        b.textContent = "copied ✓";
        setTimeout(function () { b.textContent = "copy"; }, 1500);
      });
    });
  }
  function init() { initHighlighter(); initModal(); initTheme(); initSearch(); initCopy(); }
  if (document.readyState === "complete") init();
  else document.addEventListener("readystatechange", function () { if (document.readyState === "complete") init(); });
})();
