# -*- coding: utf-8 -*-
"""Trang chủ — Modern Luxury: Hero · Khóa học · Chương trình nổi bật · Tác phẩm · Inside MUS · Hoạt động · CTA."""
import config as C
import data as D
from ui import (btn, consult_btn, course, course_card, cta_band, icon, img, layout, link_arrow, slider, variants, work, work_tile)

# (ảnh, alt, nhãn, tiêu đề, mô tả, vị trí ảnh, tông chữ)
SLIDES = [
    ("home/hero-4", "Lễ tốt nghiệp học viên Viện Thiết kế Trang sức MUS", "Lễ tốt nghiệp · Học viên MUS",
     "Vững tay nghề,<br>sẵn sàng tỏa sáng.", "Đồng hành cùng học viên từ những buổi học đầu tiên đến ngày tốt nghiệp và bước vào nghề.", "50% 45%", "light"),
    ("home/hero-1", "Nghệ nhân trẻ chế tác trang sức bên cửa sổ nhìn ra thành phố", "MUS Jewellery Institute",
     "Sáng tạo<br>không giới hạn.", "Đào tạo thiết kế và chế tác trang sức trong môi trường nghệ thuật chuyên nghiệp.", "50% 40%", "dark"),
    ("home/hero-2", "Người mẫu đeo dây chuyền kim cương giữa những dải lụa trong suốt", "Thiết kế trang sức",
     "Từ nét vẽ đến<br>tác phẩm.", "Học đủ chặng của một món trang sức: ý tưởng, thiết kế, chế tác và hoàn thiện.", "70% 35%", "dark"),
    ("home/hero-3", "Người mẫu đeo bông tai và dây chuyền đá hồng trên nền ánh sáng ngọc trai", "Ngọc học & chế tác",
     "Mỗi viên đá,<br>một câu chuyện.", "Hiểu vật liệu để thiết kế có chủ đích và chế tác tinh xảo.", "100% 35%", "dark"),
]
SLIDE_CTA = {"light": "btn--light", "dark": ""}


def mobile_set(image):
    return ", ".join(f"{p} {w}w" for w, _, p in variants(image + "-m"))


def hero():
    slides, dots = [], []
    for i, (image, alt, label, title, text, pos, tone) in enumerate(SLIDES):
        tag = "h1" if i == 0 else "h2"
        slides.append(f'''<div class="hero__slide hero__slide--{tone}{" is-active" if i == 0 else ""}" role="group" aria-roledescription="slide" aria-label="{i + 1} trên {len(SLIDES)}" style="--pos:{pos}">
      <div class="hero__bg"><picture><source media="(max-width: 1099px)" srcset="{mobile_set(image)}" sizes="100vw">{img(image, alt, "100vw", eager=i == 0)}</picture></div>
      <div class="container hero__content">
        <div class="hero__text">
          <span class="label">{label}</span>
          <{tag} class="hero__title">{title}</{tag}>
          <p>{text}</p>
          <div class="actions">{btn("Khám phá khóa học", "courses.html", SLIDE_CTA[tone])}</div>
        </div>
      </div>
    </div>''')
        dots.append(f'<button type="button" class="hero__dot" data-hero-go aria-label="Slide {i + 1} trên {len(SLIDES)}" aria-current="{"true" if i == 0 else "false"}"></button>')
    return f'''<section class="hero" data-hero aria-roledescription="carousel" aria-label="Giới thiệu nổi bật">
  <div class="hero__slides">{"".join(slides)}</div>
  <div class="hero__controls"><div class="container">
    <div class="hero__dots">{"".join(dots)}</div>
    <button type="button" class="hero__pause" data-hero-play aria-label="Tạm dừng tự động chuyển slide">{icon("pause", "i-pause")}{icon("play", "i-play")}</button>
  </div></div>
</section>'''


def head(title, link_label, href):
    return f'<header class="head"><h2>{title}</h2>{link_arrow(link_label, href)}</header>'


def build():
    HOME_CARD = {
        "design-2d": ("home/course-2d", "Giảng viên hướng dẫn học viên phác thảo thiết kế nhẫn trong lớp học"),
        "design-3d": ("home/course-3d", "Màn hình dựng mô hình 3D chiếc nhẫn cạnh sổ phác thảo"),
        "wax-carving": ("home/course-wax", "Học viên thực hành chế tác trang sức tại bàn thợ"),
        "gemology": ("home/course-gem", "Ruby, sapphire và ngọc lục bảo cạnh kính lúp và cân điện tử"),
        "diamond-design": ("home/course-diamond", "Bộ trang sức kim cương hoa trên nền ánh sáng ngọc trai"),
    }
    cards = [course_card({**c, "card": HOME_CARD[c["slug"]][0], "alt": HOME_CARD[c["slug"]][1]}) for c in D.COURSES]
    courses = slider(cards, "Khám phá các khóa học", "slider--5")
    feat = course("diamond-design")
    shown = [("home/work-1", "Dây chuyền đá hồng", "Trang sức mẫu", "Chân dung người mẫu đeo dây chuyền vàng nhạt đính đá"),
             ("home/work-2", "Nhẫn đá hồng", "Bản vẽ & nhẫn", "Nhẫn hoa đá hồng đặt trên khối đá cạnh bản phác thảo"),
             ("home/work-3", "Dây chuyền kim cương", "Trang sức mẫu", "Người mẫu đeo dây chuyền kim cương lá"),
             ("home/work-4", "Chế tác thủ công", "Xưởng MUS", "Bàn tay người thợ đang gắn đá lên nhẫn"),
             ("home/work-5", "Bông tai kim cương", "Trang sức mẫu", "Đôi bông tai kim cương giọt nước")]
    tiles = [f'''<li><figure class="work work--ov"><a href="gallery.html"><span class="work__media">{img(n, alt, "(max-width: 767px) 44vw, (max-width: 1399px) 25vw, 18vw")}</span><span class="work__info"><span class="work__title" aria-hidden="true">{ti}</span><span class="work__desc">{d}</span></span></a></figure></li>''' for n, ti, d, alt in shown]
    gallery = f'<div class="slider slider--5 collection" data-slider role="region" aria-roledescription="carousel" aria-label="Dấu ấn sáng tạo"><ul class="slider__track" tabindex="0" aria-label="Dấu ấn sáng tạo — dùng phím mũi tên để chuyển">{"".join(tiles)}</ul><div class="slider__controls"><button type="button" class="icon-btn" data-slider-prev aria-label="Trước">{icon("arrow", "flip")}</button><div class="slider__dots"></div><button type="button" class="icon-btn" data-slider-next aria-label="Tiếp theo">{icon("arrow")}</button></div></div>'

    ev = {e["slug"]: e for e in D.EVENTS}
    items = [("Workshop", ev["wax"]["title"], ev["wax"]["file"], "home/news-1"),
             (D.ARTICLES[2]["cat_label"], D.ARTICLES[2]["title"], D.ARTICLES[2]["file"], "home/news-2"),
             (D.ARTICLES[3]["cat_label"], D.ARTICLES[3]["title"], D.ARTICLES[3]["file"], "home/news-3")]
    posts = "".join(f'''<li><article class="post" data-reveal style="--delay:{i * 80}ms">
        <a class="media post__img" href="{href}" tabindex="-1" aria-hidden="true">{img(image, "", "(max-width: 767px) 38vw, 160px")}</a>
        <div class="post__body"><p class="post__cat">{cat}</p><h3><a href="{href}"><span>{title}</span></a></h3></div>
        {icon("arrow", "post__arrow")}
      </article></li>''' for i, (cat, title, href, image) in enumerate(items))

    body = f'''{hero()}

<!-- 02. Khám phá các khóa học -->
<section class="section home-courses" aria-labelledby="h-courses">
  <div class="container">
    <header class="head"><h2 id="h-courses">Khám phá các khóa học</h2>{link_arrow("Xem tất cả chương trình", "courses.html")}</header>
    {courses}
  </div>
</section>

<!-- 03. Chương trình nổi bật -->
<section class="featured" aria-labelledby="h-featured">
  <div class="featured__img" data-reveal="image">{img("home/featured", "Dây chuyền và bông tai kim cương trên nền lụa champagne", "(max-width: 1023px) 100vw, 56vw")}</div>
  <div class="featured__text" data-reveal>
    <span class="label">Chương trình nổi bật</span>
    <h2 id="h-featured">Thiết kế trang sức<br>kim cương chuyên sâu</h2>
    <p>Nâng cao tư duy thiết kế và kỹ thuật chế tác trang sức kim cương tinh xảo.</p>
    <div class="actions">{btn("Tìm hiểu chương trình", feat["file"])}</div>
  </div>
</section>

<!-- 04. Thư viện tác phẩm -->
<section class="section home-gallery" aria-labelledby="h-gallery">
  <div class="container">
    <header class="head"><h2 id="h-gallery">Dấu ấn sáng tạo</h2>{link_arrow("Khám phá thư viện", "gallery.html")}</header>
    {gallery}
    <p class="note home-gallery__note">Hình ảnh minh họa cho bản demo — chưa phải tác phẩm hay không gian thực của MUS.</p>
  </div>
</section>

<!-- 05. Inside MUS -->
<section class="inside" aria-labelledby="h-inside">
  <div class="container inside__grid">
    <a class="media inside__a" href="about.html" data-reveal="image" tabindex="-1" aria-hidden="true">{img("home/inside-a", "Nghệ nhân tỉ mỉ chế tác một món trang sức hoa tại bàn làm việc", "(max-width: 1023px) 92vw, 44vw")}</a>
    <div class="inside__text" data-reveal>
      <span class="label">Inside MUS</span>
      <h2 id="h-inside">Không gian sáng tạo<br>và thực hành chuyên nghiệp</h2>
      <p>Khám phá môi trường đào tạo, kỹ thuật chế tác và hành trình sáng tạo tại MUS.</p>
      {link_arrow("Khám phá về MUS", "about.html")}
    </div>
    <a class="media inside__b" href="about.html" data-reveal="image" style="--delay:120ms" tabindex="-1" aria-hidden="true">{img("home/inside-b", "Nhà thiết kế trong xưởng sáng ánh sáng tự nhiên cầm một chiếc nhẫn", "(max-width: 1023px) 92vw, 26vw")}</a>
  </div>
</section>

<!-- 06. Workshop & tin tức -->
<section class="section home-posts" aria-labelledby="h-posts">
  <div class="container">
    <header class="head"><h2 id="h-posts">Hoạt động và kiến thức</h2>{link_arrow("Xem tất cả bài viết", "news.html")}</header>
    <ul class="posts">{posts}</ul>
  </div>
</section>

<!-- 07. CTA tuyển sinh -->
{cta_band(image="home/cta")}'''

    return {"index.html": layout(
        "index.html", f"{C.BRAND} — Đào tạo thiết kế trang sức",
        "Viện MUS đào tạo thiết kế trang sức 2D, 3D, tạo dáng sáp, ngọc học và thiết kế kim cương tại TP. Hồ Chí Minh. Đăng ký tư vấn tuyển sinh.",
        body, css=["home", "gallery-tiles"], active="home", preload=None)}
