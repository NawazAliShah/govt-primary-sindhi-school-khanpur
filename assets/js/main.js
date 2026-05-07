/* Govt Primary Sindhi School, Khanpur — main.js
   - Language switcher (en / ur / sd) with RTL support
   - Mobile nav toggle
   - Contact form (client-side, stores submission in localStorage)
   - Active nav highlighting
   No external dependencies. */

(function () {
  "use strict";

  var I18N = window.SCHOOL_I18N || {};
  var LANG_KEY = "gpss-lang";
  var DEFAULT_LANG = "en";
  var RTL_LANGS = ["ur", "sd"];

  function t(lang, key) {
    var dict = I18N[lang] || I18N[DEFAULT_LANG] || {};
    return Object.prototype.hasOwnProperty.call(dict, key)
      ? dict[key]
      : (I18N[DEFAULT_LANG] && I18N[DEFAULT_LANG][key]) || key;
  }

  function applyLang(lang) {
    if (!I18N[lang]) lang = DEFAULT_LANG;
    var rtl = RTL_LANGS.indexOf(lang) !== -1;
    document.documentElement.setAttribute("lang", lang);
    document.documentElement.setAttribute("dir", rtl ? "rtl" : "ltr");
    document.body.setAttribute("dir", rtl ? "rtl" : "ltr");

    var nodes = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < nodes.length; i++) {
      var n = nodes[i];
      var key = n.getAttribute("data-i18n");
      var val = t(lang, key);
      val = val.replace("{year}", new Date().getFullYear());
      n.textContent = val;
    }

    // Placeholders
    var phs = document.querySelectorAll("[data-i18n-placeholder]");
    for (var j = 0; j < phs.length; j++) {
      phs[j].setAttribute("placeholder", t(lang, phs[j].getAttribute("data-i18n-placeholder")));
    }

    // aria-labels
    var arias = document.querySelectorAll("[data-i18n-aria]");
    for (var k = 0; k < arias.length; k++) {
      arias[k].setAttribute("aria-label", t(lang, arias[k].getAttribute("data-i18n-aria")));
    }

    // Update title if data-i18n-title is present on <body>
    var pageTitleKey = document.body.getAttribute("data-page-title-key");
    if (pageTitleKey) {
      document.title = t(lang, pageTitleKey) + " — " + t(lang, "site.name");
    } else {
      document.title = t(lang, "site.name");
    }

    // Toggle pressed state on lang buttons
    var btns = document.querySelectorAll(".lang-switch button");
    for (var b = 0; b < btns.length; b++) {
      btns[b].setAttribute("aria-pressed", btns[b].getAttribute("data-lang") === lang ? "true" : "false");
    }

    try { localStorage.setItem(LANG_KEY, lang); } catch (e) {}
  }

  function initLanguageSwitch() {
    var btns = document.querySelectorAll(".lang-switch button");
    for (var i = 0; i < btns.length; i++) {
      btns[i].addEventListener("click", function (ev) {
        applyLang(ev.currentTarget.getAttribute("data-lang"));
      });
    }
    var saved = DEFAULT_LANG;
    try { saved = localStorage.getItem(LANG_KEY) || DEFAULT_LANG; } catch (e) {}
    applyLang(saved);
  }

  function initNav() {
    var toggle = document.querySelector(".nav-toggle");
    var nav = document.querySelector(".main-nav");
    if (!toggle || !nav) return;
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });

    // Mark active link
    var path = (location.pathname.split("/").pop() || "index.html").toLowerCase();
    var links = nav.querySelectorAll("a");
    for (var i = 0; i < links.length; i++) {
      var href = (links[i].getAttribute("href") || "").toLowerCase();
      if (href === path || (path === "" && href === "index.html")) {
        links[i].setAttribute("aria-current", "page");
      }
    }
  }

  function initContactForm() {
    var form = document.getElementById("contact-form");
    if (!form) return;
    var status = form.querySelector(".form-status");
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var data = {
        name: (form.elements.name.value || "").trim(),
        phone: (form.elements.phone.value || "").trim(),
        email: (form.elements.email.value || "").trim(),
        subject: (form.elements.subject.value || "").trim(),
        message: (form.elements.message.value || "").trim(),
        when: new Date().toISOString()
      };
      if (!data.name || !data.phone || !data.message) {
        status.className = "form-status err";
        status.textContent = t(currentLang(), "con.form.err");
        return;
      }
      try {
        var key = "gpss-contact-submissions";
        var arr = JSON.parse(localStorage.getItem(key) || "[]");
        arr.push(data);
        localStorage.setItem(key, JSON.stringify(arr));
      } catch (e) {}
      status.className = "form-status ok";
      status.textContent = t(currentLang(), "con.form.ok");
      form.reset();
    });
  }

  function currentLang() {
    try { return localStorage.getItem(LANG_KEY) || DEFAULT_LANG; } catch (e) { return DEFAULT_LANG; }
  }

  document.addEventListener("DOMContentLoaded", function () {
    initLanguageSwitch();
    initNav();
    initContactForm();
  });
})();
