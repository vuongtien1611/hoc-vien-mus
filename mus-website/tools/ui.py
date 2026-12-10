# -*- coding: utf-8 -*-
"""Component dùng chung: ảnh responsive, icon, header, footer, form, layout.
Mỗi hàm tương ứng một partial/component khi chuyển sang Laravel Blade."""
import json
import re
import struct
from html import escape
from pathlib import Path

import config as C
import data as D

ROOT = Path(__file__).resolve().parent.parent
IMG_DIR = ROOT / "assets" / "images"


# ---------------------------------------------------------------- ảnh
def _webp_size(path):
    b = path.read_bytes()[:40]
    kind = b[12:16]
    if kind == b"VP8 ":
        w, h = struct.unpack("<HH", b[26:30])
        return w & 0x3FFF, h & 0x3FFF
    if kind == b"VP8L":
        n = struct.unpack("<I", b[21:25])[0]
        return (n & 0x3FFF) + 1, ((n >> 14) & 0x3FFF) + 1
    return int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1


def variants(name):
    """[(width, height, đường dẫn tương đối)] của một ảnh, ví dụ name='courses/design-2d'."""
    folder, stem = name.rsplit("/", 1)
    found = []
    for p in (IMG_DIR / folder).glob(stem + "-*.webp"):
        m = re.fullmatch(re.escape(stem) + r"-(\d+)\.webp", p.name)
        if m:
            w, h = _webp_size(p)
            found.append((w, h, f"assets/images/{folder}/{p.name}"))
    if not found:
        raise FileNotFoundError("Thiếu ảnh: " + name)
    return sorted(found)


def src(name, want=900):
    v = variants(name)
    return next((p for w, _, p in v if w >= want), v[-1][2])


def img(name, alt, sizes="100vw", cls="", eager=False, attrs=""):
    v = variants(name)
    mid = v[min(1, len(v) - 1)]
    big_w, big_h, _ = v[-1]
    srcset = ", ".join(f"{p} {w}w" for w, _, p in v)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{mid[2]}" srcset="{srcset}" sizes="{sizes}" width="{big_w}" height="{big_h}" '
            f'alt="{escape(alt, quote=True)}" {load}{" " + attrs if attrs else ""}>')


# ---------------------------------------------------------------- icon (sprite nội tuyến)
ICONS = {
    "arrow": '<path d="M3 12h17M14 6l6 6-6 6"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>',
    "menu": '<path d="M3 7h18M3 12h18M9 17h12"/>',
    "close": '<path d="M5 5l14 14M19 5 5 19"/>',
    "up": '<path d="M12 20V5M6 11l6-6 6 6"/>',
    "zoom": '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5M11 8.5v5M8.5 11h5"/>',
    "pause": '<path d="M9 6v12M15 6v12"/>',
    "play": '<path d="M8 5.5v13l10-6.5z"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8v.01"/>',
    "check": '<path d="m4 12.5 5 5L20 6.5"/>',
    "facebook": '<path d="M14.5 21v-7.5H17l.5-3h-3V8.6c0-1 .5-1.6 1.8-1.6h1.4V4.3c-.7-.1-1.4-.2-2.2-.2-2.3 0-3.8 1.4-3.8 3.9v2.5H8.300v3h2.4V21"/>',
    "pin": '<path d="M12 21s-6.5-6-6.5-11a6.500 6.500 0 0 1 13 0c0 5-6.500 11-6.500 11z"/><circle cx="12" cy="10" r="2.3"/>',
    "phone": '<path d="M6.5 3.500h3l1.500 4.500-2 1.500a11 11 0 0 0 5.500 5.500l1.500-2 4.500 1.500v3a2 2 0 0 1-2.200 2A16.500 16.500 0 0 1 4.500 5.700a2 2 0 0 1 2-2.200z"/>',
    "mail": '<path d="M3.500 5.500h17v13h-17zM4 6l8 7 8-7"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5.500l3.500 2"/>',
    "calendar": '<path d="M4 6h16v14H4zM4 10.500h16M8.500 3.500v4M15.500 3.500v4"/>',
    "gem": '<path d="M7 4h10l4 5.500L12 20.500 3 9.500zM3 9.500h18M9.500 4 8 9.500l4 11 4-11L14.500 4"/>',
    "ring": '<circle cx="12" cy="15" r="6.500"/><path d="M9.500 9 8 5.500 10 3h4l2 2.500L14.500 9M8 5.500h8"/>',
    "tools": '<path d="M4 20 13.500 10.500M13 5l6 6 2-2-6-6zM12 6l6 6M5 4l4 4M4 7l3-3 13.500 13.500a2.100 2.100 0 0 1-3 3z"/>',
    "teacher": '<circle cx="12" cy="8" r="4"/><path d="M4.500 20.500c.8-4.200 3.800-6 7.500-6s6.700 1.800 7.500 6M12 14.500v6"/>',
    "bench": '<path d="M3 10h18M5 10v10M19 10v10M5 15h14M9 10V7.500a3 3 0 0 1 6 0V10M12 4.500V3"/>',
    "chat": '<path d="M4 5h16v11H11l-5 4v-4H4zM8 9.500h8M8 12.500h5"/>',
    "pencil": '<path d="m4 20 1-4.500L16 4.500 19.500 8 8.500 19zM14 6.500l3.500 3.500"/>',
    "cube": '<path d="M12 3l8 4.500v9L12 21l-8-4.500v-9zM4 7.500l8 4.500 8-4.500M12 12v9"/>',
    "ruler": '<path d="M3 16.500 16.500 3 21 7.500 7.500 21zM7 12.500l2 2M10 9.500l2 2M13 6.500l2 2"/>',
    "spark": '<path d="M12 3c.8 5 2.500 7.200 8 9-5.500 1.800-7.200 4-8 9-.8-5-2.500-7.200-8-9 5.500-1.800 7.200-4 8-9z"/>',
    "book": '<path d="M12 6.500C9.500 4.500 6.500 4.500 3.500 5v13.500c3-.5 6-.5 8.500 1.500 2.500-2 5.500-2 8.500-1.500V5c-3-.5-6-.5-8.500 1.500zM12 6.500V20"/>',
    "eye": '<path d="M2.500 12S6 5.500 12 5.500 21.500 12 21.500 12 18 18.500 12 18.500 2.500 12 2.500 12z"/><circle cx="12" cy="12" r="3"/>',
    "screen": '<path d="M3 4.500h18v12H3zM9 20.500h6M12 16.500v4"/>',
    "career": '<path d="M3.500 8h17v11.500h-17zM8.500 8V4.500h7V8M3.500 13h17M10.500 13v2h3v-2"/>',
    "link": '<path d="M10 14a4 4 0 0 0 6 .5l3-3a4 4 0 0 0-5.600-5.600l-1.500 1.500M14 10a4 4 0 0 0-6-.5l-3 3a4 4 0 0 0 5.600 5.600l1.500-1.500"/>',
}


def icon(name, cls=""):
    c = "icon" + (" " + cls if cls else "")
    return f'<svg class="{c}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def sprite(html):
    used = set(re.findall(r'href="#i-([a-z]+)"', html)) | {"arrow", "close", "zoom"}
    body = "".join(f'<symbol id="i-{n}" viewBox="0 0 24 24">{ICONS[n]}</symbol>' for n in sorted(used))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute" aria-hidden="true">{body}</svg>'


# ---------------------------------------------------------------- tiện ích
def course(slug):
    return next(c for c in D.COURSES if c["slug"] == slug)


def work(key):
    ALL = D.WORKS + D.PROCESS
    return next(w for w in ALL if w[0] == key) if any(w[0] == key for w in ALL) else (key, "Ảnh quá trình thực hiện", "che-tac", "Ảnh minh họa quá trình chế tác")


def demo_note(text, extra=""):
    if not C.DEMO_NOTES:
        return ""
    return f'<p class="demo-note{" " + extra if extra else ""}">{icon("info")}<span>{text}</span></p>'


def btn(label, href, cls="", arrow=True, attrs=""):
    return f'<a class="btn{" " + cls if cls else ""}" href="{href}"{" " + attrs if attrs else ""}>{label}{icon("arrow") if arrow else ""}</a>'


def consult_btn(label="Đăng ký tư vấn", cls="", course_slug="", arrow=True):
    extra = f' data-course="{course_slug}"' if course_slug else ""
    return btn(label, "admissions.html#dang-ky", cls, arrow, 'data-dialog-open="consult-modal"' + extra)


def link_arrow(label, href, sr=""):
    s = f'<span class="sr-only"> {sr}</span>' if sr else ""
    return f'<a class="link-arrow" href="{href}">{label}{s}{icon("arrow")}</a>'


def section_head(label, title, text=""):
    p = f"<p>{text}</p>" if text else ""
    return f'<header class="section-head" data-reveal><span class="label">{label}</span><h2><span>{title}</span></h2>{p}</header>'


def left_head(label, title, aside=""):
    return f'<header class="section-head section-head--left" data-reveal><div><span class="label">{label}</span><h2>{title}</h2></div>{aside}</header>'


def banner(label, title, text, image, alt, actions="", tone="cream"):
    act = f'<div class="actions">{actions}</div>' if actions else ""
    return f'''<section class="banner" data-tone="{tone}">
  <div class="container banner__grid">
    <div class="banner__text">
      <span class="label">{label}</span>
      <h1>{title}</h1>
      <p>{text}</p>
      {act}
    </div>
    <figure class="banner__img" data-reveal="image">{img(image, alt, "(max-width: 1023px) 100vw, 54vw", eager=True)}</figure>
  </div>
</section>'''


def breadcrumb(crumbs):
    items = ['<li><a href="index.html">Trang chủ</a></li>']
    for label, href in crumbs:
        items.append(f'<li><a href="{href}">{label}</a></li>' if href else f'<li><span aria-current="page">{label}</span></li>')
    return f'<nav class="breadcrumb" aria-label="Đường dẫn"><ol class="container">{"".join(items)}</ol></nav>'


def accordion(items, numbered=False, open_first=True, name=""):
    out = []
    for i, (q, a) in enumerate(items):
        step = f'<span class="step">{i + 1:02d}</span>' if numbered else ""
        opened = " open" if open_first and i == 0 else ""
        body = a if a.startswith("<") else f"<p>{a}</p>"
        out.append(f'<details{opened}><summary>{step}<span>{q}</span></summary><div class="accordion__panel">{body}</div></details>')
    return f'<div class="accordion">{"".join(out)}</div>'


# ---------------------------------------------------------------- cards
def course_card(c, level=3, sizes="(max-width: 767px) 46vw, (max-width: 1199px) 30vw, 17vw", extra=""):
    return f'''<article class="course-card"{extra}>
  <div class="course-card__media">{img(c["card"], c["alt"], sizes)}</div>
  <h{level} class="course-card__title"><a href="{c["file"]}"><span class="course-card__name">{c["name"]}</span></a>{icon("arrow", "course-card__arrow")}</h{level}>
</article>'''


def article_card(a, level=3, attrs=""):
    return f'''<article class="card"{attrs}>
  <a class="media ratio-3x2" href="{a["file"]}" tabindex="-1" aria-hidden="true">{img(a["image"], "", "(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 430px")}</a>
  <div class="card__body">
    <p class="card__meta"><b>{a["cat_label"]}</b><span>Bài viết mẫu</span></p>
    <h{level}><a href="{a["file"]}">{a["title"]}</a></h{level}>
    <p>{a["desc"]}</p>
    {link_arrow("Đọc bài", a["file"], a["title"])}
  </div>
</article>'''


def event_card(e, level=3, attrs=""):
    when = "Mẫu trình bày" if e["status"] == "past" else "Lịch đang cập nhật"
    return f'''<article class="card"{attrs}>
  <a class="media ratio-3x2" href="{e["file"]}" tabindex="-1" aria-hidden="true">{img(e["image"], "", "(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 430px")}</a>
  <div class="card__body">
    <p class="card__meta"><b>{e["type_label"]}</b><span>{when}</span></p>
    <h{level}><a href="{e["file"]}">{e["title"]}</a></h{level}>
    <p>{e["desc"]}</p>
    <p class="card__meta">Địa điểm: đang cập nhật</p>
    {link_arrow("Xem chi tiết", e["file"], e["title"])}
  </div>
</article>'''


def lecturer_card(l, level=3, attrs=""):
    return f'''<article class="card lecturer-card"{attrs}>
  <a class="media ratio-3x4" href="{l["file"]}" tabindex="-1" aria-hidden="true">{img(l["image"], "", "(max-width: 767px) 88vw, (max-width: 1023px) 46vw, 330px")}</a>
  <div class="card__body">
    <p class="card__meta"><b>{l["field"]}</b></p>
    <h{level}><a href="{l["file"]}">{l["title"]}</a></h{level}>
    <p>Họ tên: đang cập nhật</p>
    {link_arrow("Xem hồ sơ", l["file"], l["title"])}
  </div>
</article>'''


def work_tile(key, group="works", cls="", attrs="", sizes="(max-width: 767px) 46vw, (max-width: 1199px) 31vw, 330px"):
    k, title, tags, desc = work(key)
    name = "gallery/" + k
    link = ' data-link="gallery-detail.html"' if k == D.WORK_DETAIL_KEY else ""
    return f'''<figure class="work{" " + cls if cls else ""}"{attrs}>
  <a href="{src(name, 1400)}" data-lightbox="{group}" data-title="{escape(title)}" data-desc="{escape(desc)}"{link}>
    <span class="work__media">{img(name, title, sizes)}</span>
    <span class="work__info"><span class="work__title" aria-hidden="true">{title}</span><span class="work__desc">{desc}</span></span>
  </a>
</figure>'''


def slider(items, label, cls="", autoplay=0):
    auto = f' data-autoplay="{autoplay}"' if autoplay else ""
    lis = "".join(f"<li>{i}</li>" for i in items)
    return f'''<div class="slider{" " + cls if cls else ""}" data-slider{auto} role="region" aria-roledescription="carousel" aria-label="{label}">
  <ul class="slider__track" tabindex="0" aria-label="{label} — dùng phím mũi tên để chuyển">{lis}</ul>
  <div class="slider__controls">
    <button type="button" class="icon-btn" data-slider-prev aria-label="Trước">{icon("arrow", "flip")}</button>
    <div class="slider__dots"></div>
    <button type="button" class="icon-btn" data-slider-next aria-label="Tiếp theo">{icon("arrow")}</button>
  </div>
</div>'''


def cta_band(title="Bắt đầu hành trình sáng tạo của bạn.", text="Đăng ký tư vấn để được đội ngũ MUS hỗ trợ lựa chọn chương trình phù hợp.",
             course_slug="", image="home/cta", second=None, label="Đăng ký tư vấn ngay"):
    return f'''<section class="cta-band" data-hide-cta>
  <div class="cta-band__img" aria-hidden="true">{img(image, "", "100vw")}</div>
  <div class="cta-band__text" data-reveal>
    <span class="label">Tuyển sinh</span>
    <h2>{title}</h2>
    <p>{text}</p>
    <div class="actions">{consult_btn(label, course_slug=course_slug)}</div>
  </div>
</section>'''


# ---------------------------------------------------------------- form
def _options(selected=""):
    opts = ['<option value="">— Chọn khóa học —</option>']
    for c in D.COURSES:
        opts.append(f'<option value="{c["slug"]}"{" selected" if c["slug"] == selected else ""}>{c["name"]}</option>')
    opts.append('<option value="chua-ro">Chưa rõ — cần được tư vấn</option>')
    return "".join(opts)


def form(prefix, kind="full", selected="", submit="Đăng ký nhận thông tin"):
    f = lambda n: f"{prefix}-{n}"
    parts = [
        f'<div class="field{" field--full" if kind == "compact" else ""}"><label for="{f("name")}">Họ và tên</label><input id="{f("name")}" name="name" type="text" autocomplete="name" required maxlength="80"></div>',
        f'<div class="field{" field--full" if kind == "compact" else ""}"><label for="{f("phone")}">Số điện thoại</label><input id="{f("phone")}" name="phone" type="tel" inputmode="tel" autocomplete="tel" required maxlength="20"></div>',
        f'<div class="field{" field--full" if kind in ("compact", "contact") else ""}"><label for="{f("email")}">Email <span class="opt">(không bắt buộc)</span></label><input id="{f("email")}" name="email" type="email" autocomplete="email" maxlength="120"></div>',
    ]
    if kind == "contact":
        topics = ["Tư vấn khóa học", "Lịch khai giảng", "Workshop & sự kiện", "Hợp tác", "Nội dung khác"]
        parts.append(f'<div class="field field--full"><label for="{f("topic")}">Chủ đề</label><select id="{f("topic")}" name="topic" required><option value="">— Chọn chủ đề —</option>' + "".join(f"<option>{t}</option>" for t in topics) + "</select></div>")
    else:
        parts.append(f'<div class="field{" field--full" if kind == "compact" else ""}"><label for="{f("course")}">Khóa học quan tâm</label><select id="{f("course")}" name="course" required>{_options(selected)}</select></div>')
    if kind != "compact":
        req = " required" if kind == "contact" else ""
        label = "Nội dung" if kind == "contact" else 'Nội dung cần tư vấn <span class="opt">(không bắt buộc)</span>'
        parts.append(f'<div class="field field--full"><label for="{f("message")}">{label}</label><textarea id="{f("message")}" name="message" rows="3" maxlength="800"{req}></textarea></div>')
    parts.append(f'<div class="field field--full"><label class="check" for="{f("consent")}"><input id="{f("consent")}" name="consent" type="checkbox" value="yes" required><span>Tôi đồng ý với <a href="privacy-policy.html">chính sách bảo mật</a> và việc được liên hệ tư vấn.</span></label></div>')
    parts.append(f'<div class="form__full"><button class="btn btn--dark btn--block" type="submit">{submit}{icon("arrow")}</button></div>')
    parts.append('<p class="note form__full">Bản demo: thông tin chỉ được lưu trên trình duyệt của bạn, chưa gửi đến MUS.</p>')
    parts.append(f'<noscript><p class="form__full form__status">Biểu mẫu cần JavaScript. Bạn có thể nhắn trực tiếp <a href="{C.FANPAGE}">Fanpage MUS</a>.</p></noscript>')
    return f'<form class="form" method="post" action="#" data-form="{prefix}">{"".join(parts)}</form>'


# ---------------------------------------------------------------- header / footer
NAV = [
    ("home", "index.html", "Trang chủ", None),
    ("about", "about.html", "Về MUS", [("about.html", "Giới thiệu Viện MUS"), ("lecturers.html", "Đội ngũ giảng viên"), ("contact.html", "Liên hệ")]),
    ("courses", "courses.html", "Đào tạo", "mega"),
    ("admissions", "admissions.html", "Tuyển sinh", None),
    ("gallery", "gallery.html", "Tác phẩm", None),
    ("events", "events.html", "Workshop", None),
    ("news", "news.html", "Tin tức", None),
]

MEGA_GROUPS = [
    ("Thiết kế", ["design-2d", "design-3d"]),
    ("Chế tác", ["wax-carving"]),
    ("Đá quý & kim cương", ["gemology", "diamond-design"]),
]
MEGA_MORE = [("courses.html", "Tất cả chương trình"), ("admissions.html", "Thông tin tuyển sinh"), ("admissions.html#lich-khai-giang", "Lịch khai giảng"), ("admissions.html#dang-ky", "Đăng ký tư vấn")]
MEGA_FEATURED = ["design-3d", "diamond-design"]


def brand(eager=True):
    logo = variants_logo("logo-emblem")
    return f'''<a class="brand" href="index.html">
      <img src="{logo[0]}" width="{logo[1]}" height="{logo[2]}" alt=""{"" if eager else ' loading="lazy"'}>
      <span class="brand__name"><small>Viện Thiết kế &amp; Chế tác </small><span>Trang sức MUS</span></span><span class="sr-only"> — về trang chủ</span>
    </a>'''


def variants_logo(stem):
    p = IMG_DIR / "branding" / f"{stem}.webp"
    w, h = _webp_size(p)
    return f"assets/images/branding/{stem}.webp", w, h


def _current(href, filename):
    return ' aria-current="page"' if href == filename else ""


def _mega(filename):
    cols = []
    for title, slugs in MEGA_GROUPS:
        links = "".join(f'<li><a href="{course(s)["file"]}"{_current(course(s)["file"], filename)}>{course(s)["name"]}</a></li>' for s in slugs)
        cols.append(f'<div class="mega__col"><p class="mega__title">{title}</p><ul>{links}</ul></div>')
    more = "".join(f'<li><a href="{h}">{label}</a></li>' for h, label in MEGA_MORE)
    cols.append(f'<div class="mega__col mega__more"><p class="mega__title">Khám phá</p><ul>{more}</ul></div>')
    feats = ""
    for s in MEGA_FEATURED:
        c = course(s)
        feats += f'''<a class="mega-card" data-tone="{c["tag"]}" href="{c["file"]}">
          <span class="mega-card__media">{img(c["card"], "", "280px")}</span>
          <span class="mega-card__label">Khóa học {c["num"]}</span><span class="mega-card__name">{c["name"]}</span>
        </a>'''
    return f'<div class="mega" id="mega-courses"><div class="container mega__grid"><div class="mega__cols">{"".join(cols)}</div><div class="mega__feat">{feats}</div></div></div>'


def header(active, filename):
    active = "about" if active == "contact" else active
    desk, mob = [], []
    for key, href, label, sub in NAV:
        cls = " is-active" if key == active else ""
        cur = _current(href, filename)
        label_html = label.replace("&", "&amp;")
        if sub == "mega":
            desk.append(f'<li class="has-mega"><a class="nav-link{cls}" href="{href}"{cur}>{label_html}</a><button type="button" class="sub-toggle" aria-expanded="false" aria-controls="mega-courses" aria-label="Mở menu {label_html}"></button>{_mega(filename)}</li>')
            links = "".join(f'<li><a href="{c["file"]}"{_current(c["file"], filename)}>{c["name"]}</a></li>' for c in D.COURSES)
            opened = key == active
            mob.append(f'<li><div class="offcanvas__row"><a class="m-link{cls}" href="{href}"{cur}>{label_html}</a><button type="button" class="sub-toggle" aria-expanded="{"true" if opened else "false"}" aria-controls="m-sub-{key}" aria-label="Mở menu {label_html}"></button></div><ul class="offcanvas__sub" id="m-sub-{key}"{"" if opened else " hidden"}>{links}</ul></li>')
        elif sub:
            links = "".join(f'<li><a href="{h}"{_current(h, filename)}>{t}</a></li>' for h, t in sub)
            desk.append(f'<li class="has-sub"><a class="nav-link{cls}" href="{href}"{cur}>{label_html}</a><button type="button" class="sub-toggle" aria-expanded="false" aria-controls="sub-{key}" aria-label="Mở menu {label_html}"></button><ul class="sub-menu" id="sub-{key}">{links}</ul></li>')
            opened = key == active
            mob.append(f'<li><div class="offcanvas__row"><a class="m-link{cls}" href="{href}"{cur}>{label_html}</a><button type="button" class="sub-toggle" aria-expanded="{"true" if opened else "false"}" aria-controls="m-sub-{key}" aria-label="Mở menu {label_html}"></button></div><ul class="offcanvas__sub" id="m-sub-{key}"{"" if opened else " hidden"}>{links}</ul></li>')
        else:
            desk.append(f'<li><a class="nav-link{cls}" href="{href}"{cur}>{label_html}</a></li>')
            mob.append(f'<li><a class="m-link{cls}" href="{href}"{cur}>{label_html}</a></li>')
    return f'''<header class="site-header">
  <div class="site-header__inner">
    {brand()}
    <nav class="main-nav" aria-label="Menu chính"><ul>{"".join(desk)}</ul></nav>
    <div class="header-actions">
      <a class="header-btn" href="search.html" data-dialog-open="search-dialog" aria-label="Tìm kiếm">{icon("search")}</a>
      <a class="btn btn--sm header-cta" href="admissions.html#dang-ky" data-dialog-open="consult-modal">Đăng ký tư vấn</a>
      <button type="button" class="header-btn menu-toggle" data-dialog-open="mobile-menu" aria-label="Mở menu">{icon("menu")}</button>
    </div>
  </div>
</header>
<dialog class="offcanvas" id="mobile-menu" aria-label="Menu">
  <div class="offcanvas__box">
    <div class="offcanvas__top">{brand(False)}<button type="button" class="header-btn" data-dialog-close aria-label="Đóng menu">{icon("close")}</button></div>
    <nav class="offcanvas__nav" aria-label="Menu di động"><ul>{"".join(mob)}</ul></nav>
    <div class="offcanvas__foot">
      <a class="btn btn--block" href="admissions.html#dang-ky" data-dialog-open="consult-modal">Đăng ký tư vấn{icon("arrow")}</a>
      <a class="btn btn--outline btn--block" href="{C.FANPAGE}" target="_blank" rel="noopener">Nhắn Fanpage MUS</a>
    </div>
  </div>
</dialog>'''


def dialogs(with_consult=True):
    search = f'''<dialog class="search-dialog" id="search-dialog" aria-label="Tìm kiếm">
  <div class="search-dialog__box">
    <div class="container">
      <div class="search-dialog__top"><span class="label">Tìm kiếm</span><button type="button" class="icon-btn" data-dialog-close aria-label="Đóng tìm kiếm">{icon("close")}</button></div>
      <form action="search.html" method="get" role="search">
        <label class="sr-only" for="global-search">Từ khóa</label>
        <input id="global-search" type="search" name="q" placeholder="Bạn muốn tìm gì?" autocomplete="off" required autofocus>
        <button class="header-btn" type="submit" aria-label="Tìm">{icon("search")}</button>
      </form>
      <div class="search-dialog__hints"><a href="search.html?q=3D">Thiết kế 3D</a><a href="search.html?q=s%C3%A1p">Chạm khắc sáp</a><a href="search.html?q=kim%20c%C6%B0%C6%A1ng">Kim cương</a><a href="search.html?q=workshop">Workshop</a></div>
    </div>
  </div>
</dialog>'''
    if not with_consult:
        return search
    consult = f'''<dialog class="modal" id="consult-modal" aria-labelledby="consult-title">
  <div class="modal__box">
    <button type="button" class="icon-btn modal__close" data-dialog-close aria-label="Đóng">{icon("close")}</button>
    <div class="modal__aside">{img("about/why", "", "340px")}</div>
    <div class="modal__main">
      <span class="label">Tuyển sinh</span>
      <h2 id="consult-title">Đăng ký tư vấn</h2>
      <p>Để lại thông tin, chọn chương trình bạn quan tâm.</p>
      {form("consult", "full")}
    </div>
  </div>
</dialog>'''
    return search + "\n" + consult


def footer():
    ul = lambda items: "<ul>" + "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in items) + "</ul>"
    contact = [f'<span>{C.ADDRESS or C.CITY}</span>']
    contact.append(f'<span>Hotline: <a href="tel:{C.PHONE}">{C.PHONE}</a></span>' if C.PHONE else '<span>Hotline: <span class="pending">đang cập nhật</span></span>')
    contact.append(f'<span>Email: <a href="mailto:{C.EMAIL}">{C.EMAIL}</a></span>' if C.EMAIL else '<span>Email: <span class="pending">đang cập nhật</span></span>')
    contact.append('<a href="contact.html">Gửi liên hệ</a>')
    credit = '<span>Thiết kế website: VMAX</span>' if C.SHOW_AGENCY_CREDIT else ""
    demo = '<span>Bản demo giao diện — hình ảnh và nội dung đào tạo mang tính minh họa.</span>' if C.DEMO_NOTES else ""
    full = variants_logo("logo-full")
    return f'''<footer class="site-footer" data-hide-cta>
  <div class="container footer-grid">
    <div class="footer-brand">
      <img src="{full[0]}" width="{full[1]}" height="{full[2]}" alt="Logo MUS Jewelry Design Institute" loading="lazy">
      <strong>{C.BRAND.replace("&", "&amp;")}</strong>
      <p>Nghệ thuật kiến tạo trang sức — đào tạo thiết kế và chế tác chuyên sâu.</p>
    </div>
    <nav aria-label="Về MUS"><h2>Về MUS</h2>{ul([("about.html", "Giới thiệu viện"), ("lecturers.html", "Giảng viên"), ("gallery.html", "Thư viện tác phẩm"), ("events.html", "Workshop & sự kiện"), ("news.html", "Tin tức")])}</nav>
    <nav aria-label="Chương trình đào tạo"><h2>Chương trình đào tạo</h2>{ul([(c["file"], c["name"]) for c in D.COURSES])}</nav>
    <nav aria-label="Tuyển sinh"><h2>Tuyển sinh</h2>{ul([("admissions.html", "Thông tin tuyển sinh"), ("admissions.html#lich-khai-giang", "Lịch khai giảng"), ("admissions.html#dang-ky", "Đăng ký tư vấn"), ("admissions.html#hoi-dap", "Câu hỏi thường gặp")])}</nav>
    <div><h2>Liên hệ</h2><address>{"".join(contact)}</address>
      <div class="social"><a href="{C.FANPAGE}" target="_blank" rel="noopener" aria-label="Facebook MUS (mở tab mới)">{icon("facebook")}</a></div>
    </div>
  </div>
  <div class="footer-bottom"><div class="container">
    <span>© {C.YEAR} {C.BRAND.replace("&", "&amp;")}.</span>
    {demo}{credit}
    <nav aria-label="Pháp lý"><a href="privacy-policy.html">Chính sách bảo mật</a><a href="privacy-policy.html#nguon-anh">Nguồn ảnh minh họa</a></nav>
  </div></div>
</footer>
<button type="button" class="icon-btn to-top" data-to-top aria-label="Về đầu trang">{icon("up")}</button>'''


# ---------------------------------------------------------------- layout
def bundle_css(keys, sheets):
    """Gộp + rút gọn CSS thành assets/css/dist/<tên>.css (giữ nguyên thứ tự cascade). File nguồn không đổi."""
    name = "-".join(keys) or "base"
    parts = []
    for s in sheets:
        text = (ROOT / "assets" / "css" / f"{s}.css").read_text(encoding="utf-8")
        if not s.startswith("pages/"):  # dist/ sâu hơn assets/css/ một cấp
            text = re.sub(r"url\((['\"]?)\.\./", r"url(\1../../", text)
        parts.append(text)
    css = re.sub(r"/\*.*?\*/", "", "\n".join(parts), flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r" ?([{};,]) ?", r"\1", css).replace(";}", "}").strip()
    out = ROOT / "assets" / "css" / "dist"
    out.mkdir(exist_ok=True)
    (out / f"{name}.css").write_text("/* Tự sinh bởi tools/build.py — sửa file nguồn trong assets/css/ rồi build lại. */\n" + css + "\n", encoding="utf-8", newline="\n")
    return f"assets/css/dist/{name}.css"


def abs_url(path):
    return (C.SITE_URL + path) if C.SITE_URL else path


def organization_schema():
    s = {
        "@context": "https://schema.org",
        "@type": ["Organization", "EducationalOrganization"],
        "name": C.BRAND,
        "alternateName": "MUS Jewelry Design Institute",
        "logo": abs_url("assets/images/branding/logo-512.png"),
        "address": {"@type": "PostalAddress", "addressLocality": C.CITY, "addressCountry": "VN"},
        "sameAs": [C.FANPAGE],
    }
    if C.SITE_URL:
        s["url"] = C.SITE_URL
    if C.ADDRESS:
        s["address"]["streetAddress"] = C.ADDRESS
    if C.PHONE:
        s["telephone"] = C.PHONE
    if C.EMAIL:
        s["email"] = C.EMAIL
    return s


def layout(filename, title, desc, body, css=(), active="", crumbs=None, schema=(), og_image="banners/hero-atelier",
           scripts=(), body_attrs="", preload=None, consult=True, noindex=False, head_extra=""):
    full_title = title if "MUS" in title else f"{title} | {C.BRAND_SHORT}"
    schemas = [organization_schema(), *schema]
    if crumbs:
        trail = [("Trang chủ", "index.html"), *crumbs]
        schemas.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": abs_url(h or filename)} for i, (n, h) in enumerate(trail)]})
    ld = "\n".join('<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False, separators=(",", ":")) + "</script>" for s in schemas)
    sheets = ["fonts", "variables", "reset", "typography", "layout", "components", "header", "footer", "animations", *[f"pages/{c}" for c in css], "responsive"]
    if C.BUNDLE_CSS:
        links = f'<link rel="stylesheet" href="{bundle_css(css, sheets)}">'
    else:
        links = "\n".join(f'<link rel="stylesheet" href="assets/css/{s}.css">' for s in sheets)
    js = ["main", "navigation", "modal", "slider", "animations", "filters", "gallery", "forms", *scripts]
    # chỉ nạp module cần thiết
    if "data-slider" not in body and "data-hero" not in body:
        js.remove("slider")
    if "data-filter-scope" not in body and "data-tabs" not in body:
        js.remove("filters")
    if "data-lightbox" not in body:
        js.remove("gallery")
    script_tags = "\n".join(f'<script src="assets/js/{s}.js" defer></script>' for s in js)
    fonts = ["be-vietnam-pro-400-normal-latin", "be-vietnam-pro-400-normal-vietnamese", "be-vietnam-pro-500-normal-latin", "playfair-display-400-normal-latin", "playfair-display-400-normal-vietnamese"]
    preloads = "\n".join(f'<link rel="preload" href="assets/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>' for f in fonts)
    if preload:
        v = variants(preload)
        preloads += f'\n<link rel="preload" as="image" href="{v[-1][2]}" imagesrcset="{", ".join(f"{p} {w}w" for w, _, p in v)}" imagesizes="100vw" fetchpriority="high">'
    canonical = f'<link rel="canonical" href="{abs_url("" if filename == "index.html" else filename)}">\n<meta property="og:url" content="{abs_url(filename)}">' if C.SITE_URL else "<!-- canonical & og:url: sẽ sinh khi SITE_URL được cấu hình trong tools/config.py -->"
    robots = '<meta name="robots" content="noindex, follow">\n' if noindex else ""
    og = abs_url(src(og_image, 1200))
    main = body
    html = f'''<header-placeholder>
<a class="skip-link" href="#noi-dung">Bỏ qua đến nội dung chính</a>
<!-- partial: header -->
{header(active, filename)}
<!-- /partial: header -->
<main id="noi-dung" tabindex="-1">
{main}
</main>
<!-- partial: footer -->
{footer()}
<!-- /partial: footer -->
{dialogs(consult)}'''
    html = html.replace("<header-placeholder>\n", "")
    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(full_title, quote=False)}</title>
<meta name="description" content="{escape(desc, quote=True)}">
{robots}<meta name="theme-color" content="#F8F5F1">
{head_extra}<meta property="og:type" content="website">
<meta property="og:locale" content="vi_VN">
<meta property="og:site_name" content="{escape(C.BRAND)}">
<meta property="og:title" content="{escape(full_title, quote=True)}">
<meta property="og:description" content="{escape(desc, quote=True)}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
{canonical}
<link rel="icon" type="image/png" sizes="64x64" href="assets/images/branding/favicon.png">
<link rel="apple-touch-icon" href="assets/images/branding/apple-touch-icon.png">
{preloads}
{links}
<script>(function(d){{d.classList.add('js');setTimeout(function(){{if(!window.__musReady)d.classList.remove('js')}},4000)}})(document.documentElement)</script>
{script_tags}
{ld}
</head>
<body{" " + body_attrs if body_attrs else ""}>
{sprite(html)}
{html}
</body>
</html>
'''
