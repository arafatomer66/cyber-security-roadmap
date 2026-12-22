(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var root = document.body.dataset.root;
  var store = {
    get: function (k, d) { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };

  // Theme
  $(".theme").addEventListener("click", function () {
    var next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
    document.documentElement.dataset.theme = next;
    try { localStorage.setItem("theme", next); } catch (e) {}
    if ($(".mermaid")) location.reload();
  });

  // Menu on small screens
  var menu = $(".menu");
  function setMenu(open) {
    document.body.classList.toggle("menu-open", open);
    menu.setAttribute("aria-expanded", String(open));
  }
  menu.addEventListener("click", function () { setMenu(menu.getAttribute("aria-expanded") !== "true"); });
  $("#side").addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && document.body.classList.contains("menu-open")) { setMenu(false); menu.focus(); }
  });
  var here = $('.side [aria-current="page"]');
  if (here) { var side = $("#side"); side.scrollTop = here.offsetTop - side.clientHeight / 2; }

  // Progress, kept in this browser only
  var done = store.get("csr-done", {});
  var trackable = $$(".side a[data-page]").map(function (a) { return a.dataset.page; })
    .filter(function (p) { return /^(guide\/|labs\/\d)/.test(p); });
  function paint() {
    $$("a[data-page]").forEach(function (a) { a.classList.toggle("is-done", !!done[a.dataset.page]); });
    var n = trackable.filter(function (p) { return done[p]; }).length;
    var box = $(".progress");
    box.hidden = n === 0;
    $("b", box).textContent = n + " of " + trackable.length;
    $("span", box).style.transform = "scaleX(" + n / trackable.length + ")";
    $$("[data-done]").forEach(function (b) {
      var on = !!done[b.dataset.done];
      b.setAttribute("aria-pressed", String(on));
      $("span", b).textContent = on ? "Done" : "Mark as done";
    });
    var resume = $(".resume");
    if (resume && n) {
      var next = trackable.filter(function (p) { return !done[p] && p.indexOf("guide/") === 0; })[0];
      var link = next && $('.side a[data-page="' + next + '"]');
      if (link) {
        resume.hidden = false;
        resume.textContent = "Welcome back. Next up: ";
        var a = document.createElement("a");
        a.href = link.getAttribute("href");
        a.textContent = link.textContent;
        resume.appendChild(a);
      }
    }
  }
  $$("[data-done]").forEach(function (b) {
    b.addEventListener("click", function () {
      if (done[b.dataset.done]) delete done[b.dataset.done]; else done[b.dataset.done] = 1;
      store.set("csr-done", done);
      paint();
    });
  });
  paint();

  // Tick boxes for "Do this" lists
  var key = "csr-todo:" + location.pathname.replace(/index\.html$/, "");
  var ticks = store.get(key, {});
  $$(".todo > li, li.box").forEach(function (li, i) {
    var label = document.createElement("label"), input = document.createElement("input");
    input.type = "checkbox";
    input.checked = !!ticks[i];
    input.setAttribute("aria-label", "Done: " + li.textContent.trim().slice(0, 80));
    input.addEventListener("change", function () {
      if (input.checked) ticks[i] = 1; else delete ticks[i];
      store.set(key, ticks);
    });
    label.appendChild(input);
    li.classList.add("tick");
    li.insertBefore(label, li.firstChild);
  });

  // Copy buttons
  $$(".code").forEach(function (box) {
    var b = document.createElement("button");
    b.className = "copy";
    b.type = "button";
    b.setAttribute("aria-label", "Copy code");
    b.appendChild($("#copyicons").content.cloneNode(true));
    b.addEventListener("click", function () {
      navigator.clipboard.writeText($("pre", box).textContent.replace(/\n$/, "")).then(function () {
        b.classList.add("ok");
        b.setAttribute("aria-label", "Copied");
        setTimeout(function () { b.classList.remove("ok"); b.setAttribute("aria-label", "Copy code"); }, 1600);
      });
    });
    box.appendChild(b);
  });

  // Highlight where you are in "On this page"
  var links = $$(".toc a");
  if (links.length && "IntersectionObserver" in window) {
    var seen = {};
    var heads = links.map(function (a) { return document.getElementById(decodeURIComponent(a.hash.slice(1))); });
    var mark = function () {
      var current = -1;
      heads.forEach(function (h, i) { if (h && (seen[i] || h.getBoundingClientRect().top < 140)) { if (h.getBoundingClientRect().top < 140 || current < 0) current = i; } });
      links.forEach(function (a, i) { a.classList.toggle("on", i === current); });
    };
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { seen[heads.indexOf(e.target)] = e.isIntersecting; });
      mark();
    }, { rootMargin: "-80px 0px -60% 0px", threshold: [0, 1] });
    heads.forEach(function (h) { if (h) io.observe(h); });
  }

  // Route picker
  var tabs = $$('[role="tab"]');
  function pick(i, focus) {
    tabs.forEach(function (t, n) {
      t.setAttribute("aria-selected", String(n === i));
      t.tabIndex = n === i ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = n !== i;
    });
    if (focus) tabs[i].focus();
  }
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { pick(i); });
    t.addEventListener("keydown", function (e) {
      var step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (step) { e.preventDefault(); pick((i + step + tabs.length) % tabs.length, true); }
    });
  });

  // Search
  var dialog = $("dialog.search"), input = $("#q"), list = $("#results"), index = null;
  function openSearch() {
    if (dialog.open) return;
    dialog.showModal();
    input.select();
    if (!index) {
      fetch(root + "assets/search.json").then(function (r) { return r.json(); })
        .then(function (rows) { index = rows; run(); })
        .catch(function () { message("Search couldn't load. Check your connection and try again."); });
    }
  }
  function message(text) {
    list.textContent = "";
    var li = document.createElement("li");
    li.className = "note";
    li.textContent = text;
    list.appendChild(li);
  }
  function run() {
    var words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    if (!words.length) return message("Type a word. Use the arrow keys to move through results.");
    if (!index) return message("Loading...");
    var hits = [];
    index.forEach(function (r) {
      var page = r[0].toLowerCase(), head = r[1].toLowerCase(), text = r[3].toLowerCase(), score = 0;
      for (var i = 0; i < words.length; i++) {
        var w = words[i];
        var s = (head.indexOf(w) >= 0 ? 6 : 0) + (page.indexOf(w) >= 0 ? (r[1] ? 2 : 8) : 0) + (text.indexOf(w) >= 0 ? 1 : 0);
        if (!s) return;
        score += s;
      }
      hits.push([score, r]);
    });
    hits.sort(function (a, b) { return b[0] - a[0]; });
    if (!hits.length) return message("Nothing found. Try a shorter word.");
    list.textContent = "";
    hits.slice(0, 12).forEach(function (h) {
      var r = h[1], li = document.createElement("li"), a = document.createElement("a");
      var b = document.createElement("b"), s = document.createElement("small"), p = document.createElement("span");
      b.textContent = r[1] || r[0];
      s.textContent = r[1] ? r[0] : "Page";
      var at = Math.max(0, r[3].toLowerCase().indexOf(words[0]) - 40);
      p.textContent = (at ? "..." : "") + r[3].slice(at, at + 130);
      a.href = root + r[2];
      a.appendChild(b); a.appendChild(s); a.appendChild(p);
      a.addEventListener("click", function () { dialog.close(); });
      li.appendChild(a);
      list.appendChild(li);
    });
  }
  $(".searchbtn").addEventListener("click", openSearch);
  input.addEventListener("input", run);
  dialog.addEventListener("click", function (e) { if (e.target === dialog) dialog.close(); });
  dialog.addEventListener("keydown", function (e) {
    var items = $$("a", list), at = items.indexOf(document.activeElement);
    if (e.key === "ArrowDown" && items.length) { e.preventDefault(); items[Math.min(at + 1, items.length - 1)].focus(); }
    if (e.key === "ArrowUp" && at >= 0) { e.preventDefault(); (at ? items[at - 1] : input).focus(); }
    if (e.key === "Enter" && document.activeElement === input) { e.preventDefault(); if (items[0]) items[0].click(); }
  });
  document.addEventListener("keydown", function (e) {
    var typing = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName);
    if ((e.key === "/" && !typing && !e.metaKey && !e.ctrlKey) || (e.key.toLowerCase() === "k" && (e.metaKey || e.ctrlKey))) {
      e.preventDefault();
      openSearch();
    }
  });

  // Diagrams, loaded only on pages that have one
  if ($(".mermaid")) {
    import("https://cdn.jsdelivr.net/npm/mermaid@11.4.1/dist/mermaid.esm.min.mjs").then(function (m) {
      m.default.initialize({
        startOnLoad: false, securityLevel: "strict",
        theme: document.documentElement.dataset.theme === "dark" ? "dark" : "neutral",
        fontFamily: "Geist, sans-serif"
      });
      return m.default.run();
    }).catch(function () {});
  }
})();
