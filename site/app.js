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
  });

  // Menu on small screens
  var menu = $(".menu");
  function setMenu(open) {
    document.body.classList.toggle("menu-open", open);
    menu.setAttribute("aria-expanded", String(open));
    $("#content").inert = open;
    $(".foot").inert = open;
  }
  matchMedia("(min-width: 961px)").addEventListener("change", function (e) { if (e.matches) setMenu(false); });
  menu.addEventListener("click", function () { setMenu(menu.getAttribute("aria-expanded") !== "true"); });
  $("#site-pages").addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && document.body.classList.contains("menu-open")) { setMenu(false); menu.focus(); }
  });
  var here = $('.side [aria-current="page"]');
  if (here) { var side = $("#site-pages"); side.scrollTop = here.offsetTop - side.clientHeight / 2; }

  // Progress, kept in this browser only
  var done = store.get("csr-done", {});
  var track = store.get("csr-track", "");
  var steps = $$(".side a[data-page]").map(function (a) {
    return { page: a.dataset.page, tracks: (a.dataset.tracks || "").split(" ").filter(Boolean), href: a.getAttribute("href"), title: $("span", a).textContent };
  });
  var choose = { title: "Choose your track", href: root + "index.html#tracks" };
  // Everyone takes the shared modules. Track modules count once you've picked that track.
  function mine(s) { return !s.tracks.length || s.tracks.indexOf(track) >= 0; }
  function after(list) {
    for (var i = 0; i < list.length; i++) {
      if (list[i].tracks.length && !track) return choose;
      if (mine(list[i]) && !done[list[i].page]) return list[i];
    }
  }
  function paint() {
    var plan = steps.filter(mine);
    var n = plan.filter(function (s) { return done[s.page]; }).length;
    $$("a[data-page]").forEach(function (a) {
      var on = !!done[a.dataset.page];
      var extra = !!track && !!a.dataset.tracks && a.dataset.tracks.split(" ").indexOf(track) < 0;
      a.classList.toggle("is-done", on);
      a.classList.toggle("extra", extra);
      var mark = $(".tickmark", a);
      mark.setAttribute("role", "img");
      mark.setAttribute("aria-label", on ? "Finished" : extra ? "Not in your track" : "Not finished");
    });
    $$(".progress").forEach(function (box) {
      $(".count", box).textContent = n + " of " + plan.length;
      $("i > span", box).style.transform = "scaleX(" + n / plan.length + ")";
    });
    $$(".pick").forEach(function (b) {
      var on = b.dataset.track === track;
      b.setAttribute("aria-pressed", String(on));
      b.textContent = on ? "Your track" : "Choose";
    });
    $$("[data-undo]").forEach(function (b) { b.hidden = !done[b.dataset.undo]; });
    $$("[data-finish]").forEach(function (a) {
      a.firstChild.textContent = done[a.dataset.finish] ? "Continue" : "Complete and continue";
      var at = steps.map(function (s) { return s.page; }).indexOf(a.dataset.finish);
      if (steps[at].tracks.length && !track) return;
      var next = after(steps.slice(at + 1));
      if (!next) return;
      a.href = next.href;
      $(".after").textContent = "Next: " + next.title;
    });
    $$("details.part").forEach(function (d) {
      var all = $$("a[data-page]:not(.extra)", d), ready = all.filter(function (a) { return done[a.dataset.page]; }).length;
      var facts = $("summary small", d);
      facts.dataset.text = facts.dataset.text || facts.textContent;
      d.classList.toggle("started", ready > 0);
      facts.textContent = ready ? ready + " of " + all.length + " finished" : facts.dataset.text;
    });
    // Course page: the big button always goes to the next thing to do
    var go = $(".continue");
    if (!go || !n) return;
    var next = after(steps) || { title: "You finished the course", href: "PROJECTS.html", end: true };
    $(".upnext small", go.parentNode).textContent = next.end ? "All done" : "Up next";
    $(".upnext b", go.parentNode).textContent = next.title;
    go.firstChild.textContent = next.end ? "See the projects" : "Continue";
    go.href = next.href;
    return next;
  }
  $$("[data-finish]").forEach(function (a) {
    a.addEventListener("click", function () { done[a.dataset.finish] = 1; store.set("csr-done", done); paint(); });
  });
  $$("[data-undo]").forEach(function (b) {
    b.addEventListener("click", function () {
      delete done[b.dataset.undo];
      store.set("csr-done", done);
      paint();
      $("[data-finish]").focus();
    });
  });
  $$(".pick").forEach(function (b) {
    b.addEventListener("click", function () {
      track = track === b.dataset.track ? "" : b.dataset.track;
      store.set("csr-track", track);
      paint();
    });
  });
  var upNext = paint();
  if (upNext) $$("details.part").forEach(function (d) {
    d.open = $$("a[data-page]", d).some(function (a) { return a.dataset.page === upNext.page; });
  });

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
      if (e.key === "Home" || e.key === "End") { e.preventDefault(); pick(e.key === "Home" ? 0 : tabs.length - 1, true); }
    });
  });

  // Search
  var dialog = $("dialog.search"), input = $("#search-input"), list = $("#search-results"), status = $("#search-status"), index = null;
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
    status.textContent = text;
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
    status.textContent = Math.min(hits.length, 12) + (hits.length === 1 ? " result" : " results");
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
})();
