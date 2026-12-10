"""Ghép các trang website Saigondep HomeSpa.

Phần đầu trang / chân trang dùng chung nằm ở đây; nội dung từng trang nằm trong _src/pages/.
Chạy:  python site/_src/build.py   → tạo các file .html trong thư mục site/
"""
from pathlib import Path

SRC = Path(__file__).parent
SITE = SRC.parent

BRAND = "Saigondep HomeSpa"
COMPANY = "CÔNG TY TNHH XÂY DỰNG - THƯƠNG MẠI HẢI TÂM"
ADDRESS = "451/4A Tô Hiến Thành, Phường Diên Hồng, Thành phố Hồ Chí Minh"
TAX = "0302511466"
HOTLINE, HOTLINE_TEL = "0903 761 308", "0903761308"
TECH, TECH_TEL = "0908 233 412", "0908233412"
EMAIL = "admin@saigondep.com.vn"
DOMAIN = "https://saigondep.com.vn"
# True = bản xem thử: chặn Google lập chỉ mục. Đặt False khi gắn tên miền chính thức.
PREVIEW = True
ZALO = f"https://zalo.me/{HOTLINE_TEL}"
FACEBOOK = "#"   # TODO: thay bằng link fanpage
YOUTUBE = "#"    # TODO: thay bằng link kênh YouTube

# ---------- Biểu tượng (SVG nét) ----------
def icon(name, cls=""):
    paths = {
        "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
        "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
        "pin": '<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
        "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
        "search": '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
        "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
        "close": '<path d="M18 6 6 18M6 6l12 12"/>',
        "up": '<path d="m18 15-6-6-6 6"/>',
        "caret": '<path d="m6 9 6 6 6-6"/>',
        "id": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9h4M7 13h10M7 17h6"/>',
        "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        "ruler": '<path d="M3 17 17 3l4 4L7 21z"/><path d="m7 13 2 2M10 10l2 2M13 7l2 2"/>',
        "pencil": '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
        "calc": '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 19h8"/>',
        "tool": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>',
        "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
        "award": '<circle cx="12" cy="8" r="6"/><path d="M8.2 13 7 22l5-3 5 3-1.2-9"/>',
        "cube": '<path d="M21 16V8l-9-5-9 5v8l9 5z"/><path d="M3.3 7 12 12l8.7-5M12 22V12"/>',
        "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
        "drop": '<path d="M12 2.7s7 7.1 7 12.3a7 7 0 0 1-14 0c0-5.2 7-12.3 7-12.3z"/>',
        "truck": '<path d="M1 3h15v13H1zM16 8h4l3 3v5h-7z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/>',
        "headset": '<path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1v-6h3zM3 19a2 2 0 0 0 2 2h1v-6H3z"/>',
        "home": '<path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
        "chat": '<path d="M21 12a8 8 0 0 1-11.9 7L3 21l2-6A8 8 0 1 1 21 12z"/>',
    }
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>')


FB_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8h3V4h-3a5 5 0 0 0-5 5v3H6v4h3v8h4v-8h3l1-4h-4V9a1 1 0 0 1 1-1z"/></svg>'
YT_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12 31 31 0 0 0 1 16.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.1V8.9l5.8 3.1z"/></svg>'
ZALO_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><text x="12" y="16" text-anchor="middle" font-size="9" font-weight="800" font-family="Arial" fill="currentColor">Zalo</text></svg>'

# ---------- Menu ----------
PRODUCTS = [
    ("phong-xong-hoi", "Phòng xông hơi"), ("may-xong-hoi", "Máy xông hơi"),
    ("bon-tam-massage", "Bồn tắm massage"), ("be-suc", "Bể sục nóng lạnh"),
    ("may-gia-nhiet", "Máy gia nhiệt nước nóng"), ("be-boi", "Bể bơi"),
    ("phu-kien-be-boi", "Thiết bị & phụ kiện bể bơi"),
]
SERVICES = [
    ("xong-hoi-gia-dinh", "Thi công phòng xông hơi gia đình"),
    ("spa-khach-san", "Spa, khách sạn, resort"),
    ("be-boi-be-suc", "Thi công bể bơi, bể sục"),
    ("bao-tri", "Bảo trì, sửa chữa"),
]
MENU = [
    ("index", "Trang chủ", "index.html", None),
    ("gioi-thieu", "Giới thiệu", "gioi-thieu.html", None),
    ("san-pham", "Sản phẩm", "san-pham.html", [(f"san-pham.html#{k}", v) for k, v in PRODUCTS]),
    ("dich-vu", "Dịch vụ", "dich-vu.html", [(f"dich-vu.html#{k}", v) for k, v in SERVICES]),
    ("du-an", "Dự án", "du-an.html", None),
    ("kien-thuc", "Kiến thức", "kien-thuc.html", None),
    ("lien-he", "Liên hệ", "lien-he.html", None),
]


def nav(active):
    items = []
    for key, label, href, sub in MENU:
        cls = ' class="active"' if key == active else ""
        if sub:
            dd = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in sub)
            items.append(f'<li{cls}><a href="{href}">{label}{icon("caret", "caret")}</a>'
                         f'<ul class="dropdown">{dd}</ul></li>')
        else:
            items.append(f'<li{cls}><a href="{href}">{label}</a></li>')
    return "".join(items)


def head(title, desc, path):
    full = title if BRAND in title else f"{title} | {BRAND}"
    ROBOTS = '\n<meta name="robots" content="noindex, nofollow">' if PREVIEW else ""
    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}/{'' if path == 'index.html' else path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{DOMAIN}/assets/img/hero-1.jpg">
<meta name="theme-color" content="#1F3D36">{ROBOTS}
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","name":"{BRAND}","legalName":"{COMPANY}","taxID":"{TAX}","url":"{DOMAIN}/","logo":"{DOMAIN}/assets/logo/saigondep-homespa-logo.svg","image":"{DOMAIN}/assets/img/hero-1.jpg","telephone":"+84{HOTLINE_TEL[1:]}","email":"{EMAIL}","address":{{"@type":"PostalAddress","streetAddress":"451/4A Tô Hiến Thành","addressLocality":"Phường Diên Hồng","addressRegion":"Thành phố Hồ Chí Minh","addressCountry":"VN"}},"areaServed":["Thành phố Hồ Chí Minh","Bình Dương","Đồng Nai","Long An","Bà Rịa - Vũng Tàu"]}}</script>
</head>
<body>
<a class="skip" href="#main">Bỏ qua, tới nội dung chính</a>
'''


def header(active):
    return f'''<div class="topbar">
  <div class="container">
    <span class="tagline">Saigondep HomeSpa — Thiết kế, thi công phòng xông hơi, bồn tắm massage, bể sục, bể bơi tại TP.HCM</span>
    <div class="topbar-right">
      <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
      <a class="quote" href="lien-he.html#bao-gia">Nhận báo giá</a>
      <div class="social"><a href="{FACEBOOK}" aria-label="Facebook">{FB_SVG}</a><a href="{YOUTUBE}" aria-label="YouTube">{YT_SVG}</a></div>
    </div>
  </div>
</div>
<header class="header" id="header">
  <div class="container">
    <a class="brand" href="index.html" aria-label="{BRAND} — Trang chủ"><img src="assets/logo/saigondep-homespa-logo.svg" alt="{BRAND}" width="222" height="58"></a>
    <nav class="nav" id="nav" aria-label="Menu chính">
      <button class="icon-btn nav-close" type="button" aria-label="Đóng menu" data-nav-close>{icon("close")}</button>
      <ul>{nav(active)}</ul>
    </nav>
    <div class="nav-overlay" data-nav-close></div>
    <div class="header-actions">
      <button class="icon-btn" type="button" aria-label="Tìm kiếm" data-search-open>{icon("search")}</button>
      <a class="hotline" href="tel:{HOTLINE_TEL}" aria-label="Gọi hotline {HOTLINE}"><span class="ring">{icon("phone")}</span><span><small>Hotline tư vấn</small>{HOTLINE}</span></a>
      <button class="icon-btn menu-toggle" type="button" aria-label="Mở menu" aria-controls="nav" aria-expanded="false" data-nav-open>{icon("menu")}</button>
    </div>
  </div>
</header>
<div class="search-panel" id="search" role="dialog" aria-label="Tìm kiếm">
  <button class="close" type="button" aria-label="Đóng" data-search-close>&times;</button>
  <form action="san-pham.html" role="search"><label class="sr-only" for="q">Từ khóa</label><input id="q" name="q" type="search" placeholder="Tìm phòng xông hơi, bể sục, máy xông hơi…"><button class="btn btn-primary" type="submit">Tìm</button></form>
</div>
'''


def footer():
    prods = "".join(f'<li><a href="san-pham.html#{k}">{v}</a></li>' for k, v in PRODUCTS[:5])
    return f'''<section class="cta-band">
  <div class="container">
    <div>
      <span class="eyebrow">Khảo sát &amp; thiết kế 3D miễn phí</span>
      <h2>Bạn đang muốn làm phòng xông hơi, bể sục hay bể bơi?</h2>
      <p>Gọi ngay để được tư vấn phương án, thiết bị chính hãng và báo giá phù hợp với không gian nhà bạn.</p>
    </div>
    <div class="cta-actions">
      <a class="phone" href="tel:{HOTLINE_TEL}">{HOTLINE}</a>
      <a class="btn btn-primary" href="lien-he.html#bao-gia">{icon("doc")}Nhận báo giá miễn phí</a>
    </div>
  </div>
</section>
<footer class="footer">
  <div class="container footer-grid">
    <div>
      <img class="f-logo" src="assets/logo/saigondep-homespa-logo-nen-toi.svg" alt="{BRAND}" width="245" height="64" loading="lazy">
      <p class="company">{COMPANY}</p>
      <ul class="contact-list">
        <li>{icon("pin")}<span>{ADDRESS}</span></li>
        <li>{icon("phone")}<span>Hotline: <a href="tel:{HOTLINE_TEL}">{HOTLINE}</a><br>Kỹ thuật: <a href="tel:{TECH_TEL}">{TECH}</a></span></li>
        <li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{icon("id")}<span>MST: {TAX}</span></li>
      </ul>
      <div class="social"><a href="{FACEBOOK}" aria-label="Facebook">{FB_SVG}</a><a href="{YOUTUBE}" aria-label="YouTube">{YT_SVG}</a><a href="{ZALO}" aria-label="Zalo" target="_blank" rel="noopener">{ZALO_SVG}</a></div>
    </div>
    <div>
      <h3>Sản phẩm</h3>
      <ul>{prods}<li><a href="dich-vu.html">Dịch vụ thi công</a></li></ul>
    </div>
    <div>
      <h3>Chính sách</h3>
      <ul>
        <li><a href="chinh-sach.html#dia-ban">Địa bàn thi công</a></li>
        <li><a href="chinh-sach.html#mua-hang">Hướng dẫn mua hàng</a></li>
        <li><a href="chinh-sach.html#thanh-toan">Chính sách thanh toán</a></li>
        <li><a href="chinh-sach.html#bao-hanh">Bảo hành, hỗ trợ kỹ thuật</a></li>
        <li><a href="chinh-sach.html#van-chuyen">Chính sách vận chuyển</a></li>
        <li><a href="chinh-sach.html#doi-tra">Chính sách đổi trả</a></li>
        <li><a href="chinh-sach.html#bao-mat">Chính sách bảo mật</a></li>
      </ul>
    </div>
    <div>
      <h3>Đăng ký tư vấn</h3>
      <p>Để lại số điện thoại, Saigondep HomeSpa sẽ gọi lại tư vấn miễn phí cho bạn.</p>
      <form class="mini-form" data-lead-form data-form-name="Đăng ký tư vấn"><input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="field"><label class="sr-only" for="f-name">Họ và tên</label><input id="f-name" name="name" placeholder="Họ và tên" required autocomplete="name"></div>
        <div class="field"><label class="sr-only" for="f-phone">Số điện thoại</label><input id="f-phone" name="phone" type="tel" placeholder="Số điện thoại" required autocomplete="tel" pattern="[0-9 +.]{{9,15}}"></div>
        <div class="field"><label class="sr-only" for="f-msg">Nhu cầu</label><textarea id="f-msg" name="message" rows="2" placeholder="Bạn cần tư vấn gì?"></textarea></div>
        <button class="btn btn-primary btn-sm" type="submit">Gửi yêu cầu</button>
        <p class="form-note" aria-live="polite"></p>
      </form>
    </div>
  </div>
  <div class="container footer-bottom">
    <span>© <span data-year>2026</span> {BRAND}. Bản quyền thuộc về {COMPANY}.</span>
    <span>MST: {TAX}</span>
  </div>
</footer>
<div class="float-contact" aria-label="Liên hệ nhanh">
  <a class="fc-quote" href="lien-he.html#bao-gia" data-tip="Nhận báo giá">{icon("doc")}</a>
  <a class="fc-zalo" href="{ZALO}" target="_blank" rel="noopener" data-tip="Chat Zalo">Zalo</a>
  <a class="fc-call" href="tel:{HOTLINE_TEL}" data-tip="Gọi {HOTLINE}">{icon("phone")}</a>
  <button class="fc-top" type="button" aria-label="Lên đầu trang" data-to-top>{icon("up")}</button>
</div>
<nav class="mobile-bar" aria-label="Liên hệ nhanh">
  <a class="mb-zalo" href="{ZALO}" target="_blank" rel="noopener"><span class="mb-ico"><b>Zalo</b></span><span class="mb-txt">Chat Zalo</span></a>
  <a class="mb-call" href="tel:{HOTLINE_TEL}"><span class="mb-ico">{icon("phone")}</span><span class="mb-txt">Gọi ngay</span></a>
  <a class="mb-quote" href="lien-he.html#bao-gia"><span class="mb-ico">{icon("doc")}</span><span class="mb-txt">Báo giá</span></a>
</nav>
<script src="assets/js/main.js" defer></script>
</body>
</html>
'''


def banner(title, desc, crumb, img="banner.jpg"):
    return f'''<section class="page-banner">
  <img src="assets/img/{img}" alt="" fetchpriority="high">
  <div class="container">
    <ol class="crumbs"><li><a href="index.html">Trang chủ</a></li><li>{crumb}</li></ol>
    <h1>{title}</h1>
    <p>{desc}</p>
  </div>
</section>'''


# ---------- Danh sách trang ----------
PAGES = [
    # file, title, description, menu active, banner (title, desc, img) or None
    ("index.html", "Saigondep HomeSpa — Thiết kế, thi công phòng xông hơi, bồn tắm massage, bể sục, bể bơi tại TP.HCM",
     "Saigondep HomeSpa thiết kế, thi công phòng xông hơi khô, ướt, hồng ngoại, bồn tắm massage, bể sục jacuzzi, bể bơi gia đình tại TP.HCM và miền Nam. Khảo sát, thiết kế 3D miễn phí.",
     "index", None),
    ("gioi-thieu.html", "Giới thiệu", "Saigondep HomeSpa — đơn vị thiết kế, thi công giải pháp spa tại gia: phòng xông hơi, bồn tắm massage, bể sục, bể bơi tại TP.HCM.",
     "gioi-thieu", ("Về Saigondep HomeSpa", "Mang trải nghiệm spa cao cấp về tận ngôi nhà của bạn — tận tâm từ bản vẽ đến ngày bàn giao.", "gioi-thieu.jpg")),
    ("san-pham.html", "Sản phẩm", "Phòng xông hơi, máy xông hơi, bồn tắm massage, bể sục nóng lạnh, máy gia nhiệt, bể bơi và phụ kiện chính hãng tại Saigondep HomeSpa.",
     "san-pham", ("Sản phẩm", "Giải pháp xông hơi – spa – bể bơi trọn gói, thiết bị chính hãng, bảo hành dài hạn.", "sp-xong-kho.jpg")),
    ("san-pham-chi-tiet.html", "Phòng xông hơi khô gia đình 2–3 người", "Phòng xông hơi khô gia đình 2–3 người gỗ thông Phần Lan, máy xông hơi chính hãng, lắp đặt trọn gói tại TP.HCM.",
     "san-pham", None),
    ("dich-vu.html", "Dịch vụ", "Dịch vụ thiết kế, thi công phòng xông hơi gia đình, spa khách sạn, bể bơi, bể sục và bảo trì tại TP.HCM.",
     "dich-vu", ("Dịch vụ thiết kế & thi công", "Từ khảo sát, thiết kế 3D đến thi công và bảo trì — một đầu mối duy nhất cho toàn bộ không gian spa.", "hero-2.jpg")),
    ("du-an.html", "Dự án thực tế", "Các công trình phòng xông hơi, bể sục, bể bơi do Saigondep HomeSpa thiết kế và thi công.",
     "du-an", ("Dự án thực tế", "Hình ảnh các không gian spa tại gia, spa và resort đã được thiết kế, thi công.", "hero-3.jpg")),
    ("kien-thuc.html", "Kiến thức xông hơi, spa, bể bơi", "Chia sẻ kinh nghiệm chọn, thiết kế, sử dụng và bảo trì phòng xông hơi, bể sục, bể bơi gia đình.",
     "kien-thuc", ("Kiến thức", "Kinh nghiệm chọn, thiết kế, sử dụng và bảo trì phòng xông hơi, bể sục, bể bơi.", "blog-2.jpg")),
    ("lien-he.html", "Liên hệ & nhận báo giá", "Liên hệ Saigondep HomeSpa: 451/4A Tô Hiến Thành, TP.HCM. Hotline 0903 761 308. Nhận báo giá và khảo sát miễn phí.",
     "lien-he", ("Liên hệ & báo giá", "Để lại thông tin — kỹ sư của chúng tôi sẽ gọi lại trong giờ làm việc.", "da-2.jpg")),
    ("chinh-sach.html", "Chính sách", "Chính sách bảo hành, thanh toán, vận chuyển, đổi trả và bảo mật của Saigondep HomeSpa.",
     "", ("Chính sách", "Minh bạch trong mua hàng, thanh toán, bảo hành và bảo mật thông tin.", "da-6.jpg")),
]


def build():
    for file, title, desc, active, ban in PAGES:
        src = SRC / "pages" / file
        if not src.exists():
            print("skip", file)
            continue
        body = src.read_text(encoding="utf-8")
        body = body.replace("{{HOTLINE}}", HOTLINE).replace("{{HOTLINE_TEL}}", HOTLINE_TEL) \
                   .replace("{{TECH}}", TECH).replace("{{TECH_TEL}}", TECH_TEL) \
                   .replace("{{EMAIL}}", EMAIL).replace("{{ADDRESS}}", ADDRESS) \
                   .replace("{{ZALO}}", ZALO).replace("{{COMPANY}}", COMPANY).replace("{{TAX}}", TAX)
        # {{icon:name}} → SVG
        import re
        body = re.sub(r"\{\{icon:(\w+)\}\}", lambda m: icon(m.group(1)), body)
        top = banner(ban[0], ban[1], ban[0], ban[2]) if ban else ""
        html = head(title, desc, file) + header(active) + f'<main id="main">\n{top}\n{body}\n</main>\n' + footer()
        (SITE / file).write_text(html, encoding="utf-8")
        print("built", file)


if __name__ == "__main__":
    build()
