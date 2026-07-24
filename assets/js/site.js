/* Shared site behaviour: theme toggle, mobile nav, demo tabs. No dependencies. */
(function () {
  "use strict";

  // ---- theme ---------------------------------------------------------------
  var root = document.documentElement;
  var stored = null;
  try { stored = localStorage.getItem("dsp-theme"); } catch (e) {}
  if (stored) root.setAttribute("data-theme", stored);

  function currentTheme() {
    var t = root.getAttribute("data-theme");
    if (t) return t;
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }

  function wire() {
    var toggle = document.querySelector("[data-theme-toggle]");
    if (toggle) {
      var paint = function () {
        toggle.textContent = currentTheme() === "dark" ? "☀️" : "\u{1F319}";
        toggle.setAttribute("aria-label", currentTheme() === "dark" ? "Switch to light mode" : "Switch to dark mode");
      };
      paint();
      toggle.addEventListener("click", function () {
        var next = currentTheme() === "dark" ? "light" : "dark";
        root.setAttribute("data-theme", next);
        try { localStorage.setItem("dsp-theme", next); } catch (e) {}
        paint();
        window.dispatchEvent(new CustomEvent("themechange", { detail: next }));
      });
    }

    // ---- mobile nav --------------------------------------------------------
    var nav = document.querySelector(".nav");
    var burger = document.querySelector(".nav-toggle");
    if (nav && burger) {
      burger.addEventListener("click", function () {
        nav.classList.toggle("open");
        burger.setAttribute("aria-expanded", nav.classList.contains("open"));
      });
      nav.querySelectorAll(".nav-links a").forEach(function (a) {
        a.addEventListener("click", function () { nav.classList.remove("open"); });
      });
    }

    // ---- generic tab groups ------------------------------------------------
    document.querySelectorAll("[data-tabs]").forEach(function (group) {
      var btns = group.querySelectorAll(".demo-tabs button");
      var panels = document.querySelectorAll("[data-tab-panel]");
      btns.forEach(function (btn) {
        btn.addEventListener("click", function () {
          var id = btn.getAttribute("data-tab");
          btns.forEach(function (b) { b.classList.toggle("active", b === btn); });
          panels.forEach(function (p) {
            p.classList.toggle("active", p.getAttribute("data-tab-panel") === id);
          });
          if (window.DSPDemos && window.DSPDemos.activate) window.DSPDemos.activate(id);
          try { history.replaceState(null, "", "#" + id); } catch (e) {}
        });
      });
      // open from hash
      var hash = (location.hash || "").replace("#", "");
      var target = hash && group.querySelector('[data-tab="' + hash + '"]');
      (target || btns[0]).click();
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", wire);
  else wire();
})();
