# Website Viện Thiết kế & Chế tác Trang sức MUS

Website tĩnh cho viện đào tạo trang sức (không phải cửa hàng: không giỏ hàng, thanh toán, tài khoản hay giá bán).
Phong cách **Luxury – Artistic – Academy**, concept *“The Art of Jewellery – Nghệ thuật kiến tạo trang sức”*.

- **Công nghệ:** HTML5, CSS3, JavaScript thuần (ES6+). Không framework, không bundler, không cần Node.
- **Trạng thái:** bản demo giao diện. Nội dung và hình ảnh còn mang tính minh họa — xem [Cần MUS cung cấp](#cần-mus-cung-cấp).
- **Kiểm thử:** xem [TEST_REPORT.md](TEST_REPORT.md).

## Chạy website

Chọn một trong các cách (đều dùng đường dẫn tương đối, không cần cấu hình):

| Cách | Lệnh |
|---|---|
| VS Code **Live Server** | Mở thư mục, bấm *Go Live* trên `index.html` |
| Python | `python -m http.server 8000` trong thư mục dự án, rồi mở `http://localhost:8000` |
| GitHub Pages / hosting tĩnh | Đẩy nguyên thư mục lên; `404.html` tự xử lý đường dẫn con |
| Mở thẳng `index.html` | Chạy được, nhưng console có thể báo cảnh báo CORS của thẻ preload phông chữ (phông vẫn tải bình thường) |

## Sơ đồ website (33 trang)

```
index.html                         Trang chủ (12 phần)
├─ about.html                      Giới thiệu
│  └─ lecturers.html               Giảng viên (lọc theo chuyên môn)
│     ├─ lecturer-detail.html          Thiết kế trang sức 2D
│     ├─ lecturer-design-3d.html       Thiết kế 3D
│     ├─ lecturer-wax.html             Tạo dáng sáp
│     ├─ lecturer-gemology.html        Ngọc học
│     └─ lecturer-goldsmith.html       Kim hoàn
├─ courses.html                    Danh mục khóa học (lọc + tìm)
│  ├─ course-design-2d.html
│  ├─ course-design-3d.html
│  ├─ course-wax-carving.html
│  ├─ course-gemology.html
│  └─ course-diamond-design.html
├─ admissions.html                 Tuyển sinh + biểu mẫu đăng ký
├─ gallery.html                    Thư viện tác phẩm (masonry, lọc, lightbox)
│  └─ gallery-detail.html          Chi tiết một tác phẩm (từ phác thảo đến thành phẩm)
├─ events.html                     Sự kiện
│  ├─ event-detail.html · event-gouache.html · event-gem-talk.html · event-exhibition.html
├─ news.html                       Tin tức (lọc, tìm, phân trang)
│  ├─ article-detail.html · article-lost-wax.html · article-sketching.html
│  └─ article-mohs.html · article-trends.html · article-studio.html
├─ contact.html                    Liên hệ
├─ search.html                     Kết quả tìm kiếm (noindex)
├─ privacy-policy.html             Chính sách bảo mật + nguồn ảnh
└─ 404.html                        Không tìm thấy (noindex)
sitemap.xml · robots.txt
```

## Cấu trúc thư mục

```
assets/
  css/
    fonts · variables · reset · typography · layout · components · header · footer · animations · responsive   ← lõi dùng chung
    pages/   home · about · courses · course · admissions · lecturers · gallery · gallery-tiles · events · news · contact · misc
    main.css          Danh sách @import theo đúng thứ tự (dùng khi chuyển sang Laravel/Vite)
    dist/             File đã gộp + rút gọn, mỗi trang nạp 1 file (tự sinh, đừng sửa)
  js/
    main · navigation · modal · slider · animations · filters · gallery · forms · search · search-index
  fonts/              Cormorant Garamond + Be Vietnam Pro (OFL, tự lưu trữ, không gọi Google Fonts)
  images/             WebP theo mẫu  tên-<chiều rộng>.webp  (srcset)  ·  branding/ (logo, favicon)
tools/                Bộ sinh trang bằng Python (xem bên dưới)
```

### Thiết kế chung

- **Token** (`variables.css`) — hướng *Royal Blue Luxury*, màu lấy từ logo chính thức: Brand `#00508E`, Deep `#00365F`, Light `#EAF2F8`, vàng logo `#F4E63A` (chỉ chấm nhỏ trên nền xanh), champagne `#C5A573`, ivory `#F8F6F2`, chữ `#151515` / `#666666`, viền `#E1E5E9`. Mọi màu chỉ khai báo trong `variables.css`; các file khác dùng biến. Chi tiết ở `DESIGN_SYSTEM.md`. Phông: Playfair Display + Be Vietnam Pro. Bo góc 0, nút xanh chữ trắng, chuyển động 250–400ms.
- **Component dùng chung:** header một tầng (sticky 80px, logo chính thức 60px, dropdown/mega, off-canvas + accordion; không có thanh thông báo), footer gọn, nút, thẻ khóa học, form, modal tư vấn, hộp tìm kiếm, toast, nút về đầu trang, slider/carousel, lightbox, accordion, tabs, bộ lọc.
- **JS:** script cổ điển `defer`, không module, mỗi tính năng một file; trang chỉ nạp file cần dùng.
- **Hiệu ứng:** reveal khi cuộn, stagger, parallax nhẹ — tắt hoàn toàn khi `prefers-reduced-motion`. Không bật JS thì nội dung vẫn hiển thị đầy đủ.

## Sửa nội dung & bộ sinh trang

Các trang `.html` đã được sinh sẵn, có thể sửa tay. Để sửa **header/footer/dữ liệu đồng loạt**:

```
python tools/build.py          # Python 3.9+, chỉ dùng thư viện chuẩn
```

| File | Nội dung |
|---|---|
| `tools/config.py` | Tên, domain (`SITE_URL`), địa chỉ/hotline/email/giờ làm việc/bản đồ, bật–tắt credit VMAX, bật–tắt ghi chú “minh họa”, `BUNDLE_CSS` |
| `tools/data.py` | Khóa học, giảng viên, tác phẩm, sự kiện, bài viết, FAQ |
| `tools/ui.py` | Component dùng chung: header, footer, form, card, layout, SEO, JSON-LD |
| `tools/page_*.py` | Nội dung từng nhóm trang |
| `tools/images.json` | Nguồn và giấy phép từng ảnh (hiển thị tại `privacy-policy.html#nguon-anh`) |

`build.py` cũng sinh lại `sitemap.xml`, `robots.txt`, `assets/js/search-index.js` và `assets/css/dist/`.
**Khi đang chỉnh CSS**, đặt `BUNDLE_CSS = False` trong `config.py` để trang nạp thẳng các file nguồn; đặt lại `True` và build trước khi triển khai.

Khi có domain thật: điền `SITE_URL` → build → canonical, `og:url`, JSON-LD, sitemap tự đúng. Với môi trường staging, đổi `robots.txt` thành `Disallow: /`.

## Chuyển sang Laravel Blade

Cấu trúc được dựng để chuyển thẳng:

- `ui.header()`, `ui.footer()`, `ui.dialogs()`, `ui.layout()` → `partials/header.blade.php`, `footer`, `modals`, `layouts/app.blade.php` (`@yield('content')`, `@stack('css')`).
- `ui.course_card()`, `event_card()`, `article_card()`, `lecturer_card()`, `work_tile()`, `form()`, `cta_band()` → Blade component.
- `data.py` → bảng/model (courses, lecturers, works, events, posts); `assets/js/search-index.js` → route JSON.
- `assets/css/main.css` là manifest `@import` theo thứ tự cascade; đưa vào Vite/Mix hoặc dùng thẳng.
- **Biểu mẫu:** `assets/js/forms.js` chỉ cần đổi hàm `saveLocal()` thành `fetch()` tới route `POST` có CSRF; thêm thông báo thành công thật sau khi server xác nhận.

## Về dữ liệu biểu mẫu (demo)

Chưa có backend. Khi gửi biểu mẫu, dữ liệu **chỉ lưu trong `localStorage` của trình duyệt đang dùng** (khóa `mus-demo-submissions`, tối đa 20 mục) và **không gửi đến MUS** — website nói rõ điều này khi báo kết quả và hướng người dùng sang Fanpage. Không dùng API key, không gọi dịch vụ bên ngoài. Trang chính sách bảo mật có nút xóa dữ liệu demo.

## Cần MUS cung cấp

Hiện các mục dưới đây **chưa có dữ liệu thật** nên website ghi “đang cập nhật”/“mẫu trình bày”, không tự điền.

| # | Hạng mục | Ghi chú |
|---|---|---|
| 1 | **Logo gốc (vector SVG/AI) và bộ nhận diện** | Website đang dùng file logo JPG 200×200 chính thức (giữ nguyên hình và màu). Cần bản vector/PNG nền trong suốt độ phân giải cao để logo sắc nét hơn ở màn hình lớn |
| 2 | **Địa chỉ, hotline, email, giờ làm việc, link nhúng Google Maps** | Điền vào `tools/config.py`; bản đồ chỉ hiển thị khi có địa chỉ xác nhận |
| 3 | **Tên miền chính thức** | Để sinh canonical/OG/sitemap/JSON-LD đúng |
| 4 | **Thông tin từng khóa học** | Thời lượng, học phí, lịch khai giảng, hình thức, điều kiện đầu vào, phần mềm/dụng cụ, chính sách chứng nhận, quy mô lớp. Lộ trình học hiện là **đề xuất** |
| 5 | **Hồ sơ giảng viên** | Họ tên, ảnh chân dung, tiểu sử, kinh nghiệm, tác phẩm (có đồng ý). Hiện chỉ có hồ sơ theo chuyên môn kèm ảnh công việc minh họa |
| 6 | **Ảnh thật** | Xưởng/lớp học, học viên thực hành, tác phẩm học viên (kèm quyền sử dụng và tên tác giả), ảnh sự kiện. Ảnh hiện tại là ảnh giấy phép mở/hiện vật bảo tàng/dựng 3D — không phải của MUS |
| 7 | **Giới thiệu viện** | Lịch sử hình thành, người sáng lập, mốc quan trọng; duyệt tầm nhìn/sứ mệnh (đang là đề xuất) |
| 8 | **Sự kiện** | Ngày, địa điểm, chương trình, chính sách đăng ký, ảnh thật |
| 9 | **Bài viết** | Nội dung được giảng viên biên tập, tác giả, ngày đăng. Các bài hiện là “bài viết mẫu” |
| 10 | **Quy trình tuyển sinh & backend nhận đăng ký** | Endpoint, nơi nhận (email/CRM), người phụ trách phản hồi |
| 11 | **Chính sách bảo mật** | Bản hiện tại là dự thảo cho giai đoạn demo, cần pháp chế rà soát |
| 12 | **Credit “Thiết kế website: VMAX”** | Đặt `SHOW_AGENCY_CREDIT = True` khi được duyệt |
| 13 | **Ảnh tham chiếu giao diện MUS và ảnh tham chiếu phong cách luxury** | Chưa nhận được khi xây dựng; giao diện làm theo mô tả trong brief |

## Nguồn ảnh & phông chữ

Danh sách đầy đủ (tên tác phẩm, tác giả, giấy phép, link gốc) nằm ở `privacy-policy.html#nguon-anh`, sinh từ `tools/images.json`.
Ảnh lấy từ **Wikimedia Commons** (CC0, phạm vi công cộng, CC BY, CC BY-SA — đã cắt/thu nhỏ, giữ ghi công) và **Cleveland Museum of Art** (CC0). Mô hình 3D là hình dựng riêng bằng mã cho bản demo. Phông chữ theo SIL OFL.
