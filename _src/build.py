"""Ghép các trang website Saigondep HomeSpa.

Phần đầu trang / chân trang dùng chung nằm ở đây; nội dung từng trang nằm trong _src/pages/.
Chạy:  python site/_src/build.py   → tạo các file .html trong thư mục site/
"""
from pathlib import Path
import re
from catalog import CATALOG, slugify
from content import PROJECTS, POSTS, PROJECT_FILTERS

SRC = Path(__file__).parent
SITE = SRC.parent

BRAND = "Saigondep HomeSpa"
COMPANY = "CÔNG TY TNHH XÂY DỰNG - THƯƠNG MẠI HẢI TÂM"
ADDRESS = "451/4A Tô Hiến Thành, Phường Diên Hồng, Thành phố Hồ Chí Minh"
TAX = "0302511466"
HOTLINE, HOTLINE_TEL = "0903 761 308", "0903761308"
TECH, TECH_TEL = "0908 233 412", "0908233412"
TECH2, TECH2_TEL = "0777 798 896", "0777798896"
EMAIL = "admin@saigondep.com.vn"
DOMAIN = "https://saigondep.com.vn"
# True = bản xem thử: chặn Google lập chỉ mục. Đặt False khi gắn tên miền chính thức.
PREVIEW = True
ZALO = f"https://zalo.me/{HOTLINE_TEL}"
# Dạng profile.php?id= xem được khi chưa đăng nhập; dạng facebook.com/<id>/ bắt đăng nhập.
FACEBOOK = "https://www.facebook.com/profile.php?id=61597426558795"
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

def social(zalo=False):
    """Nút mạng xã hội — chỉ hiện khi đã điền link thật (FACEBOOK, YOUTUBE ở đầu file)."""
    links = [(u, n, svg) for u, n, svg in ((FACEBOOK, "Facebook", FB_SVG), (YOUTUBE, "YouTube", YT_SVG)) if u and u != "#"]
    html = "".join(f'<a href="{u}" aria-label="{n}" target="_blank" rel="noopener">{svg}</a>' for u, n, svg in links)
    if zalo:
        html += f'<a href="{ZALO}" aria-label="Zalo" target="_blank" rel="noopener">{ZALO_SVG}</a>'
    return f'<div class="social">{html}</div>' if html else ""


# ---------- Menu ----------
SERVICES = [
    ("xong-hoi-gia-dinh", "Thi công phòng xông hơi gia đình"),
    ("spa-khach-san", "Spa, khách sạn, resort"),
    ("be-boi-be-suc", "Thi công bể bơi, bể sục"),
    ("bao-tri", "Bảo trì, sửa chữa"),
]
MENU = [
    ("index", "Trang chủ", "index.html", None),
    ("gioi-thieu", "Giới thiệu", "gioi-thieu.html", None),
    ("san-pham", "Sản phẩm", "san-pham.html", "mega"),
    ("dich-vu", "Dịch vụ", "dich-vu.html", [(f"dich-vu.html#{k}", v) for k, v in SERVICES]),
    ("du-an", "Dự án", "du-an.html", None),
    ("kien-thuc", "Kiến thức", "kien-thuc.html", None),
    ("lien-he", "Liên hệ", "lien-he.html", None),
]


def nav(active):
    items = []
    for key, label, href, sub in MENU:
        cls = ' class="active"' if key == active else ""
        if sub == "mega":
            cls = ' class="has-mega active"' if key == active else ' class="has-mega"'
            items.append(f'<li{cls}><a href="{href}">{label}{icon("caret", "caret")}</a>{mega()}</li>')
        elif sub:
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
<meta name="theme-color" content="#0A3170">{ROBOTS}
<link rel="icon" href="assets/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","name":"{BRAND}","legalName":"{COMPANY}","taxID":"{TAX}","url":"{DOMAIN}/","logo":"{DOMAIN}/assets/img/logo-saigondep.png","image":"{DOMAIN}/assets/img/hero-1.jpg","telephone":"+84{HOTLINE_TEL[1:]}","email":"{EMAIL}","address":{{"@type":"PostalAddress","streetAddress":"451/4A Tô Hiến Thành","addressLocality":"Phường Diên Hồng","addressRegion":"Thành phố Hồ Chí Minh","addressCountry":"VN"}},"areaServed":["Thành phố Hồ Chí Minh","Bình Dương","Đồng Nai","Long An","Bà Rịa - Vũng Tàu"],"sameAs":["{FACEBOOK}"]}}</script>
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
      {social()}
    </div>
  </div>
</div>
<header class="header" id="header">
  <div class="container">
    <a class="brand" href="index.html" aria-label="{BRAND} — Trang chủ"><img src="assets/img/logo-saigondep.png" alt="{BRAND}" width="900" height="225"></a>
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
    prods = "".join(f'<li><a href="{c.slug}.html">{c.name}</a></li>' for c in CATALOG)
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
      <img class="f-logo" src="assets/img/logo-saigondep.png" alt="{BRAND}" width="900" height="225" loading="lazy">
      <p class="company">{COMPANY}</p>
      <ul class="contact-list">
        <li>{icon("pin")}<span>{ADDRESS}</span></li>
        <li>{icon("phone")}<span>Hotline: <a href="tel:{HOTLINE_TEL}">{HOTLINE}</a><br>Kỹ thuật: <a href="tel:{TECH_TEL}">{TECH}</a> – <a href="tel:{TECH2_TEL}">{TECH2}</a></span></li>
        <li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{icon("id")}<span>MST: {TAX}</span></li>
      </ul>
      {social(True)}
    </div>
    <div>
      <h3>Sản phẩm</h3>
      <ul>{prods}</ul>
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


# ---------- Cửa hàng: menu lớn, trang danh mục (cấp 1), nhóm (cấp 2), sản phẩm (cấp 3) ----------
# Dữ liệu nằm trong _src/catalog.py. Link cũ dạng san-pham.html#... được đổi sang trang danh mục mới.
OLD_ANCHORS = {"phong-xong-hoi": "phong-xong-hoi", "may-xong-hoi": "may-xong-hoi", "bon-tam-massage": "bon-tam-massage",
               "be-suc": "be-suc-nong-lanh", "may-gia-nhiet": "may-gia-nhiet", "be-boi": "be-boi",
               "phu-kien-be-boi": "phu-kien-ho-boi"}


def esc(t):
    return t.replace("&", "&amp;").replace('"', "&quot;")


def lc(t):
    return t[0].lower() + t[1:]


def on(flag, cls="on"):
    return f' class="{cls}"' if flag else ""


def locate(p):
    """Trả về (danh mục, nhóm cấp 2 hoặc None) của một sản phẩm."""
    for c in CATALOG:
        for s in c.subs:
            if p in s.items:
                return c, s
        if p in c.direct:
            return c, None


def pimgs(c, p):
    """Ảnh của sản phẩm: ảnh riêng nếu có, nếu không thì xoay vòng ảnh minh họa của danh mục."""
    if p.imgs:
        return p.imgs
    i, pool = c.items.index(p), c.pool
    return [pool[(i + k) % len(pool)] for k in range(min(4, len(pool)))]


def leaf_links(c):
    """Cấp ngay dưới danh mục: các nhóm cấp 2, hoặc các sản phẩm nếu danh mục không có cấp 2."""
    if c.subs:
        return [(s.slug, s.name) for s in c.subs]
    return [(p.slug, p.name) for p in c.items]


def mega():
    tabs, panes = [], []
    for i, c in enumerate(CATALOG):
        act = " active" if i == 0 else ""
        links = "".join(f'<li><a href="{h}.html">{esc(t)}</a></li>' for h, t in leaf_links(c))
        tabs.append(f'<li><a class="mega-tab{act}" href="{c.slug}.html" data-mega-tab="{i}">{esc(c.name)}<span aria-hidden="true">›</span></a>'
                    f'<ul class="mega-mob">{links}</ul></li>')
        panes.append(f'<div class="mega-pane{act}" data-mega-pane="{i}"><div><p class="mega-title">{esc(c.name)}</p><p class="mega-desc">{c.desc}</p>'
                     f'<ul class="mega-links">{links}</ul>'
                     f'<a class="btn-pill" href="{c.slug}.html">Xem sản phẩm {esc(lc(c.name))} <span aria-hidden="true">→</span></a></div>'
                     f'<img src="assets/img/{c.img}" alt="" loading="lazy"></div>')
    return (f'<div class="dropdown mega"><ul class="mega-tabs">{"".join(tabs)}'
            f'<li class="mega-all"><a href="san-pham.html">Xem tất cả sản phẩm <span aria-hidden="true">→</span></a></li></ul>'
            f'<div class="mega-panes">{"".join(panes)}</div></div>')


def pcard(c, p, extra=False):
    img = pimgs(c, p)[0]
    return (f'<article class="card"{" data-extra" if extra else ""}><a class="card-media" href="{p.slug}.html">'
            f'<img src="assets/img/{img}" alt="{esc(p.name)}" loading="lazy"></a>'
            f'<div class="card-body"><h3><a href="{p.slug}.html">{esc(p.name)}</a></h3><div class="card-foot stack">'
            f'<a class="link-arrow" href="{p.slug}.html">Xem chi tiết</a>'
            f'<a class="quote-link" href="lien-he.html#bao-gia">{icon("doc")}Nhận báo giá</a></div></div></article>')


def cat_grid():
    """Khối danh mục trên trang chủ: 3 thẻ lớn + các thẻ còn lại."""
    out = []
    for i, c in enumerate(CATALOG):
        links = leaf_links(c)
        sub = " ".join(f'<a href="{h}.html">{esc(t)}</a>' for h, t in links[:2])
        if len(links) > 2:
            sub += f' <span class="more">+{len(links) - 2}</span>'
        tag = f'<span class="card-tag">{c.tag}</span>' if c.tag else ""
        out.append(f'''      <article class="cat-card{" lg" if i < 3 else ""} reveal">
        <a class="cat-media" href="{c.slug}.html"><img src="assets/img/{c.img}" alt="{esc(c.name)}" loading="lazy">{tag}</a>
        <div class="cat-body">
          <h3><a href="{c.slug}.html">{esc(c.name)}</a></h3>
          <p>{c.desc}</p>
          <div class="cat-subs">{sub}</div>
          <a class="link-arrow" href="{c.slug}.html">Xem sản phẩm</a>
        </div>
      </article>''')
    return "\n".join(out)


def overview():
    """Trang Sản phẩm tổng: mỗi danh mục một thẻ giới thiệu + 4 sản phẩm tiêu biểu."""
    tabs = "".join(f'<a href="#{c.slug}">{esc(c.name)}</a>' for c in CATALOG)
    groups = []
    for c in CATALOG:
        cards = "".join(pcard(c, p, extra=k >= 4) for k, p in enumerate(c.items))
        groups.append(f'''  <section class="group" id="{c.slug}">
    <div class="group-banner"><a href="{c.slug}.html"><img src="assets/img/{c.img}" alt="{esc(c.name)}" loading="lazy"></a><div><h2><a href="{c.slug}.html">{esc(c.name)}</a></h2><p>{c.desc}</p><a class="link-arrow" href="{c.slug}.html">Xem tất cả {esc(lc(c.name))} ({len(c.items)} sản phẩm)</a></div></div>
    <div class="cards four">{cards}</div>
  </section>''')
    return f'''<div class="container shop-lead"><p>Saigondep HomeSpa cung cấp, thiết kế và thi công trọn gói phòng xông hơi, máy xông hơi, bồn tắm massage, bể sục nóng lạnh, máy gia nhiệt, bể bơi và phụ kiện hồ bơi — thiết bị chính hãng, khảo sát và tư vấn miễn phí tại TP.HCM.</p></div>
<nav class="tabs-nav" aria-label="Nhóm sản phẩm"><div class="container">{tabs}</div></nav>
<div class="container">
  <p data-search-note hidden style="margin-top:32px;padding:14px 18px;background:var(--cream);border-radius:12px">Kết quả tìm kiếm cho “<b></b>” — <a class="link-arrow" href="san-pham.html">Xem tất cả sản phẩm</a></p>
{chr(10).join(groups)}
  <section class="section-sm prose">
    <h2>Vì sao nên mua sản phẩm tại Saigondep HomeSpa?</h2>
    <p>Saigondep HomeSpa không chỉ bán thiết bị mà cung cấp giải pháp trọn gói: khảo sát, tính toán công suất, thiết kế 3D, thi công và bảo trì. Nhờ vậy, mỗi sản phẩm được lắp đặt đúng kỹ thuật và vận hành bền bỉ.</p>
    <ul>
      <li>Gỗ làm phòng xông hơi được xử lý chống ẩm, chống cong vênh.</li>
      <li>Thiết bị chính hãng, có chứng từ và tem bảo hành.</li>
      <li>Tư vấn đúng công suất — không bán thừa, không thiếu.</li>
    </ul>
  </section>
</div>'''


def crumbs(items):
    li = "".join(f'<li><a href="{h}">{esc(t)}</a></li>' if h else f'<li aria-current="page">{esc(t)}</li>' for t, h in items)
    return f'<nav aria-label="Đường dẫn"><ol class="crumbs">{li}</ol></nav>'


def slim_banner(title, crumb_items, img):
    return f'''<section class="page-banner slim">
  <img src="assets/img/{img}" alt="" fetchpriority="high">
  <div class="container">{crumbs(crumb_items)}<h1>{esc(title)}</h1></div>
</section>'''


def help_card():
    return f'''<div class="help-card">
        <p class="help-title">Cần tư vấn chọn sản phẩm?</p>
        <p>Kỹ thuật viên Saigondep HomeSpa tư vấn miễn phí, khảo sát tận nơi.</p>
        <a class="help-phone" href="tel:{HOTLINE_TEL}">{icon("phone")}{HOTLINE}</a>
        <a class="btn btn-primary btn-sm" href="lien-he.html#bao-gia">{icon("doc")}Nhận báo giá</a>
        <a class="btn btn-sm help-zalo" href="{ZALO}" target="_blank" rel="noopener">{icon("chat")}Chat Zalo</a>
      </div>'''


def sidebar(cur_c, cur_s=None):
    rows = []
    for c in CATALOG:
        subs = "".join(f'<li><a href="{s.slug}.html"{on(s is cur_s)}>{esc(s.name)}<small>{len(s.items)}</small></a></li>' for s in c.subs)
        rows.append(f'<li{on(c is cur_c, "open")}><a href="{c.slug}.html"{on(c is cur_c and cur_s is None)}>{esc(c.name)}<small>{len(c.items)}</small></a>'
                    + (f'<ul>{subs}</ul>' if subs else "") + '</li>')
    return f'''<aside class="shop-side">
      <div class="side-box"><p class="side-title">{icon("menu")}Danh mục sản phẩm</p><ul class="side-tree">{"".join(rows)}</ul></div>
      {help_card()}
    </aside>'''


def empty_box(title):
    return f'''<div class="empty-box">{icon("cube")}<h3>Sản phẩm đang được cập nhật</h3>
      <p>Mẫu {esc(lc(title))} mới đang được Saigondep HomeSpa cập nhật. Liên hệ ngay để được tư vấn và nhận báo giá phù hợp với không gian nhà bạn.</p>
      <div class="actions"><a class="btn btn-primary" href="lien-he.html#bao-gia">{icon("doc")}Nhận tư vấn &amp; báo giá</a><a class="btn btn-outline" href="tel:{HOTLINE_TEL}">{icon("phone")}{HOTLINE}</a></div></div>'''


def shop_page(c, s=None):
    items = s.items if s else c.items
    title = s.name if s else c.name
    crumb = [("Trang chủ", "index.html"), ("Sản phẩm", "san-pham.html")]
    crumb += [(c.name, f"{c.slug}.html"), (s.name, None)] if s else [(c.name, None)]
    pills = ""
    if c.subs:
        pl = [f'<a href="{c.slug}.html"{on(s is None)}>Tất cả <small>{len(c.items)}</small></a>']
        pl += [f'<a href="{x.slug}.html"{on(x is s)}>{esc(x.name)} <small>{len(x.items)}</small></a>' for x in c.subs]
        pills = f'<nav class="pills" aria-label="Nhóm {esc(c.name)}">{"".join(pl)}</nav>'
    intro = f'<p>{s.desc if s else c.desc}</p>' + ("" if s else f'<p>{c.about}</p>')
    grid = (f'<p class="count"><b>{len(items)}</b> sản phẩm</p><div class="pgrid">{"".join(pcard(c, p) for p in items)}</div>'
            if items else empty_box(title))
    perks = "".join(f"<li>{x}</li>" for x in c.perks)
    return f'''{slim_banner(title, crumb, c.img)}
<section class="section-sm">
  <div class="container shop">
    {sidebar(c, s)}
    <div class="shop-main">
      {pills}
      <div class="shop-intro">{intro}<p class="hint">Nhấn vào mẫu bạn thích để xem thông tin chi tiết.</p></div>
      {grid}
      <div class="shop-about">
        <h2>Vì sao chọn {esc(lc(c.name))} tại Saigondep HomeSpa?</h2>
        <ul class="checks">{perks}</ul>
        <div class="actions"><a class="btn btn-primary" href="lien-he.html#bao-gia">{icon("doc")}Nhận báo giá miễn phí</a><a class="link-arrow" href="du-an.html">Xem dự án thực tế</a></div>
      </div>
    </div>
  </div>
</section>'''


def specs_for(c, s, p):
    d = {}
    m = re.search(r"(\d+)\s*[–-]\s*(\d+)\s*người", p.name)
    if m:
        d["Số người"] = f"{m.group(1)}–{m.group(2)} người"
    m = re.search(r"(\d+)\s*kW", p.name, re.I)
    if m:
        d["Công suất"] = f"{m.group(1)} kW"
    m = re.search(r"\b([A-Z])(-\d+)?\b", p.name)
    if m and m.group(2):
        d["Mã sản phẩm"] = m.group(0)
    d["Danh mục"] = (s or c).name
    # Thương hiệu: ghi riêng trong catalog > chữ cái mã trong tên (A, B…) > thương hiệu chung của danh mục
    d["Thương hiệu"] = p.brand or (m.group(1) if m else "") or c.brand or "Đang cập nhật"
    d["Tư vấn, khảo sát"] = "Miễn phí tận nơi"
    d["Lắp đặt"] = "Trọn gói tại TP.HCM và các tỉnh lân cận"
    d["Bảo hành"] = "Theo chính sách hãng và hợp đồng thi công"
    d.update(p.specs)
    return d


def product_page(p):
    c, s = locate(p)
    imgs = pimgs(c, p)
    group = s or c
    crumb = [("Trang chủ", "index.html"), ("Sản phẩm", "san-pham.html"), (c.name, f"{c.slug}.html")]
    if s:
        crumb.append((s.name, f"{s.slug}.html"))
    crumb.append((p.name, None))
    thumbs = "".join(f'<button type="button"{on(k == 0, "active")} aria-label="Ảnh {k + 1}"><img src="assets/img/{im}" alt="" loading="lazy"></button>'
                     for k, im in enumerate(imgs))
    sp = specs_for(c, s, p)
    keys = [k for k in ("Số người", "Công suất", "Mã sản phẩm") if k in sp][:2] or ["Tư vấn, khảo sát", "Lắp đặt"]
    boxes = f'<div><small>Danh mục</small><a href="{group.slug}.html">{esc(group.name)}</a></div>'
    boxes += f'<div class="brand-box"><small>Thương hiệu</small><b>{esc(sp["Thương hiệu"])}</b></div>'
    boxes += "".join(f'<div><small>{k}</small><b>{esc(sp[k])}</b></div>' for k in keys)
    perks = "".join(f"<li>{x}</li>" for x in c.perks)
    table = "".join(f"<tr><th>{k}</th><td>{esc(v)}</td></tr>" for k, v in sp.items())
    sibs = [x for x in group.items if x is not p] + [x for x in c.items if x not in group.items]
    related = "".join(pcard(c, x) for x in sibs[:4])
    rel = (f'''<section class="section-sm">
  <div class="container">
    <div class="head-row"><div class="section-head left"><span class="eyebrow">Sản phẩm liên quan</span><h2>Có thể bạn quan tâm</h2></div><a class="btn-pill" href="{group.slug}.html">Xem tất cả <span aria-hidden="true">→</span></a></div>
    <div class="cards four">{related}</div>
  </div>
</section>''' if related else "")
    return f'''{slim_banner(p.name, crumb, c.img)}
<!-- TODO: ảnh minh họa và thông số mẫu — cập nhật theo sản phẩm thật trong _src/catalog.py -->
<section class="section-sm">
  <div class="container pd">
    <div class="gallery">
      <div class="main"><img src="assets/img/{imgs[0]}" alt="{esc(p.name)}"></div>
      <div class="thumbs">{thumbs}</div>
    </div>
    <div class="pd-info">
      <div class="pd-boxes">{boxes}</div>
      <p class="pd-sub">Ưu điểm nổi bật:</p>
      <ul class="checks">{perks}</ul>
      <a class="btn btn-primary pd-quote" href="lien-he.html#bao-gia">{icon("doc")}Nhận báo giá sản phẩm này</a>
      <div class="pd-actions">
        <a class="btn btn-outline" href="tel:{HOTLINE_TEL}">{icon("phone")}{HOTLINE}</a>
        <a class="btn help-zalo" href="{ZALO}" target="_blank" rel="noopener">{icon("chat")}Chat Zalo</a>
      </div>
      <div class="perks">
        <div>{icon("ruler")}Tư vấn, thiết kế miễn phí</div>
        <div>{icon("award")}Thiết bị nhập khẩu chính hãng</div>
        <div>{icon("truck")}Lắp đặt, thi công tận nơi</div>
        <div>{icon("headset")}Hỗ trợ kỹ thuật, bảo hành</div>
      </div>
    </div>
  </div>
</section>
<section class="section-sm bg-soft">
  <div class="container pd-detail">
    <div class="prose">
      <h2>Thông tin chi tiết</h2>
      <p><b>{esc(p.name)}</b> thuộc nhóm {esc(lc(group.name))} của Saigondep HomeSpa. {group.desc}</p>
      <p>{c.about}</p>
      <h3>Thông số</h3>
      <table class="spec">{table}</table>
      <h3>Quy trình lắp đặt</h3>
      <ol>
        <li>Tiếp nhận nhu cầu, tư vấn phương án phù hợp.</li>
        <li>Khảo sát thực tế, đo đạc vị trí lắp đặt.</li>
        <li>Thiết kế, báo giá chi tiết từng hạng mục.</li>
        <li>Thi công, lắp đặt và chạy thử.</li>
        <li>Bàn giao, hướng dẫn sử dụng và bảo hành.</li>
      </ol>
    </div>
    <aside class="pd-side">{help_card()}</aside>
  </div>
</section>
{rel}'''


def build_shop():
    """Sinh trang cho mọi danh mục, nhóm, sản phẩm trong catalog.py; xóa trang của mục đã bỏ khỏi catalog."""
    pages = []
    for pj in PROJECTS:
        pages.append((pj.slug, pj.title, f"{pj.title} — {pj.intro}", project_page(pj), "du-an"))
    for po in POSTS:
        pages.append((po.slug, po.title, po.summary + " " + po.lead[:110], post_page(po), "kien-thuc"))
    for c in CATALOG:
        pages.append((c.slug, c.name, f"{c.name} chính hãng tại Saigondep HomeSpa — {c.desc}", shop_page(c), "san-pham"))
        for s in c.subs:
            pages.append((s.slug, s.name, f"{s.name} tại Saigondep HomeSpa — {s.desc} Tư vấn, khảo sát miễn phí tại TP.HCM.", shop_page(c, s), "san-pham"))
        for p in c.items:
            pages.append((p.slug, p.name, f"{p.name} tại Saigondep HomeSpa: tư vấn, khảo sát miễn phí, lắp đặt trọn gói tại TP.HCM. Hotline {HOTLINE}.", product_page(p), "san-pham"))
    fixed = {f[:-5] for f, *_ in PAGES}
    slugs = [x[0] for x in pages]
    dup = {x for x in slugs if slugs.count(x) > 1 or x in fixed}
    assert not dup, f"Trùng đường dẫn, hãy đặt slug khác: {dup}"
    for slug, title, desc, body, active in pages:
        file = f"{slug}.html"
        html = head(title, desc, file) + header(active) + f'<main id="main">\n{body}\n</main>\n' + footer()
        (SITE / file).write_text(html, encoding="utf-8")
    listing = SRC / "generated.txt"
    old = set(listing.read_text(encoding="utf-8").split()) if listing.exists() else set()
    new = {f"{x}.html" for x in slugs}
    for f in old - new:
        (SITE / f).unlink(missing_ok=True)
        print("removed", f)
    listing.write_text("\n".join(sorted(new)) + "\n", encoding="utf-8")
    print(f"built {len(pages)} generated pages (projects, posts, shop)")



# ---------- Dự án thực tế & Kiến thức: danh sách + trang chi tiết (dữ liệu trong _src/content.py) ----------
def product_by_slug(slug):
    for c in CATALOG:
        for p in c.items:
            if p.slug == slug:
                return c, p
    raise KeyError(f"Không tìm thấy sản phẩm '{slug}' trong catalog.py")


def mini_products(slugs, title="Sản phẩm nên xem"):
    if not slugs:
        return ""
    rows = []
    for sl in slugs:
        c, p = product_by_slug(sl)
        rows.append(f'<li><a href="{p.slug}.html"><img src="assets/img/{pimgs(c, p)[0]}" alt="" loading="lazy"><span>{esc(p.name)}</span></a></li>')
    return f'<div class="side-box"><p class="side-title">{icon("cube")}{title}</p><ul class="mini-list">{"".join(rows)}</ul></div>'


def project_card(pj, cls="", lazy=True):
    big = "big" in cls.split()
    extra = f"<p>{pj.intro}</p>" if big else ""
    return (f'<a class="pj {cls}" data-cat="{pj.cats}" href="{pj.slug}.html"><img src="assets/img/{pj.imgs[0]}" alt="{esc(pj.title)}"{" loading=\"lazy\"" if lazy else ""}>'
            f'<div class="pj-meta"><span class="pj-badge">{icon("home")}Dự án thực tế</span><h3>{esc(pj.title)}</h3>{extra}</div></a>')


def project_feature():
    """Khối dự án trang chủ: 1 thẻ lớn + 4 thẻ nhỏ."""
    return "\n".join("      " + project_card(pj, "big reveal" if i == 0 else "reveal") for i, pj in enumerate(PROJECTS[:5]))


def projects_list():
    btns = "".join(f'<button{on(k == "all", "active")} type="button" data-filter="{k}">{t}</button>' for k, t in PROJECT_FILTERS)
    cards = "\n".join("      " + project_card(pj) for pj in PROJECTS)
    return f'''<section class="section">
  <div class="container">
    <div class="filters" data-filter-group="#project-grid" role="group" aria-label="Lọc dự án">{btns}</div>
    <!-- TODO: dự án minh họa — thay bằng công trình thật trong _src/content.py -->
    <div class="pj-grid" id="project-grid">
{cards}
    </div>
  </div>
</section>'''


def cta_card(title, text, btn):
    return f'''<div class="help-card">
        <span class="eyebrow">Dự án thực tế</span>
        <p class="help-title">{title}</p>
        <p>{text}</p>
        <a class="btn btn-primary btn-sm" href="lien-he.html#bao-gia">{icon("doc")}{btn}</a>
        <a class="help-phone" href="tel:{HOTLINE_TEL}">{icon("phone")}{HOTLINE}</a>
        <a class="btn btn-sm help-zalo" href="{ZALO}" target="_blank" rel="noopener">{icon("chat")}Chat Zalo</a>
      </div>'''


def project_page(pj):
    crumb = [("Trang chủ", "index.html"), ("Dự án thực tế", "du-an.html"), (pj.title, None)]
    g = pj.imgs[:5]
    mosaic = "".join(f'<a href="assets/img/{im}" class="m{k}" target="_blank" rel="noopener"><img src="assets/img/{im}" alt="{esc(pj.title)} — ảnh {k + 1}"{" loading=\"lazy\"" if k else ""}></a>'
                     for k, im in enumerate(g))
    items = "".join(f"<li>{x}</li>" for x in pj.items)
    rows = [("Tên dự án", esc(pj.title)), ("Chủ đầu tư", esc(pj.owner)), ("Địa điểm", esc(pj.place)), ("Hạng mục", esc(pj.kind)),
            ("Vật liệu, thiết bị", f"<ul>{items}</ul>")]
    if pj.duration:
        rows.append(("Thời gian thi công", esc(pj.duration)))
    table = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows)
    used = ""
    if pj.products:
        cards = "".join(pcard(*product_by_slug(sl)) for sl in pj.products)
        used = f'<h2>Sản phẩm sử dụng trong dự án</h2><div class="pgrid used">{cards}</div>'
    others = [x for x in PROJECTS if x is not pj and set(x.cats.split()) & set(pj.cats.split())]
    others += [x for x in PROJECTS if x is not pj and x not in others]
    more = "\n".join(project_card(x) for x in others[:3])
    return f'''{slim_banner(pj.title, crumb, pj.imgs[0])}
<!-- TODO: dự án minh họa — thay ảnh và thông tin thật trong _src/content.py -->
<section class="section-sm">
  <div class="container">
    <div class="mosaic">{mosaic}</div>
  </div>
</section>
<section class="section-sm pt0">
  <div class="container pd-detail">
    <article class="prose">
      <p class="lead-in">{pj.intro}</p>
      <h2>Thông tin dự án</h2>
      <table class="spec info">{table}</table>
      <h2>Yêu cầu của khách hàng</h2>
      <p>{pj.need}</p>
      <h2>Giải pháp của Saigondep HomeSpa</h2>
      <p>{pj.solution}</p>
      <h2>Kết quả</h2>
      <p>{pj.result}</p>
      {used}
    </article>
    <aside class="pd-side">{cta_card("Bạn muốn công trình tương tự?", "Khảo sát, tư vấn thiết kế và báo giá phù hợp với không gian của bạn.", "Nhận báo giá dự án tương tự")}</aside>
  </div>
</section>
<section class="section-sm bg-soft">
  <div class="container">
    <div class="head-row"><div class="section-head left"><span class="eyebrow">Dự án thực tế</span><h2>Dự án khác</h2></div><a class="btn-pill" href="du-an.html">Xem tất cả dự án <span aria-hidden="true">→</span></a></div>
    <div class="pj-grid">{more}</div>
  </div>
</section>'''


def post_card(po, cls="card post"):
    return (f'<article class="{cls}" data-cat="{slugify(po.topic)}"><a class="card-media" href="{po.slug}.html"><img src="assets/img/{po.img}" alt="{esc(po.title)}" loading="lazy"></a>'
            f'<div class="card-body"><time>{po.topic}</time><h3><a href="{po.slug}.html">{esc(po.title)}</a></h3><p>{po.summary}</p>'
            f'<div class="card-foot"><a class="link-arrow" href="{po.slug}.html">Đọc tiếp</a></div></div></article>')


def blog_cards():
    return "\n".join("      " + post_card(po, "card post reveal") for po in POSTS[:3])


def featured_list(exclude=None):
    rows = "".join(f'<li><a href="{po.slug}.html"><img src="assets/img/{po.img}" alt="" loading="lazy"><span>{esc(po.title)}</span></a></li>'
                   for po in POSTS if po is not exclude)
    return f'<div class="side-box"><p class="side-title">{icon("award")}Bài viết nổi bật</p><ul class="mini-list">{rows}</ul></div>'


def posts_list():
    topics = []
    for po in POSTS:
        if po.topic not in topics:
            topics.append(po.topic)
    btns = '<button class="active" type="button" data-filter="all">Tất cả</button>' + "".join(
        f'<button type="button" data-filter="{slugify(t)}">{t}</button>' for t in topics)
    cards = "\n".join("        " + post_card(po) for po in POSTS)
    return f'''<section class="section">
  <div class="container shop blog-wrap">
    <div class="shop-main">
      <div class="filters left" data-filter-group="#post-grid" role="group" aria-label="Lọc bài viết">{btns}</div>
      <div class="pgrid posts" id="post-grid">
{cards}
      </div>
    </div>
    <aside class="shop-side">
      {mini_products(["phong-xong-hoi-kho-1-2-nguoi", "may-xong-hoi-kho-a-8kw", "be-suc-ngoai-troi", "bon-tam-massage-a-123"])}
      {help_card()}
    </aside>
  </div>
</section>'''


def post_page(po):
    crumb = [("Trang chủ", "index.html"), ("Kiến thức", "kien-thuc.html"), (po.topic, None)]
    toc, body = [], []
    for k, (h, html) in enumerate(po.sections, 1):
        hid = f"muc-{k}"
        toc.append(f'<li><a href="#{hid}">{esc(h)}</a></li>')
        body.append(f'<h2 id="{hid}">{esc(h)}</h2>{html}')
    related = "".join(post_card(x) for x in [x for x in POSTS if x is not po][:3])
    return f'''{slim_banner(po.title, crumb, po.img)}
<section class="section-sm">
  <div class="container pd-detail">
    <article class="prose post-body">
      <p class="post-meta"><span>{po.topic}</span><span>{po.minutes} phút đọc</span><span>Saigondep HomeSpa</span></p>
      <p class="lead-in">{po.lead}</p>
      <figure><img src="assets/img/{po.img}" alt="{esc(po.caption)}"><figcaption>{esc(po.caption)}</figcaption></figure>
      <details class="toc" open><summary>{icon("menu")}Mục lục</summary><ol{' class="plain"' if po.sections[0][0][:1].isdigit() else ''}>{"".join(toc)}</ol></details>
      {"".join(body)}
      <div class="post-cta"><p><b>Cần tư vấn cho công trình của bạn?</b> Kỹ thuật viên Saigondep HomeSpa khảo sát, thiết kế 3D và báo giá miễn phí.</p>
        <div class="actions"><a class="btn btn-primary" href="lien-he.html#bao-gia">{icon("doc")}Nhận báo giá miễn phí</a><a class="btn btn-outline" href="tel:{HOTLINE_TEL}">{icon("phone")}{HOTLINE}</a></div></div>
    </article>
    <aside class="pd-side side-stack">
      {featured_list(po)}
      {mini_products(po.products)}
      <a class="btn btn-dark side-all" href="dich-vu.html">Xem tất cả dịch vụ <span aria-hidden="true">→</span></a>
    </aside>
  </div>
</section>
<section class="section-sm bg-soft">
  <div class="container">
    <div class="head-row"><div class="section-head left"><span class="eyebrow">Kiến thức</span><h2>Bài viết liên quan</h2></div><a class="btn-pill" href="kien-thuc.html">Xem tất cả <span aria-hidden="true">→</span></a></div>
    <div class="cards">{related}</div>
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
        gen = {"san-pham.html": overview, "du-an.html": projects_list, "kien-thuc.html": posts_list}
        if not src.exists() and file not in gen:
            print("skip", file)
            continue
        body = gen[file]() if file in gen else src.read_text(encoding="utf-8")
        body = body.replace("{{CAT_GRID}}", cat_grid()).replace("{{PROJECT_FEATURE}}", project_feature())                    .replace("{{BLOG_CARDS}}", blog_cards())
        for old, new in OLD_ANCHORS.items():
            body = body.replace(f"san-pham.html#{old}", f"{new}.html")
        body = body.replace("{{HOTLINE}}", HOTLINE).replace("{{HOTLINE_TEL}}", HOTLINE_TEL) \
                   .replace("{{TECH}}", TECH).replace("{{TECH_TEL}}", TECH_TEL).replace("{{TECH2}}", TECH2).replace("{{TECH2_TEL}}", TECH2_TEL) \
                   .replace("{{EMAIL}}", EMAIL).replace("{{ADDRESS}}", ADDRESS) \
                   .replace("{{ZALO}}", ZALO).replace("{{FACEBOOK}}", FACEBOOK).replace("{{FB_SVG}}", FB_SVG).replace("{{COMPANY}}", COMPANY).replace("{{TAX}}", TAX)
        # {{icon:name}} → SVG
        body = re.sub(r"\{\{icon:(\w+)\}\}", lambda m: icon(m.group(1)), body)
        top = banner(ban[0], ban[1], ban[0], ban[2]) if ban else ""
        html = head(title, desc, file) + header(active) + f'<main id="main">\n{top}\n{body}\n</main>\n' + footer()
        (SITE / file).write_text(html, encoding="utf-8")
        print("built", file)
    build_shop()


if __name__ == "__main__":
    build()
