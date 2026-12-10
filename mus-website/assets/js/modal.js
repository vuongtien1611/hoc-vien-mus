/* Quản lý <dialog>: đăng ký tư vấn, tìm kiếm, menu mobile.
   showModal() tự giữ focus trong hộp thoại và hỗ trợ phím ESC. */
(() => {
  'use strict';
  const { $, $$ } = window.MUS;
  if (typeof HTMLDialogElement !== 'function') return; /* trình duyệt cũ: link vẫn đi tới trang đăng ký */

  const openers = new WeakMap();

  const sync = () => document.documentElement.classList.toggle('has-dialog', !!$('dialog[open]'));

  const open = (dialog, opener) => {
    if (dialog.open) return;
    $$('dialog[open]').forEach((d) => {
      /* mở modal từ menu mobile: đóng menu, trả focus về nút mở menu */
      opener = openers.get(d) || opener;
      d.close();
    });
    openers.set(dialog, opener);
    dialog.showModal();
    sync();
  };

  window.MUS.openDialog = open;

  document.addEventListener('click', (e) => {
    const trigger = e.target.closest('[data-dialog-open]');
    if (trigger) {
      const dialog = document.getElementById(trigger.dataset.dialogOpen);
      if (!dialog || e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      const course = trigger.dataset.course || document.body.dataset.course;
      const select = dialog.querySelector('select[name="course"]');
      if (course && select) select.value = course;
      open(dialog, trigger);
      return;
    }
    const closer = e.target.closest('[data-dialog-close]');
    if (closer) closer.closest('dialog').close();
  });

  $$('dialog').forEach((dialog) => {
    let downOnBackdrop = false;
    dialog.addEventListener('pointerdown', (e) => { downOnBackdrop = e.target === dialog; });
    dialog.addEventListener('click', (e) => { if (downOnBackdrop && e.target === dialog) dialog.close(); });
    dialog.addEventListener('close', () => {
      sync();
      const opener = openers.get(dialog);
      if (opener && opener.isConnected && !$('dialog[open]')) opener.focus({ preventScroll: true });
    });
  });
})();
