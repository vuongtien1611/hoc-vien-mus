/* Bộ lọc + tìm trong danh sách + phân trang, và Tabs */
(() => {
  'use strict';
  const { $, $$, normalize } = window.MUS;

  $$('[data-filter-scope]').forEach((scope) => {
    const buttons = $$('[data-filter]', scope);
    const items = $$('[data-item]', scope);
    const input = $('[data-filter-input]', scope);
    const empty = $('[data-filter-empty]', scope);
    const count = $('[data-filter-count]', scope);
    const pager = $('[data-pager]', scope);
    const perPage = Number(scope.dataset.perPage) || 0;
    let active = 'all';
    let page = 1;

    const matches = (item) => {
      const tags = (item.dataset.tags || '').split(' ');
      if (active !== 'all' && !tags.includes(active)) return false;
      const q = normalize(input?.value);
      return !q || normalize(item.dataset.text || item.textContent).includes(q);
    };

    const renderPager = (pages) => {
      if (!pager) return;
      pager.textContent = '';
      pager.hidden = pages < 2;
      if (pages < 2) return;
      const add = (label, target, aria, current) => {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'pager__btn';
        b.textContent = label;
        b.setAttribute('aria-label', aria);
        if (current) b.setAttribute('aria-current', 'page');
        b.disabled = target < 1 || target > pages;
        b.addEventListener('click', () => {
          page = target;
          apply();
          scope.scrollIntoView({ block: 'start' });
          $(`.pager__btn[aria-current]`, pager)?.focus({ preventScroll: true });
        });
        pager.append(b);
      };
      add('←', page - 1, 'Trang trước');
      for (let i = 1; i <= pages; i++) add(String(i), i, `Trang ${i}`, i === page);
      add('→', page + 1, 'Trang sau');
    };

    const apply = () => {
      const found = items.filter(matches);
      const pages = perPage ? Math.max(1, Math.ceil(found.length / perPage)) : 1;
      page = Math.min(page, pages);
      const visible = perPage ? found.slice((page - 1) * perPage, page * perPage) : found;
      items.forEach((item) => {
        const on = visible.includes(item);
        item.hidden = !on;
        if (on && item.hasAttribute('data-reveal')) item.classList.add('is-in');
      });
      scope.classList.toggle('is-filtered', active !== 'all' || !!input?.value);
      if (empty) empty.hidden = found.length > 0;
      if (count) count.textContent = `${found.filter((i) => !i.hasAttribute('data-nocount')).length} kết quả`;
      renderPager(pages);
    };

    const select = (value) => {
      active = value;
      page = 1;
      buttons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.filter === value)));
      apply();
    };

    buttons.forEach((b) => b.addEventListener('click', () => select(b.dataset.filter)));
    input?.addEventListener('input', () => { page = 1; apply(); });
    input?.closest('form')?.addEventListener('submit', (e) => e.preventDefault());

    const preset = new URLSearchParams(location.search).get('loc');
    if (preset && buttons.some((b) => b.dataset.filter === preset)) select(preset);
    else apply();
  });

  /* Tabs theo chuẩn WAI-ARIA */
  $$('[data-tabs]').forEach((root) => {
    const tabs = $$('[role="tab"]', root);
    const select = (tab, focus) => {
      tabs.forEach((t) => {
        const on = t === tab;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      const panel = document.getElementById(tab.getAttribute('aria-controls'));
      $$('[data-reveal]', panel).forEach((el) => el.classList.add('is-in'));
      if (focus) tab.focus();
    };
    tabs.forEach((tab, i) => {
      tab.addEventListener('click', () => select(tab));
      tab.addEventListener('keydown', (e) => {
        const map = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 };
        if (!(e.key in map)) return;
        e.preventDefault();
        select(tabs[(map[e.key] + tabs.length) % tabs.length], true);
      });
    });
    if (tabs.length) select(tabs[0]);
  });
})();
