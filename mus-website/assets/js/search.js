/* Trang kết quả tìm kiếm. Chỉ mục: assets/js/search-index.js (window.MUS_SEARCH) */
(() => {
  'use strict';
  const { $, $$, normalize } = window.MUS;
  const list = $('[data-search-results]');
  if (!list) return;

  const index = (window.MUS_SEARCH || []).map((p) => ({
    ...p,
    _t: normalize(p.title),
    _all: normalize(`${p.title} ${p.type} ${p.desc} ${p.keywords || ''}`),
  }));
  const input = $('#search-page-input');
  const status = $('[data-search-status]');
  const filters = $('[data-search-types]');
  let type = 'all';

  const find = (query) => {
    const terms = normalize(query).split(/\s+/).filter(Boolean);
    if (!terms.length) return [];
    return index
      .filter((p) => terms.every((t) => p._all.includes(t)))
      .map((p) => ({ ...p, score: terms.reduce((s, t) => s + (p._t.includes(t) ? 3 : 1), 0) }))
      .sort((a, b) => b.score - a.score);
  };

  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  };

  const render = () => {
    const q = input.value.trim();
    const all = find(q);
    const types = [...new Set(all.map((r) => r.type))];
    if (!types.includes(type)) type = 'all';
    const shown = all.filter((r) => type === 'all' || r.type === type);

    filters.textContent = '';
    if (types.length > 1) {
      ['all', ...types].forEach((t) => {
        const b = el('button', 'chip', t === 'all' ? `Tất cả (${all.length})` : `${t} (${all.filter((r) => r.type === t).length})`);
        b.type = 'button';
        b.setAttribute('aria-pressed', String(t === type));
        b.addEventListener('click', () => { type = t; render(); });
        filters.append(b);
      });
    }

    list.textContent = '';
    shown.forEach((r) => {
      const li = el('li', 'result');
      const a = el('a', 'result__link');
      a.href = r.url;
      a.append(el('span', 'result__type', r.type), el('h2', 'result__title', r.title), el('p', 'result__desc', r.desc));
      li.append(a);
      list.append(li);
    });

    if (!q) status.textContent = 'Nhập từ khóa để tìm khóa học, tác phẩm, bài viết hoặc sự kiện.';
    else if (!all.length) status.textContent = `Không tìm thấy kết quả cho “${q}”. Hãy thử từ khóa ngắn hơn như “3D”, “sáp”, “kim cương”.`;
    else status.textContent = `${shown.length} kết quả cho “${q}”`;
  };

  input.value = new URLSearchParams(location.search).get('q') || '';
  input.addEventListener('input', render);
  $('[data-search-page-form]').addEventListener('submit', (e) => {
    e.preventDefault();
    const url = new URL(location.href);
    url.searchParams.set('q', input.value.trim());
    history.replaceState(null, '', url);
    render();
  });
  $$('[data-search-suggest]').forEach((b) => b.addEventListener('click', () => { input.value = b.textContent; render(); }));
  render();
})();
