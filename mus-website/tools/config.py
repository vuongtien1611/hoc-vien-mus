# -*- coding: utf-8 -*-
"""Cấu hình chung. Sửa ở đây rồi chạy:  python tools/build.py"""

# Domain triển khai. Để trống khi chưa chốt -> không sinh canonical / og:url.
# Ví dụ: "https://vientrangsucmus.com/"
SITE_URL = ""

# Domain dùng tạm cho sitemap.xml khi SITE_URL trống (CẦN KHÁCH XÁC NHẬN).
SITEMAP_FALLBACK = "https://vientrangsucmus.com/"

BRAND = "Viện Thiết kế & Chế tác Trang sức MUS"
BRAND_SHORT = "Viện Trang sức MUS"
FANPAGE = "https://www.facebook.com/vientrangsucmus"
CITY = "Thành phố Hồ Chí Minh"

# Thông tin liên hệ — CHƯA được xác minh. Điền khi MUS cung cấp.
ADDRESS = ""
PHONE = ""
EMAIL = ""
HOURS = ""
MAP_EMBED_URL = ""   # chỉ điền khi địa chỉ đã được xác nhận

YEAR = 2026

# Dòng "Thiết kế website: VMAX" ở footer — chỉ bật khi được chấp thuận.
SHOW_AGENCY_CREDIT = False

# Các ghi chú "nội dung minh họa". Tắt khi đã thay toàn bộ dữ liệu thật.
DEMO_NOTES = True
# True: mỗi trang nạp một file CSS đã gộp trong assets/css/dist/. Đặt False khi đang chỉnh CSS để thấy thay đổi ngay.
BUNDLE_CSS = True
