"""Nội dung Dự án thực tế và bài Kiến thức — mỗi mục tự có trang chi tiết riêng.

Thêm dự án: thêm một Project(...) vào PROJECTS (ảnh đặt trong assets/img/, ảnh đầu tiên là ảnh bìa).
Thêm bài viết: thêm một Post(...) vào POSTS; phần thân là danh sách (tiêu đề mục, đoạn HTML).
Chạy lại: python site/_src/build.py — trang chủ, trang Dự án, trang Kiến thức tự cập nhật.

TODO: dự án dưới đây là MINH HỌA (ảnh mẫu, địa điểm mẫu) — thay bằng công trình thật của công ty.
"""
from catalog import slugify


class Project:
    def __init__(self, title, cats, kind, place, imgs, intro, items, need, solution, result,
                 owner="", duration="", products=(), slug=None):
        self.title, self.cats, self.kind, self.place, self.imgs = title, cats, kind, place, imgs
        self.intro, self.items, self.need, self.solution, self.result = intro, items, need, solution, result
        self.owner = owner or f"Khách hàng tại {place}"
        self.duration, self.products = duration, list(products)
        self.slug = slug or slugify(title)


class Post:
    def __init__(self, title, topic, img, summary, lead, sections, products=(), minutes=5, slug=None, caption=""):
        self.title, self.topic, self.img, self.summary, self.lead = title, topic, img, summary, lead
        self.sections, self.products, self.minutes = sections, list(products), minutes
        self.caption = caption or title
        self.slug = slug or slugify(title)


# Nhóm lọc dự án: xonghoi, besuc, beboi, spa (khớp nút lọc ở trang Dự án)
PROJECT_FILTERS = [("all", "Tất cả"), ("xonghoi", "Phòng xông hơi"), ("besuc", "Bể sục, bồn tắm"),
                   ("beboi", "Bể bơi"), ("spa", "Spa, khách sạn")]

PROJECTS = [
    Project("Thi công phòng xông hơi kết hợp bồn ngâm gỗ biệt thự Thảo Điền", "xonghoi besuc",
            "Phòng xông hơi khô, bồn ngâm", "Thảo Điền, TP. Thủ Đức",
            ["da-2.jpg", "da-1.jpg", "sp-xong-kho.jpg", "da-4.jpg", "hero-1.jpg"],
            "Phòng tắm master của căn biệt thự được chuyển thành một góc spa riêng: phòng xông hơi khô gỗ thông nối liền bồn ngâm, vách kính cường lực và ánh sáng gián tiếp ấm áp.",
            ["Phòng xông hơi khô 3 người, gỗ thông nhập khẩu", "Máy xông hơi khô kèm bảng điều khiển ngoài",
             "Bồn ngâm ốp gỗ chịu nước", "Vách kính cường lực 10 mm, đèn LED gián tiếp chống ẩm"],
            "Gia chủ muốn có không gian thư giãn sau giờ làm ngay trong phòng tắm, không làm ảnh hưởng thẩm mỹ chung và phải dễ vệ sinh.",
            "Saigondep HomeSpa bố trí phòng xông hơi sát vách kính để giữ tầm nhìn thoáng, đặt bồn ngâm liền kề để gia chủ chuyển nhanh giữa nóng và mát. Toàn bộ điện được đi âm, tách riêng aptomat cho máy xông.",
            "Không gian spa riêng hoàn thiện đúng tiến độ, phòng nóng nhanh, giữ nhiệt tốt và hài hòa với nội thất phòng tắm.",
            duration="9 ngày", products=["phong-xong-hoi-kho-3-5-nguoi", "may-xong-hoi-kho-a-8kw"]),
    Project("Thi công hồ bơi trong nhà cho khách sạn tại Quận 1", "beboi spa",
            "Hồ bơi trong nhà", "Quận 1, TP.HCM",
            ["da-3.jpg", "sp-be-boi.jpg", "da-7.jpg", "sp-phu-kien.jpg", "hero-3.jpg"],
            "Hồ bơi trong nhà phục vụ khách lưu trú, yêu cầu vận hành quanh năm, nước luôn trong và ấm, chi phí vận hành hợp lý.",
            ["Hồ bơi bê tông chống thấm nhiều lớp", "Hệ thống lọc cát tuần hoàn", "Máy gia nhiệt nước nóng",
             "Đèn hồ bơi âm tường, hệ thống thông gió hút ẩm"],
            "Khách sạn cần hồ bơi trong nhà vận hành ổn định, tiếng ồn thấp và không gây đọng ẩm cho khu vực xung quanh.",
            "Thiết kế hệ thống lọc tuần hoàn theo đúng thể tích hồ, bổ sung máy gia nhiệt và giải pháp hút ẩm. Phòng máy được đặt tách biệt, có lối bảo trì riêng.",
            "Hồ bơi đưa vào khai thác đúng kế hoạch, nước ấm ổn định, khu vực hồ khô thoáng.",
            duration="Theo tiến độ dự án", products=["be-boi-khach-san", "may-gia-nhiet-a-99", "binh-loc-f-3"]),
    Project("Lắp đặt bể ngâm thư giãn căn hộ Quận 7", "besuc",
            "Bể ngâm, bồn tắm", "Quận 7, TP.HCM",
            ["da-4.jpg", "sp-bon-tam.jpg", "da-2.jpg", "hero-2.jpg", "sp-be-suc.jpg"],
            "Căn hộ diện tích vừa phải nhưng gia chủ vẫn muốn có bể ngâm thư giãn như ở resort.",
            ["Bồn tắm massage đặt sàn", "Hệ thống sục khí, sục nước", "Ốp lát đá chống trơn", "Cấp thoát nước, chống thấm lại sàn"],
            "Phòng tắm căn hộ có kích thước giới hạn, cần chọn bồn phù hợp và đảm bảo chống thấm tuyệt đối với căn hộ bên dưới.",
            "Đo đạc chi tiết, chọn bồn đặt sàn kích thước gọn, làm lại lớp chống thấm và thử nước 48 giờ trước khi ốp lát.",
            "Góc thư giãn sang trọng trong căn hộ, vận hành êm, không thấm dột.",
            duration="5 ngày", products=["bon-tam-massage-a-123", "bon-tam-massage-a-456"]),
    Project("Thi công bể bơi sân vườn biệt thự Thủ Đức", "beboi",
            "Bể bơi gia đình", "TP. Thủ Đức",
            ["da-5.jpg", "sp-be-boi.jpg", "da-7.jpg", "da-3.jpg", "sp-phu-kien.jpg"],
            "Bể bơi gia đình nằm giữa sân vườn nhiệt đới, kết hợp sàn gỗ ngoài trời và khu ghế nằm thư giãn.",
            ["Bể bơi bê tông cốt thép", "Hệ thống lọc cát, máy bơm tuần hoàn", "Đèn LED dưới nước", "Sàn gỗ ngoài trời quanh bể"],
            "Gia chủ muốn bể bơi cho cả gia đình, an toàn cho trẻ nhỏ và hòa vào cảnh quan sân vườn sẵn có.",
            "Thiết kế bể có bậc cạn cho trẻ em, bố trí phòng máy âm đất gọn gàng, giữ lại cây xanh hiện hữu.",
            "Bể bơi hoàn thiện đẹp, nước trong, vận hành đơn giản; gia chủ được hướng dẫn chi tiết cách xử lý nước.",
            duration="Theo hồ sơ thiết kế", products=["be-boi-gia-dinh", "may-bom-c-2", "binh-loc-h-67"]),
    Project("Lắp đặt phòng xông hơi khô 3 người nhà phố Bình Thạnh", "xonghoi",
            "Phòng xông hơi khô", "Bình Thạnh, TP.HCM",
            ["da-1.jpg", "sp-xong-kho.jpg", "da-8.jpg", "hero-1.jpg", "sp-may-xong.jpg"],
            "Phòng xông hơi khô 3 người đặt tại tầng thượng nhà phố, tận dụng khoảng trống cạnh phòng tập.",
            ["Phòng xông hơi khô 3 người gỗ thông", "Máy xông hơi khô", "Cửa kính cường lực, tay nắm gỗ", "Đèn chống ẩm, ghế tựa"],
            "Không gian tầng thượng nóng, cần cách nhiệt tốt để phòng không tốn điện và không ảnh hưởng khu vực xung quanh.",
            "Bổ sung lớp bông khoáng và giấy bạc phản nhiệt, chọn công suất máy đúng thể tích phòng.",
            "Phòng nóng nhanh, tiết kiệm điện; gia đình dùng hằng ngày sau giờ tập.",
            duration="6 ngày", products=["phong-xong-hoi-kho-3-5-nguoi", "may-xong-hoi-kho-b-8kw"]),
    Project("Thi công phòng xông hơi ướt cho spa tại Quận 3", "xonghoi spa",
            "Phòng xông hơi ướt", "Quận 3, TP.HCM",
            ["da-6.jpg", "sp-xong-uot.jpg", "da-8.jpg", "da-2.jpg", "blog-2.jpg"],
            "Phòng xông hơi ướt phục vụ khách spa, vận hành liên tục nhiều giờ mỗi ngày.",
            ["Phòng xông hơi ướt ốp đá", "Máy xông hơi ướt công suất lớn", "Trần vòm chống nhỏ giọt", "Hệ thống thoát nước sàn"],
            "Spa cần phòng xông ướt bền, dễ vệ sinh, hơi lên đều và không nhỏ nước lên khách.",
            "Làm trần vòm thoát nước ngưng tụ, ốp đá toàn bộ, chọn máy xông ướt có tự xả cặn để giảm bảo trì.",
            "Phòng xông vận hành ổn định với lượng khách đông, dễ vệ sinh cuối ngày.",
            duration="10 ngày", products=["phong-xong-hoi-uot-3-5-nguoi", "may-xong-hoi-uot-a-12kw"]),
    Project("Thi công bể bơi tràn bờ hướng biển resort Vũng Tàu", "beboi spa",
            "Bể bơi tràn bờ", "Vũng Tàu",
            ["da-7.jpg", "da-5.jpg", "sp-be-boi.jpg", "da-3.jpg", "hero-3.jpg"],
            "Bể bơi tràn bờ hướng ra biển, điểm nhấn của khu nghỉ dưỡng.",
            ["Bể bơi tràn bờ, máng thu nước", "Bể điều hòa và hệ thống lọc", "Đèn LED dưới nước", "Hệ thống châm hóa chất"],
            "Resort cần bể bơi tạo hiệu ứng mặt nước liền biển, chịu được gió biển và vận hành bền bỉ.",
            "Tính toán máng tràn và bể điều hòa chính xác, chọn thiết bị chịu môi trường hơi muối.",
            "Hiệu ứng tràn bờ đẹp, nước ổn định, khách lưu trú đánh giá cao.",
            duration="Theo tiến độ dự án", products=["be-boi-khach-san", "may-bom-e-8", "binh-loc-h-67"]),
    Project("Lắp đặt phòng xông hơi gia đình biệt thự Quận 2", "xonghoi",
            "Phòng xông hơi khô", "Quận 2, TP. Thủ Đức",
            ["da-8.jpg", "da-1.jpg", "sp-xong-kho.jpg", "hero-1.jpg", "blog-1.jpg"],
            "Phòng xông hơi khô cho cả gia đình, đặt trong khu thư giãn tầng hầm biệt thự.",
            ["Phòng xông hơi khô 5 người", "Máy xông hơi khô", "Đèn đổi màu, loa âm trần", "Hệ thống thông gió tuần hoàn"],
            "Tầng hầm kín, cần thông gió tốt và kiểm soát độ ẩm để gỗ bền lâu.",
            "Thiết kế đường cấp – thoát khí riêng, chọn gỗ đã xử lý chống ẩm, lắp thêm loa và đèn theo sở thích gia đình.",
            "Không gian thư giãn cho cả nhà, khí luôn dễ chịu.",
            duration="8 ngày", products=["phong-xong-hoi-kho-3-5-nguoi", "may-xong-hoi-kho-b-15kw"]),
    Project("Lắp đặt bể sục ngoài trời nhà vườn Bình Dương", "besuc",
            "Bể sục ngoài trời", "Bình Dương",
            ["sp-be-suc.jpg", "hero-2.jpg", "da-4.jpg", "da-5.jpg", "sp-bon-tam.jpg"],
            "Bể sục nóng lạnh ngoài trời đặt trên sàn gỗ sân vườn, có mái che di động.",
            ["Bể sục nóng lạnh ngoài trời", "Sàn gỗ ngoài trời", "Mái che di động", "Nguồn điện riêng có chống giật"],
            "Gia chủ muốn ngâm nước ấm buổi tối ngoài trời, cần an toàn điện và chịu được mưa nắng.",
            "Gia cố nền đặt bể, đi điện riêng có thiết bị chống giật, lắp mái che di động và nắp giữ nhiệt.",
            "Góc thư giãn ngoài trời dùng được cả mùa mưa, an toàn cho gia đình.",
            duration="4 ngày", products=["be-suc-ngoai-troi", "may-gia-nhiet-b-88"]),
    Project("Thi công phòng xông hơi ướt vách kính căn hộ Quận 7", "xonghoi",
            "Phòng xông hơi ướt", "Quận 7, TP.HCM",
            ["sp-xong-uot.jpg", "da-6.jpg", "da-2.jpg", "da-4.jpg", "blog-2.jpg"],
            "Phòng xông hơi ướt nhỏ gọn, vách kính trong suốt, tích hợp ngay trong phòng tắm căn hộ.",
            ["Phòng xông hơi ướt 1–2 người", "Máy xông hơi ướt nhỏ gọn", "Vách kính cường lực, gioăng kín hơi", "Ốp đá, chống thấm sàn"],
            "Phòng tắm căn hộ hẹp, cần giải pháp kín hơi, không làm ẩm phần còn lại của phòng tắm.",
            "Sử dụng vách kính kín hơi, máy xông đặt trong tủ kỹ thuật, đường thoát nước riêng.",
            "Gọn, đẹp, dùng thoải mái hằng ngày mà phòng tắm vẫn khô ráo.",
            duration="5 ngày", products=["phong-xong-hoi-uot-1-2-nguoi", "may-xong-hoi-uot-b-8kw"]),
    Project("Lắp đặt bồn tắm massage đặt sàn căn hộ Quận 2", "besuc",
            "Bồn tắm massage", "Quận 2, TP. Thủ Đức",
            ["sp-bon-tam.jpg", "da-4.jpg", "da-2.jpg", "hero-2.jpg", "sp-be-suc.jpg"],
            "Bồn tắm massage đặt sàn đặt cạnh cửa sổ lớn, tận dụng ánh sáng và tầm nhìn thành phố.",
            ["Bồn tắm massage đặt sàn", "Vòi xả đặt sàn", "Cấp điện riêng có chống giật", "Ốp lát hoàn thiện"],
            "Gia chủ muốn bồn tắm làm điểm nhấn phòng tắm, vận hành êm và an toàn điện.",
            "Chọn bồn có kích thước vừa không gian, đi điện âm sàn có chống giật, căn chỉnh vị trí vòi đẹp mắt.",
            "Phòng tắm sang trọng hơn hẳn, bồn vận hành êm ái.",
            duration="3 ngày", products=["bon-tam-massage-b-345", "bon-tam-massage-a-456"]),
    Project("Lắp đặt phòng xông hơi hồng ngoại nhà phố Gò Vấp", "xonghoi",
            "Phòng xông hồng ngoại", "Gò Vấp, TP.HCM",
            ["sp-hong-ngoai.jpg", "da-1.jpg", "sp-xong-kho.jpg", "da-8.jpg", "hero-1.jpg"],
            "Phòng xông hồng ngoại nhỏ gọn cho 1–2 người, đặt trong phòng ngủ master.",
            ["Phòng xông hồng ngoại 1–2 người", "Tấm sưởi hồng ngoại", "Gỗ tuyết tùng", "Bảng điều khiển trong phòng"],
            "Gia chủ thích xông nhưng không chịu được nhiệt độ quá cao, muốn lắp đặt nhanh, tiết kiệm điện.",
            "Tư vấn xông hồng ngoại nhiệt độ dịu, khởi động nhanh; lắp đặt gọn trong một ngày.",
            "Gia chủ dùng thường xuyên, hóa đơn điện tăng không đáng kể.",
            duration="1 ngày", products=["phong-xong-hoi-kho-1-2-nguoi"]),
]


def S(title, html):
    return (title, html)


POSTS = [
    Post("Xông khô hay xông ướt: nên chọn loại nào cho gia đình?", "Kinh nghiệm", "blog-1.jpg",
         "So sánh cảm giác, chi phí, yêu cầu lắp đặt để chọn đúng loại phòng xông hơi phù hợp.",
         "Xông khô và xông ướt đều giúp thư giãn, ra mồ hôi và ngủ ngon hơn, nhưng cảm giác, cách lắp đặt và chi phí vận hành khá khác nhau. Bài viết giúp bạn so sánh nhanh để chọn đúng loại cho gia đình mình.",
         [S("Xông khô là gì?", "<p>Xông khô (sauna kiểu Phần Lan) làm nóng không khí trong phòng lên khoảng 70–90°C bằng máy xông có đá tích nhiệt, độ ẩm thấp. Khi muốn tăng độ ẩm, người dùng dội một ít nước lên đá nóng.</p><ul><li>Cảm giác nóng sâu, ra nhiều mồ hôi.</li><li>Phòng làm bằng gỗ, vận hành đơn giản, ít bảo trì.</li><li>Không cần đường cấp nước cho máy.</li></ul>"),
          S("Xông ướt là gì?", "<p>Xông ướt (steam) dùng máy tạo hơi nước nóng đưa vào phòng kín, nhiệt độ khoảng 40–50°C nhưng độ ẩm gần như bão hòa. Phòng thường ốp đá hoặc gạch, có trần dốc để nước ngưng tụ chảy xuống.</p><ul><li>Hơi ẩm dễ chịu cho đường hô hấp và làn da.</li><li>Cần cấp nước, thoát nước và chống thấm tốt.</li><li>Máy cần xả cặn định kỳ.</li></ul>"),
          S("So sánh nhanh", "<table class=\"spec\"><tr><th>Tiêu chí</th><td><b>Xông khô</b> / <b>Xông ướt</b></td></tr><tr><th>Nhiệt độ</th><td>70–90°C / 40–50°C</td></tr><tr><th>Độ ẩm</th><td>Thấp / Rất cao</td></tr><tr><th>Vật liệu phòng</th><td>Gỗ / Đá, gạch, kính</td></tr><tr><th>Yêu cầu lắp đặt</th><td>Điện / Điện, cấp – thoát nước, chống thấm</td></tr><tr><th>Bảo trì</th><td>Ít / Xả cặn máy định kỳ</td></tr></table>"),
          S("Nên chọn loại nào?", "<p>Nếu bạn thích cảm giác nóng sâu, muốn lắp nhanh ở tầng thượng, phòng tập hoặc phòng ngủ — hãy chọn <b>xông khô</b>. Nếu bạn hay bị khô da, thích hơi ấm dễ thở và có sẵn phòng tắm đủ rộng — <b>xông ướt</b> là lựa chọn tốt. Nhiều gia đình kết hợp cả hai trong một khu spa liên hoàn.</p><p>Saigondep HomeSpa khảo sát miễn phí để tư vấn loại phòng, vị trí và công suất máy phù hợp với không gian thực tế.</p>")],
         products=["phong-xong-hoi-kho-1-2-nguoi", "phong-xong-hoi-uot-1-2-nguoi", "may-xong-hoi-kho-a-8kw", "may-xong-hoi-uot-a-12kw"], minutes=5),
    Post("Kích thước phòng xông hơi gia đình chuẩn cho 1–4 người", "Thiết kế", "blog-2.jpg",
         "Gợi ý kích thước, chiều cao ghế, công suất máy cho từng số người sử dụng.",
         "Kích thước phòng quyết định cảm giác thoải mái, tốc độ làm nóng và lượng điện tiêu thụ. Dưới đây là các kích thước tham khảo phổ biến cho phòng xông hơi gia đình.",
         [S("Kích thước tham khảo theo số người", "<table class=\"spec\"><tr><th>Số người</th><td>Kích thước sàn tham khảo (dài × rộng)</td></tr><tr><th>1 người</th><td>khoảng 1,0 × 1,0 m</td></tr><tr><th>2 người</th><td>khoảng 1,2 × 1,0 m</td></tr><tr><th>3 người</th><td>khoảng 1,5 × 1,2 m</td></tr><tr><th>4 người</th><td>khoảng 1,8 × 1,5 m</td></tr></table><p>Chiều cao phòng thường từ 2,0–2,1 m. Phòng quá cao sẽ khó làm nóng phần dưới và tốn điện.</p>"),
          S("Chiều cao và bố trí ghế", "<ul><li>Ghế tầng trên cách trần khoảng 1,0–1,1 m để ngồi thẳng lưng thoải mái.</li><li>Ghế nên sâu 45–60 cm; nếu muốn nằm, chiều dài ghế tối thiểu khoảng 1,8 m.</li><li>Có thể làm 2 tầng ghế: tầng trên nóng hơn, tầng dưới dịu hơn cho trẻ em hoặc người mới xông.</li></ul>"),
          S("Chọn công suất máy", "<p>Công suất máy xông khô được tính theo thể tích phòng, vật liệu và diện tích kính. Phòng có nhiều kính hoặc tường đá cần công suất lớn hơn so với phòng gỗ kín. Kỹ thuật viên sẽ tính toán cụ thể khi khảo sát để máy không quá yếu (lâu nóng) hoặc quá mạnh (tốn điện).</p>"),
          S("Lưu ý khi đặt phòng trong nhà", "<ul><li>Cửa mở ra ngoài, kính cường lực, không có khóa trong.</li><li>Có lỗ cấp và thoát khí để không khí luôn dễ chịu.</li><li>Nguồn điện riêng, có aptomat chống giật.</li></ul>")],
         products=["phong-xong-hoi-kho-1-2-nguoi", "phong-xong-hoi-kho-3-5-nguoi", "may-xong-hoi-kho-a-10kw", "may-xong-hoi-kho-b-8kw"], minutes=4),
    Post("Chi phí làm phòng xông hơi tại nhà gồm những gì?", "Báo giá", "blog-3.jpg",
         "Những yếu tố ảnh hưởng đến giá và cách tối ưu ngân sách mà vẫn bền đẹp.",
         "Chi phí làm phòng xông hơi không chỉ là tiền máy. Hiểu rõ các hạng mục giúp bạn so sánh báo giá chính xác và tránh phát sinh khi thi công.",
         [S("Các hạng mục chính trong báo giá", "<ul><li><b>Vật liệu phòng:</b> gỗ ốp, khung, cách nhiệt, giấy bạc phản nhiệt.</li><li><b>Máy xông hơi:</b> loại máy, công suất, bảng điều khiển.</li><li><b>Phụ kiện:</b> cửa kính, đèn, ghế, xô gáo, nhiệt kế, đồng hồ cát.</li><li><b>Điện:</b> dây, aptomat riêng, thiết bị chống giật.</li><li><b>Nhân công:</b> thi công, lắp đặt, chạy thử, vận chuyển.</li></ul>"),
          S("Yếu tố làm thay đổi chi phí", "<ul><li>Kích thước và số người sử dụng.</li><li>Loại gỗ (thông, hemlock, tuyết tùng…) và độ dày ván.</li><li>Loại phòng: xông khô, xông ướt hay hồng ngoại.</li><li>Tỷ lệ kính, phụ kiện trang trí, đèn, loa.</li><li>Điều kiện mặt bằng: tầng cao, cần cải tạo điện nước, chống thấm.</li></ul>"),
          S("Cách tối ưu ngân sách", "<ul><li>Chọn kích thước vừa đủ số người dùng thường xuyên.</li><li>Ưu tiên cách nhiệt tốt — tiết kiệm điện lâu dài.</li><li>Chọn đúng công suất máy, tránh mua thừa.</li><li>Yêu cầu báo giá bóc tách chi tiết từng hạng mục để so sánh.</li></ul>"),
          S("Nhận báo giá chính xác", "<p>Mỗi công trình có điều kiện khác nhau, vì vậy báo giá chính xác cần dựa trên khảo sát thực tế. Saigondep HomeSpa khảo sát, thiết kế 3D phương án đầu tiên miễn phí và gửi báo giá bóc tách rõ ràng, không phát sinh.</p>")],
         products=["phong-xong-hoi-kho-3-5-nguoi", "may-xong-hoi-kho-a-8kw", "phong-xong-hoi-uot-3-5-nguoi", "may-xong-hoi-uot-b-8kw"], minutes=4),
    Post("Lắp bể sục jacuzzi ngoài trời: 7 lưu ý quan trọng", "Bể sục", "sp-be-suc.jpg",
         "Nền móng, nguồn điện, mái che, xử lý nước và an toàn cho trẻ nhỏ.",
         "Bể sục ngoài trời mang lại trải nghiệm thư giãn như resort ngay tại nhà. Tuy nhiên, để dùng bền và an toàn, bạn cần chuẩn bị kỹ trước khi lắp đặt.",
         [S("1. Nền đặt bể đủ chịu lực", "<p>Bể sục khi đầy nước và có người ngồi nặng hơn nhiều so với bạn nghĩ. Nền cần phẳng, chắc chắn; với sân thượng phải kiểm tra kết cấu sàn trước khi lắp.</p>"),
          S("2. Nguồn điện riêng, có chống giật", "<p>Bể sục dùng điện cho bơm, sưởi và đèn. Cần đường dây riêng, aptomat chống giật và ổ cắm chống nước đúng tiêu chuẩn.</p>"),
          S("3. Mái che và nắp giữ nhiệt", "<p>Mái che giúp bảo vệ vỏ bể khỏi nắng gắt, mưa và lá rụng. Nắp giữ nhiệt giúp nước ấm lâu, tiết kiệm điện.</p>"),
          S("4. Cấp và thoát nước thuận tiện", "<p>Bố trí điểm cấp nước gần bể và đường thoát nước để thay nước định kỳ nhanh chóng.</p>"),
          S("5. Xử lý nước định kỳ", "<p>Kiểm tra độ pH, châm hóa chất đúng liều và vệ sinh lõi lọc thường xuyên để nước luôn trong, không mùi.</p>"),
          S("6. An toàn cho trẻ nhỏ", "<p>Luôn đậy nắp khi không sử dụng, có người lớn giám sát và đặt nhiệt độ nước vừa phải cho trẻ.</p>"),
          S("7. Chọn đơn vị lắp đặt có bảo trì", "<p>Bể sục cần kiểm tra bơm, sưởi định kỳ. Hãy chọn đơn vị có đội kỹ thuật hỗ trợ tận nơi.</p>")],
         products=["be-suc-ngoai-troi", "be-suc-gia-dinh", "may-gia-nhiet-a-99"], minutes=4),
    Post("Cách vệ sinh, bảo trì máy xông hơi để dùng bền lâu", "Bảo trì", "sp-may-xong.jpg",
         "Lịch vệ sinh, thay đá, kiểm tra điện giúp máy luôn vận hành ổn định.",
         "Máy xông hơi được bảo trì đúng cách sẽ nóng nhanh, tiết kiệm điện và bền hơn nhiều năm. Dưới đây là lịch chăm sóc đơn giản bạn có thể tự làm.",
         [S("Với máy xông hơi khô", "<ul><li><b>Sau mỗi lần dùng:</b> để cửa phòng hé mở cho khô thoáng.</li><li><b>Hằng tháng:</b> lau bụi vỏ máy khi máy đã nguội, kiểm tra đá có bị nứt vỡ.</li><li><b>Mỗi năm:</b> xếp lại hoặc thay đá núi lửa bị vỡ vụn để nhiệt lưu thông đều.</li></ul>"),
          S("Với máy xông hơi ướt", "<ul><li><b>Hằng ngày (với spa):</b> xả cặn theo hướng dẫn của máy.</li><li><b>Định kỳ:</b> vệ sinh bình chứa và đầu phun hơi, đặc biệt nếu nguồn nước nhiều cặn vôi.</li><li>Có thể lắp thêm bộ lọc nước đầu vào để giảm đóng cặn.</li></ul>"),
          S("Kiểm tra an toàn điện", "<p>Định kỳ kiểm tra aptomat chống giật, dây nguồn và các đầu nối. Khi thấy máy chập chờn, có mùi khét hoặc nhảy aptomat, hãy ngắt điện và gọi kỹ thuật viên.</p>"),
          S("Khi nào cần gọi kỹ thuật?", "<p>Máy lâu nóng bất thường, không lên hơi, báo lỗi trên bảng điều khiển hoặc có tiếng kêu lạ. Đường dây kỹ thuật của Saigondep HomeSpa hỗ trợ nhanh trong suốt thời gian sử dụng.</p>")],
         products=["may-xong-hoi-kho-a-8kw", "may-xong-hoi-kho-b-15kw", "may-xong-hoi-uot-a-18kw", "may-xong-hoi-uot-c-10kw"], minutes=3),
    Post("Bể bơi gia đình: hệ thống lọc hoạt động thế nào?", "Bể bơi", "sp-be-boi.jpg",
         "Hiểu cách bơm và bình lọc cát giữ nước trong sạch, cùng chi phí vận hành cần biết.",
         "Hệ thống lọc là “trái tim” giúp nước bể bơi luôn trong và an toàn. Hiểu cách nó hoạt động giúp bạn vận hành đúng và tiết kiệm chi phí.",
         [S("Nguyên lý lọc tuần hoàn", "<p>Máy bơm hút nước từ bể qua các cửa thu, đẩy qua bình lọc để giữ lại cặn bẩn, sau đó trả nước sạch về bể qua các đầu trả. Quá trình lặp lại nhiều lần mỗi ngày.</p>"),
          S("Bình lọc cát", "<p>Bình lọc cát dùng lớp cát thạch anh để giữ cặn. Ưu điểm là bền, dễ súc rửa ngược (backwash) và chi phí thay vật liệu thấp. Đây là lựa chọn phổ biến cho bể bơi gia đình và khách sạn.</p>"),
          S("Chọn máy bơm phù hợp", "<p>Công suất bơm cần tương xứng với thể tích bể và bình lọc. Bơm quá yếu khiến nước lâu sạch; bơm quá mạnh gây tốn điện và giảm hiệu quả lọc.</p>"),
          S("Lịch vận hành gợi ý", "<ul><li>Chạy lọc mỗi ngày vài giờ tùy lượng người bơi và thời tiết.</li><li>Súc rửa ngược bình lọc khi áp suất tăng cao.</li><li>Kiểm tra pH, clo định kỳ và vớt rác bề mặt.</li></ul>")],
         products=["may-bom-c-2", "may-bom-e-8", "binh-loc-f-3", "binh-loc-h-67"], minutes=4),
]
