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

  // Preview loops autoplay with no controls. Off screen they pause; under reduced motion they stay on their
  // poster frame, and a click or tap plays or pauses one on purpose.
  var loops = document.querySelectorAll('video[data-loop]');
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  loops.forEach(function (v) {
    v.removeAttribute('controls');
    v.addEventListener('click', function () { if (v.paused) { v.play(); } else { v.pause(); } });
  });
  if (still) {
    loops.forEach(function (v) { v.autoplay = false; v.pause(); v.preload = 'metadata'; });
    return;
  }
  if (!('IntersectionObserver' in window)) return;
  var seen = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      var v = e.target;
      if (e.isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else { v.pause(); }
    });
  }, { threshold: 0.2 });
  loops.forEach(function (v) { seen.observe(v); });
})();
