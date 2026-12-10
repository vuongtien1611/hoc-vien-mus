/* MUS — tiện ích dùng chung. Nạp đầu tiên (defer). */
(() => {
  'use strict';
  const MUS = (window.MUS = window.MUS || {});

  MUS.$ = (sel, ctx = document) => ctx.querySelector(sel);
  MUS.$$ = (sel, ctx = document) => Array.from(ctx.querySelectorAll(sel));
  MUS.reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* Bỏ dấu tiếng Việt để tìm kiếm */
  MUS.normalize = (s) =>
    String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').trim();

  MUS.toast = (message, ms = 6000) => {
    let region = MUS.$('.toast-region');
    if (!region) {
      region = document.createElement('div');
      region.className = 'toast-region';
      region.setAttribute('role', 'status');
      region.setAttribute('aria-live', 'polite');
      document.body.append(region);
    }
    /* Toast phải nằm trên dialog đang mở (top layer) */
    const openDialog = MUS.$('dialog[open]');
    (openDialog || document.body).append(region);
    const el = document.createElement('div');
    el.className = 'toast';
    el.textContent = message;
    region.append(el);
    setTimeout(() => el.remove(), ms);
  };

  /* Nút về đầu trang */
  const toTop = MUS.$('[data-to-top]');
  if (toTop) {
    const onScroll = () => toTop.classList.toggle('is-visible', window.scrollY > 700);
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
    toTop.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: MUS.reducedMotion.matches ? 'auto' : 'smooth' });
      MUS.$('.brand')?.focus({ preventScroll: true });
    });
  }

  /* Thanh CTA cố định trên mobile: ẩn khi form đăng ký đang hiển thị */
  const bar = MUS.$('.mobile-cta');
  if (bar && 'IntersectionObserver' in window) {
    const targets = MUS.$$('[data-hide-cta]');
    const seen = new Set();
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => (e.isIntersecting ? seen.add(e.target) : seen.delete(e.target)));
      bar.classList.toggle('is-hidden', seen.size > 0);
    });
    targets.forEach((t) => io.observe(t));
  }

  /* Chia sẻ bài viết */
  const shareUrl = () => encodeURIComponent(location.href);
  MUS.$$('[data-share]').forEach((el) => {
    const kind = el.dataset.share;
    if (kind === 'facebook') {
      el.href = `https://www.facebook.com/sharer/sharer.php?u=${shareUrl()}`;
    } else if (kind === 'copy') {
      el.addEventListener('click', async () => {
        try {
          await navigator.clipboard.writeText(location.href);
          MUS.toast('Đã sao chép liên kết bài viết.');
        } catch {
          MUS.toast('Không sao chép được. Vui lòng sao chép địa chỉ trên thanh trình duyệt.');
        }
      });
    }
  });

  /* So sánh khung dây / phối cảnh (trang Thiết kế 3D) */
  MUS.$$('[data-compare]').forEach((box) => {
    const range = box.querySelector('input[type="range"]');
    const sync = () => box.style.setProperty('--pos', `${range.value}%`);
    range.addEventListener('input', sync);
    sync();
  });

  window.__musReady = true;
})();
