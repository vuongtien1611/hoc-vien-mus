/* Hiệu ứng xuất hiện khi cuộn và parallax nhẹ */
(() => {
  'use strict';
  const { $$, reducedMotion } = window.MUS;

  /* So le cho các phần tử con */
  $$('[data-stagger]').forEach((group) => {
    const step = Number(group.dataset.stagger) || 110;
    Array.from(group.children).forEach((child, i) => {
      if (!child.hasAttribute('data-reveal')) child.setAttribute('data-reveal', '');
      child.style.setProperty('--delay', `${Math.min(i, 5) * step}ms`);
    });
  });

  const targets = $$('[data-reveal]');
  const show = (el) => el.classList.add('is-in');

  if (reducedMotion.matches || !('IntersectionObserver' in window)) {
    targets.forEach(show);
  } else {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        /* phần tử đã bị cuộn qua cũng được hiển thị */
        if (!e.isIntersecting && e.boundingClientRect.top > 0) return;
        show(e.target);
        io.unobserve(e.target);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.01 });
    targets.forEach((el) => io.observe(el));
    window.addEventListener('beforeprint', () => targets.forEach(show));
  }

  /* Parallax nhẹ cho banner trên màn hình lớn */
  const layers = $$('[data-parallax]');
  const wide = window.matchMedia('(min-width: 1024px)');
  if (!layers.length || reducedMotion.matches) return;
  let ticking = false;
  const draw = () => {
    ticking = false;
    const vh = window.innerHeight;
    layers.forEach((layer) => {
      const r = layer.parentElement.getBoundingClientRect();
      if (!wide.matches) { layer.style.transform = ''; return; }
      if (r.bottom < 0 || r.top > vh) return;
      const progress = (r.top + r.height / 2 - vh / 2) / (vh / 2 + r.height / 2);
      layer.style.transform = `translate3d(0, ${(-progress * r.height * 0.05).toFixed(1)}px, 0)`;
    });
  };
  const request = () => { if (!ticking) { ticking = true; requestAnimationFrame(draw); } };
  window.addEventListener('scroll', request, { passive: true });
  window.addEventListener('resize', request);
  request();
})();
