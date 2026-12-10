# -*- coding: utf-8 -*-
"""Sự kiện, tin tức, liên hệ, tìm kiếm, chính sách bảo mật, 404."""
import json
import re
from html import escape, unescape
from urllib.parse import urlparse

import config as C
import data as D
from ui import (ROOT, abs_url, article_card, banner, breadcrumb, btn, consult_btn, course, course_card, cta_band, demo_note,
                event_card, form, icon, img, layout, left_head, link_arrow, section_head, src, work_tile)

BRAND_HTML = C.BRAND.replace("&", "&amp;")


def chips(filters):
    return "".join(f'<button type="button" class="chip" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}</button>' for k, t in filters)


def when_of(e):
    return "Mẫu trình bày" if e["status"] == "past" else "Lịch đang cập nhật"


# ---------------------------------------------------------------- sự kiện
def events():
    top = D.EVENTS[0]
    upcoming = [e for e in D.EVENTS if e["status"] == "upcoming"]
    past = [e for e in D.EVENTS if e["status"] == "past"]
    cards = lambda items: "".join(event_card(e, 3, f' data-item data-tags="{e["type"]}"') for e in items)
    rows = "".join(f'''<li>
  <span class="agenda__when">{icon("calendar")}{when_of(e)}</span>
  <div><h3><a href="{e["file"]}">{e["title"]}</a></h3><p>{e["who"]}</p></div>
  {link_arrow("Chi tiết", e["file"], e["title"])}
</li>''' for e in D.EVENTS if e["type"] == "workshop")
    past_html = "".join(f'''<article class="past" data-item data-tags="{e["type"]}">
  <a class="media ratio-16x9" href="{e["file"]}" tabindex="-1" aria-hidden="true">{img(e["image"], "", "(max-width: 1023px) 92vw, 700px")}</a>
  <div class="stack"><p class="card__meta"><b>{e["type_label"]}</b><span>{when_of(e)}</span></p><h3><a href="{e["file"]}">{e["title"]}</a></h3><p class="muted">{e["desc"]}</p>{link_arrow("Xem lại", e["file"], e["title"])}</div>
</article>''' for e in past)

    body = f'''{banner("Workshop · Hội thảo · Triển lãm", "Sự kiện tại MUS", "Những buổi gặp gỡ để chạm vào vật liệu, thử một kỹ thuật và trò chuyện cùng người làm nghề.", "banners/events", "Không gian triển lãm trang sức với các tác phẩm vàng trưng bày trên mannequin",
                     btn("Sự kiện sắp tới", "#sap-dien-ra") + btn("Nhận thông tin", "#nhan-tin", "btn--outline"), "sky")}
{breadcrumb([("Sự kiện", None)])}

<section class="spotlight" data-tone="blush" aria-labelledby="spot-title">
  <figure class="spotlight__img">{img(top["image"], top["alt"], "(max-width: 1023px) 100vw, 55vw")}</figure>
  <div class="spotlight__text stack" data-reveal>
    <span class="label">Sự kiện nổi bật</span>
    <h2 id="spot-title">{top["title"]}</h2>
    <p>{top["desc"]}</p>
    <ul class="meta-lines"><li>{icon("calendar")}Thời gian: đang cập nhật</li><li>{icon("pin")}Địa điểm: đang cập nhật</li></ul>
    <div class="actions">{btn("Xem chi tiết", top["file"])}</div>
  </div>
</section>

<div data-filter-scope>
<section class="section" id="sap-dien-ra">
  <div class="container">
    {section_head("Lịch hoạt động", "Sắp diễn ra")}
    <div class="chips chips--center chips--scroll" role="group" aria-label="Lọc theo loại sự kiện">{chips([("all", "Tất cả"), ("workshop", "Workshop"), ("hoi-thao", "Hội thảo"), ("trien-lam", "Triển lãm")])}</div>
    <div class="event-group"><div class="cards">{cards(upcoming)}</div><p class="empty-state group-empty">Chưa có sự kiện sắp diễn ra ở loại này.</p></div>
    {demo_note("Các sự kiện là mẫu trình bày, chưa phải lịch đã công bố. Thời gian và địa điểm sẽ cập nhật khi MUS xác nhận.", "events-note")}
  </div>
</section>

<section class="section section--cream past-wrap">
  <div class="container">
    {left_head("Đã diễn ra", "Nhìn lại dấu ấn")}
    <div class="event-group">{past_html}<p class="empty-state group-empty">Chưa có sự kiện đã diễn ra ở loại này.</p></div>
  </div>
</section>
</div>

<section class="section section--mint">
  <div class="container split split--top split--wide-right">
    <div class="stack" data-reveal><span class="label">Workshop</span><h2>Danh sách trải nghiệm</h2><p class="muted">Buổi học ngắn dành cho người muốn thử trước khi chọn một lộ trình dài.</p></div>
    <ul class="agenda" data-reveal>{rows}</ul>
  </div>
</section>

<section class="section section--cream" id="nhan-tin" data-hide-cta>
  <div class="container split">
    <div class="stack" data-reveal><span class="label">Nhận thông tin</span><h2>Đừng bỏ lỡ buổi gặp tới</h2><p class="muted">Để lại thông tin và chương trình bạn quan tâm. Bạn cũng có thể theo dõi Fanpage để xem hoạt động mới nhất.</p>
      <a class="link-arrow" href="{C.FANPAGE}" target="_blank" rel="noopener">Theo dõi Fanpage MUS{icon("arrow")}</a></div>
    <div class="form-card" data-reveal><h3>Nhận lịch sự kiện</h3>{form("events", "compact", submit="Nhận thông tin sự kiện")}</div>
  </div>
</section>'''
    return layout("events.html", "Workshop, hội thảo và triển lãm trang sức", "Hoạt động tại Viện MUS: workshop chạm khắc sáp, vẽ trang sức, chuyên đề đá quý và triển lãm đồ án.",
                  body, css=["events"], active="events", crumbs=[("Sự kiện", None)], og_image="banners/events")


def event_detail(e):
    c = course(e["course"])
    past = e["status"] == "past"
    program = "".join(f'<li data-reveal><span class="timeline__step">{t}</span><p>{d}</p></li>' for t, d in e["program"])
    facts = [("calendar", "Thời gian", "Mẫu trình bày" if past else "Đang cập nhật"), ("pin", "Địa điểm", "Đang cập nhật"),
             ("teacher", "Đối tượng", e["who"].rstrip(".")), ("info", "Chi phí tham dự", "Liên hệ MUS")]
    facts_html = "".join(f"<div>{icon(i)}<dt>{k}</dt><dd>{v}</dd></div>" for i, k, v in facts)
    gallery = "".join(work_tile(k, "event") for k in e["gallery"])
    others = [x for x in D.EVENTS if x["slug"] != e["slug"]][:3]
    if past:
        signup = f'''<section class="section section--cream">
  <div class="container center stack" data-reveal><span class="label">Sự kiện tiếp theo</span><h2>Hẹn gặp ở lần sau</h2><p class="muted">Sự kiện dạng này đã khép lại. Xem các hoạt động sắp tới hoặc để lại thông tin nhận lịch.</p><div class="actions">{btn("Sự kiện sắp tới", "events.html#sap-dien-ra", "btn--dark")}{btn("Nhận thông tin", "events.html#nhan-tin", "btn--outline")}</div></div>
</section>'''
    else:
        signup = f'''<section class="section section--cream" id="dang-ky-su-kien" data-hide-cta>
  <div class="container split">
    <div class="stack" data-reveal><span class="label">Đăng ký tham dự</span><h2>Giữ một chỗ cho bạn</h2><p class="muted">Để lại thông tin, MUS sẽ liên hệ khi lịch được xác nhận. Khóa học liên quan được chọn sẵn để tư vấn viên hiểu mối quan tâm của bạn.</p>{demo_note("Biểu mẫu demo: chưa gửi đến MUS. Vui lòng nhắn Fanpage nếu bạn muốn đăng ký thật.")}</div>
    <div class="form-card" data-reveal><h3>Đăng ký sự kiện</h3>{form("event-" + e["slug"], "compact", e["course"], "Đăng ký tham dự")}</div>
  </div>
</section>'''

    body = f'''<div class="crumb-top">{breadcrumb([("Sự kiện", "events.html"), (e["type_label"], None)])}</div>
{banner(f"{e['type_label']} · {when_of(e)}", e["title"], e["desc"], e["image"], e["alt"],
       btn("Xem lại chương trình" if past else "Đăng ký tham dự", "#chuong-trinh" if past else "#dang-ky-su-kien") + (btn("Chương trình", "#chuong-trinh", "btn--outline") if not past else ""), "sky")}

<div class="container"><dl class="facts-bar">{facts_html}</dl></div>

<section class="section" id="chuong-trinh">
  <div class="container split split--top split--wide-right">
    <div class="stack sticky-col" data-reveal><span class="label">Chương trình</span><h2>Nội dung buổi gặp</h2><p class="muted">Khung nội dung đề xuất; thời lượng từng phần sẽ công bố cùng lịch chính thức.</p></div>
    <ol class="timeline">{program}</ol>
  </div>
</section>

<section class="section section--blush">
  <div class="container">
    {section_head("Hình ảnh", "Cảm hứng của chủ đề")}
    <div class="trio-gallery">{gallery}</div>
    {demo_note("Ảnh minh họa chủ đề, không phải ảnh chụp tại sự kiện của MUS.")}
  </div>
</section>
{signup}

<section class="section">
  <div class="container split split--wide-right">
    <div class="stack" data-reveal><span class="label">Muốn đi xa hơn</span><h2>Học bài bản</h2><p class="muted">Nếu buổi gặp khơi lên hứng thú, đây là chương trình nối tiếp.</p>{consult_btn("Tư vấn khóa học", "btn--dark", c["slug"])}</div>
    <div data-reveal>{course_card(c, 3, "(max-width: 1023px) 92vw, 760px")}</div>
  </div>
</section>

<section class="section section--white">
  <div class="container">
    {left_head("Xem thêm", "Sự kiện khác", link_arrow("Tất cả sự kiện", "events.html"))}
    <div class="cards">{"".join(event_card(x) for x in others)}</div>
  </div>
</section>'''
    # Không sinh JSON-LD Event khi chưa có ngày và địa điểm thật.
    return layout(e["file"], e["title"], e["desc"], body, css=["events", "gallery-tiles"], active="events",
                  crumbs=[("Sự kiện", "events.html"), (e["title"], None)], og_image=e["image"])


# ---------------------------------------------------------------- tin tức
def news():
    top = D.ARTICLES[0]
    cards = "".join(article_card(a, 3, f' data-item data-tags="{a["cat"]}" data-text="{escape(a["title"] + " " + a["desc"] + " " + a["cat_label"], quote=True)}"') for a in D.ARTICLES)
    body = f'''{banner("Tạp chí MUS", "Tin tức &amp; kiến thức", "Thiết kế, đá quý, kỹ thuật chế tác và những chuyện bên bàn thợ.", "banners/news", "Cận cảnh bàn tay gắn đá lên chiếc nhẫn hoa", tone="blush")}
{breadcrumb([("Tin tức", None)])}

<section class="section lead-story" aria-labelledby="lead-title">
  <div class="container split split--wide-left">
    <a class="media ratio-3x2" href="{top["file"]}" tabindex="-1" aria-hidden="true" data-reveal="image">{img(top["image"], "", "(max-width: 1023px) 92vw, 760px")}</a>
    <div class="stack" data-reveal>
      <span class="label">Bài nổi bật</span>
      <p class="card__meta"><b>{top["cat_label"]}</b><span>Bài viết mẫu</span></p>
      <h2 id="lead-title"><a href="{top["file"]}">{top["title"]}</a></h2>
      <p class="muted">{top["desc"]}</p>
      {btn("Đọc bài viết", top["file"], "btn--dark")}
    </div>
  </div>
</section>

<section class="section section--cream" id="tat-ca" data-filter-scope data-per-page="4">
  <div class="container">
    <h2 class="sr-only">Tất cả bài viết</h2>
    <div class="toolbar">
      <div class="chips chips--scroll" role="group" aria-label="Lọc theo chuyên mục">{chips(D.NEWS_FILTERS)}</div>
      <form class="search-field" role="search">{icon("search")}<label class="sr-only" for="news-search">Tìm bài viết</label><input id="news-search" type="search" placeholder="Tìm bài viết" data-filter-input autocomplete="off"></form>
    </div>
    <p class="note" aria-live="polite" data-filter-count></p>
    <div class="cards cards--2 news-grid">{cards}</div>
    <p class="empty-state" data-filter-empty hidden>Không có bài viết phù hợp. Hãy thử từ khóa khác.</p>
    <nav class="pager" data-pager aria-label="Phân trang" hidden></nav>
  </div>
</section>
{cta_band("Đọc rồi, giờ thử làm", "Kiến thức trở thành kỹ năng khi bạn ngồi vào bàn thợ.")}'''
    return layout("news.html", "Tin tức và kiến thức trang sức", "Bài viết về thiết kế trang sức, đá quý, kỹ thuật chế tác, xu hướng và hoạt động tại Viện MUS.",
                  body, css=["news"], active="news", crumbs=[("Tin tức", None)], og_image="banners/news")


INLINE_IMG = {
    "article-detail.html": ("gallery/necklace-leaf", "Dây chuyền kim cương hình lá", "Ảnh minh họa: nhiều viên giác cắt được xếp theo nhịp lớn dần."),
    "article-lost-wax.html": ("gallery/craft-bench", "Học viên thực hành tại bàn thợ", "Mỗi chi tiết trên mẫu cần được kiểm tra kỹ trước khi đúc."),
    "article-sketching.html": ("gallery/sketch-flower", "Phác thảo nhẫn hoa trên giấy", "Nhiều phương án đặt cạnh nhau giúp so sánh tỷ lệ."),
    "article-mohs.html": ("news/stones", "Ruby, sapphire và ngọc lục bảo cạnh kính lúp", "Quan sát kỹ viên đá trước khi chọn kiểu ổ."),
    "article-trends.html": ("gallery/story-ring", "Nhẫn đá hồng hoa nở", "Cánh hoa xếp lớp quanh viên đá chủ."),
    "article-studio.html": ("about/workbench", "Bàn làm việc của nhà thiết kế", "Bản vẽ và dụng cụ nằm trong tầm tay."),
}


def slugify(text):
    table = str.maketrans("àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ",
                          "aaaaaaaaaaaaaaaaaeeeeeeeeeeeiiiiiooooooooooooooooouuuuuuuuuuuyyyyyd")
    return re.sub(r"[^a-z0-9]+", "-", text.lower().translate(table)).strip("-")


def article_body(a):
    out, toc, seen_h2 = [], [], 0
    image, alt, caption = INLINE_IMG[a["file"]]
    figure = f'<figure>{img(image, alt, "(max-width: 767px) 92vw, 720px")}<figcaption>{caption}</figcaption></figure>'
    for kind, value in a["body"]:
        if kind == "h2":
            seen_h2 += 1
            if seen_h2 == 3:
                out.append(figure)
                figure = ""
            anchor = slugify(value)
            toc.append((anchor, value))
            out.append(f'<h2 id="{anchor}">{value}</h2>')
        elif kind == "p":
            out.append(f"<p>{value}</p>")
        elif kind == "quote":
            out.append(f"<blockquote><p>{value}</p></blockquote>")
        elif kind == "ul":
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in value) + "</ul>")
        elif kind == "table":
            head = "".join(f'<th scope="col">{x}</th>' for x in value[0])
            rows = "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{x}</td>" for x in r[1:]) + "</tr>" for r in value[1:])
            out.append(f'<div class="table-wrap"><table class="table"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
    if figure:
        out.append(figure)
    return "".join(out), toc


def article(a):
    content, toc = article_body(a)
    c = course(a["course"])
    toc_html = "".join(f'<li><a href="#{k}">{v}</a></li>' for k, v in toc)
    same = [x for x in D.ARTICLES if x is not a and x["cat"] == a["cat"]]
    rest = [x for x in D.ARTICLES if x is not a and x["cat"] != a["cat"]]
    related = "".join(article_card(x) for x in (same + rest)[:3])
    body = f'''<div class="crumb-top">{breadcrumb([("Tin tức", "news.html"), (a["cat_label"], f'news.html?loc={a["cat"]}#tat-ca')])}</div>
<article>
  <header class="article-head container">
    <p class="card__meta"><b>{a["cat_label"]}</b><span>Bài viết mẫu · Ngày đăng cập nhật khi xuất bản</span></p>
    <h1>{a["title"]}</h1>
    <p class="lead">{a["desc"]}</p>
  </header>
  <figure class="article-cover container">{img(a["image"], a["alt"], "(max-width: 1100px) 94vw, 1080px", eager=True)}</figure>
  <div class="container article-layout">
    <aside class="article-side">
      <nav class="toc" aria-labelledby="toc-title"><h2 id="toc-title">Mục lục</h2><ol>{toc_html}</ol></nav>
      <div class="share"><span>Chia sẻ</span>
        <a class="icon-btn" data-share="facebook" href="https://www.facebook.com/sharer/sharer.php" target="_blank" rel="noopener" aria-label="Chia sẻ lên Facebook (mở tab mới)">{icon("facebook")}</a>
        <button type="button" class="icon-btn" data-share="copy" aria-label="Sao chép liên kết">{icon("link")}</button>
      </div>
    </aside>
    <div class="prose article-body">
      <p class="article-intro">{a["intro"]}</p>
      {content}
      {demo_note("Bài viết mẫu mang tính tổng quan để minh họa bố cục, chờ giảng viên MUS biên tập trước khi xuất bản chính thức.")}
      <aside class="article-course">
        <a class="media ratio-4x3" href="{c["file"]}" tabindex="-1" aria-hidden="true">{img(c["card"], "", "(max-width: 767px) 92vw, 280px")}</a>
        <div><span class="label">Khóa học liên quan</span><p class="article-course__name">{c["name"]}</p><p>{c["short"]}</p>
          <div class="actions">{btn("Xem khóa học", c["file"], "btn--dark btn--sm")}{consult_btn("Tư vấn", "btn--outline btn--sm", c["slug"], False)}</div></div>
      </aside>
    </div>
  </div>
</article>

<section class="section section--cream">
  <div class="container">
    {left_head("Đọc tiếp", "Bài viết liên quan", link_arrow("Tất cả bài viết", "news.html"))}
    <div class="cards">{related}</div>
  </div>
</section>'''
    schema = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
              "image": abs_url(src(a["image"], 1200)), "inLanguage": "vi", "articleSection": a["cat_label"],
              "author": {"@type": "Organization", "name": C.BRAND}, "publisher": {"@type": "Organization", "name": C.BRAND}}
    return layout(a["file"], a["title"], a["desc"], body, css=["news"], active="news",
                  crumbs=[("Tin tức", "news.html"), (a["title"], None)], schema=[schema], og_image=a["image"])


# ---------------------------------------------------------------- liên hệ
def contact():
    pending = '<span class="pending">Đang cập nhật</span>'
    rows = [("pin", "Địa chỉ", C.ADDRESS or f'{C.CITY}<br><span class="pending">Địa chỉ chi tiết đang cập nhật</span>'),
            ("phone", "Hotline", f'<a href="tel:{C.PHONE}">{C.PHONE}</a>' if C.PHONE else pending),
            ("mail", "Email", f'<a href="mailto:{C.EMAIL}">{C.EMAIL}</a>' if C.EMAIL else pending),
            ("clock", "Giờ làm việc", C.HOURS or pending),
            ("facebook", "Facebook", f'<a href="{C.FANPAGE}" target="_blank" rel="noopener">facebook.com/vientrangsucmus</a>')]
    rows_html = "".join(f"<div>{icon(i)}<dt>{k}</dt><dd>{v}</dd></div>" for i, k, v in rows)
    if C.MAP_EMBED_URL and C.ADDRESS:
        place = f'<iframe class="map" src="{C.MAP_EMBED_URL}" title="Bản đồ đến {BRAND_HTML}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>'
    else:
        place = f'''<div class="panel-pending map-pending">{icon("pin", "icon--lg")}<h2>Bản đồ đang chờ địa chỉ chính thức</h2><p>Google Maps sẽ được gắn khi MUS xác nhận địa chỉ. Trước khi đến, vui lòng nhắn Fanpage để được hướng dẫn.</p><a class="link-arrow" href="{C.FANPAGE}" target="_blank" rel="noopener">Nhắn Fanpage MUS{icon("arrow")}</a></div>'''
    body = f'''{banner("Liên hệ", "Ghé chơi, trò chuyện về nghề", "Hỏi về khóa học, lịch khai giảng, workshop hoặc hợp tác — chúng tôi lắng nghe.", "banners/contact", "Nhẫn đá hồng, bản phác thảo và dụng cụ trên bàn thiết kế", tone="mint")}
{breadcrumb([("Liên hệ", None)])}
<section class="section">
  <div class="container contact">
    <div class="contact__info" data-reveal>
      <span class="label">Thông tin</span>
      <h2>{BRAND_HTML}</h2>
      <p class="muted">Đào tạo thiết kế trang sức chuyên nghiệp, chuyên sâu.</p>
      <dl class="contact-list">{rows_html}</dl>
    </div>
    <div class="form-card" data-reveal data-hide-cta>
      <h2>Gửi lời nhắn</h2>
      <p>Chọn chủ đề để lời nhắn đến đúng người.</p>
      {form("contact", "contact", submit="Gửi liên hệ")}
    </div>
  </div>
</section>
<section class="map-wrap" aria-label="Bản đồ">{place}</section>
<section class="section section--cream">
  <div class="container split split--top split--wide-right">
    <div class="stack" data-reveal><span class="label">Trước khi gửi</span><h2>Có thể bạn đang hỏi</h2>{link_arrow("Thông tin tuyển sinh", "admissions.html")}</div>
    <div data-reveal>{__import__("ui").accordion(D.FAQ_GENERAL)}</div>
  </div>
</section>'''
    return layout("contact.html", "Liên hệ Viện MUS", f"Liên hệ {C.BRAND} tại {C.CITY} để được tư vấn khóa học thiết kế và chế tác trang sức.",
                  body, css=["contact"], active="contact", crumbs=[("Liên hệ", None)], og_image="banners/contact")


# ---------------------------------------------------------------- tìm kiếm
TAG_NAMES = dict(D.GALLERY_FILTERS)


def search_index():
    plain = lambda s: unescape(re.sub(r"<[^>]+>", "", s))
    items = []
    add = lambda url, title, type_, desc, keywords="": items.append({"url": url, "title": plain(title), "type": type_, "desc": plain(desc), "keywords": plain(keywords)})
    for c in D.COURSES:
        words = [c["lead"], *c["audience"], *c["objectives"], *(s[1] for s in c["skills"]), *(m[0] for m in c["modules"])]
        add(c["file"], c["name"], "Khóa học", c["short"], " ".join(words) + " học phí lịch khai giảng")
    for l in D.LECTURERS:
        add(l["file"], l["title"], "Giảng viên", l["intro"], " ".join([l["field"], *l["areas"]]))
    for e in D.EVENTS:
        add(e["file"], e["title"], "Sự kiện", e["desc"], e["type_label"] + " " + " ".join(d for _, d in e["program"]))
    for a in D.ARTICLES:
        text = [a["intro"]]
        for kind, value in a["body"]:
            if kind in ("h2", "p", "quote"):
                text.append(value)
        add(a["file"], a["title"], "Bài viết", a["desc"], a["cat_label"] + " " + " ".join(text))
    for key, title, tags, desc in D.WORKS + D.PROCESS:
        names = " ".join(TAG_NAMES.get(t, "") for t in tags.split())
        url = "gallery-detail.html" if key == D.WORK_DETAIL_KEY else "gallery.html?loc=" + tags.split()[0]
        add(url, title, "Tác phẩm", f"{names} — {desc}", names)
    for url, title, desc, keywords in [
        ("about.html", "Giới thiệu Viện MUS", "Câu chuyện, triết lý đào tạo và giá trị cốt lõi.", "viện học viện tầm nhìn sứ mệnh xưởng"),
        ("courses.html", "Chương trình đào tạo", "Tất cả khóa học thiết kế, chế tác và ngọc học.", "khóa học danh mục"),
        ("admissions.html", "Tuyển sinh", "Quy trình đăng ký, lịch khai giảng, câu hỏi thường gặp.", "đăng ký học phí tư vấn khai giảng"),
        ("gallery.html", "Thư viện tác phẩm", "Nhẫn, dây chuyền, bông tai, vòng tay, bản vẽ và mô hình 3D.", "triển lãm portfolio"),
        ("events.html", "Sự kiện", "Workshop, hội thảo, triển lãm.", "workshop hội thảo"),
        ("contact.html", "Liên hệ", "Thông tin liên hệ và biểu mẫu gửi lời nhắn.", "địa chỉ hotline email facebook"),
        ("privacy-policy.html", "Chính sách bảo mật", "Cách website xử lý dữ liệu và nguồn ảnh minh họa.", "quyền riêng tư dữ liệu bản quyền ảnh"),
    ]:
        add(url, title, "Trang", desc, keywords)
    (ROOT / "assets" / "js" / "search-index.js").write_text(
        "/* Tự sinh bởi tools/build.py — không sửa tay. */\nwindow.MUS_SEARCH=" + json.dumps(items, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8", newline="\n")


def search():
    suggest = "".join(f'<button type="button" class="chip" data-search-suggest>{t}</button>' for t in ["3D", "sáp", "kim cương", "đá quý", "nhẫn", "workshop"])
    quick = "".join(f'<li><a href="{c["file"]}">{c["name"]}</a></li>' for c in D.COURSES)
    body = f'''<section class="search-hero">
  <div class="container container--narrow">
    <span class="label">Tìm kiếm</span>
    <h1>Bạn đang tìm điều gì?</h1>
    <form class="search-big" action="search.html" method="get" role="search" data-search-page-form>
      <label class="sr-only" for="search-page-input">Từ khóa</label>
      <input id="search-page-input" type="search" name="q" placeholder="Khóa học, tác phẩm, bài viết…" autocomplete="off">
      <button class="btn" type="submit">Tìm{icon("search")}</button>
    </form>
    <div class="chips search-suggest" role="group" aria-label="Từ khóa gợi ý">{suggest}</div>
  </div>
</section>
<section class="section section--tight">
  <div class="container container--narrow">
    <p class="search-status" role="status" aria-live="polite" data-search-status></p>
    <div class="chips" data-search-types role="group" aria-label="Lọc theo loại kết quả"></div>
    <ol class="results" data-search-results></ol>
    <noscript><p class="empty-state">Tìm kiếm cần JavaScript. Bạn có thể xem nhanh các chương trình:</p><ul class="list-gem">{quick}</ul></noscript>
  </div>
</section>
<section class="section section--cream">
  <div class="container">
    {left_head("Khám phá", "Chương trình đào tạo", link_arrow("Tất cả khóa học", "courses.html"))}
    <div class="cards">{"".join(course_card(c) for c in D.COURSES[:3])}</div>
  </div>
</section>'''
    return layout("search.html", "Tìm kiếm", "Tìm khóa học, tác phẩm, bài viết và sự kiện trên website Viện MUS.", body, css=["misc"],
                  crumbs=None, scripts=["search-index", "search"], noindex=True)


# ---------------------------------------------------------------- chính sách bảo mật
def credits():
    data = json.loads((ROOT / "tools" / "images.json").read_text(encoding="utf-8"))
    grouped = {}
    for key, v in data.items():
        grouped.setdefault(v["page"], {**v, "keys": []})["keys"].append(key)
    rows = []
    for v in sorted(grouped.values(), key=lambda x: x["title"].lower()):
        title = re.sub(r"^File:|\.(jpe?g|png|tiff?|webp)$", "", unescape(v["title"]), flags=re.I)
        creator = unescape(re.sub(r"<[^>]+>", "", unescape(v.get("creator") or "")))
        creator = re.sub(r"\s*-\s*https?://\S*$", "", creator).strip() or "Không rõ"
        source = "Wikimedia Commons" if v["src"] == "commons" else "Cleveland Museum of Art"
        rows.append(f'<tr><th scope="row"><a href="{escape(v["page"], quote=True)}" target="_blank" rel="noopener">{escape(title)}</a></th><td>{escape(creator)}</td><td>{escape(v["lic"])}</td><td>{source}</td></tr>')
    return "".join(rows), len(rows)


def privacy():
    rows, total = credits()
    sections = [
        ("pham-vi", "Phạm vi áp dụng", f"<p>Trang này mô tả cách website của {BRAND_HTML} xử lý thông tin của bạn <strong>ở giai đoạn bản demo giao diện</strong>. Đây là bản dự thảo: MUS cần rà soát, bổ sung đơn vị chịu trách nhiệm và kênh liên hệ trước khi vận hành chính thức.</p>"),
        ("du-lieu", "Thông tin bạn nhập", "<p>Các biểu mẫu tư vấn, sự kiện và liên hệ có thể yêu cầu:</p><ul><li>Họ và tên;</li><li>Số điện thoại;</li><li>Email (không bắt buộc);</li><li>Khóa học hoặc chủ đề quan tâm, nội dung lời nhắn.</li></ul><p>Vui lòng không nhập thông tin nhạy cảm như số giấy tờ tùy thân hoặc thông tin tài chính.</p>"),
        ("luu-tru", "Nơi dữ liệu được lưu", f'<p>Website hiện <strong>chưa có máy chủ nhận dữ liệu</strong>. Khi bạn bấm gửi, thông tin chỉ được lưu trong bộ nhớ <code>localStorage</code> của chính trình duyệt đang dùng (tối đa 20 lượt gần nhất). MUS không nhận được dữ liệu này và website không gửi nó đến dịch vụ bên ngoài.</p><p>Dữ liệu còn trên thiết bị cho đến khi bạn xóa. Nếu dùng máy chung, hãy xóa sau khi thử:</p><p><button type="button" class="btn btn--dark" data-clear-demo>Xóa dữ liệu demo trên trình duyệt này</button></p>'),
        ("cookie", "Cookie và công cụ theo dõi", "<p>Website không đặt cookie và không cài công cụ phân tích hay quảng cáo. Phông chữ và hình ảnh được tải từ chính website.</p><p>Khi bạn mở liên kết đến Facebook hoặc trang nguồn ảnh, chính sách của các dịch vụ đó sẽ áp dụng.</p>"),
        ("sau-nay", "Khi hệ thống đăng ký hoạt động", "<p>Trước khi kết nối máy chủ để nhận đăng ký, chính sách này cần được cập nhật: mục đích thu thập, thời gian lưu trữ, người được truy cập, cách yêu cầu chỉnh sửa hoặc xóa dữ liệu, phù hợp quy định pháp luật Việt Nam về bảo vệ dữ liệu cá nhân.</p>"),
        ("lien-he", "Liên hệ", f'<p>Câu hỏi về quyền riêng tư có thể gửi qua <a href="{C.FANPAGE}" target="_blank" rel="noopener">Fanpage MUS</a>' + (f' hoặc <a href="mailto:{C.EMAIL}">{C.EMAIL}</a>' if C.EMAIL else "") + ".</p>"),
    ]
    toc = "".join(f'<li><a href="#{k}">{t}</a></li>' for k, t, _ in sections) + '<li><a href="#nguon-anh">Nguồn ảnh minh họa</a></li>'
    content = "".join(f'<h2 id="{k}">{t}</h2>{b}' for k, t, b in sections)
    body = f'''<section class="plain-hero"><div class="container"><span class="label">Pháp lý</span><h1>Chính sách bảo mật</h1><p>Bản dự thảo cho giai đoạn demo.</p></div></section>
{breadcrumb([("Chính sách bảo mật", None)])}
<section class="section section--tight">
  <div class="container legal">
    <nav class="toc legal__toc" aria-label="Mục lục"><h2>Mục lục</h2><ol>{toc}</ol></nav>
    <div class="prose">{content}</div>
  </div>
</section>
<section class="section section--cream" id="nguon-anh">
  <div class="container">
    {left_head("Ghi công", "Nguồn ảnh minh họa")}
    <div class="prose credits-intro">
      <p>Ảnh trên bản demo dùng giấy phép mở hoặc thuộc phạm vi công cộng và <strong>không phải hình ảnh của MUS</strong>. Ảnh đã được cắt khung, thu nhỏ, chuyển sang WebP. Các ảnh theo giấy phép CC BY-SA sau khi chỉnh sửa vẫn được chia sẻ theo cùng giấy phép.</p>
      <ul>
        <li>Mô hình 3D (khung dây và phối cảnh nhẫn) được dựng bằng mã riêng cho bản demo.</li>
        <li>Logo MUS lấy từ ảnh đại diện công khai trên Fanpage của viện và đổi sang tông champagne; MUS cần cung cấp tệp logo gốc.</li>
        <li>Phông Playfair Display và Be Vietnam Pro dùng theo giấy phép SIL Open Font License.</li>
        <li>Các ảnh chân dung, không gian xưởng và trang sức champagne trên website (trang chủ, banner, thư viện tác phẩm, giảng viên, tin tức…) do chủ dự án cung cấp để minh họa giao diện (không nằm trong danh sách bên dưới). Đây là hình minh họa, <strong>không phải học viên, giảng viên, cơ sở hay sản phẩm thực của MUS</strong>; nguồn gốc và quyền sử dụng cần được MUS xác nhận trước khi vận hành chính thức.</li>
      </ul>
    </div>
    <details class="credits"><summary>Danh sách {total} ảnh và tác giả</summary>
      <div class="table-wrap" tabindex="0" role="region" aria-label="Bảng nguồn ảnh"><table class="table"><thead><tr><th scope="col">Tác phẩm</th><th scope="col">Tác giả</th><th scope="col">Giấy phép</th><th scope="col">Nguồn</th></tr></thead><tbody>{rows}</tbody></table></div>
    </details>
  </div>
</section>'''
    return layout("privacy-policy.html", "Chính sách bảo mật", "Cách website Viện MUS xử lý dữ liệu biểu mẫu ở giai đoạn demo và danh sách nguồn ảnh minh họa.",
                  body, css=["misc"], crumbs=[("Chính sách bảo mật", None)], consult=True)


# ---------------------------------------------------------------- 404
def not_found():
    # Trang 404 có thể được phục vụ ở đường dẫn lồng nhau (GitHub Pages…): đặt <base> để tài nguyên tương đối vẫn đúng.
    root = urlparse(C.SITE_URL).path if C.SITE_URL else ""
    base = ("<script>(function(l){if(l.protocol.indexOf('http')!==0||/\\/404\\.html$/.test(l.pathname))return;var r=" + json.dumps(root) +
            r"||(/\.github\.io$/.test(l.hostname)?'/'+(l.pathname.split('/')[1]||'')+'/':'');r=r.replace(/\/+$/,'/');"
            "if(!r||l.pathname.replace(/[^\\/]*$/,'')===r)return;var b=document.createElement('base');b.href=r;document.head.appendChild(b)})(location)</script>\n")
    body = f'''<section class="lost" data-tone="cream">
  <div class="container lost__grid">
    <div class="lost__text">
      <p class="lost__num" aria-hidden="true">404</p>
      <h1>Viên đá này lạc khỏi ổ</h1>
      <p>Trang bạn tìm không tồn tại hoặc đã được chuyển đi. Hãy quay về trang chủ hoặc thử tìm kiếm.</p>
      <div class="actions">{btn("Về trang chủ", "index.html")}{btn("Khóa học", "courses.html", "btn--outline")}{btn("Tìm kiếm", "search.html", "btn--outline")}</div>
    </div>
    <figure class="lost__img media" data-reveal="image">{img("banners/cta", "", "(max-width: 1023px) 100vw, 46vw", eager=True)}</figure>
  </div>
</section>'''
    return layout("404.html", "Không tìm thấy trang", "Trang bạn tìm không tồn tại.", body, css=["misc"], noindex=True, head_extra=base)


def build():
    search_index()
    pages = {"events.html": events(), "news.html": news(), "contact.html": contact(), "search.html": search(),
             "privacy-policy.html": privacy(), "404.html": not_found()}
    for e in D.EVENTS:
        pages[e["file"]] = event_detail(e)
    for a in D.ARTICLES:
        pages[a["file"]] = article(a)
    return pages
