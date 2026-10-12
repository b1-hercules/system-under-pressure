/* SYSTEM UNDER PRESSURE — client behaviour.
   Everything here is progressive enhancement: every page reads fine with JS off.
   State lives only in this browser's localStorage. Nothing is sent anywhere. */
(function () {
  'use strict';

  var TOTAL = parseInt(document.body.getAttribute('data-total') || '38', 10) || 38;
  var KEY_DONE = 'sup-done';
  var KEY_LANG = 'sup-lang';
  var KEY_LAST = 'sup-last';

  function store(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function load(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }

  function getDone() {
    try {
      var arr = JSON.parse(load(KEY_DONE) || '[]');
      return Array.isArray(arr) ? arr.filter(function (n) { return n >= 1 && n <= TOTAL; }) : [];
    } catch (e) { return []; }
  }
  function setDone(arr) { store(KEY_DONE, JSON.stringify(arr)); }

  var body = document.body;
  var lang = body.getAttribute('data-lang') || 'id';
  var session = parseInt(body.getAttribute('data-session') || '0', 10);

  // Remember the language the reader is on, so the root redirect honours it next visit.
  store(KEY_LANG, lang);

  // ── Math: typeset LaTeX spans with KaTeX (loaded only on pages with math) ──
  if (window.katex) {
    Array.prototype.forEach.call(document.querySelectorAll('.math'), function (el) {
      try {
        window.katex.render(el.textContent, el, {
          displayMode: el.classList.contains('math-display'),
          throwOnError: false, output: 'htmlAndMathml'
        });
      } catch (e) { /* leave the raw TeX visible */ }
    });
  }

  // ── Language switch: keep the reader at the same section ───────────────
  var sw = document.querySelector('.lang-switch');
  if (sw) {
    sw.addEventListener('click', function () {
      store(KEY_LANG, sw.getAttribute('data-lang-target'));
      // Section ids differ between languages, so carry the section *index* instead.
      var heads = Array.prototype.slice.call(document.querySelectorAll('.prose h2'));
      var idx = -1;
      for (var i = 0; i < heads.length; i++) {
        if (heads[i].getBoundingClientRect().top < 140) idx = i;
      }
      if (idx >= 0) sw.setAttribute('href', sw.getAttribute('href').split('#')[0] + '#s' + idx);
    });
  }
  // Arriving via "#sN" from the other language: jump to the N-th section.
  var m = /^#s(\d+)$/.exec(location.hash);
  if (m) {
    var target = document.querySelectorAll('.prose h2')[parseInt(m[1], 10)];
    if (target) {
      history.replaceState(null, '', '#' + target.id);
      target.scrollIntoView();
    }
  }

  // ── Session page ───────────────────────────────────────────────────────
  if (session) {
    store(KEY_LAST, String(session));

    var btn = document.querySelector('.mark-done');
    function paint() {
      var on = getDone().indexOf(session) !== -1;
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
      btn.textContent = btn.getAttribute(on ? 'data-label-on' : 'data-label-off');
    }
    if (btn) {
      paint();
      btn.addEventListener('click', function () {
        var d = getDone(), i = d.indexOf(session);
        if (i === -1) d.push(session); else d.splice(i, 1);
        setDone(d);
        paint();
      });
    }

    // Reading progress bar + active TOC entry, one rAF-throttled scroll handler.
    var bar = document.querySelector('.progress-bar span');
    var article = document.querySelector('.session');
    var links = Array.prototype.slice.call(document.querySelectorAll('.toc a'));
    var sections = links.map(function (a) {
      return document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)));
    });
    var ticking = false;

    function onScroll() {
      ticking = false;
      if (bar && article) {
        var r = article.getBoundingClientRect();
        var span = r.height - window.innerHeight;
        var p = span > 0 ? Math.min(1, Math.max(0, -r.top / span)) : 1;
        bar.style.width = (p * 100).toFixed(1) + '%';
      }
      var active = sections.length ? 0 : -1;
      for (var i = 0; i < sections.length; i++) {
        if (sections[i] && sections[i].getBoundingClientRect().top < 140) active = i;
      }
      links.forEach(function (a, i) {
        a.classList.toggle('is-active', i === active);
        if (i === active) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current');
      });
    }
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
    }, { passive: true });
    onScroll();
  }

  // ── Index page ─────────────────────────────────────────────────────────
  var cards = Array.prototype.slice.call(document.querySelectorAll('.card'));
  if (cards.length) {
    var done = getDone();
    var doneLabel = lang === 'en' ? '(done)' : '(selesai)';
    cards.forEach(function (c) {
      var n = parseInt(c.getAttribute('data-session'), 10);
      var isDone = done.indexOf(n) !== -1;
      c.classList.toggle('is-done', isDone);
      var sr = c.querySelector('.card-done-sr');
      if (sr) sr.textContent = isDone ? doneLabel : '';
    });

    var count = document.querySelector('.overall-count');
    var track = document.querySelector('.overall-track span');
    if (count) count.textContent = String(done.length);
    if (track) track.style.width = (done.length / TOTAL * 100).toFixed(1) + '%';
    var all = document.querySelector('.done-all');
    if (all) all.hidden = done.length !== TOTAL;

    // CTA: continue from the first unfinished session after the last one read.
    var cta = document.getElementById('cta-start');
    if (cta && done.length) {
      var last = parseInt(load(KEY_LAST) || '0', 10) || 1;
      var next = 0;
      for (var k = 0; k < TOTAL; k++) {
        var cand = ((last - 1 + k) % TOTAL) + 1;
        if (done.indexOf(cand) === -1) { next = cand; break; }
      }
      if (next) {
        cta.href = 'sesi-' + (next < 10 ? '0' : '') + next + '.html';
        var word = lang === 'en' ? 'Session' : 'Sesi';
        cta.textContent = cta.getAttribute('data-label-continue') + ' \u00b7 ' + word + ' ' + next;
      }
    }

    // Filter
    var input = document.getElementById('filter');
    var noMatch = document.querySelector('.no-match');
    var levels = Array.prototype.slice.call(document.querySelectorAll('.level'));
    if (input) {
      input.addEventListener('input', function () {
        var q = input.value.trim().toLowerCase();
        var shown = 0;
        cards.forEach(function (c) {
          var hit = !q || c.getAttribute('data-search').indexOf(q) !== -1;
          c.hidden = !hit;
          if (hit) shown++;
        });
        levels.forEach(function (lv) {
          lv.hidden = !lv.querySelector('.card:not([hidden])');
        });
        if (noMatch) noMatch.hidden = shown !== 0;
      });
    }
  }
})();
