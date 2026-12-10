"""Cây sản phẩm Saigondep HomeSpa — 3 cấp: danh mục (cấp 1) › nhóm (cấp 2, có thể không có) › sản phẩm (cấp 3).

Cách thêm / sửa (rồi chạy lại: python site/_src/build.py):
  • Thêm sản phẩm: thêm một dòng P("Tên sản phẩm") vào đúng nhóm.
      - Có thể kèm ảnh riêng: P("Tên", imgs=["ten-anh-1.jpg", "ten-anh-2.jpg"])  (ảnh đặt trong assets/img/)
      - Kèm thông số riêng: P("Tên", specs={"Kích thước": "1800 × 1500 × 2100 mm"})
      - Ghi thương hiệu: P("Tên", brand="Harvia"). Nếu bỏ trống: lấy chữ cái mã trong tên (A, B…),
        hoặc thương hiệu chung của danh mục (Cat(..., brand=...)), hoặc hiện "Đang cập nhật".
  • Thêm nhóm cấp 2: thêm một Sub("Tên nhóm", "mô tả", [ ...sản phẩm... ]) vào danh mục.
  • Danh mục không có cấp 2 (như Bồn tắm massage): để sản phẩm trực tiếp trong items=[...].
  • Thêm danh mục cấp 1 mới: thêm một Cat(...) vào CATALOG — menu, chân trang, trang chủ,
    trang Sản phẩm và các trang danh mục tự cập nhật theo.
Đường dẫn (slug) tự tạo từ tên, ví dụ "Phòng xông hơi khô" → phong-xong-hoi-kho.html.

TODO: ảnh hiện là ảnh minh họa; tên mẫu (A 8kW, A-123…) lấy theo bảng khách gửi — thay bằng sản phẩm thật.
"""
import re
import unicodedata


def slugify(text):
    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFD", text)
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


class P:
    def __init__(self, name, imgs=None, specs=None, slug=None, brand=""):
        self.name, self.imgs, self.specs, self.brand = name, imgs, specs or {}, brand
        self.slug = slug or slugify(name)


class Sub:
    def __init__(self, name, desc, items, slug=None):
        self.name, self.desc, self.items = name, desc, items
        self.slug = slug or slugify(name)


class Cat:
    def __init__(self, name, desc, img, pool, subs=(), items=(), slug=None, tag="", perks=(), about="", brand=""):
        self.name, self.desc, self.img, self.pool = name, desc, img, pool
        self.subs, self.direct = list(subs), list(items)
        self.slug = slug or slugify(name)
        self.tag, self.perks, self.about = tag, list(perks), about
        self.brand = brand  # thương hiệu mặc định cho cả danh mục (nếu sản phẩm không ghi riêng)

    @property
    def items(self):
        """Tất cả sản phẩm của danh mục (gồm cả trong các nhóm cấp 2)."""
        return [p for s in self.subs for p in s.items] + self.direct


CATALOG = [
    Cat("Phòng xông hơi",
        "Thiết kế, thi công phòng xông hơi khô, ướt và hồng ngoại theo kích thước riêng cho gia đình, spa, khách sạn — gỗ nhập khẩu, máy chính hãng.",
        "sp-xong-kho.jpg", ["sp-xong-kho.jpg", "da-1.jpg", "da-8.jpg", "hero-1.jpg", "sp-xong-uot.jpg", "da-6.jpg"],
        tag="Bán chạy", brand="Saigondep HomeSpa",
        perks=["Làm theo kích thước thực tế của không gian", "Gỗ nhập khẩu sấy, xử lý chống ẩm, không cong vênh",
               "Máy xông hơi chính hãng, điều khiển nhiệt độ, hẹn giờ", "Thi công nhanh, bàn giao trọn gói"],
        about="Xông hơi giúp cơ thể ra mồ hôi, thư giãn cơ bắp, lưu thông tuần hoàn và ngủ ngon hơn. Saigondep HomeSpa khảo sát mặt bằng, lên phương án 3D, chọn gỗ và máy phù hợp với số người sử dụng, rồi thi công trọn gói từ khung, cách nhiệt, điện đến hoàn thiện.",
        subs=[
            Sub("Phòng xông hơi khô", "Xông khô kiểu Phần Lan: không khí nóng 70–90°C, độ ẩm thấp, vận hành đơn giản, ít bảo trì.", [
                P("Phòng xông hơi khô 1–2 người", slug="phong-xong-hoi-kho-1-2-nguoi"),
                P("Phòng xông hơi khô 3–5 người", slug="phong-xong-hoi-kho-3-5-nguoi"),
            ]),
            Sub("Phòng xông hơi ướt", "Xông ướt bằng hơi nước nóng 40–50°C, độ ẩm cao, dễ chịu cho đường hô hấp và làn da.", [
                P("Phòng xông hơi ướt 1–2 người", imgs=["sp-xong-uot.jpg", "da-6.jpg", "da-1.jpg"], slug="phong-xong-hoi-uot-1-2-nguoi"),
                P("Phòng xông hơi ướt 3–5 người", imgs=["da-6.jpg", "sp-xong-uot.jpg", "da-8.jpg"], slug="phong-xong-hoi-uot-3-5-nguoi"),
            ]),
            Sub("Phòng xông hồng ngoại", "Đèn hồng ngoại làm ấm trực tiếp cơ thể ở nhiệt độ dịu, khởi động nhanh, tiết kiệm điện.", []),
        ]),
    Cat("Máy xông hơi",
        "Máy xông hơi khô, máy xông hơi ướt chính hãng. Công suất được tính đúng theo thể tích phòng để tiết kiệm điện và an toàn.",
        "sp-may-xong.jpg", ["sp-may-xong.jpg", "blog-1.jpg", "hero-1.jpg", "da-8.jpg"],
        perks=["Hàng chính hãng, đủ chứng từ, tem bảo hành", "Tư vấn công suất đúng thể tích phòng",
               "Bảng điều khiển nhiệt độ, hẹn giờ dễ dùng", "Lắp đặt, đấu nối điện an toàn tận nơi"],
        about="Máy xông hơi là trái tim của phòng xông hơi. Chọn đúng công suất giúp phòng nóng nhanh, giữ nhiệt ổn định và tiết kiệm điện. Kỹ thuật viên Saigondep HomeSpa tính công suất theo thể tích phòng, vật liệu và số người dùng trước khi tư vấn máy.",
        subs=[
            Sub("Máy xông hơi khô", "Máy xông khô dùng đá núi lửa tích nhiệt, phù hợp phòng xông khô gia đình và spa.", [
                P("Máy xông hơi khô A 8kW"), P("Máy xông hơi khô A 10kW"),
                P("Máy xông hơi khô B 8kW"), P("Máy xông hơi khô B 15kW"),
            ]),
            Sub("Máy xông hơi ướt", "Máy tạo hơi nước nóng cho phòng xông ướt, vận hành êm, tự xả cặn.", [
                P("Máy xông hơi ướt A 12kW", imgs=["sp-xong-uot.jpg", "sp-may-xong.jpg", "da-6.jpg"]),
                P("Máy xông hơi ướt A 18kW", imgs=["sp-xong-uot.jpg", "sp-may-xong.jpg", "da-6.jpg"]),
                P("Máy xông hơi ướt B 8kW", imgs=["sp-xong-uot.jpg", "sp-may-xong.jpg", "da-6.jpg"]),
                P("Máy xông hơi ướt C 10kW", imgs=["sp-xong-uot.jpg", "sp-may-xong.jpg", "da-6.jpg"]),
            ]),
        ]),
    Cat("Bồn tắm massage",
        "Bồn tắm massage hiện đại, sang trọng — thả lỏng cơ thể sau một ngày dài làm việc ngay trong phòng tắm nhà bạn.",
        "sp-bon-tam.jpg", ["sp-bon-tam.jpg", "da-4.jpg", "da-2.jpg"],
        perks=["Hệ thống sục khí, sục nước massage toàn thân", "Vật liệu acrylic cao cấp, bền màu, dễ vệ sinh",
               "Nhiều kích thước cho phòng tắm nhỏ đến lớn", "Lắp đặt, đấu nối điện nước trọn gói"],
        about="Bồn tắm massage kết hợp sục khí và sục nước giúp thư giãn cơ, giảm căng thẳng sau giờ làm việc. Saigondep HomeSpa tư vấn kích thước, kiểu dáng phù hợp phòng tắm và lắp đặt hoàn chỉnh.",
        items=[P("Bồn tắm massage A-123"), P("Bồn tắm massage A-456"), P("Bồn tắm massage B-345")]),
    Cat("Bể sục nóng lạnh",
        "Bể sục jacuzzi nóng lạnh giúp thư giãn cơ, giảm căng thẳng — đặt trong nhà hoặc ngoài sân vườn, sân thượng.",
        "sp-be-suc.jpg", ["sp-be-suc.jpg", "hero-2.jpg", "da-4.jpg"],
        tag="Xu hướng",
        perks=["Nước nóng lạnh theo ý muốn quanh năm", "Hệ thống lọc tuần hoàn giữ nước sạch",
               "Đặt trong nhà hoặc ngoài trời", "Bảo trì định kỳ tận nơi"],
        about="Bể sục nóng lạnh là không gian thư giãn cho cả gia đình, có thể đặt trong nhà, sân vườn hoặc sân thượng. Saigondep HomeSpa khảo sát vị trí, tính tải trọng sàn, cấp thoát nước và lắp đặt trọn gói.",
        items=[P("Bể sục gia đình"), P("Bể sục ngoài trời")]),
    Cat("Máy gia nhiệt",
        "Máy gia nhiệt nước nóng cho gia đình, bể bơi, bể sục — tiết kiệm điện, vận hành ổn định.",
        "sp-gia-nhiet.jpg", ["sp-gia-nhiet.jpg", "sp-phu-kien.jpg", "da-3.jpg"],
        perks=["Làm nóng nước nhanh, ổn định", "Tiết kiệm điện so với gia nhiệt thông thường",
               "Dùng cho bể bơi, bể sục, nước sinh hoạt", "Lắp đặt, bảo hành tận nơi"],
        about="Máy gia nhiệt giúp bể bơi, bể sục và hệ thống nước sinh hoạt có nước ấm quanh năm. Saigondep HomeSpa tính công suất theo thể tích nước và nhu cầu sử dụng để chọn máy phù hợp.",
        items=[P("Máy gia nhiệt A-99"), P("Máy gia nhiệt B-88")]),
    Cat("Bể bơi",
        "Thiết kế, thi công bể bơi gia đình, biệt thự, khách sạn — hệ thống lọc tuần hoàn tiết kiệm, bàn giao trọn gói.",
        "sp-be-boi.jpg", ["sp-be-boi.jpg", "da-3.jpg", "da-5.jpg", "da-7.jpg", "hero-3.jpg"], brand="Saigondep HomeSpa",
        perks=["Thiết kế theo mặt bằng và phong cách công trình", "Chống thấm nhiều lớp, bền lâu",
               "Hệ thống lọc tuần hoàn, tiết kiệm điện", "Bảo trì, xử lý nước định kỳ"],
        about="Saigondep HomeSpa thiết kế và thi công bể bơi từ kết cấu, chống thấm, ốp lát đến hệ thống lọc, đèn và gia nhiệt — một đầu mối, một trách nhiệm.",
        items=[P("Bể bơi gia đình"), P("Bể bơi khách sạn")]),
    Cat("Phụ kiện hồ bơi",
        "Máy bơm, bình lọc cát và các thiết bị cho hồ bơi — hàng chính hãng, lắp đặt và bảo hành tận nơi.",
        "sp-phu-kien.jpg", ["sp-phu-kien.jpg", "sp-be-boi.jpg", "da-3.jpg"],
        perks=["Thiết bị chính hãng, đủ chứng từ", "Tư vấn đúng công suất, lưu lượng hồ bơi",
               "Thay thế, lắp đặt nhanh tận nơi", "Bảo hành, hỗ trợ kỹ thuật dài hạn"],
        about="Thiết bị đúng công suất giúp hồ bơi luôn sạch, vận hành êm và tiết kiệm điện. Saigondep HomeSpa cung cấp, thay thế và bảo trì thiết bị hồ bơi tận nơi.",
        subs=[
            Sub("Máy bơm", "Máy bơm tuần hoàn cho hồ bơi gia đình và công trình, vận hành êm, bền bỉ.", [
                P("Máy bơm C-2"), P("Máy bơm E-8"),
            ]),
            Sub("Bình lọc cát", "Bình lọc cát giữ nước hồ bơi trong sạch, dễ súc rửa, tuổi thọ cao.", [
                P("Bình lọc F-3"), P("Bình lọc H-67"),
            ]),
        ]),
]
