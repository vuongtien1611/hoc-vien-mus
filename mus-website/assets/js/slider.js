/* Hero slider (fade) và carousel (scroll-snap + kéo thả) */
(() => {
  'use strict';
  const { $, $$, reducedMotion } = window.MUS;

  /* ---------- Hero ---------- */
  $$('[data-hero]').forEach((root) => {
    const slides = $$('.hero__slide', root);
    const dots = $$('[data-hero-go]', root);
    const playBtn = $('[data-hero-play]', root);
    if (slides.length < 2) return;
    let index = 0;
    let timer = null;
    let userPaused = reducedMotion.matches;
    const INTERVAL = 3000; // 3 giây chuyển slide một lần, lặp vô hạn (slide cuối quay về slide đầu)
    // Chỉ tạm dừng khi người dùng đang điều hướng bằng bàn phím trong hero (không dừng vì chuột hoặc vì vừa bấm chuột)
    const keyboardInside = () => root.contains(document.activeElement) && document.activeElement.matches(':focus-visible');

    const render = () => {
      slides.forEach((s, i) => {
        const on = i === index;
        s.classList.toggle('is-active', on);
        s.inert = !on;
        s.setAttribute('aria-hidden', String(!on));
        if (on) $$('img[loading="lazy"]', s).forEach((img) => { img.loading = 'eager'; });
      });
      dots.forEach((d, i) => d.setAttribute('aria-current', String(i === index)));
    };
    const stop = () => { clearInterval(timer); timer = null; root.classList.remove('is-playing'); };
    const start = () => {
      stop();
      if (userPaused || document.hidden || keyboardInside()) return;
      root.classList.add('is-playing');
      timer = setInterval(() => go(index + 1), INTERVAL);
    };
    const go = (i) => { index = (i + slides.length) % slides.length; render(); };
    const label = () => {
      if (!playBtn) return;
      playBtn.classList.toggle('is-paused', userPaused);
      playBtn.setAttribute('aria-label', userPaused ? 'Tự động chuyển slide' : 'Tạm dừng tự động chuyển slide');
    };
    const manual = (i) => { go(i); start(); };

    $('[data-hero-prev]', root)?.addEventListener('click', () => manual(index - 1));
    $('[data-hero-next]', root)?.addEventListener('click', () => manual(index + 1));
    dots.forEach((d, i) => d.addEventListener('click', () => manual(i)));
    playBtn?.addEventListener('click', () => { userPaused = !userPaused; label(); userPaused ? stop() : (playBtn.blur(), start()); });
    root.addEventListener('focusin', () => { if (keyboardInside()) stop(); });
    root.addEventListener('focusout', () => setTimeout(start, 0));
    document.addEventListener('visibilitychange', start);
    root.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft') manual(index - 1);
      if (e.key === 'ArrowRight') manual(index + 1);
    });

    /* Vuốt / kéo chuột */
    let x0 = null, y0 = 0;
    root.addEventListener('pointerdown', (e) => {
      if (e.target.closest('a, button')) return;
      x0 = e.clientX; y0 = e.clientY;
    });
    root.addEventListener('pointerup', (e) => {
      if (x0 === null) return;
      const dx = e.clientX - x0;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(e.clientY - y0)) manual(index + (dx < 0 ? 1 : -1));
      x0 = null;
    });
    root.addEventListener('pointercancel', () => { x0 = null; });

    render();
    label();
    start();

    /* Ảnh của các slide ẩn chỉ tải sau khi trang đã hiển thị xong (giữ LCP) */
    const ready = () => setTimeout(() => root.classList.add('is-ready'), 1200);
    if (document.readyState === 'complete') ready(); else window.addEventListener('load', ready, { once: true });
  });

  /* ---------- Carousel ---------- */
  $$('[data-slider]').forEach((root) => {
    const track = $('.slider__track', root);
    const prev = $('[data-slider-prev]', root);
    const next = $('[data-slider-next]', root);
    const dotsBox = $('.slider__dots', root);
    const controls = $('.slider__controls', root);
    if (!track) return;
    const items = () => Array.from(track.children);
    const behavior = () => (reducedMotion.matches ? 'auto' : 'smooth');
    const step = () => {
      const [a, b] = items();
      return b ? b.offsetLeft - a.offsetLeft : track.clientWidth;
    };
    const perView = () => Math.max(1, Math.round((track.clientWidth + 1) / step()));
    const pages = () => Math.max(1, items().length - perView() + 1);
    const current = () => {
      const max = track.scrollWidth - track.clientWidth;
      if (track.scrollLeft >= max - 4) return pages() - 1;
      return Math.min(pages() - 1, Math.round(track.scrollLeft / step()));
    };
    const goTo = (i) => track.scrollTo({ left: i * step(), behavior: behavior() });

    const update = () => {
      const c = current();
      if (dotsBox) Array.from(dotsBox.children).forEach((d, i) => d.setAttribute('aria-current', String(i === c)));
    };
    const build = () => {
      const n = pages();
      if (controls) controls.hidden = n < 2;
      if (dotsBox && dotsBox.children.length !== n) {
        dotsBox.textContent = '';
        for (let i = 0; i < n; i++) {
          const b = document.createElement('button');
          b.type = 'button';
          b.className = 'slider__dot';
          b.setAttribute('aria-label', `Đến vị trí ${i + 1} trên ${n}`);
          b.addEventListener('click', () => { goTo(i); pause(); });
          dotsBox.append(b);
        }
      }
      update();
    };
    const move = (dir) => {
      const n = pages();
      goTo((current() + dir + n) % n);
    };

    /* Tự chạy (tùy chọn), dừng hẳn khi người dùng tương tác */
    let timer = null;
    const pause = () => { clearInterval(timer); timer = null; };
    const delay = Number(root.dataset.autoplay);
    if (delay && !reducedMotion.matches && 'IntersectionObserver' in window) {
      let stopped = false;
      new IntersectionObserver(([entry]) => {
        pause();
        if (entry.isIntersecting && !stopped) timer = setInterval(() => move(1), delay);
      }, { threshold: .5 }).observe(root);
      ['pointerenter', 'pointerdown', 'focusin', 'keydown', 'wheel'].forEach((ev) =>
        root.addEventListener(ev, () => { stopped = true; pause(); }, { passive: true }));
    }

    prev?.addEventListener('click', () => { move(-1); pause(); });
    next?.addEventListener('click', () => { move(1); pause(); });
    track.addEventListener('keydown', (e) => {
      if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
      e.preventDefault();
      move(e.key === 'ArrowRight' ? 1 : -1);
    });
    let raf = 0;
    track.addEventListener('scroll', () => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(update);
    }, { passive: true });

    /* Kéo thả bằng chuột (cảm ứng dùng cuộn gốc của trình duyệt) */
    let startX = 0, startLeft = 0, dragging = false, down = false, startIndex = 0;
    track.addEventListener('pointerdown', (e) => {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      down = true; dragging = false; startX = e.clientX; startLeft = track.scrollLeft; startIndex = current();
    });
    window.addEventListener('pointermove', (e) => {
      if (!down) return;
      const dx = e.clientX - startX;
      if (!dragging && Math.abs(dx) > 6) { dragging = true; track.classList.add('is-dragging'); }
      if (dragging) track.scrollLeft = startLeft - dx;
    });
    window.addEventListener('pointerup', (e) => {
      if (!down) return;
      down = false;
      if (!dragging) return;
      const dx = e.clientX - startX;
      const moved = Math.max(1, Math.round(Math.abs(dx) / step()));
      const target = Math.abs(dx) > 50 ? startIndex + (dx < 0 ? moved : -moved) : startIndex;
      goTo(Math.max(0, Math.min(pages() - 1, target)));
      setTimeout(() => track.classList.remove('is-dragging'), 450);
    });
    track.addEventListener('dragstart', (e) => e.preventDefault());

    if ('ResizeObserver' in window) new ResizeObserver(build).observe(track);
    build();
  });
})();
