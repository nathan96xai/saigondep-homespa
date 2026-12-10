# Website Saigondep HomeSpa

Website tĩnh (HTML/CSS/JS), không cần cơ sở dữ liệu — đưa lên được mọi hosting (cPanel, Vercel, Netlify, Cloudflare Pages…).

## Cấu trúc
- `*.html` — các trang đã ghép sẵn (đây là thứ được đưa lên mạng)
- `_src/build.py` — phần đầu trang, chân trang, menu, thông tin công ty (sửa hotline, email… ở đầu file)
- `_src/pages/*.html` — nội dung từng trang
- `_src/catalog.py` — **cây sản phẩm 3 cấp** (danh mục › nhóm › sản phẩm). Menu Sản phẩm, chân trang, trang chủ, trang Sản phẩm, trang danh mục, trang nhóm và trang chi tiết từng sản phẩm đều tự sinh từ file này. Hướng dẫn thêm/sửa nằm ở đầu file.
- `_src/content.py` — **dự án thực tế và bài Kiến thức**: mỗi dự án / bài viết tự có trang chi tiết riêng; trang chủ, trang Dự án, trang Kiến thức tự cập nhật.
- `assets/css/style.css` — giao diện, màu sắc
- `assets/js/main.js` — slider, menu điện thoại, lọc dự án, form
- `assets/img/` — ảnh minh họa (Unsplash, miễn phí dùng thương mại) → **thay bằng ảnh công trình thật**
- `assets/img/logo-saigondep.png` — logo khách gửi (đã tách nền)

## Sửa nội dung
1. Sửa file trong `_src/pages/` hoặc `_src/build.py`
2. Chạy: `python _src/build.py`
3. Xem thử: `python -m http.server 5173` rồi mở http://localhost:5173

## Việc cần làm trước khi chạy thật (tìm chữ `TODO` trong mã)
- Số liệu ở trang chủ / giới thiệu (500+ công trình, 5 năm bảo hành…) là **số mẫu**
- Tên các hãng thiết bị ở khối “Thương hiệu” — chỉ giữ hãng công ty thật sự phân phối
- Dự án trong `_src/content.py` là minh họa (ảnh, địa điểm mẫu) — thay bằng công trình thật
- Thương hiệu sản phẩm: đang lấy chữ cái mã (A, B…) hoặc "Đang cập nhật" — ghi `brand=` thật trong `catalog.py`
- Sản phẩm trong `_src/catalog.py`: tên mẫu theo bảng khách gửi (A 8kW, A-123…), ảnh minh họa và thông số chung — thay bằng ảnh, thông số thật
- Link Facebook, YouTube (`FACEBOOK`, `YOUTUBE` trong `build.py`) — nút chỉ hiện khi đã điền link thật
- Form gửi về admin@saigondep.com.vn qua FormSubmit: lần đầu có người gửi, chủ web cần mở email "Activate Form" và bấm xác nhận (đổi email ở `LEAD_EMAIL` trong `main.js`)
- Nội dung trang Chính sách cần công ty rà soát

## Bản xem thử → chạy chính thức
Bản xem thử đang chặn Google (`PREVIEW = True` trong `_src/build.py` và file `robots.txt`). Khi khách duyệt và gắn tên miền:
1. Đặt `PREVIEW = False`, chạy lại `python _src/build.py`
2. Sửa `robots.txt` thành `User-agent: *` + `Allow: /` (kèm `Sitemap:` nếu có)
3. GitHub → Settings → Pages → Custom domain: `saigondep.com.vn`; tại nhà cung cấp tên miền tạo bản ghi CNAME `www` → `<tài-khoản>.github.io` và 4 bản ghi A cho tên miền gốc trỏ về 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
