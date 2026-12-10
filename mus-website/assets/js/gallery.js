/* Lightbox: phóng to, chuyển ảnh, vuốt, phím mũi tên và ESC */
(() => {
  'use strict';
  const { $, $$ } = window.MUS;
  const links = $$('[data-lightbox]');
  if (!links.length || typeof HTMLDialogElement !== 'function') return;

  const icon = (id) => `<svg class="icon" aria-hidden="true"><use href="#i-${id}"></use></svg>`;
  const dialog = document.createElement('dialog');
  dialog.className = 'lightbox on-dark';
  dialog.setAttribute('aria-label', 'Xem ảnh tác phẩm');
  dialog.innerHTML = `
    <div class="lightbox__bar">
      <span class="lightbox__count" aria-live="polite"></span>
      <div class="lightbox__tools">
        <button type="button" class="icon-btn" data-lb="zoom" aria-label="Phóng to ảnh" aria-pressed="false">${icon('zoom')}</button>
        <button type="button" class="icon-btn" data-lb="close" aria-label="Đóng">${icon('close')}</button>
      </div>
    </div>
    <div class="lightbox__stage"><img alt=""></div>
    <div class="lightbox__foot">
      <button type="button" class="icon-btn" data-lb="prev" aria-label="Ảnh trước">${icon('arrow').replace('class="icon"', 'class="icon flip"')}</button>
      <div class="lightbox__caption"><strong></strong><span></span><a class="link-arrow" href="#">Xem chi tiết tác phẩm ${icon('arrow')}</a></div>
      <button type="button" class="icon-btn" data-lb="next" aria-label="Ảnh sau">${icon('arrow')}</button>
    </div>`;
  document.body.append(dialog);

  const stage = $('.lightbox__stage', dialog);
  const img = $('img', stage);
  const zoomBtn = $('[data-lb="zoom"]', dialog);
  let set = [], index = 0, opener = null;

  const zoom = (on, x = 50, y = 50) => {
    stage.classList.toggle('is-zoomed', on);
    zoomBtn.setAttribute('aria-pressed', String(on));
    img.style.transformOrigin = `${x}% ${y}%`;
  };
  const point = (e) => {
    const r = stage.getBoundingClientRect();
    return [
      Math.max(0, Math.min(100, ((e.clientX - r.left) / r.width) * 100)),
      Math.max(0, Math.min(100, ((e.clientY - r.top) / r.height) * 100)),
    ];
  };
  const show = (i) => {
    index = (i + set.length) % set.length;
    const a = set[index];
    zoom(false);
    img.src = a.getAttribute('href');
    img.alt = a.dataset.title || '';
    $('.lightbox__caption strong', dialog).textContent = a.dataset.title || '';
    $('.lightbox__caption span', dialog).textContent = a.dataset.desc || '';
    const more = $('.lightbox__caption a', dialog);
    more.hidden = !a.dataset.link;
    if (a.dataset.link) more.href = a.dataset.link;
    $('.lightbox__count', dialog).textContent = `${index + 1} / ${set.length}`;
    $$('[data-lb="prev"], [data-lb="next"]', dialog).forEach((b) => { b.style.visibility = set.length > 1 ? '' : 'hidden'; });
  };

  links.forEach((a) => a.addEventListener('click', (e) => {
    if (e.ctrlKey || e.metaKey || e.shiftKey) return;
    e.preventDefault();
    const group = a.dataset.lightbox;
    set = links.filter((l) => l.dataset.lightbox === group && !l.closest('[hidden]'));
    opener = a;
    show(set.indexOf(a));
    dialog.showModal();
    document.documentElement.classList.add('has-dialog');
  }));

  dialog.addEventListener('click', (e) => {
    const action = e.target.closest('[data-lb]')?.dataset.lb;
    if (action === 'close') dialog.close();
    else if (action === 'prev') show(index - 1);
    else if (action === 'next') show(index + 1);
    else if (action === 'zoom') zoom(!stage.classList.contains('is-zoomed'));
    else if (e.target === img && !swiped) zoom(!stage.classList.contains('is-zoomed'), ...point(e));
    else if (e.target === stage && !swiped) dialog.close();
  });
  dialog.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') show(index - 1);
    if (e.key === 'ArrowRight') show(index + 1);
  });
  dialog.addEventListener('close', () => {
    document.documentElement.classList.remove('has-dialog');
    opener?.focus({ preventScroll: true });
  });

  let x0 = null, swiped = false;
  stage.addEventListener('pointerdown', (e) => { x0 = e.clientX; swiped = false; });
  stage.addEventListener('pointermove', (e) => {
    if (stage.classList.contains('is-zoomed')) img.style.transformOrigin = point(e).map((v) => `${v}%`).join(' ');
  });
  stage.addEventListener('pointerup', (e) => {
    if (x0 === null) return;
    const dx = e.clientX - x0;
    x0 = null;
    if (!stage.classList.contains('is-zoomed') && Math.abs(dx) > 50) { swiped = true; show(index + (dx < 0 ? 1 : -1)); }
  });
})();
