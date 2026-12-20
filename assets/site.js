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

  // Preview loops play only while on screen. Under reduced motion they stay on their poster frame, with
  // controls so the clip can still be played on purpose.
  var loops = document.querySelectorAll('video[data-loop]');
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (still || !('IntersectionObserver' in window)) {
    loops.forEach(function (v) { v.controls = true; v.preload = 'metadata'; });
    return;
  }
  var seen = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      var v = e.target;
      if (e.isIntersecting) {
        var p = v.play();
        if (p && p.catch) p.catch(function () { v.controls = true; });
      } else {
        v.pause();
      }
    });
  }, { threshold: 0.35 });
  loops.forEach(function (v) { seen.observe(v); });
})();
