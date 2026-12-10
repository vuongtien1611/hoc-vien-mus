# -*- coding: utf-8 -*-
"""Giới thiệu, giảng viên, thư viện tác phẩm, chi tiết tác phẩm."""
import config as C
import data as D
from ui import (abs_url, banner, breadcrumb, btn, consult_btn, course, course_card, cta_band, demo_note, event_card, icon,
                img, layout, lecturer_card, left_head, link_arrow, section_head, slider, src, work, work_tile)

BRAND_HTML = C.BRAND.replace("&", "&amp;")


# ---------------------------------------------------------------- giới thiệu
def about():
    values = [("eye", "Tỉ mỉ", "Trân trọng từng chi tiết nhỏ nhất của tác phẩm."), ("spark", "Sáng tạo", "Khuyến khích mỗi người tìm ngôn ngữ riêng."),
              ("check", "Trung thực", "Nói đúng về vật liệu, đá quý và tay nghề."), ("book", "Kế thừa", "Gìn giữ kỹ nghệ thủ công, đón nhận công nghệ mới.")]
    values_html = "".join(f'<li class="feature">{icon(i, "icon--lg")}<h3>{t}</h3><p>{d}</p></li>' for i, t, d in values)
    method = [("Quan sát", "Xem mẫu thật, phân tích hình khối và kết cấu."), ("Thị phạm", "Người hướng dẫn làm mẫu và giải thích lý do của từng bước."),
              ("Thực hành", "Người học tự làm, được sửa ngay trên bài."), ("Đồ án", "Kết nối kỹ năng thành một tác phẩm hoàn chỉnh.")]
    method_html = "".join(f"<li><div><h3>{t}</h3><p>{d}</p></div></li>" for t, d in method)
    space = [("about/classroom", "Phòng thiết kế", "wide"), ("about/workbench", "Bàn thợ", ""), ("about/tools", "Dụng cụ chế tác", ""),
             ("about/torch", "Góc hoàn thiện", ""), ("about/rolling", "Làm việc nhóm", "")]
    space_html = "".join(f'<figure class="{cls}"><span class="media">{img(s, t, "(max-width: 767px) 80vw, 640px" if cls else "(max-width: 767px) 80vw, 340px")}</span><figcaption>{t}</figcaption></figure>' for s, t, cls in space)

    body = f'''{banner("Về chúng tôi", "Gìn giữ kỹ nghệ, khơi mở sáng tạo", f"{BRAND_HTML} — đào tạo thiết kế trang sức chuyên nghiệp, chuyên sâu tại {C.CITY}.", "banners/about", "Nghệ nhân trẻ chế tác trang sức bên cửa sổ nhìn ra thành phố",
                     btn("Câu chuyện MUS", "#cau-chuyen") + btn("Xem chương trình", "courses.html", "btn--outline"), "cream")}
{breadcrumb([("Giới thiệu", None)])}

<section class="section" id="cau-chuyen">
  <div class="container story">
    <div class="story__text stack" data-reveal>
      <span class="label">Câu chuyện</span>
      <h2>Bắt đầu từ một đôi tay</h2>
      <p class="lead dropcap">Trang sức là nghệ thuật ở khoảng cách rất gần: nằm trên da, đi cùng người đeo qua những ngày đáng nhớ. Làm ra nó cần con mắt của người thiết kế và sự kiên nhẫn của người thợ.</p>
      <p class="muted">{BRAND_HTML} được hình thành quanh mối quan tâm ấy: đào tạo thiết kế trang sức chuyên nghiệp, chuyên sâu, để người học không chỉ vẽ đẹp mà còn hiểu món đồ được làm ra thế nào.</p>
      {demo_note("Lịch sử hình thành, năm thành lập và người sáng lập: chờ MUS cung cấp để hoàn thiện mục này.")}
    </div>
    <figure class="story__img media" data-reveal="image">{img("about/hands", "Bàn tay người thợ tỉ mỉ gắn đá lên chiếc nhẫn hoa", "(max-width: 1023px) 70vw, 460px")}</figure>
    <figure class="story__img2 media" data-reveal="image">{img("about/vise", "Học viên chăm chú làm việc tại bàn chế tác", "(max-width: 1023px) 46vw, 300px")}</figure>
  </div>
</section>

<section class="section section--emerald vm">
  <div class="container vm__grid">
    <article data-reveal><span class="label">Tầm nhìn</span><h2>Nơi ươm những nhà thiết kế</h2><p>Trở thành địa chỉ đào tạo trang sức được tin cậy, nơi kỹ nghệ kim hoàn Việt tiếp nối bằng tư duy thiết kế đương đại.</p></article>
    <article data-reveal style="--delay:140ms"><span class="label">Sứ mệnh</span><h2>Trao nghề bằng sự tận tâm</h2><p>Giúp người học đi từ đam mê đến năng lực thật: biết hình thành ý tưởng, lựa chọn vật liệu và hoàn thiện tác phẩm.</p></article>
    {demo_note("Tầm nhìn và sứ mệnh là nội dung đề xuất, chờ MUS duyệt.", "vm__note")}
  </div>
</section>

<section class="section section--cream">
  <div class="container split">
    <figure class="media ratio-4x3 frame" data-reveal="image">{img("about/soldering", "Nghệ nhân chế tác một món trang sức hoa tại bàn làm việc", "(max-width: 1023px) 92vw, 640px")}</figure>
    <div class="stack" data-reveal>
      <span class="label">Triết lý đào tạo</span>
      <blockquote class="philosophy">“Hiểu vật liệu rồi mới tự do sáng tạo.”</blockquote>
      <p class="muted">Ý tưởng hay cần được kiểm chứng bằng kim loại, sáp và đá. Vì vậy thiết kế và chế tác không tách rời nhau trong cách chúng tôi dạy và học.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    {section_head("Giá trị cốt lõi", "Điều chúng tôi gìn giữ")}
    <ul class="features features--4" data-stagger="90">{values_html}</ul>
  </div>
</section>

<section class="section section--white">
  <div class="container split split--top">
    <div class="stack" data-reveal><span class="label">Phương pháp</span><h2>Học bằng làm</h2><p class="muted">Bốn nhịp lặp lại trong mỗi chặng học.</p>
      <figure class="media ratio-4x3 method-img">{img("about/sketch", "Bản phác thảo trang sức hoa trên bàn thiết kế", "(max-width: 1023px) 92vw, 600px")}</figure></div>
    <ol class="numbered" data-reveal>{method_html}</ol>
  </div>
</section>

<section class="section section--cream">
  <div class="container">
    {left_head("Đội ngũ", "Giảng viên &amp; nghệ nhân", link_arrow("Xem tất cả", "lecturers.html"))}
    {slider([lecturer_card(l) for l in D.LECTURERS], "Đội ngũ giảng viên", "slider--4")}
  </div>
</section>

<section class="section section--white">
  <div class="container">
    {section_head("Không gian", "Học tập &amp; xưởng chế tác")}
    <div class="walk">{space_html}</div>
    {demo_note("Ảnh minh họa không gian xưởng kim hoàn, chưa phải cơ sở của MUS.")}
  </div>
</section>

<section class="section">
  <div class="container">
    {left_head("Hoạt động", "Nhịp sống nghề", link_arrow("Tất cả sự kiện", "events.html"))}
    <div class="cards" data-stagger="100">{"".join(event_card(e) for e in D.EVENTS[:3])}</div>
  </div>
</section>
{cta_band()}'''
    return layout("about.html", "Giới thiệu Viện MUS", f"Câu chuyện, triết lý đào tạo và giá trị của {C.BRAND} — đào tạo thiết kế trang sức chuyên nghiệp tại TP. Hồ Chí Minh.",
                  body, css=["about"], active="about", crumbs=[("Giới thiệu", None)], og_image="banners/about")


# ---------------------------------------------------------------- giảng viên
def lecturers():
    chips = "".join(f'<button type="button" class="chip" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}</button>'
                    for k, t in [("all", "Tất cả"), ("thiet-ke", "Thiết kế"), ("che-tac", "Chế tác"), ("ngoc-hoc", "Ngọc học")])
    cards = "".join(lecturer_card(l, 2, f' data-item data-tags="{l["tag"]}"') for l in D.LECTURERS)
    body = f'''{banner("Người truyền nghề", "Giảng viên &amp; nghệ nhân", "Mỗi chuyên ngành có một người dẫn đường — cùng bạn rèn con mắt, đôi tay và kỷ luật của nghề.", "banners/lecturers", "Nghệ nhân chế tác trang sức hoa tại bàn làm việc", tone="sky")}
{breadcrumb([("Giới thiệu", "about.html"), ("Giảng viên", None)])}
<section class="section" data-filter-scope>
  <div class="container">
    <div class="chips chips--center chips--scroll" role="group" aria-label="Lọc theo chuyên môn">{chips}</div>
    <div class="portraits">{cards}</div>
    <p class="empty-state" data-filter-empty hidden>Chưa có hồ sơ ở chuyên môn này.</p>
    {demo_note("Hồ sơ minh họa theo chuyên môn, ảnh là ảnh công việc minh họa. Họ tên, chân dung, kinh nghiệm sẽ cập nhật khi MUS cung cấp.", "portraits__note")}
  </div>
</section>
{cta_band("Học cùng người làm nghề", "Cho chúng tôi biết chuyên ngành bạn quan tâm để được tư vấn đúng người.", second=("Khám phá khóa học", "courses.html"))}'''
    return layout("lecturers.html", "Đội ngũ giảng viên và nghệ nhân", "Giảng viên, nghệ nhân và chuyên gia theo chuyên ngành thiết kế, chế tác trang sức và ngọc học tại Viện MUS.",
                  body, css=["lecturers"], active="about", crumbs=[("Giới thiệu", "about.html"), ("Giảng viên", None)], og_image="banners/lecturers")


def lecturer_detail(l):
    areas = "".join(f"<li>{a}</li>" for a in l["areas"])
    works = "".join(work_tile(k, "lecturer") for k in l["works"])
    courses = "".join(course_card(course(s)) for s in l["courses"])
    i = D.LECTURERS.index(l)
    related = (D.LECTURERS[i + 1:] + D.LECTURERS[:i])[:4]
    body = f'''<div class="profile-top">{breadcrumb([("Giảng viên", "lecturers.html"), (l["title"], None)])}</div>
<section class="profile" data-tone="sky">
  <div class="container profile__grid">
    <figure class="profile__portrait frame">{img(l["image"], f"Ảnh minh họa công việc: {l['field']}", "(max-width: 1023px) 80vw, 520px", eager=True)}</figure>
    <div class="stack">
      <span class="label">{l["field"]}</span>
      <h1>{l["title"]}</h1>
      <p class="profile__name">Họ tên: đang cập nhật</p>
      <p class="profile__intro">{l["intro"]}</p>
      <div class="actions">{consult_btn("Tư vấn khóa học", course_slug=l["courses"][0])}{btn("Tất cả giảng viên", "lecturers.html", "btn--outline")}</div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container split split--top">
    <div class="stack" data-reveal><span class="label">Chuyên môn</span><h2>Lĩnh vực đào tạo</h2><ul class="list-gem areas">{areas}</ul></div>
    <div class="stack" data-reveal><span class="label">Kinh nghiệm</span><h2>Hành trình nghề</h2>
      <p class="muted">Quá trình công tác, đào tạo và các dấu mốc nghề nghiệp sẽ được công bố khi MUS cung cấp thông tin đã xác minh.</p>
      {demo_note("Không có thành tích hay chứng chỉ nào được tự bổ sung. Đây là khung trình bày hồ sơ.")}
    </div>
  </div>
</section>

<section class="section section--blush">
  <div class="container">
    {section_head("Tác phẩm", "Tiêu biểu theo chuyên môn")}
    <div class="trio">{works}</div>
    {demo_note("Ảnh minh họa, không phải tác phẩm cá nhân của giảng viên.")}
  </div>
</section>

<section class="section section--cream">
  <div class="container">
    {left_head("Giảng dạy", "Khóa học phụ trách", link_arrow("Tất cả khóa học", "courses.html"))}
    <div class="cards cards--2 taught">{courses}</div>
  </div>
</section>

<section class="section">
  <div class="container">
    {left_head("Cùng đội ngũ", "Giảng viên khác")}
    {slider([lecturer_card(x) for x in related], "Giảng viên liên quan", "slider--4")}
  </div>
</section>
{cta_band(course_slug=l["courses"][0])}'''
    return layout(l["file"], f"{l['title']} — {l['field']}", f"{l['title']} tại Viện MUS: {l['intro']}", body, css=["lecturers", "gallery-tiles"], active="about",
                  crumbs=[("Giảng viên", "lecturers.html"), (l["title"], None)], og_image=l["image"])


# ---------------------------------------------------------------- thư viện
def gallery():
    chips = "".join(f'<button type="button" class="chip" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}</button>' for k, t in D.GALLERY_FILTERS)
    tiles = "".join(work_tile(w[0], "gallery", attrs=f' data-item data-tags="{w[2]}"', sizes="(max-width: 767px) 48vw, (max-width: 1199px) 32vw, 340px") for w in D.WORKS)
    body = f'''{banner("Triển lãm trực tuyến", "Thư viện tác phẩm", "Nhẫn, dây chuyền, bông tai, bản phác thảo và những khoảnh khắc chế tác — nơi cảm hứng gặp kỹ thuật.", "banners/gallery", "Dây chuyền và bông tai kim cương trên nền lụa champagne", tone="cream")}
{breadcrumb([("Tác phẩm", None)])}

<section class="section section--tight feature-work">
  <div class="container split split--wide-left">
    <a class="media ratio-16x9" href="gallery-detail.html" data-reveal="image">{img("gallery/story-ring", "Nhẫn đá hồng hoa nở trên khối đá, cạnh dải lụa champagne", "(max-width: 1023px) 92vw, 760px")}</a>
    <div class="stack" data-reveal>
      <span class="label">Câu chuyện tác phẩm</span>
      <h2>Nhẫn hoa đá hồng</h2>
      <p class="muted">Từ một bản phác thảo, qua bàn thợ, đến thành phẩm. Xem trọn từng chặng.</p>
      {btn("Xem quá trình", "gallery-detail.html", "btn--dark")}
    </div>
  </div>
</section>

<section class="section section--dark" data-filter-scope>
  <div class="container">
    <h2 class="sr-only">Toàn bộ tác phẩm</h2>
    <div class="chips chips--center chips--scroll" role="group" aria-label="Lọc theo loại tác phẩm">{chips}</div>
    <p class="note center gallery-count" aria-live="polite" data-filter-count></p>
    <div class="masonry">{tiles}</div>
    <p class="empty-state" data-filter-empty hidden>Chưa có tác phẩm trong mục này.</p>
    {demo_note('Hình ảnh minh họa cho bản demo — không phải tác phẩm của học viên MUS. <a href="privacy-policy.html#nguon-anh">Xem nguồn ảnh</a>.', "gallery-demo")}
  </div>
</section>
{cta_band("Tác phẩm tiếp theo có thể là của bạn", "Bắt đầu từ một nét vẽ — chúng tôi sẽ cùng bạn đi phần còn lại.")}'''
    return layout("gallery.html", "Thư viện tác phẩm trang sức", "Thư viện tác phẩm theo phong cách triển lãm: nhẫn, dây chuyền, bông tai, vòng tay, bản vẽ 2D và thiết kế 3D.",
                  body, css=["gallery", "gallery-tiles"], active="gallery", crumbs=[("Tác phẩm", None)], og_image="banners/gallery")


def gallery_detail():
    chapters = [
        ("01", "Ý tưởng sáng tạo", "Từ một bông hoa", "Cánh hoa xếp lớp quanh viên đá chủ — chỉ vài nét bút để chốt tỷ lệ giữa đá, cánh hoa và thân nhẫn.", "gallery/ring-sketch", "Bản phác thảo chiếc nhẫn hoa đá hồng trên giấy", "Bản phác thảo"),
        ("02", "Quá trình thiết kế", "Đối chiếu với bản vẽ", "Nhà thiết kế cầm mẫu lên, đặt cạnh bản vẽ để kiểm tra tỷ lệ và đường cong trước khi gắn đá.", "gallery/design-atelier", "Nhà thiết kế cầm chiếc nhẫn để đối chiếu với bản vẽ", "Đối chiếu bản vẽ"),
        ("03", "Kiểm tra mẫu", "Gắn đá bằng nhíp", "Từng viên đá nhỏ được đặt và kiểm tra dưới ánh sáng. Sai lệch nhỏ nhất cũng hiện rõ trên bề mặt hoàn thiện.", "gallery/ring-rose-closeup", "Cận cảnh chiếc nhẫn đá hồng đang được gắn đá bằng nhíp", "Gắn đá"),
    ]
    chapters_html = "".join(f'''<section class="chapter{" chapter--flip" if i % 2 else ""}">
  <div class="container split">
    <figure data-reveal="image">{img(s, alt, "(max-width: 1023px) 92vw, 660px")}<figcaption>{cap}</figcaption></figure>
    <div class="stack" data-reveal><span class="chapter__num" aria-hidden="true">{n}</span><span class="label">{label}</span><h2>{title}</h2><p class="muted">{text}</p></div>
  </div>
</section>''' for i, (n, label, title, text, s, alt, cap) in enumerate(chapters))
    detail = "".join(work_tile(k, "detail") for k in ["ring-pink-stone", "ring-sketch", "design-atelier", "ring-rose-closeup"])
    related = "".join(work_tile(k, "related") for k in ["craft-detail", "craft-bench", "sketch-flower", "ring-flower-rock"])

    body = f'''{breadcrumb([("Tác phẩm", "gallery.html"), ("Nhẫn hoa đá hồng", None)])}
<section class="art-hero" data-tone="champagne">
  <figure class="art-hero__img">{img("gallery/story-ring", "Nhẫn đá hồng hoa nở trên khối đá, cạnh dải lụa champagne", "(max-width: 1023px) 100vw, 56vw", eager=True)}</figure>
  <div class="art-hero__text">
    <span class="label">Câu chuyện tác phẩm</span>
    <h1>Nhẫn hoa đá hồng</h1>
    <dl class="art-meta">
      <div><dt>Chất liệu</dt><dd>Vàng, đá hồng, kim cương (theo hình minh họa)</dd></div>
      <div><dt>Các chặng</dt><dd>Phác thảo, đối chiếu, gắn đá, hoàn thiện</dd></div>
      <div><dt>Nguồn ảnh</dt><dd>Ảnh minh họa do chủ dự án cung cấp</dd></div>
    </dl>
    <p class="note">Trang minh họa cách trình bày một tác phẩm qua từng chặng. Đây không phải tác phẩm của học viên hay giảng viên MUS; hình ảnh chỉ để minh họa giao diện.</p>
  </div>
</section>
{chapters_html}

<section class="section section--emerald">
  <div class="container finished">
    <span class="label">Hoàn thiện</span>
    <h2>Thành phẩm dưới ánh sáng</h2>
    <figure data-reveal="image">{img("gallery/ring-diamond-set", "Nhẫn hoa kim cương dưới ánh sáng studio", "(max-width: 1023px) 92vw, 760px")}</figure>
    <p>Sau khi hoàn thiện, bề mặt được đánh bóng và kiểm tra lần cuối dưới ánh sáng; các lớp cánh hoa và hạt đá nhỏ hiện lên rõ.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    {section_head("Gallery", "Chi tiết từng chặng", "Chạm vào ảnh để phóng to.")}
    <div class="quad">{detail}</div>
  </div>
</section>

<section class="section section--cream">
  <div class="container split split--wide-right">
    <div class="stack" data-reveal><span class="label">Khóa học liên quan</span><h2>Học kỹ thuật này</h2><p class="muted">Câu chuyện trên bắt đầu từ bản phác thảo — chặng đầu tiên của chương trình Thiết kế trang sức 2D.</p>{consult_btn("Đăng ký tư vấn", "btn--dark", "design-2d")}</div>
    <div data-reveal>{course_card(course("design-2d"), 3, "(max-width: 1023px) 92vw, 760px")}</div>
  </div>
</section>

<section class="section">
  <div class="container">
    {left_head("Tiếp tục tham quan", "Tác phẩm liên quan", link_arrow("Về thư viện", "gallery.html"))}
    <div class="quad">{related}</div>
  </div>
</section>'''
    art = {"@context": "https://schema.org", "@type": "CreativeWork", "name": "Nhẫn hoa đá hồng", "image": abs_url(src("gallery/story-ring", 900))}
    return layout("gallery-detail.html", "Nhẫn hoa đá hồng — từ phác thảo đến thành phẩm", "Câu chuyện minh họa một món trang sức: ý tưởng, bản phác thảo, đối chiếu, gắn đá và thành phẩm.",
                  body, css=["gallery", "gallery-tiles"], active="gallery", crumbs=[("Tác phẩm", "gallery.html"), ("Nhẫn hoa đá hồng", None)], schema=[art], og_image="gallery/story-ring")


def build():
    pages = {"about.html": about(), "lecturers.html": lecturers(), "gallery.html": gallery(), "gallery-detail.html": gallery_detail()}
    for l in D.LECTURERS:
        pages[l["file"]] = lecturer_detail(l)
    return pages
