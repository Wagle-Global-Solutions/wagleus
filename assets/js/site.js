// Header rule on scroll, current year, and system drawings that draw themselves in when seen.
(function () {
  var h = document.getElementById('header');
  var onScroll = function () { h.classList.toggle('is-scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  document.querySelectorAll('[data-year]').forEach(function (n) { n.textContent = new Date().getFullYear(); });

  var figs = document.querySelectorAll('[data-draw]');
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) {
    figs.forEach(function (f) { f.classList.add('on'); });
    return;
  }
  document.documentElement.classList.add('draws');
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('on'); io.unobserve(en.target); } });
  }, { threshold: 0.25 });
  figs.forEach(function (f) { io.observe(f); });
})();
