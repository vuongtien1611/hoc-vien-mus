/* Kiểm tra và xử lý form.
   BẢN DEMO: chưa có backend — dữ liệu chỉ lưu trong localStorage của trình duyệt,
   KHÔNG được gửi tới MUS. Khi tích hợp Laravel, thay hàm saveLocal() bằng fetch() tới route lưu đăng ký. */
(() => {
  'use strict';
  const { $, $$, toast } = window.MUS;
  const KEY = 'mus-demo-submissions';
  const FANPAGE = 'https://www.facebook.com/vientrangsucmus';

  const rules = {
    name: (v) => (v.length < 2 ? 'Vui lòng nhập họ và tên của bạn.' : ''),
    phone: (v) => {
      if (!v) return 'Vui lòng nhập số điện thoại.';
      return /^(\+?84|0)\d{9,10}$/.test(v.replace(/[\s.\-()]/g, '')) ? '' : 'Số điện thoại chưa đúng. Ví dụ: 0912 345 678.';
    },
    email: (v) => (v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) ? 'Email chưa đúng định dạng. Ví dụ: ten@example.com.' : ''),
    course: (v, el) => (el.required && !v ? 'Vui lòng chọn một mục.' : ''),
    topic: (v, el) => (el.required && !v ? 'Vui lòng chọn chủ đề.' : ''),
    message: (v, el) => (el.required && v.length < 5 ? 'Vui lòng nhập nội dung (ít nhất 5 ký tự).' : ''),
    consent: (v, el) => (el.checked ? '' : 'Bạn cần đồng ý với chính sách bảo mật để tiếp tục.'),
  };

  const validate = (el) => {
    const rule = rules[el.name];
    if (!rule) return true;
    const message = rule(el.value.trim(), el);
    const field = el.closest('.field');
    let error = field.querySelector('.field__error');
    if (message) {
      if (!error) {
        error = document.createElement('span');
        error.className = 'field__error';
        error.id = `${el.id}-error`;
        field.append(error);
      }
      error.textContent = message;
      el.setAttribute('aria-invalid', 'true');
      el.setAttribute('aria-describedby', error.id);
    } else {
      error?.remove();
      el.removeAttribute('aria-invalid');
      el.removeAttribute('aria-describedby');
    }
    return !message;
  };

  const saveLocal = (data) => {
    const all = JSON.parse(localStorage.getItem(KEY) || '[]');
    all.push(data);
    localStorage.setItem(KEY, JSON.stringify(all.slice(-20)));
  };

  const status = (form, isError, parts) => {
    let box = $('.form__status', form);
    if (!box) {
      box = document.createElement('div');
      box.className = 'form__status';
      box.setAttribute('role', 'status');
      box.tabIndex = -1;
      form.append(box);
    }
    box.classList.toggle('form__status--error', isError);
    box.textContent = '';
    box.append(...parts);
    box.hidden = false;
    box.focus({ preventScroll: true });
    box.scrollIntoView({ block: 'nearest' });
  };
  const link = () => {
    const a = document.createElement('a');
    a.href = FANPAGE; a.target = '_blank'; a.rel = 'noopener';
    a.textContent = 'Fanpage MUS';
    return a;
  };

  $$('form[data-form]').forEach((form) => {
    form.noValidate = true;
    const fields = () => Array.from(form.elements).filter((el) => rules[el.name]);

    form.addEventListener('input', (e) => { if (e.target.getAttribute('aria-invalid')) validate(e.target); });
    form.addEventListener('change', (e) => { if (e.target.name === 'consent' || e.target.getAttribute('aria-invalid')) validate(e.target); });
    form.addEventListener('focusout', (e) => { if (e.target.value && rules[e.target.name] && e.target.type !== 'checkbox') validate(e.target); });

    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const button = $('[type="submit"]', form);
      if (button.getAttribute('aria-busy') === 'true') return;
      const box = $('.form__status', form);
      if (box) box.hidden = true;

      const invalid = fields().filter((el) => !validate(el));
      if (invalid.length) {
        invalid[0].focus();
        toast(`Còn ${invalid.length} mục cần kiểm tra lại.`, 4000);
        return;
      }

      const label = button.innerHTML;
      button.setAttribute('aria-busy', 'true');
      button.textContent = 'Đang xử lý…';
      const data = Object.fromEntries(new FormData(form));
      data.form = form.dataset.form;
      data.savedAt = new Date().toISOString();

      setTimeout(() => {
        button.removeAttribute('aria-busy');
        button.innerHTML = label;
        try {
          saveLocal(data);
        } catch {
          status(form, true, ['Trình duyệt không cho phép lưu dữ liệu. Vui lòng liên hệ trực tiếp qua ', link(), '.']);
          return;
        }
        form.reset();
        const preset = document.body.dataset.course;
        const select = form.elements.course;
        if (preset && select) select.value = preset;
        status(form, false, [
          'Thông tin hợp lệ và đã được lưu thử trên trình duyệt này. Đây là bản demo nên đăng ký CHƯA được gửi đến MUS — để được tư vấn ngay, vui lòng nhắn tin qua ',
          link(), '.',
        ]);
        toast('Đã lưu thử trên trình duyệt (chưa gửi đến MUS).');
      }, 700);
    });
  });

  /* Chọn sẵn khóa học theo trang hoặc theo ?khoa= */
  const preset = new URLSearchParams(location.search).get('khoa') || document.body.dataset.course;
  if (preset) {
    $$('form[data-form] select[name="course"]').forEach((s) => {
      if (Array.from(s.options).some((o) => o.value === preset)) s.value = preset;
    });
  }

  $('[data-clear-demo]')?.addEventListener('click', () => {
    try { localStorage.removeItem(KEY); toast('Đã xóa dữ liệu demo trên trình duyệt này.'); }
    catch { toast('Không truy cập được bộ nhớ trình duyệt.'); }
  });
})();
