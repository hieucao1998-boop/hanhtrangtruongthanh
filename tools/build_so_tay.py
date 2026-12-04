# Tạo so-tay.html (bản đọc trực tuyến) từ ảnh trang trong so-tay/img và chữ trong file PDF.
# Chạy: python3 tools/build_so_tay.py
import html, subprocess, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "so-tay", "So-tay-Hanh-Trang-Truong-Thanh.pdf")

GROUPS = [
    ("mo-dau", "Mở đầu", None, [
        ("bia", "Bìa và cách dùng sổ tay", [1, 2]),
    ]),
    ("chang-0", "Chặng 0", "Trước khi rời Làng", [
        ("muc-01", "01 · Đặt mục tiêu 3 năm và tinh thần tự học", [3, 4, 5]),
        ("muc-02", "02 · Cân đối thu chi những tháng đầu đi làm", [6, 7, 8]),
        ("muc-03", "03 · Chọn nghề và tìm người hướng dẫn", [9, 10, 11]),
    ]),
    ("chang-1", "Chặng 1", "Tuần đầu", [
        ("muc-04", "04 · Giấy tờ và thuê trọ an toàn", [12, 13, 14]),
        ("muc-05", "05 · Tài khoản ngân hàng an toàn", [15, 16, 17]),
        ("muc-06", "06 · Sống ở nơi mới", [18, 19, 20]),
    ]),
    ("chang-2", "Chặng 2", "Tháng đầu", [
        ("muc-07", "07 · Tìm việc an toàn", [21, 22, 23]),
        ("muc-08", "08 · Viết CV và đi phỏng vấn", [24, 25, 26]),
        ("muc-09", "09 · Lương, bảo hiểm và VssID", [27, 28, 29, 30]),
    ]),
    ("chang-3", "Chặng 3", "Năm đầu", [
        ("muc-10", "10 · Hợp đồng lao động, khi bị vi phạm", [31, 32, 33]),
        ("muc-11", "11 · Khi ốm đau", [34, 35, 36]),
        ("muc-12", "12 · Khi quá tải", [37, 38, 39]),
        ("muc-13", "13 · Học tiếp", [40, 41, 42]),
    ]),
    ("phu-luc", "Phụ lục", "Luôn mang theo", [
        ("muc-14", "14 · Danh bạ khẩn cấp", [43, 44]),
        ("muc-15", "15 · Gặp nhóm TH Truelove", [45, 46]),
        ("trang-cua-em", "Trang của em", [47, 48]),
    ]),
]
COLORS = {"chang-0": "c0", "chang-1": "c1", "chang-2": "c2", "chang-3": "c3", "phu-luc": "c4", "mo-dau": "c4"}


def page_text(n):
    t = subprocess.run(["pdftotext", "-layout", "-f", str(n), "-l", str(n), PDF, "-"],
                       capture_output=True, text=True).stdout
    lines = [l.rstrip() for l in t.splitlines()]
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines).strip("\n")


def esc(s):
    return html.escape(s, quote=True)


toc, body = [], []
for gid, gname, gsub, sections in GROUPS:
    toc.append(f'<li class="toc-group"><span class="toc-chip {COLORS[gid]}"></span><b>{esc(gname)}</b>'
               + (f' <span>{esc(gsub)}</span>' if gsub else '') + '<ul>')
    for sid, title, pages in sections:
        toc.append(f'<li><a href="#{sid}">{esc(title)}</a></li>')
        figs = []
        for n in pages:
            txt = page_text(n)
            figs.append(
                f'<figure class="pg" id="trang-{n}">'
                f'<img src="so-tay/img/trang-{n:02d}.webp" width="1000" height="1419" loading="lazy" decoding="async" '
                f'alt="Trang {n}: {esc(title)}">'
                f'<figcaption><span>Trang {n}</span>'
                f'<details><summary>Xem dạng chữ</summary><pre>{esc(txt)}</pre></details></figcaption>'
                f'</figure>')
        eyebrow = gname + (f" · {gsub}" if gsub else "")
        body.append(
            f'<section class="sec" id="{sid}"><div class="sec-head"><div class="eb">{esc(eyebrow)}</div>'
            f'<h2 class="h">{esc(title)}</h2>'
            f'<a class="top-link" href="#muc-luc">Về mục lục</a></div>'
            f'<div class="pages">{"".join(figs)}</div></section>')
    toc.append('</ul></li>')

tpl = open(os.path.join(ROOT, "tools", "so-tay.template.html"), encoding="utf-8").read()
out = tpl.replace("{{TOC}}", "\n".join(toc)).replace("{{BODY}}", "\n".join(body))
open(os.path.join(ROOT, "so-tay.html"), "w", encoding="utf-8").write(out)
print("ok", len(out))
