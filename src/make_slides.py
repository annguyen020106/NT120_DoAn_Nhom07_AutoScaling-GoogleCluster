"""Sinh slide thuyết trình đồ án NT120 Nhóm 07 bằng python-pptx."""
import sys
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION

ROOT = __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))).replace("\\", "/")
IMG = ROOT + "/Images/dubao_phanvi/"
OUT = sys.argv[1] if len(sys.argv) > 1 else ROOT + "/slides/NT120_DoAn_Nhom07_TrinhBay.pptx"

# Bảng màu: xanh than của trung tâm dữ liệu, hổ phách cho cảnh báo cấp thiếu
NAVY = RGBColor(0x12, 0x23, 0x3B)
TEAL = RGBColor(0x0E, 0x7C, 0x86)
ICE = RGBColor(0xE6, 0xF1, 0xF3)
AMBER = RGBColor(0xE8, 0x8A, 0x1A)
INK = RGBColor(0x1F, 0x29, 0x37)
MUTED = RGBColor(0x5B, 0x67, 0x78)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
HEAD, BODY = "Cambria", "Calibri"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
W, H = 13.333, 7.5


def bg(slide, color):
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = color


def text(slide, x, y, w, h, runs, size=16, color=INK, font=BODY, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, italic=False, space_after=6):
    """runs: chuỗi, hoặc danh sách đoạn; mỗi đoạn là chuỗi hoặc danh sách (chuỗi, {tùy chọn})."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        parts = para if isinstance(para, list) else [(para, {})]
        for t, o in parts:
            r = p.add_run()
            r.text = t
            f = r.font
            f.name = o.get("font", font)
            f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold)
            f.italic = o.get("italic", italic)
            f.color.rgb = o.get("color", color)
    return tb


def title(slide, t, sub=None, dark=False):
    text(slide, 0.6, 0.4, 12.1, 0.8, t, size=34, bold=True, font=HEAD, color=WHITE if dark else NAVY)
    if sub:
        text(slide, 0.6, 1.15, 12.1, 0.5, sub, size=16, italic=True, color=ICE if dark else MUTED)


def card(slide, x, y, w, h, fill=ICE):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.adjustments[0] = 0.06
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    s.line.fill.background()
    s.shadow.inherit = False
    return s


def badge(slide, x, y, label, fill=TEAL, d=0.55):
    s = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    s.line.fill.background()
    tf = s.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.size, r.font.bold, r.font.name = Pt(18), True, BODY
    r.font.color.rgb = WHITE
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return s


def picture(slide, name, x, y, w, h, alt):
    """Đặt hình vừa khung (giữ tỉ lệ), căn giữa trong khung."""
    iw, ih = Image.open(IMG + name).size
    s = min(w / iw, h / ih)
    pw, ph = iw * s, ih * s
    pic = slide.shapes.add_picture(IMG + name, Inches(x + (w - pw) / 2), Inches(y + (h - ph) / 2), Inches(pw), Inches(ph))
    pic._element.nvPicPr.cNvPr.set("descr", alt)
    return pic


def stat(slide, x, y, w, big, label, color=TEAL, big_size=54):
    text(slide, x, y, w, 1.0, big, size=big_size, bold=True, font=HEAD, color=color)
    text(slide, x, y + 1.0, w, 0.9, label, size=14, color=MUTED)


def footer(slide, n, dark=False):
    text(slide, 0.6, 7.0, 9, 0.35, "NT120.R12 · Nhóm 07 · Dự báo phân vị cho Auto-Scaling", size=10,
         color=ICE if dark else MUTED)
    text(slide, 11.7, 7.0, 1.0, 0.35, str(n), size=10, color=ICE if dark else MUTED, align=PP_ALIGN.RIGHT)


def notes(slide, t):
    slide.notes_slide.notes_text_frame.text = t


n = 0
def new(dark=False):
    global n
    n += 1
    s = prs.slides.add_slide(BLANK)
    bg(s, NAVY if dark else WHITE)
    if n > 1:
        footer(s, n, dark)
    return s


# 1. Bìa ----------------------------------------------------------------------
s = new(dark=True)
text(s, 0.8, 1.2, 11.5, 0.5, "ĐỒ ÁN NT120 · ĐỀ 20 · CLOUD WORKLOAD PREDICTION FOR AUTO-SCALING",
     size=13, color=ICE, bold=True)
text(s, 0.8, 1.9, 11.5, 2.0, "Dự báo phân vị tải CPU để bật năng lực cụm trước khi cần", size=40, bold=True,
     font=HEAD, color=WHITE)
text(s, 0.8, 3.75, 11.5, 0.9, "Google Cluster Data 2019, tự trích bằng BigQuery · cell e và 3 cell đối chứng",
     size=20, italic=True, color=ICE)
text(s, 0.8, 5.0, 7.5, 1.6, [
    [("Nhóm 07 · Lớp NT120.R12", {"bold": True})],
    "Huỳnh Phước An · Nguyễn Chiêu Ân · Vũ Quang Hậu",
    "GVHD: TS. Huỳnh Văn Đặng, ThS. Nguyễn Khánh Thuật",
], size=16, color=WHITE)
card(s, 9.3, 4.9, 3.2, 1.6, fill=TEAL)
text(s, 9.4, 4.95, 3.0, 0.85, "4–15%", size=40, bold=True, font=HEAD, color=WHITE, align=PP_ALIGN.CENTER)
text(s, 9.4, 5.8, 3.0, 0.6, "rẻ hơn Reactive khi bật máy mất ≥ 10 phút", size=13, color=WHITE, align=PP_ALIGN.CENTER)
notes(s, "Hậu mở đầu. Giới thiệu nhóm và đề 20. Nói trước kết luận chính, và nói luôn điều kiện: "
         "dự báo chỉ có ích khi bật năng lực mất từ khoảng 10 phút; mức lợi dao động 4 đến 15% tùy giai đoạn.")

# 2. Bài toán ------------------------------------------------------------------
s = new()
title(s, "Bài toán: bật đủ năng lực cụm trước khi tải tới",
      "Nhà cung cấp tự scale cụm; máy mới mất khoảng 10 phút mới phục vụ được")
steps = [("1", "Quan sát", ["Tải CPU của cell", "đến chu kỳ t", "(mỗi chu kỳ 5 phút)"]),
         ("2", "Dự báo", ["Mức tải L tại t + 10 phút", "(độ trễ h = 2 chu kỳ)"]),
         ("3", "Bật năng lực", ["n = ⌈L / C⌉ bậc", "C = 1/20 sức chứa cell", "= 363 NCU"]),
         ("4", "Đếm", ["Thiếu: bật ít hơn cần", "Thừa: bật nhiều hơn cần", "Chi phí = 5 × thiếu + thừa"])]
for i, (k, h1, body) in enumerate(steps):
    x = 0.6 + i * 3.07
    card(s, x, 2.0, 2.9, 2.6)
    badge(s, x + 0.25, 2.25, k)
    text(s, x + 0.95, 2.3, 1.85, 0.5, h1, size=20, bold=True, color=NAVY)
    text(s, x + 0.25, 3.0, 2.55, 1.5, body, size=15, space_after=2)
card(s, 0.6, 5.0, 12.1, 1.7, fill=WHITE)
text(s, 0.8, 5.05, 11.7, 1.6, [
    [("Reactive (đối thủ theo đề): ", {"bold": True, "color": AMBER}),
     ("bật theo tải hiện tại, nên luôn chậm 10 phút khi tải đang lên.", {})],
    [("Cách của nhóm: ", {"bold": True, "color": TEAL}),
     ("dự báo phân vị q của tải 10 phút sau. q là núm vặn giữa thiếu và thừa.", {})],
], size=17)
notes(s, "Hậu. Nhấn mạnh: đây là scale năng lực cụm phía nhà cung cấp, giống Cluster Autoscaler, không phải scale "
         "một ứng dụng. Độ trễ 10 phút, cỡ bậc 1/20 và W = 5 là giả định của bài toán, có bảng nguồn ở báo cáo mục 2.4.")

# 3. Vì sao q = W/(W+1) --------------------------------------------------------
s = new()
title(s, "Vì sao chọn q = W / (W + 1) = 0,833", "Thiếu đắt gấp W = 5 lần thừa: bài toán người bán báo (Arrow và cộng sự, 1951)")
card(s, 0.6, 1.9, 6.0, 4.8)
text(s, 0.9, 2.05, 5.4, 0.5, "Chứng minh trong 3 dòng", size=20, bold=True, color=NAVY)
text(s, 0.9, 2.7, 5.4, 3.9, [
    "Bật thêm 1 bậc (n → n + 1):",
    [("• thừa thêm 1 nếu D ≤ n", {})],
    [("• bớt thiếu W nếu D > n", {})],
    [("Δ(n) = (W + 1)·P(D ≤ n) − W", {"bold": True, "color": TEAL})],
    "Dừng khi Δ ≥ 0, tức P(D ≤ n) ≥ W/(W + 1).",
    "Vậy số bậc tối ưu là phân vị W/(W + 1) của nhu cầu.",
], size=16, space_after=8)
stat(s, 7.1, 1.95, 5.6, "3/3", "giá trị W = 1, 2, 5: q tốt nhất trên validation đúng bằng công thức", big_size=48)
stat(s, 7.1, 3.55, 5.6, "≤ 3,2%", "thiệt so với q tốt nhất ở mọi W thử (1 đến 20)", big_size=48)
stat(s, 7.1, 5.15, 5.6, "14,3%", "Reactive lệch tới mức này: biên cộng vào tải hiện tại không phải phân vị đúng",
     color=AMBER, big_size=48)
notes(s, "An. Công thức đúng khi dự báo phân vị được hiệu chỉnh tốt, nên nhóm kiểm tra trên validation: hiệu chỉnh "
         "trên VA1, đánh giá trên VA2, không dùng test. W = 5 là giả định của người vận hành, không chứng minh được; "
         "nhưng với mọi W, mức tối ưu là W/(W + 1), và đường đánh đổi đã quét W từ 1 đến 99.")

# 4. Dữ liệu ---------------------------------------------------------------------
s = new()
title(s, "Dữ liệu: tự trích tải CPU 5 phút từ BigQuery", "Google Cluster Data 2019, cell e, 29 ngày, đơn vị NCU thật")
picture(s, "01_eda_cell_e.png", 0.5, 1.7, 7.6, 5.2, "Tải CPU 5 phút của cell e, nhịp theo giờ và tự tương quan")
for i, (big, lab) in enumerate([("7.267 NCU", "sức chứa thật của cell e (bảng machine_events)"),
                                 ("Cộng theo thời lượng", "sửa đỉnh giả 8.295 NCU, vượt cả sức chứa, của cách cộng thô"),
                                 ("4 cell thật", "e, b, g, h có đơn vị và sức chứa thật để kiểm tra lại")]):
    stat(s, 8.5, 1.8 + i * 1.7, 4.3, big, lab, big_size=30)
notes(s, "Ân. Dữ liệu gốc rất lớn, nhóm viết một truy vấn BigQuery gom về chuỗi 5 phút. Cách cộng thô tạo đỉnh nhọn giả "
         "vì đếm một task nhiều lần; cộng theo thời lượng chạy trong mỗi chu kỳ thì hết. Tải có quán tính rất mạnh "
         "và nhịp ngày rõ, nên Reactive đã là đối thủ khó.")

# 5. Phương pháp -------------------------------------------------------------------
s = new()
title(s, "Phương pháp: 10 cách dự báo, so cùng một thước đo", "Mọi lựa chọn làm trên validation; test chỉ dùng để báo cáo")
flow = [("Ứng viên", "3 cách đơn giản (Reactive, trung bình 1 giờ, cùng giờ hôm qua) và 7 mô hình học máy: tuyến tính hoặc phi tuyến, dự báo điểm hoặc dự báo thẳng phân vị"),
        ("Chia tập", "Theo thời gian 60 / 10 / 10 / 20: train, VA1 chọn mô hình, VA2 hiệu chỉnh biên, test"),
        ("Tinh chỉnh", "182 cấu hình, chấm trên 4 khối kiểm định cuốn chiếu 2 ngày; mô hình phi tuyến học phần chênh y(t+h) − y(t)"),
        ("So sánh", "Mọi cách cộng cùng một biên hiệu chỉnh trên VA2, rồi so đường đánh đổi ở cùng số chu kỳ thừa")]
for i, (h1, body) in enumerate(flow):
    y = 1.85 + i * 1.22
    badge(s, 0.6, y + 0.15, str(i + 1), d=0.6)
    text(s, 1.4, y, 2.4, 0.9, h1, size=20, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 3.8, y, 8.9, 0.9, body, size=16, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "An. Vì sao so ở cùng số chu kỳ thừa chứ không ở cùng q: hai cách đặt cùng q vẫn có thể đứng ở hai điểm rất khác "
         "nhau trên đường đánh đổi; so cùng mức thừa thì công bằng với Reactive. Mô hình chính được chọn trên VA1 là "
         "QR tuyến tính (hồi quy phân vị).")

# 6. Kết quả chính ------------------------------------------------------------------
s = new()
title(s, "Kết quả: mọi mô hình học đều thắng Reactive", "Cell e, tập test 1.669 chu kỳ (5,8 ngày), độ trễ 10 phút")
picture(s, "02_duong_danh_doi.png", 0.5, 1.65, 7.4, 5.2, "Đường đánh đổi thiếu – thừa của các cách dự báo trên tập test")
stat(s, 8.3, 1.75, 4.5, "11/11", "điểm của QR nằm dưới Reactive; thiếu ít hơn TB 14,1 chu kỳ ở cùng mức thừa", big_size=44)
stat(s, 8.3, 3.45, 4.5, "66 vs 83", "chu kỳ thiếu tại q = 0,833 (thừa 654 vs 668)", color=AMBER, big_size=44)
stat(s, 8.3, 5.15, 4.5, "−10,2%", "chi phí ở W = 5: 1.005 so với 1.119 của Reactive", big_size=44)
notes(s, "An. Đọc hình: trục ngang là số chu kỳ thừa, trục dọc là số chu kỳ thiếu, càng gần gốc càng tốt. Đường đỏ là "
         "Reactive. Bảy mô hình học máy chỉ cách nhau vài chu kỳ: điều quan trọng là có dự báo, không phải mô hình nào. "
         "MLP còn rẻ hơn QR 3% trên test, nhưng nhóm giữ QR vì chọn theo test là rò rỉ.")

# 7. Một ngày + demo -----------------------------------------------------------------
s = new()
title(s, "Một ngày trong tập test: bật trước khi tải lên", "Reactive đổi theo tải hiện tại nên trễ một nhịp và dao động nhiều")
picture(s, "03_mot_ngay_test.png", 0.5, 1.7, 12.3, 4.1, "Năng lực cấp của Reactive và QR so với tải thật trong một ngày")
card(s, 0.6, 5.95, 12.1, 0.95)
text(s, 0.8, 6.0, 11.7, 0.85, [
    [("Demo real-time: ", {"bold": True, "color": TEAL}),
     ("src/demo_realtime.py phát lại test từng 5 phút, mỗi tick chỉ thấy dữ liệu tới hiện tại. "
      "Kết quả khớp notebook (66 / 654): không dùng thông tin tương lai.", {})],
], size=15, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "Hậu. Chỉ vào buổi sáng tải lên: đường đỏ lên bậc sau tải, đường xanh lên trước. QR là trung bình có trọng số "
         "của 1 giờ qua, nên lọc nhiễu thay vì chép từng dao động như Reactive. Chạy demo 1–2 phút ở đây.")

# 8. Độ vững -------------------------------------------------------------------------
s = new()
title(s, "Kết quả có đứng vững không?", "Cùng một chiều lặp lại khi đổi dữ liệu, tham số và đối thủ")
checks = [("4/4 cell thật", "e, b, g, h: 25/25 điểm dưới đường Reactive, lợi thế +11,8 đến +15,8 chu kỳ"),
          ("12/12 thiết lập", "độ trễ 5, 10, 15, 20 phút × 10, 20, 40 bậc: QR luôn thiếu ít hơn"),
          ("5/5 cách chia tập", "dời vị trí và độ dài tập test: giảm chi phí 3,5% đến 14,5%"),
          ("Reactive có cooldown", "kiểu Kubernetes HPA, tự chọn K và q trên VA1: QR vẫn rẻ hơn 15%"),
          ("Vòng kín", "việc thiếu máy dồn sang chu kỳ sau: 5.929 so với 9.734 NCU·chu kỳ phải chờ")]
for i, (k, v) in enumerate(checks):
    y = 1.85 + i * 0.86
    card(s, 0.6, y, 12.1, 0.72)
    text(s, 0.85, y, 3.4, 0.72, k, size=17, bold=True, color=TEAL, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 4.3, y, 8.3, 0.72, v, size=16, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 6.25, 12.1, 0.6, [[("Trung thực: ", {"bold": True, "color": AMBER}),
     ("ở riêng một mức q, khoảng tin cậy bootstrap (khối 24 giờ) vẫn chứa 0; các lần so trên không độc lập hoàn toàn.", {})]],
     size=15)
notes(s, "An. Ba câu hay bị hỏi: có phải may mắn không, có phụ thuộc tham số không, có so với đối thủ yếu không. "
         "Trả lời: thừa nhận khoảng tin cậy chứa 0 ở một q, rồi chỉ ra cùng một chiều lặp lại ở mọi kiểm tra. "
         "Cooldown chỉ đổi thiếu lấy thừa (83/668 thành 10/1.179 ở 60 phút), không kéo đường xuống.")

# 9. Điều kiện áp dụng (biểu đồ) ----------------------------------------------------------
s = new()
title(s, "Điều kiện áp dụng: chỉ có ích khi bật máy chậm", "Giảm chi phí của QR so với Reactive ở W = 5, 20 bậc, theo độ trễ khởi động")
cd = CategoryChartData()
cd.categories = ["5 phút", "10 phút", "15 phút", "20 phút"]
cd.add_series("Giảm chi phí (%)", (1.0, 10.2, 12.2, 18.2))
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.8), Inches(7.6), Inches(4.9), cd)
ch = gf.chart
ch.has_legend = False
ch.has_title = False
ch.font.size, ch.font.name = Pt(14), BODY
pl = ch.plots[0]
pl.gap_width = 80
pl.has_data_labels = True
dl = pl.data_labels
dl.number_format, dl.number_format_is_linked = '0.0"%"', False
dl.position = XL_LABEL_POSITION.OUTSIDE_END
dl.font.size, dl.font.bold = Pt(16), True
ser = pl.series[0]
for j, pt_col in enumerate((AMBER, TEAL, TEAL, TEAL)):
    pt = ser.points[j]
    tf_ = pt.data_label.text_frame          # nhãn dạng chữ để dùng dấu phẩy thập phân
    tf_.text = ("1,0%", "10,2%", "12,2%", "18,2%")[j]
    tf_.paragraphs[0].runs[0].font.size, tf_.paragraphs[0].runs[0].font.bold = Pt(16), True
    pt.data_label.position = XL_LABEL_POSITION.OUTSIDE_END
    pt.format.fill.solid()
    pt.format.fill.fore_color.rgb = pt_col
va = ch.value_axis
va.has_major_gridlines = True
va.major_gridlines.format.line.color.rgb = RGBColor(0xDD, 0xE3, 0xE8)
va.format.line.fill.background()
va.maximum_scale, va.minimum_scale = 22, 0
va.tick_labels.font.color.rgb = MUTED
ch.category_axis.tick_labels.font.color.rgb = INK
card(s, 8.6, 1.9, 4.1, 4.8)
text(s, 8.85, 2.05, 3.6, 4.6, [
    [("Độ trễ càng dài, phản ứng theo hiện tại càng trễ nhịp", {"bold": True, "color": NAVY})],
    "Lợi thế ở cùng mức thừa: +6,9 / +14,6 / +22,5 / +28,1 chu kỳ.",
    [("Ở 5 phút gần như không lợi: ", {"bold": True, "color": AMBER}),
     ("Reactive đã đủ nhanh.", {})],
    "VM và node thật mất vài phút đến hơn 10 phút để khởi động (Mao và Humphrey, 2012).",
], size=15, space_after=10)
notes(s, "Ân. Đây là kết quả đúng như lý thuyết dự đoán, và là lý do nhóm nói kết luận có điều kiện. "
         "Số liệu từ notebook mục 11.2, lưới đầy đủ 4 độ trễ × 3 số bậc.")

# 10. Hạn chế ---------------------------------------------------------------------------
s = new()
title(s, "Hạn chế và điều nhóm học được", "Ghi rõ để người nghe biết kết quả đúng tới đâu")
items = [("!", AMBER, "Test ngắn, chưa có ý nghĩa ở một q", "5,8 ngày test; khoảng tin cậy chứa 0. Kết luận dựa trên chiều lặp lại, nêu thành khoảng 4–15%."),
         ("!", AMBER, "W, cỡ bậc, độ trễ là giả định", "Không có dữ liệu chi phí thật; đã kiểm tra kết luận không đổi khi các số này đổi."),
         ("!", AMBER, "Test đã được xem nhiều lần", "Mọi lựa chọn làm trên VA1, VA2, khối cuốn chiếu; kiểm lại bằng 5 cách chia và 3 cell khác."),
         ("✓", TEAL, "Bài học chính", "Chấm bằng chi phí của quyết định, không chỉ sai số; chọn trên validation kể cả khi test không có lợi.")]
for i, (ic, col, h1, body) in enumerate(items):
    x = 0.6 + (i % 2) * 6.15
    y = 1.9 + (i // 2) * 2.45
    card(s, x, y, 5.95, 2.1)
    badge(s, x + 0.3, y + 0.3, ic, fill=col)
    text(s, x + 1.05, y + 0.28, 4.75, 0.6, h1, size=18, bold=True, color=NAVY)
    text(s, x + 1.05, y + 0.92, 4.75, 1.15, body, size=15)
notes(s, "Hậu. Chủ động nói các hạn chế trước khi bị hỏi. Thêm: Random Forest, GBM, MLP overfit nhẹ (xấu đi hơn mốc "
         "Reactive 4 đến 9%); chỉ xét CPU; mô hình huấn luyện một lần.")

# 11. Kết luận -----------------------------------------------------------------------------
s = new(dark=True)
title(s, "Kết luận và hướng phát triển", dark=True)
for i, (big, lab) in enumerate([("11/11", "điểm dưới đường Reactive (cell e), thiếu ít hơn TB 14,1 chu kỳ"),
                                 ("4–15%", "rẻ hơn Reactive ở W = 5, tùy giai đoạn test"),
                                 ("≥ 10 phút", "độ trễ khởi động để dự báo đáng dùng")]):
    text(s, 0.6 + i * 4.1, 1.6, 3.9, 1.0, big, size=48, bold=True, font=HEAD, color=AMBER)
    text(s, 0.6 + i * 4.1, 2.65, 3.7, 0.8, lab, size=15, color=ICE)
text(s, 0.6, 3.8, 12.1, 0.5, "Hướng phát triển", size=22, bold=True, color=WHITE)
text(s, 0.6, 4.35, 12.1, 2.4, [
    "Giữ một đoạn dữ liệu mới chưa từng xem để thử lần cuối; lấy thêm cell a, c, d, f",
    "Biên phân vị tự điều chỉnh theo thời gian (conformal thích nghi) khi tải đổi kiểu",
    "Dự báo cả RAM; đưa chính sách vào Kubernetes Cluster Autoscaler ở môi trường thử",
], size=17, color=WHITE, space_after=10)
notes(s, "Hậu kết. Nhắc lại ba con số và điều kiện áp dụng, rồi mời câu hỏi. Notebook Run All khoảng 2,5 phút, "
         "có thể chạy lại ngay trong buổi hỏi đáp. Câu hỏi khó đã chuẩn bị ở tài liệu giải đáp, mục Câu hỏi khó khi bảo vệ.")

prs.save(OUT)
print("saved", OUT, len(prs.slides), "slides")
