# -*- coding: utf-8 -*-
"""Danh mục khóa học, 5 trang chi tiết, tuyển sinh."""
import config as C
import data as D
from ui import (abs_url, accordion, banner, breadcrumb, btn, consult_btn, course, course_card, cta_band, demo_note, form,
                icon, img, layout, link_arrow, left_head, section_head, src, work, work_tile)


# ---------------------------------------------------------------- khối đặc trưng từng khóa
def sig_2d():
    steps = [("gallery/sketch-flower", "Phác thảo bố cục", "Dựng đường trục và nhịp điệu của món đồ."),
             ("gallery/ring-sketch", "Phát triển phương án", "So sánh nhiều biến thể cùng một ý tưởng."),
             ("gallery/ring-pink-stone", "Diễn tả chất liệu", "Lên màu kim loại, đá và bóng đổ.")]
    items = "".join(f'<figure class="sheet" data-reveal style="--delay:{i * 120}ms">{img(s, t, "(max-width: 767px) 92vw, 280px")}<figcaption><strong>{t}</strong>{d}</figcaption></figure>' for i, (s, t, d) in enumerate(steps))
    return f'''<section class="course-block" aria-labelledby="sig-title">
  <span class="label">Bảng vẽ</span><h2 id="sig-title">Ba lớp của một bản thiết kế</h2>
  <div class="sheets">{items}</div>
</section>'''


def sig_3d():
    return f'''<section class="course-block" aria-labelledby="sig-title">
  <span class="label">Không gian dựng hình</span><h2 id="sig-title">Từ khung dây đến phối cảnh</h2>
  <p class="muted">Kéo thanh trượt để so sánh cùng một mẫu nhẫn ở hai chế độ hiển thị.</p>
  <figure class="compare" data-compare>
    {img("courses/compare-solid", "Phối cảnh vật liệu vàng của chiếc nhẫn halo", "(max-width: 1023px) 92vw, 880px")}
    <div class="compare__top">{img("courses/compare-wire", "Khung dây 3D của chiếc nhẫn halo", "(max-width: 1023px) 92vw, 880px")}</div>
    <span class="compare__line" aria-hidden="true"></span>
    <label class="sr-only" for="compare-range">Tỷ lệ hiển thị khung dây</label>
    <input id="compare-range" type="range" min="0" max="100" value="50">
  </figure>
  <p class="note">Hình dựng minh họa cho bản demo, không phải bài làm của học viên.</p>
</section>'''


def sig_wax():
    steps = [("gallery/ring-sketch", "Phác & chuyển mẫu", "Từ bản vẽ sang phôi, chốt tỷ lệ."), ("gallery/craft-artisan", "Chạm khối", "Gọt giũa theo hình, tạo độ nổi."),
             ("gallery/craft-detail", "Chi tiết nhỏ", "Kiểm tra, làm mịn từng chi tiết."), ("gallery/ring-pink-stone", "Thành phẩm", "Hoàn thiện, đánh bóng, kiểm tra cuối.")]
    items = "".join(f'<li data-reveal style="--delay:{i * 100}ms"><div class="media ratio-1">{img(s, t, "(max-width: 767px) 44vw, 210px")}</div><span class="strip__num">{i + 1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (s, t, d) in enumerate(steps))
    return f'''<section class="course-block" aria-labelledby="sig-title">
  <span class="label">Một mẫu, bốn chặng</span><h2 id="sig-title">Theo chân một món trang sức</h2>
  <ol class="strip">{items}</ol>
  {link_arrow("Xem câu chuyện tác phẩm", "gallery-detail.html")}
</section>'''


def sig_gem():
    rows = [("Kim cương", "Carbon", "10", "#E9EEF2"), ("Ruby", "Corundum", "9", "#9B1B3A"), ("Sapphire", "Corundum", "9", "#1F3F8F"),
            ("Ngọc lục bảo", "Beryl", "7,5 – 8", "#0F6B45"), ("Amethyst", "Thạch anh", "7", "#6E3F8E"), ("Peridot", "Olivin", "6,5 – 7", "#8DA23A"), ("Ngọc trai", "Hữu cơ", "2,5 – 4,5", "#EDE6D8")]
    body = "".join(f'<tr><th scope="row"><span class="swatch" style="--c:{c}" aria-hidden="true"></span>{n}</th><td>{g}</td><td>{h}</td></tr>' for n, g, h, c in rows)
    return f'''<section class="course-block" aria-labelledby="sig-title">
  <span class="label">Tra cứu nhanh</span><h2 id="sig-title">Những viên đá thường gặp</h2>
  <div class="table-wrap"><table class="table gem-table"><thead><tr><th scope="col">Đá</th><th scope="col">Nhóm</th><th scope="col">Độ cứng Mohs</th></tr></thead><tbody>{body}</tbody></table></div>
  {link_arrow("Tìm hiểu thang độ cứng Mohs", "article-mohs.html")}
</section>'''


def sig_diamond():
    cs = [("Cut", "Giác cắt", "Tỷ lệ và độ đối xứng quyết định ánh sáng quay trở lại mắt."), ("Color", "Màu sắc", "Thang D đến Z cho kim cương không màu."),
          ("Clarity", "Độ tinh khiết", "Đặc điểm bên trong và bề mặt, xem ở 10x."), ("Carat", "Trọng lượng", "1 carat = 0,2 gram.")]
    items = "".join(f'<li class="feature"><span class="four__en">{en}</span><h3>{vi}</h3><p>{d}</p></li>' for en, vi, d in cs)
    return f'''<section class="course-block" aria-labelledby="sig-title">
  <span class="label">Nền tảng</span><h2 id="sig-title">Bốn chữ C</h2>
  <ul class="features features--4">{items}</ul>
  {link_arrow("Đọc bài viết về tiêu chuẩn 4C", "article-detail.html")}
</section>'''


TONES = {"2d": "blush", "3d": "sky", "che-tac": "mint", "ngoc-hoc": "sky", "chuyen-sau": "champagne"}
SIGNATURE = {"design-2d": sig_2d, "design-3d": sig_3d, "wax-carving": sig_wax, "gemology": sig_gem, "diamond-design": sig_diamond}
METHOD = {
    "design-2d": [("Thị phạm từng nét", "Quan sát người hướng dẫn vẽ mẫu, sau đó tự thực hiện."), ("Bài tập tăng dần", "Từ hình đơn đến bộ sưu tập."), ("Góp ý trên bài", "Chỉnh sửa trực tiếp, giải thích lý do.")],
    "design-3d": [("Làm theo dự án", "Mỗi kỹ thuật gắn với một mẫu trang sức cụ thể."), ("Kiểm tra khả thi", "Đối chiếu thông số với yêu cầu chế tác."), ("Phản hồi mô hình", "Rà lỗi, tối ưu cấu trúc dựng.")],
    "wax-carving": [("Học bằng tay", "Phần lớn thời lượng đề xuất dành cho thao tác thực."), ("Mẫu đối chiếu", "So sánh với mẫu chuẩn sau mỗi bước."), ("Kèm theo nhịp riêng", "Tiến độ theo khả năng của từng người.")],
    "gemology": [("Quan sát mẫu", "Soi, ghi chép và so sánh nhiều viên đá."), ("Phương pháp loại trừ", "Đi từ dấu hiệu đến kết luận có căn cứ."), ("Tình huống thực tế", "Trao đổi các trường hợp dễ nhầm lẫn.")],
    "diamond-design": [("Nghiên cứu mẫu", "Phân tích kết cấu trang sức cao cấp."), ("Xưởng ý tưởng", "Phát triển và phản biện phương án."), ("Bảo vệ đồ án", "Trình bày bộ thiết kế và nhận góp ý.")],
}


def course_page(c):
    lect = next(l for l in D.LECTURERS if l["slug"] == c["lecturer"])
    audience = "".join(f"<li>{a}</li>" for a in c["audience"])
    objectives = "".join(f"<li><div><h3>{o}</h3></div></li>" for o in c["objectives"])
    skills = "".join(f'<li class="feature">{icon(i, "icon--lg")}<h3>{t}</h3><p>{d}</p></li>' for i, t, d in c["skills"])
    modules = accordion([(t, '<ul class="list-gem">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>") for t, items in c["modules"]], numbered=True)
    method = "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in METHOD[c["slug"]])
    works = "".join(work_tile(k, "course", sizes="(max-width: 767px) 46vw, 290px") for k in c["works"])
    facts = [("clock", "Thời lượng"), ("bench", "Hình thức"), ("ruler", "Cấp độ"), ("calendar", "Lịch học")]
    facts_html = "".join(f'<div>{icon(i)}<dt>{t}</dt><dd>Liên hệ tư vấn</dd></div>' for i, t in facts)
    related = [x for x in D.COURSES if x["slug"] != c["slug"]]
    start = D.COURSES.index(c)
    related = (D.COURSES[start + 1:] + D.COURSES[:start])[:3]

    body = f'''{banner("Khóa học", c["headline"], c["lead"], c["banner"], c["alt"],
                     consult_btn("Đăng ký tư vấn", course_slug=c["slug"]) + btn("Xem lộ trình", "#lo-trinh", "btn--outline"), TONES[c["tag"]])}
{breadcrumb([("Khóa học", "courses.html"), (c["name"], None)])}
<div class="container course-layout">
  <div class="course-main">
    <section class="course-block" aria-labelledby="tong-quan">
      <span class="label">Tổng quan</span><h2 id="tong-quan">{c["name"]}</h2>
      {"".join(f'<p class="{"lead" if i == 0 else "muted"}">{p}</p>' for i, p in enumerate(c["overview"]))}
      <dl class="facts">{facts_html}</dl>
    </section>

    <section class="course-block" aria-labelledby="doi-tuong">
      <span class="label">Đối tượng</span><h2 id="doi-tuong">Chương trình dành cho ai</h2>
      <ul class="list-gem two-col">{audience}</ul>
    </section>

    <section class="course-block" aria-labelledby="muc-tieu">
      <span class="label">Mục tiêu đào tạo</span><h2 id="muc-tieu">Sau khóa học, bạn hướng tới</h2>
      <ol class="numbered">{objectives}</ol>
    </section>

    <section class="course-block" aria-labelledby="ky-nang">
      <span class="label">Kiến thức &amp; kỹ năng</span><h2 id="ky-nang">Hành trang đạt được</h2>
      <ul class="features">{skills}</ul>
    </section>

    {SIGNATURE[c["slug"]]()}

    <section class="course-block" aria-labelledby="lo-trinh">
      <span class="label">Lộ trình đào tạo</span><h2 id="lo-trinh">Đi từng chặng</h2>
      {modules}
      {demo_note("Lộ trình đề xuất để minh họa cấu trúc chương trình, chờ MUS xác nhận.")}
    </section>

    <section class="course-block" aria-labelledby="phuong-phap">
      <span class="label">Phương pháp</span><h2 id="phuong-phap">Cách chúng tôi giảng dạy</h2>
      <ol class="method">{method}</ol>
    </section>

    <section class="course-block" aria-labelledby="giang-vien">
      <span class="label">Đồng hành</span><h2 id="giang-vien">Giảng viên phụ trách</h2>
      <article class="mentor">
        <a class="media ratio-3x4" href="{lect["file"]}" tabindex="-1" aria-hidden="true">{img(lect["image"], "", "200px")}</a>
        <div><p class="card__meta"><b>{lect["field"]}</b></p><h3>{lect["title"]}</h3><p class="muted">{lect["intro"]}</p><p class="note">Họ tên và hồ sơ: đang cập nhật.</p>{link_arrow("Xem hồ sơ", lect["file"], lect["title"])}</div>
      </article>
    </section>

    <section class="course-block" aria-labelledby="tac-pham">
      <span class="label">Cảm hứng</span><h2 id="tac-pham">Tác phẩm liên quan</h2>
      <div class="works-3">{works}</div>
      {demo_note("Ảnh minh họa, không phải tác phẩm của học viên MUS.")}
    </section>

    <section class="course-block" aria-labelledby="hoc-phi">
      <span class="label">Thông tin ghi danh</span><h2 id="hoc-phi">Học phí &amp; lịch khai giảng</h2>
      <div class="tuition">
        <div><h3>Học phí</h3><p>MUS sẽ gửi mức học phí và hình thức đóng chính xác khi tư vấn.</p></div>
        <div><h3>Khai giảng</h3><p>Lịch được cập nhật theo từng đợt. Để lại thông tin để nhận lịch gần nhất.</p></div>
        <div class="tuition__cta">{consult_btn("Nhận học phí & lịch học", "btn--dark", c["slug"])}</div>
      </div>
    </section>

    <section class="course-block" aria-labelledby="hoi-dap">
      <span class="label">Hỏi đáp</span><h2 id="hoi-dap">Câu hỏi thường gặp</h2>
      {accordion(c["faq"])}
    </section>
  </div>

  <aside class="course-aside" aria-label="Đăng ký tư vấn">
    <div class="form-card" id="dang-ky" data-hide-cta>
      <h2 class="aside-title">Đăng ký tư vấn</h2>
      <p>{c["name"]}</p>
      {form("side", "compact", c["slug"], "Gửi đăng ký")}
    </div>
  </aside>
</div>

<section class="section section--cream">
  <div class="container">
    {section_head("Tiếp tục khám phá", "Khóa học liên quan")}
    <div class="cards related">{"".join(course_card(x) for x in related)}</div>
  </div>
</section>
{cta_band("Sẵn sàng cho chặng đầu tiên?", f"Trao đổi cùng MUS về khóa {c['name']} — lịch học, học phí và lộ trình phù hợp với bạn.", c["slug"], second=("Xem tất cả khóa học", "courses.html"))}
<div class="mobile-cta">
  <span><small>Khóa học</small>{c["name"]}</span>
  {consult_btn("Đăng ký", "btn--sm", c["slug"], arrow=False)}
</div>'''

    schema = {"@context": "https://schema.org", "@type": "Course", "name": c["name"], "description": c["short"],
              "image": abs_url(src(c["card"], 900)), "inLanguage": "vi",
              "provider": {"@type": "EducationalOrganization", "name": C.BRAND, "sameAs": C.FANPAGE}}
    return layout(c["file"], f"Khóa học {c['name']}", f"{c['short']} Đăng ký tư vấn khóa {c['name']} tại Viện MUS.", body,
                  css=["course", "gallery-tiles"], active="courses", crumbs=[("Khóa học", "courses.html"), (c["name"], None)],
                  schema=[schema], og_image=c["card"], body_attrs=f'data-course="{c["slug"]}" class="has-mobile-cta"')


# ---------------------------------------------------------------- danh mục
def catalogue():
    chips = "".join(f'<button type="button" class="chip" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}</button>' for k, t in D.COURSE_FILTERS)
    cards = "".join(f'''<article class="card catalog-card" data-tone="{c["tag"]}" data-item data-tags="{c["tag"]}" data-text="{c["name"]} {c["short"]} {c["lead"]}">
  <a class="media ratio-4x5" href="{c["file"]}" tabindex="-1" aria-hidden="true">{img(c["card"], "", "(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 430px")}</a>
  <div class="card__body">
    <h3><a href="{c["file"]}">{c["name"]}</a></h3>
    <p>{c["short"]}</p>
    <dl class="catalog-card__info"><div><dt>Thời lượng</dt><dd>Liên hệ</dd></div><div><dt>Khai giảng</dt><dd>Liên hệ</dd></div></dl>
    {link_arrow("Xem chi tiết", c["file"], c["name"])}
  </div>
</article>''' for c in D.COURSES)
    helper = f'''<article class="catalog-help" data-item data-nocount data-tags="all" data-text="tư vấn chọn khóa học">
  <h3>Chưa biết nên bắt đầu từ đâu?</h3>
  <p>Chia sẻ sở thích và nền tảng của bạn, MUS sẽ gợi ý lộ trình.</p>
  {consult_btn("Tư vấn cho tôi", "btn--sm", "chua-ro")}
</article>'''
    paths = [("pencil", "Tôi thích vẽ và sáng tạo trên giấy", "design-2d"), ("tools", "Tôi muốn tự tay làm ra sản phẩm", "wax-carving"),
             ("screen", "Tôi thích công nghệ và dựng hình", "design-3d"), ("gem", "Tôi muốn hiểu về đá quý", "gemology"), ("spark", "Tôi đã có nền tảng, muốn nâng cao", "diamond-design")]
    path_html = "".join(f'<li><a href="{course(s)["file"]}">{icon(i, "icon--lg")}<span class="path__q">{q}</span><span class="path__a">{course(s)["name"]}</span>{icon("arrow")}</a></li>' for i, q, s in paths)

    body = f'''{banner("Chương trình đào tạo", "Học nghề từ nét vẽ đến viên đá", "Năm chương trình cho những xuất phát điểm khác nhau — chọn một con đường, hoặc kết hợp để đi trọn hành trình.", "banners/courses", "Bộ trang sức kim cương hoa trên nền ánh sáng ngọc trai",
                     btn("Xem danh sách", "#danh-sach") + consult_btn("Nhờ tư vấn chọn khóa", "btn--outline", "chua-ro", arrow=False), "mint")}
{breadcrumb([("Khóa học", None)])}

<section class="section" id="danh-sach" data-filter-scope>
  <div class="container">
    {left_head("Danh mục", "Chương trình đào tạo", '<p class="muted catalog-intro">Lọc theo chuyên ngành hoặc tìm theo từ khóa. Thời lượng và học phí được tư vấn trực tiếp.</p>')}
    <div class="toolbar">
      <div class="chips chips--scroll" role="group" aria-label="Lọc khóa học">{chips}</div>
      <form class="search-field" role="search">{icon("search")}<label class="sr-only" for="course-search">Tìm khóa học</label><input id="course-search" type="search" placeholder="Tìm khóa học…" data-filter-input autocomplete="off"></form>
    </div>
    <p class="sr-only" aria-live="polite" data-filter-count></p>
    <div class="cards">{cards}{helper}</div>
    <p class="empty-state" data-filter-empty hidden>Chưa có khóa học khớp với lựa chọn của bạn. Hãy thử từ khóa khác hoặc liên hệ để được tư vấn.</p>
  </div>
</section>

<section class="section section--sky">
  <div class="container">
    {section_head("Tư vấn lựa chọn", "Bạn đang tìm điều gì?")}
    <ul class="paths" data-stagger="80">{path_html}</ul>
  </div>
</section>

<section class="section">
  <div class="container split split--wide-right split--top">
    <header class="stack" data-reveal><span class="label">Hỏi đáp</span><h2>Trước khi đăng ký</h2><p class="muted">Không thấy câu trả lời bạn cần? Hãy nhắn cho chúng tôi.</p>{link_arrow("Gửi câu hỏi", "contact.html")}</header>
    <div data-reveal>{accordion(D.FAQ_GENERAL)}</div>
  </div>
</section>
{cta_band()}'''
    items = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": abs_url(c["file"]), "name": c["name"]} for i, c in enumerate(D.COURSES)]}
    return layout("courses.html", "Chương trình đào tạo trang sức", "Danh mục khóa học tại Viện MUS: thiết kế trang sức 2D, 3D, tạo dáng sáp tay, ngọc học và thiết kế trang sức kim cương chuyên sâu.",
                  body, css=["courses"], active="courses", crumbs=[("Khóa học", None)], schema=[items], og_image="banners/courses")


# ---------------------------------------------------------------- tuyển sinh
def admissions():
    programs = "".join(f'''<li><a href="{c["file"]}"><span class="media ratio-4x5">{img(c["card"], "", "(max-width: 767px) 40vw, 250px")}</span><span class="program__name">{c["name"]}</span></a></li>''' for c in D.COURSES)
    chips = '<button type="button" class="chip" data-filter="all" aria-pressed="true">Tất cả</button>' + "".join(
        f'<button type="button" class="chip" data-filter="{c["slug"]}" aria-pressed="false">{c["name"].split(" – ")[0].replace("Thiết kế trang sức ", "").replace("Tạo dáng trang sức bằng sáp tay", "Sáp tay").replace("kim cương chuyên sâu", "Kim cương")}</button>' for c in D.COURSES)
    rows = "".join(f'''<tr data-item data-tags="{c["slug"]}"><th scope="row"><a href="{c["file"]}">{c["name"]}</a></th><td data-label="Khai giảng">Đang cập nhật</td><td data-label="Lịch học">Đang cập nhật</td><td data-label="Hình thức">Liên hệ tư vấn</td><td>{consult_btn("Nhận lịch", "btn--outline btn--sm", c["slug"], arrow=False)}</td></tr>''' for c in D.COURSES)
    process = [("Lựa chọn khóa học", "Xem chương trình, chọn khóa phù hợp hoặc nhờ gợi ý."), ("Gửi thông tin đăng ký", "Điền biểu mẫu ngắn — không cần tạo tài khoản."),
               ("Nhận tư vấn chương trình", "Trao đổi về lộ trình, lịch học và học phí."), ("Xác nhận nhập học", "Chốt thông tin và chuẩn bị buổi học đầu tiên.")]
    process_html = "".join(f'<li><span class="flow__num">{i + 1}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(process))
    audience = [("spark", "Người mới bắt đầu", "Yêu trang sức, muốn tìm hiểu nghề một cách bài bản."), ("tools", "Thợ kim hoàn", "Muốn bổ sung tư duy thiết kế và công nghệ."),
                ("pencil", "Người làm sáng tạo", "Học mỹ thuật, thiết kế muốn mở sang trang sức."), ("career", "Chủ thương hiệu, kinh doanh", "Muốn chủ động mẫu và hiểu vật liệu.")]
    audience_html = "".join(f'<li class="feature">{icon(i, "icon--lg")}<h3>{t}</h3><p>{d}</p></li>' for i, t, d in audience)
    contact = [("facebook", "Fanpage MUS", f'<a href="{C.FANPAGE}" target="_blank" rel="noopener">Nhắn tin trên Facebook</a>'),
               ("phone", "Hotline", f'<a href="tel:{C.PHONE}">{C.PHONE}</a>' if C.PHONE else "Đang cập nhật"),
               ("mail", "Email", f'<a href="mailto:{C.EMAIL}">{C.EMAIL}</a>' if C.EMAIL else "Đang cập nhật"),
               ("pin", "Địa điểm", C.ADDRESS or f"{C.CITY} — địa chỉ đang cập nhật")]
    contact_html = "".join(f'<li class="feature">{icon(i, "icon--lg")}<h3>{t}</h3><p>{v}</p></li>' for i, t, v in contact)

    body = f'''{banner("Tuyển sinh", "Cánh cửa vào nghề kim hoàn", "Đăng ký để được tư vấn chương trình, lịch khai giảng và học phí. Không cần tạo tài khoản.", "banners/admissions", "Giảng viên hướng dẫn học viên cùng thiết kế trang sức",
                     btn("Đăng ký ngay", "#dang-ky") + btn("Xem lịch khai giảng", "#lich-khai-giang", "btn--outline"), "blush")}
{breadcrumb([("Tuyển sinh", None)])}

<section class="section">
  <div class="container">
    {section_head("Chương trình", "Năm hướng đào tạo", "Mỗi chương trình có mục tiêu riêng và có thể kết hợp với nhau.")}
    <ul class="programs" data-stagger="90">{programs}</ul>
  </div>
</section>

<section class="section section--cream" id="lich-khai-giang" data-filter-scope>
  <div class="container">
    {left_head("Lịch khai giảng", "Chọn khóa, nhận lịch")}
    <div class="chips chips--scroll schedule-chips" role="group" aria-label="Lọc theo khóa học">{chips}</div>
    <table class="table schedule"><caption class="sr-only">Lịch khai giảng các khóa học</caption>
      <thead><tr><th scope="col">Khóa học</th><th scope="col">Khai giảng</th><th scope="col">Lịch học</th><th scope="col">Hình thức</th><th scope="col"><span class="sr-only">Đăng ký</span></th></tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </div>
</section>

<section class="section section--emerald">
  <div class="container">
    {section_head("Quy trình", "Bốn bước ghi danh")}
    <ol class="flow" data-stagger="110">{process_html}</ol>
  </div>
</section>

<section class="section">
  <div class="container">
    {section_head("Đối tượng tuyển sinh", "Ai có thể theo học")}
    <ul class="features features--4" data-stagger="80">{audience_html}</ul>
  </div>
</section>

<section class="section section--cream" id="dang-ky" data-hide-cta>
  <div class="container split split--wide-right split--top">
    <div class="stack" data-reveal>
      <span class="label">Đăng ký</span><h2>Gửi thông tin cho MUS</h2>
      <p class="muted">Điền càng rõ mục tiêu của bạn, buổi tư vấn càng hữu ích.</p>
      <ul class="list-gem"><li>Không mất phí đăng ký nhận tư vấn</li><li>Không cần tạo tài khoản</li><li>Thông tin chỉ dùng để liên hệ tư vấn</li></ul>
      <div class="media ratio-4x3 admission-photo">{img("about/ring-hand", "Cận cảnh nhẫn đá hồng trong tay thợ chế tác", "(max-width: 1023px) 92vw, 440px")}</div>
    </div>
    <div class="form-card" data-reveal><h3>Phiếu đăng ký tư vấn</h3><p>Các trường không ghi “không bắt buộc” là bắt buộc.</p>{form("admission", "full")}</div>
  </div>
</section>

<section class="section" id="hoi-dap">
  <div class="container container--narrow">
    {section_head("Hỏi đáp", "Câu hỏi thường gặp")}
    {accordion(D.FAQ_GENERAL)}
  </div>
</section>

<section class="section section--white">
  <div class="container">
    {section_head("Liên hệ trực tiếp", "Trò chuyện với chúng tôi")}
    <ul class="features features--4">{contact_html}</ul>
  </div>
</section>'''
    return layout("admissions.html", "Tuyển sinh và lịch khai giảng", "Thông tin tuyển sinh Viện MUS: các khóa thiết kế, chế tác trang sức, quy trình ghi danh và biểu mẫu đăng ký tư vấn.",
                  body, css=["admissions"], active="admissions", crumbs=[("Tuyển sinh", None)], og_image="banners/admissions", consult=True)


def build():
    pages = {"courses.html": catalogue(), "admissions.html": admissions()}
    for c in D.COURSES:
        pages[c["file"]] = course_page(c)
    return pages
