// Theme toggle and preview loops. The theme itself is set before first paint by the inline snippet in each
// page's <head>.
(function () {
  var root = document.documentElement;
  var button = document.getElementById('theme');
  function label() {
    var dark = root.dataset.theme === 'dark';
    button.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
    button.title = button.getAttribute('aria-label');
  }
  if (button) {
    label();
    button.addEventListener('click', function () {
      var next = root.dataset.theme === 'dark' ? 'light' : 'dark';
      root.dataset.theme = next;
      try { localStorage.setItem('theme', next); } catch (e) { /* storage blocked: theme lasts this visit */ }
      label();
    });
  }

  var copy = document.getElementById('copy-email');
  if (copy) {
    copy.addEventListener('click', function () {
      navigator.clipboard.writeText(copy.dataset.copy).then(function () {
        copy.classList.add('done');
        setTimeout(function () { copy.classList.remove('done'); }, 1500);
      });
    });
  }

  // Mark the section being read in the top bar. #earlier counts as Work.
  var links = document.querySelectorAll('.bar nav a');
  var spots = ['research', 'work', 'earlier', 'skills', 'experience', 'credentials']
    .map(function (id) { return document.getElementById(id); }).filter(Boolean);
  function mark() {
    var line = document.querySelector('.bar').offsetHeight + 60;
    var here = '';
    spots.forEach(function (s) { if (s.getBoundingClientRect().top <= line) here = s.id; });
    if (window.innerHeight + window.scrollY >= document.body.scrollHeight - 2) here = 'credentials';
    if (here === 'earlier') here = 'work';
    links.forEach(function (a) {
      var on = a.hash === '#' + here;
      if (on === a.hasAttribute('aria-current')) return;
      if (!on) { a.removeAttribute('aria-current'); return; }
      a.setAttribute('aria-current', 'location');
      var nav = a.parentNode; // keep the marked link visible in the phone's scrolling row
      nav.scrollLeft = a.offsetLeft - nav.offsetLeft - (nav.clientWidth - a.offsetWidth) / 2;
    });
  }
  if (spots.length) {
    window.addEventListener('scroll', mark, { passive: true });
    mark();
  }

  // Preview loops autoplay, muted, with no controls, for every visitor (his call, 20 Dec 2026: a still poster
  // read as a broken page, including on Windows with animations turned off). Off screen they pause; a click or
  // tap pauses or resumes one, and a clip paused that way stays paused.
  var loops = document.querySelectorAll('video[data-loop]');
  loops.forEach(function (v) {
    v.removeAttribute('controls');
    v.muted = true;
    var p0 = v.play(); if (p0 && p0.catch) p0.catch(function () {});
    v.addEventListener('click', function () {
      if (v.paused) { v.dataset.held = ''; v.play(); } else { v.dataset.held = '1'; v.pause(); }
    });
  });
  if (!('IntersectionObserver' in window)) return;
  var seen = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      var v = e.target;
      if (e.isIntersecting) { if (v.dataset.held === '1') return; var p = v.play(); if (p && p.catch) p.catch(function () {}); } else { v.pause(); }
    });
  }, { threshold: 0.2 });
  loops.forEach(function (v) { seen.observe(v); });
})();
