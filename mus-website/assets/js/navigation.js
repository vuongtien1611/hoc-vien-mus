/* Header cố định, dropdown desktop, accordion trong menu mobile */
(() => {
  'use strict';
  const { $, $$ } = window.MUS;
  const header = $('.site-header');
  if (!header) return;

  /* Thu gọn khi cuộn — dùng ngưỡng kép để không nhấp nháy.
     main có padding-top cố định nên không gây giật layout. */
  let small = false;
  const onScroll = () => {
    const y = window.scrollY;
    if (!small && y > 60) { small = true; header.classList.add('is-scrolled'); }
    else if (small && y < 20) { small = false; header.classList.remove('is-scrolled'); }
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  const items = $$('.main-nav .has-sub, .main-nav .has-mega');
  const setOpen = (li, open) => {
    li.classList.toggle('is-open', open);
    li.querySelector('.sub-toggle').setAttribute('aria-expanded', String(open));
  };
  items.forEach((li) => {
    const toggle = li.querySelector('.sub-toggle');
    toggle.addEventListener('click', () => {
      const open = !li.classList.contains('is-open');
      items.forEach((other) => setOpen(other, false));
      li.classList.remove('is-dismissed');
      setOpen(li, open);
    });
    li.addEventListener('focusout', (e) => { if (!li.contains(e.relatedTarget)) setOpen(li, false); });
    li.addEventListener('mouseleave', () => { setOpen(li, false); li.classList.remove('is-dismissed'); });
    li.addEventListener('keydown', (e) => {
      if (e.key !== 'Escape') return;
      setOpen(li, false);
      li.classList.add('is-dismissed');
      toggle.focus();
    });
  });
  document.addEventListener('click', (e) => {
    items.forEach((li) => { if (!li.contains(e.target)) setOpen(li, false); });
  });

  /* Menu mobile: accordion */
  $$('.offcanvas .sub-toggle').forEach((btn) => {
    btn.addEventListener('click', () => {
      const panel = document.getElementById(btn.getAttribute('aria-controls'));
      const open = btn.getAttribute('aria-expanded') !== 'true';
      btn.setAttribute('aria-expanded', String(open));
      panel.hidden = !open;
    });
  });

  /* Đóng menu mobile khi chuyển sang màn hình lớn */
  window.matchMedia('(min-width: 1100px)').addEventListener('change', (e) => {
    const menu = $('#mobile-menu');
    if (e.matches && menu?.open) menu.close();
  });
})();
