# MUS Design System v4 — Royal Blue Luxury

Nguồn duy nhất của màu: `assets/css/variables.css`. Các file CSS khác chỉ dùng biến (`var(--…)`), không ghi mã màu trực tiếp.

## Logo
- Dùng file chính thức `images/logo/logo (2).jpg` (200×200, nền xanh). Chỉ đổi định dạng/kích thước: `assets/images/branding/logo-104.webp`, `logo-200.webp`, `logo-200.png`, `favicon.png`, `apple-touch-icon.png` (giải mã ra điểm ảnh giống hệt bản gốc ở bản 200px).
- Không vẽ lại, không đổi màu, không kéo giãn. Hiển thị vuông: 60px (header desktop), 52/48px (tablet/mobile), 96px (footer).

## Màu
| Token | Mã | Dùng cho |
|---|---|---|
| `--blue` | #00508E | nút chính, liên kết hover, mục đang chọn, chữ nhấn |
| `--blue-deep` | #00365F | footer, chương trình nổi bật, banner CTA, hover nút |
| `--blue-light` | #EAF2F8 | nền section phụ, banner trang con, Inside MUS |
| `--yellow` | #F4E63A | chỉ chấm/đường nhỏ trên nền xanh đậm, viền focus trên nền xanh |
| `--champagne` | #C5A573 | gạch chân mục đang chọn, đường kẻ, hover nút sáng |
| `--ivory` / `--white` | #F8F6F2 / #FFFFFF | nền chủ đạo / nền nội dung |
| `--text` / `--text-2` | #151515 / #666666 | chữ chính / chữ phụ |
| `--border` | #E1E5E9 | đường viền |

Màu phái sinh (tính từ token trên): `--champagne-soft`, `--champagne-pale`, `--on-dark`, `--on-dark-2`, `--line-dark`, `--border-strong`, `--error-bg`, `--*-rgb` (dùng cho `rgb(var(--…) / alpha)`).
Quy tắc: vàng tươi không làm nền lớn, không làm chữ trên nền sáng; champagne không làm chữ trên nền sáng.

## Ngữ cảnh nền tối
`.section--deep`, `.on-dark`, `.cta-band`, `.featured` đặt lại `--text`, `--text-2`, `--border`, `--blue` và kiểu nút để thành phần bên trong tự đúng màu. Footer dùng `--blue-deep` riêng.

## Thành phần
Button (`.btn`, `--outline`, `--light`, `--ghost`), link-arrow, chip/tab, card khóa học, form/input, accordion, modal, search dialog, toast, to-top, slider, lightbox, banner, breadcrumb, pagination dùng chung token. Chuyển động 250–400ms; `prefers-reduced-motion` tắt hiệu ứng.
