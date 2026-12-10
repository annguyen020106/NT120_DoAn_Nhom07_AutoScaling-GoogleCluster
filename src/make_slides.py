"""Sinh slide thuyết trình đồ án NT120 Nhóm 07 bằng python-pptx."""
import sys
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

ROOT = __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))).replace("\\", "/")
IMG = ROOT + "/Images/"
OUT = sys.argv[1] if len(sys.argv) > 1 else ROOT + "/slides/NT120_DoAn_Nhom07_TrinhBay.pptx"
POOL = {}  # điền từ notebook nếu có: {"rieng": "8/8", "chung": "...", "chuyen_giao": "..."}
if len(sys.argv) > 2:
    import json
    POOL = json.loads(open(sys.argv[2], encoding="utf-8").read())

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
    text(slide, 0.6, 7.0, 9, 0.35, "NT120.R12 · Nhóm 07 · Dự báo tải cho Auto-Scaling", size=10,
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
text(s, 0.8, 1.2, 11.5, 0.5, "ĐỒ ÁN NT120 · NHẬP MÔN TRÍ TUỆ NHÂN TẠO CHO MẠNG MÁY TÍNH VÀ AN TOÀN THÔNG TIN",
     size=13, color=ICE, bold=True)
text(s, 0.8, 1.9, 11.5, 2.0, "Dự báo tải đám mây cho cơ chế Auto-Scaling", size=40, bold=True, font=HEAD, color=WHITE)
text(s, 0.8, 3.55, 11.5, 0.9, "Hồi quy phân vị có tính độ trễ khởi tạo, trên Google Cluster Data 2019 (8 cell)",
     size=20, italic=True, color=ICE)
text(s, 0.8, 5.0, 7.5, 1.6, [
    [("Nhóm 07 · Lớp NT120.R12", {"bold": True})],
    "Huỳnh Phước An · Nguyễn Chiêu Ân · Vũ Quang Hậu",
    "GVHD: TS. Huỳnh Văn Đặng, ThS. Nguyễn Khánh Thuật",
], size=16, color=WHITE)
card(s, 9.3, 4.9, 3.2, 1.6, fill=TEAL)
text(s, 9.4, 4.95, 3.0, 0.85, "−17,5%", size=40, bold=True, font=HEAD, color=WHITE, align=PP_ALIGN.CENTER)
text(s, 9.4, 5.8, 3.0, 0.6, "chi phí cấp phát so với Reactive", size=13, color=WHITE, align=PP_ALIGN.CENTER)
notes(s, "Hậu mở đầu. Giới thiệu nhóm và đề tài 20: dự báo tải để auto-scaling chủ động. "
         "Nói trước kết quả chính: giảm 17,5% chi phí cấp phát so với chính sách phản ứng kiểu HPA.")

# 2. Bài toán ------------------------------------------------------------------
s = new()
title(s, "Bài toán: cấp đủ máy trước khi tải tới", "Máy mới mất khoảng 10 phút mới phục vụ được, nên phải quyết định từ trước")
steps = [("1", "Quan sát", "Tải CPU của cell\nđến chu kỳ t\n(mỗi chu kỳ 5 phút)"),
         ("2", "Dự báo", "Tải tại t + h, h = 2\n(10 phút khởi tạo)"),
         ("3", "Cấp phát", "⌈dự báo / C⌉ instance\nC: sức chứa 1 instance"),
         ("4", "Tính chi phí", "Thiếu 1 instance: phạt 5\nDư 1 instance: phạt 1")]
for i, (k, h1, body) in enumerate(steps):
    x = 0.6 + i * 3.07
    card(s, x, 2.0, 2.9, 2.6)
    badge(s, x + 0.25, 2.25, k)
    text(s, x + 0.95, 2.3, 1.8, 0.5, h1, size=20, bold=True, color=NAVY)
    text(s, x + 0.25, 3.0, 2.55, 1.5, body.split("\n"), size=15, space_after=2)
card(s, 0.6, 5.0, 12.1, 1.7, fill=WHITE)
text(s, 0.8, 5.05, 11.7, 1.6, [
    [("Mục tiêu học: ", {"bold": True, "color": TEAL}),
     ("dự báo phân vị τ = W / (W + 1) ≈ 0,833 của tải tương lai, thay vì dự báo trung bình.", {})],
    [("Vì sao: ", {"bold": True, "color": TEAL}),
     ("khi phạt thiếu gấp 5 lần phạt dư, mức cấp phát tối ưu nằm ở phân vị 83%, không phải ở giá trị kỳ vọng.", {})],
], size=17)
notes(s, "Hậu. Nhấn mạnh hai điểm khác phiên bản 1: có độ trễ khởi tạo 10 phút (phải dự báo trước 2 chu kỳ), "
         "và hàm chi phí bất đối xứng. Từ hàm chi phí suy ra luôn mục tiêu học là phân vị W/(W+1) — "
         "đây là bài toán newsvendor kinh điển.")

# 3. Vì sao làm lại --------------------------------------------------------------
s = new()
title(s, "Vì sao làm lại: phiên bản 1 học trên nhiễu", "Cùng gốc Google 2019, khác nhau ở cách lấy dữ liệu")
for x, head, big, color, lines in [
    (0.6, "Phiên bản 1 · mẫu Kaggle", "ACF(1) ≈ 0,04", AMBER,
     ["405.894 dòng, chỉ một phần nhỏ số task", "Gom theo giờ: 745 điểm", "Chuỗi gần như nhiễu trắng",
      "Mọi mô hình suy biến thành hằng số"]),
    (6.85, "Phiên bản 2 · chuỗi đầy đủ (Rossi et al., 2023)", "ACF(1) = 0,98", TEAL,
     ["Cộng mọi task của cell, chu kỳ 5 phút", "8 cell × khoảng 8.350 điểm, 29 ngày", "Có quán tính và chu kỳ ngày",
      "Học được: giảm 17,5% chi phí"]),
]:
    card(s, x, 1.9, 5.9, 4.8)
    text(s, x + 0.3, 2.05, 5.3, 0.5, head, size=18, bold=True, color=NAVY)
    text(s, x + 0.3, 2.6, 5.3, 1.0, big, size=44, bold=True, font=HEAD, color=color)
    text(s, x + 0.3, 3.8, 5.3, 2.8, lines, size=17, space_after=10)
notes(s, "Ân. Lý do phiên bản 1 thất bại không nằm ở mô hình: tổng tải của một mẫu con ngẫu nhiên các task "
         "dao động thất thường, nên mất quán tính. Gộp theo giờ dữ liệu đầy đủ vẫn có ACF(1) khoảng 0,94 "
         "(Phụ lục A), chứng tỏ vấn đề là lấy mẫu.")

# 4. Dữ liệu -----------------------------------------------------------------------
s = new()
title(s, "Dữ liệu: tải CPU 5 phút của 8 cell", "Google Cluster Data 2019, trích từ BigQuery bởi Rossi et al. (2023)")
picture(s, "01_chuoi_tai_8_cell.png", 0.5, 1.7, 7.6, 5.2, "Chuỗi tải CPU 5 phút của 8 cell trong 29 ngày")
for i, (big, lab) in enumerate([("8 × 8.350", "chu kỳ 5 phút, 01–30/05/2019"),
                                 ("8/8 cell", "qua go/no-go: thiếu ≤ 1%, ACF(1) ≥ 0,5, skill Naive ≥ 0,2"),
                                 ("4 MB", "tổng dung lượng; notebook tự tải lại khi chạy")]):
    stat(s, 8.5, 1.8 + i * 1.7, 4.3, big, lab, big_size=36)
notes(s, "Ân. Mỗi dòng là tổng tải của cả cell trong 5 phút. Tiêu chí go/no-go được đặt trước khi xem dữ liệu "
         "(mục 1.3), cả 8 cell đều đạt. Dữ liệu đã MinMax về [0, 1] nên không còn đơn vị gốc.")

# 5. EDA --------------------------------------------------------------------------
s = new()
title(s, "Khám phá: quán tính mạnh, chu kỳ ngày yếu hơn", "Naive (giữ nguyên giá trị hiện tại) đã là đối thủ khó")
picture(s, "02_acf_va_skill_naive.png", 0.5, 1.75, 12.3, 3.6, "Tự tương quan và skill của Naive theo cell")
text(s, 0.6, 5.5, 12.1, 1.4, [
    [("ACF(1) 0,90–0,99 ", {"bold": True, "color": TEAL}), ("ở mọi cell: tải 5 phút sau gần như bằng tải hiện tại.", {})],
    [("Seasonal-naive kém Naive tới 209% ", {"bold": True, "color": AMBER}),
     ("ở cell e: mức tải trôi giữa các ngày, nên chép \"giờ này hôm qua\" không đủ.", {})],
], size=17)
notes(s, "Ân. Hai hệ quả cho thiết kế: đặc trưng lag gần là quan trọng nhất; đặc trưng hôm qua chỉ bổ trợ. "
         "Vì Naive rất mạnh, thắng Naive về RMSE là khó — đó là lý do nhóm chấm bằng chi phí cấp phát.")

# 6. Phương pháp --------------------------------------------------------------------
s = new()
title(s, "Phương pháp: dự báo đúng phân vị, chọn theo chi phí", "Mọi lựa chọn đều dựa trên tập validation, test chỉ dùng một lần")
flow = [("Đặc trưng", "23 đặc trưng quá khứ: lag 1 giờ, cùng giờ hôm qua, trung bình/độ lệch/max 1–3 giờ, giờ trong ngày"),
        ("Chia tập", "Theo thời gian 60/20/20, đệm h chu kỳ giữa các tập; chuẩn hóa chỉ fit trên train"),
        ("Mô hình", "QR tuyến tính và GBR phân vị (τ = 0,833); Ridge và GBR trung bình để so sánh"),
        ("Đối chứng", "Static, Reactive kiểu HPA, P99 trượt, N-Sigma, Max — tham số chỉnh trên validation")]
for i, (h1, body) in enumerate(flow):
    y = 1.85 + i * 1.22
    badge(s, 0.6, y + 0.1, str(i + 1), d=0.6)
    text(s, 1.4, y, 2.4, 0.8, h1, size=20, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 3.8, y, 8.9, 0.9, body, size=16, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "An. Giải thích vì sao chọn mô hình theo chi phí trên validation: lần chạy đầu nhóm lỡ chọn theo test, "
         "sửa lại thì thấy GBR không ổn định — kết quả trung thực hơn. "
         "Đối chứng P99 và N-Sigma lấy từ các bộ dự báo của Borg (Bashir et al.).")

# 7. Kết quả chính ------------------------------------------------------------------
s = new()
title(s, "Kết quả: QR tuyến tính giảm 17,5% chi phí", "Cell e, tập test 1.613 chu kỳ (khoảng 5,6 ngày)")
picture(s, "04_chi_phi_test.png", 0.5, 1.75, 8.0, 4.4, "Chi phí cấp phát trên tập test theo chính sách")
stat(s, 8.9, 1.8, 3.9, "0,945", "chi phí/chu kỳ của QR tuyến tính (Reactive: 1,146)")
stat(s, 8.9, 3.6, 3.9, "93 vs 176", "chu kỳ cấp thiếu: QR so với Reactive", color=AMBER, big_size=44)
text(s, 0.6, 6.25, 12.1, 0.7, [[("Cùng thuật toán GBR: ", {"bold": True}),
     ("dự báo trung bình đắt hơn Reactive khoảng 55%, dự báo phân vị gần ngang Reactive. Mục tiêu học quan trọng hơn độ phức tạp mô hình.", {})]],
     size=15, color=INK)
notes(s, "An. Đọc biểu đồ từ dưới lên. M1 (giảm ≥ 10%) và M2 (không cấp thiếu nhiều hơn Reactive) đều đạt. "
         "Về RMSE, mô hình tốt nhất chỉ hơn Naive 7% — nếu chấm bằng RMSE sẽ bỏ lỡ lợi ích này.")

# 8. Mô phỏng -----------------------------------------------------------------------
s = new()
title(s, "Mô phỏng 2 ngày: chủ động đón đỉnh tải", "Reactive luôn đi sau tải 10 phút; QR cấp trước theo dự báo phân vị")
picture(s, "05_mo_phong_2_ngay.png", 0.5, 1.75, 12.3, 4.0, "Số instance cấp phát so với nhu cầu trong 2 ngày")
text(s, 0.6, 5.9, 12.1, 1.0, [
    [("Đánh đổi: ", {"bold": True, "color": TEAL}),
     ("QR dư nhiều chu kỳ hơn (894 so với 775) nhưng thiếu ít hơn gần một nửa; trung bình chỉ thêm 0,14 instance.", {})],
], size=17)
notes(s, "Hậu. Chỉ vào các đoạn tải tăng: đường Reactive bậc thang trễ sau nhu cầu, đường QR nằm trên nhu cầu. "
         "Đây là đúng hành vi mong muốn khi phạt thiếu lớn hơn phạt dư.")

# 9. Độ tin cậy ----------------------------------------------------------------------
s = new()
title(s, "Kết quả có đáng tin không?", "Bảy kiểm tra trên cùng pipeline, mục 7.2 của notebook")
picture(s, "07_luoi_W_h.png", 0.5, 1.75, 4.2, 3.0, "Mức giảm chi phí theo lưới W và h")
picture(s, "08_theo_cell.png", 4.9, 1.75, 7.9, 3.0, "Mức giảm chi phí theo từng cell")
pool_line = (f"Mô hình chung 8 cell: thắng {POOL['chung']} cell; học từ 7 cell khác: thắng {POOL['chuyen_giao']}"
             if POOL else "Mô hình chung 8 cell và chuyển giao sang cell chưa thấy: xem mục 7.2(f)")
checks = [("Bootstrap theo ngày", "QR − Reactive = −0,20, KTC 95% [−0,28; −0,18], không chứa 0"),
          ("8 cell × 9 tổ hợp W × h", "thắng 8/8 cell (10,5–24,7%) và 9/9 tổ hợp (10–25%)"),
          ("Rò rỉ và tái lập", "xáo trộn tương lai không đổi đặc trưng; QR ra giống hệt trên Windows và Linux"),
          ("Tổng quát hóa", pool_line)]
for i, (k, v) in enumerate(checks):
    y = 4.95 + i * 0.5
    text(s, 0.6, y, 3.4, 0.5, k, size=15, bold=True, color=TEAL)
    text(s, 4.0, y, 8.7, 0.5, v, size=15)
notes(s, "An. Ba câu hỏi giảng viên hay hỏi: có phải may mắn không (bootstrap), có phụ thuộc tham số không (lưới W × h), "
         "có rò rỉ không (kiểm tra xáo trộn). Mô hình chung cho thấy học từ cell khác có dùng được cho cell mới không.")

# 10. Hạn chế ---------------------------------------------------------------------------
s = new()
title(s, "Hạn chế và điều nhóm học được", "Ghi rõ để người đọc biết kết quả đúng tới đâu")
items = [("!", AMBER, "GBR không tái lập được", "Cùng mã, cùng seed: GBR ra 1,11 trên Windows, 1,17 trên Linux; có lần được chọn rồi thua Reactive 29%."),
         ("!", AMBER, "Dữ liệu đã MinMax", "Không còn đơn vị gốc; sức chứa C là giả định (trung vị train / 8), không phải máy thật."),
         ("!", AMBER, "Chưa tách tầng priority", "Tải gộp production và batch; batch thường không cần auto-scaling nhanh."),
         ("✓", TEAL, "Bài học chính", "Chấm bằng chi phí của quyết định, không chỉ bằng sai số dự báo; chọn mô hình trên validation.")]
for i, (ic, col, h1, body) in enumerate(items):
    x = 0.6 + (i % 2) * 6.15
    y = 1.9 + (i // 2) * 2.45
    card(s, x, y, 5.95, 2.0)
    badge(s, x + 0.3, y + 0.3, ic, fill=col)
    text(s, x + 1.05, y + 0.3, 4.7, 0.55, h1, size=19, bold=True, color=NAVY)
    text(s, x + 1.05, y + 0.9, 4.7, 1.25, body, size=15)
notes(s, "Hậu. Chủ động nói về việc GBR cho kết quả khác nhau giữa Windows và Linux (mục 7.2(g)) trước khi bị hỏi. Hạn chế 2 và 3 chính là lý do của hướng phát triển: "
         "tự trích dữ liệu BigQuery để có đơn vị thật và tách tầng production.")

# 11. Kết luận -----------------------------------------------------------------------------
s = new(dark=True)
title(s, "Kết luận và hướng phát triển", dark=True)
for i, (big, lab) in enumerate([("−17,5%", "chi phí cấp phát so với Reactive (cell e)"),
                                 ("−47%", "số chu kỳ cấp thiếu (93 so với 176)"),
                                 ("8/8", "cell đều thắng Reactive, 10,5–24,7%")]):
    text(s, 0.6 + i * 4.1, 1.6, 3.9, 1.0, big, size=48, bold=True, font=HEAD, color=AMBER)
    text(s, 0.6 + i * 4.1, 2.65, 3.7, 0.8, lab, size=15, color=ICE)
text(s, 0.6, 3.8, 12.1, 0.5, "Hướng phát triển", size=22, bold=True, color=WHITE)
text(s, 0.6, 4.35, 12.1, 2.4, [
    "Tự trích BigQuery: đơn vị thật, tách tầng production và batch, sức chứa máy thật",
    "Điều chuẩn GBR mạnh hơn để mô hình ổn định và tái lập được giữa các môi trường",
    "Thêm RAM làm biến thứ hai; mô phỏng có thời gian thu hồi instance",
], size=17, color=WHITE, space_after=10)
notes(s, "Hậu kết. Nhắc lại ba con số, rồi mời câu hỏi. Notebook nộp bài chạy Run All khoảng 1 phút, "
         "tự tải dữ liệu, có thể chạy lại ngay trong buổi hỏi đáp.")

prs.save(OUT)
print("saved", OUT, len(prs.slides), "slides")
