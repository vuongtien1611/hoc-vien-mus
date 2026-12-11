# Báo cáo kiểm thử — MUS Modern Luxury

Ngày chạy: 2026-12-09. Máy Windows 10, Playwright (Chrome, Edge, Firefox, WebKit), Lighthouse 12. Máy chủ cục bộ có nén gzip. **Không có** thiết bị thật, không có trình đọc màn hình, **WebKit của Playwright không phải Safari thật**.

## Kết quả

| Hạng mục | Kết quả |
|---|---|
| Liên kết/ảnh/tham chiếu nội bộ (`links.py`) | 33 trang, 5.886 tham chiếu, **0 lỗi**; heading không nhảy cấp |
| Tương tác e2e (25 kịch bản: menu, modal, hero, carousel, lọc, tìm kiếm, form demo, lightbox, giảm chuyển động, không JS, 404 lồng nhau…) | Chrome 25/25 · Edge 25/25 (1 lần lỗi mạng thoáng qua, chạy lại đạt) · Firefox 25/25 · WebKit 25/25 |
| Ma trận 33 trang × 9 độ rộng (1920→320) trên Chrome: tràn ngang, ảnh hỏng, vùng chạm < 24px, lỗi console | 297 lượt, **1 lượt** `gallery-detail` 390px báo tràn 1px — không tái hiện được khi đo lại 4 lần (nghi sai số đo lúc đang chạy hiệu ứng) |
| Lighthouse desktop (index, courses, gallery) | Hiệu năng 100 · Trợ năng 100 · Best Practices 100 · SEO 100; CLS 0 |
| Lighthouse mobile (index, gallery, about) | Hiệu năng 95–97 · Trợ năng 100 · BP 100 · SEO 100; LCP 2,4–2,9 s; CLS 0 (có 1 lần đo gallery ra 57 do TBT đột biến, chạy lại 96–97) |

Đã sửa trong đợt kiểm thử: CLS 0,34 ở `courses` (chưa preload phông 400/500), nút mở menu con quá nhỏ/bị che, liên kết thiếu tương phản ở trang Tác phẩm, vùng chạm liên kết footer.

## Giới hạn / cần làm tiếp
- Bộ kiểm thử e2e và ma trận đã được cập nhật cho thiết kế mới (trang chủ không còn tab, bộ lọc, nút prev/next hero). Chụp toàn trang bằng Playwright có thể thấy khối chưa hiện do hiệu ứng reveal; khi cuộn thật tất cả khối đều hiện (đã kiểm tra bằng cuộn từng bước).
- Chưa thử trên iPhone/Android thật, chưa kiểm tra bằng NVDA/VoiceOver.
- Lighthouse mobile phụ thuộc máy chạy; chênh vài điểm giữa các lần đo.

## Ảnh cần thay bằng ảnh thật/ảnh được cấp phép đồng nhất
1. **Hero (3 ảnh):** hiện là ảnh nhẫn studio (CC BY-SA, W.carter, Wikimedia Commons — đã ghi ở trang Chính sách bảo mật). Chưa có ảnh người mẫu/fashion editorial được cấp phép: cần chụp hoặc mua.
2. **5 ảnh khóa học:** phong cách chưa đồng nhất (tranh gouache, khung 3D, sáp, đá, kim cương) — nên chụp lại cùng một art direction.
3. **Banner kim cương, ảnh Inside MUS (thợ chế tác + studio), ảnh workshop/tin tức, nền CTA (đá pha lê macro):** đang dùng ảnh minh họa; thay bằng ảnh thật của MUS.
4. **Thư viện tác phẩm:** là hiện vật bảo tàng/bản dựng minh họa, đã ghi chú rõ không phải sản phẩm của học viên.
5. Ảnh thương hiệu thật của MUS (logo gốc, ảnh cơ sở, giảng viên) chưa được cung cấp nên chưa thể dùng.

## Cập nhật: bộ ảnh mới và hero toàn màn hình
- Ảnh trang chủ và trang con lấy từ thư mục `images/` do chủ dự án cung cấp (cắt khung, đổi WebP). Đây là ảnh minh họa, không phải học viên/cơ sở/sản phẩm thực của MUS; nguồn gốc và quyền sử dụng cần MUS xác nhận.
- Thư viện tác phẩm đã chuyển sang 21 ảnh minh họa mới (cắt từ bộ ảnh), bộ lọc: Tất cả / Nhẫn / Dây chuyền / Bông tai / Phác thảo & thiết kế / Chế tác. Giữ nguyên câu chuyện "Chú chó Basset" (gallery-detail, ảnh CC BY-SA ghi công) và các ảnh quá trình trong trang khóa học Tạo dáng sáp, vì đó là hồ sơ quá trình có thật.
- Hero trang chủ cao = 100% viewport trừ header (đo: 1440×900 → 824px; 1920×1080 → 1004px; mobile 390×844 → 780px).
- Kiểm tra lại: liên kết 0 lỗi; e2e Chrome 25/25; ma trận 297 lượt 0 vấn đề; Lighthouse mobile 96–97, desktop 100.
- Sau khi đổi thư viện: liên kết 0 lỗi (5.770 tham chiếu); e2e 25/25 trên Chrome, Edge, Firefox, WebKit; ma trận 297 lượt 0 vấn đề; Lighthouse mobile 96–97, desktop 100.
- Sau khi dùng 5 ảnh mới trong thư mục images-moi (hero xưởng, lớp thiết kế, đá quý, CAD 3D, triển lãm): liên kết 0 lỗi; e2e 25/25 trên 4 engine; ma trận 297 lượt; Lighthouse xem bên dưới.

## Cập nhật: Royal Blue Luxury theo logo chính thức

- Logo: dùng đúng file `images/logo/logo (2).jpg`; bản 200px giải mã giống hệt từng điểm ảnh với bản gốc, bản 104px/favicon chỉ thu nhỏ. Không có bản nền trong suốt (JPG nền xanh, không tách nền để tránh làm hỏng nét).
- Màu: toàn bộ khai báo trong `assets/css/variables.css`; không còn mã màu rải rác trong CSS (trừ màu dữ liệu đá quý ở bảng Mohs).
- Kiểm thử: liên kết 0 lỗi (5.911 tham chiếu); e2e 25/25 trên Chrome, Edge, Firefox, WebKit; ma trận 33 trang × 9 độ rộng = 297 lượt, 0 vấn đề (tràn ngang, ảnh hỏng, lỗi console); Lighthouse mobile 92–97 (Accessibility 100, SEO 100), desktop 100.
- Ảnh trước/sau: `docs/redesign/truoc`, `docs/redesign/sau` (chụp toàn trang; vùng trống màu xanh/xám trong ảnh chụp mobile là do hiệu ứng hiện dần khi cuộn, trình duyệt thật hiển thị bình thường).
- Còn tồn tại: ảnh minh họa chưa có sapphire/royal blue (cần MUS cung cấp); logo chỉ 200×200 nên hơi mềm ở màn hình mật độ cao; chưa thử trên thiết bị và trình đọc màn hình thật.
