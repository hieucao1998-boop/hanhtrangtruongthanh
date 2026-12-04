# Tạo so-tay.html (bản đọc trực tuyến) từ ảnh trang trong so-tay/img và chữ trong file PDF.
# Chạy: python3 tools/build_so_tay.py
import html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "so-tay", "So-tay-Hanh-Trang-Truong-Thanh.pdf")

GROUPS = [
    ("mo-dau", "Mở đầu", None, [
        ("bia", "Dùng sổ tay thế nào", [1, 2]),
    ]),
    ("chang-0", "Chặng 0", "Trước khi rời Làng", [
        ("muc-01", "Đặt mục tiêu 3 năm và tinh thần tự học", [3, 4, 5]),
        ("muc-02", "Cân đối thu chi những tháng đầu đi làm", [6, 7, 8]),
        ("muc-03", "Chọn nghề và tìm người hướng dẫn", [9, 10, 11]),
    ]),
    ("chang-1", "Chặng 1", "Tuần đầu", [
        ("muc-04", "Giấy tờ và thuê trọ an toàn", [12, 13, 14]),
        ("muc-05", "Tài khoản ngân hàng an toàn", [15, 16, 17]),
        ("muc-06", "Sống ở nơi mới", [18, 19, 20]),
    ]),
    ("chang-2", "Chặng 2", "Tháng đầu", [
        ("muc-07", "Tìm việc an toàn", [21, 22, 23]),
        ("muc-08", "Viết CV và đi phỏng vấn", [24, 25, 26]),
        ("muc-09", "Lương, bảo hiểm và VssID", [27, 28, 29, 30]),
    ]),
    ("chang-3", "Chặng 3", "Năm đầu", [
        ("muc-10", "Hợp đồng lao động, khi bị vi phạm", [31, 32, 33]),
        ("muc-11", "Khi ốm đau", [34, 35, 36]),
        ("muc-12", "Khi quá tải", [37, 38, 39]),
        ("muc-13", "Học tiếp", [40, 41, 42]),
    ]),
    ("phu-luc", "Phụ lục", "Luôn mang theo", [
        ("muc-14", "Danh bạ khẩn cấp", [43, 44]),
        ("muc-15", "Gặp nhóm TH Truelove", [45, 46]),
        ("trang-cua-em", "Trang của em", [47, 48]),
    ]),
]
COLORS = {"chang-0": "c0", "chang-1": "c1", "chang-2": "c2", "chang-3": "c3", "phu-luc": "c4", "mo-dau": "c4"}


TEXT = {}
_cur = None
for _l in open(os.path.join(ROOT, "tools", "so-tay-text.md"), encoding="utf-8"):
    _m = re.match(r"^## (\d+)\s*$", _l)
    if _m:
        _cur = int(_m.group(1)); TEXT[_cur] = []
    elif _cur:
        TEXT[_cur].append(_l.rstrip("\n"))


def inline(t):
    t = html.escape(t, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)


def page_html(n):
    out, lst, tbl = [], None, []
    def close():
        nonlocal lst, tbl
        if lst: out.append(f"</{lst}>"); lst = None
        if tbl:
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in tbl if not re.match(r"^\|[-| ]+\|$", r.strip())]
            h = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
            out.append(f'<div class="tw"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'); tbl = []
    for l in TEXT.get(n, []):
        if not l.strip():
            close(); continue
        if l.startswith("|"):
            if lst: out.append(f"</{lst}>"); lst = None
            tbl.append(l); continue
        if tbl: close()
        m = re.match(r"^(- |\d+\. )(.*)", l)
        if m:
            kind = "ol" if m.group(1)[0].isdigit() else "ul"
            if lst != kind:
                if lst: out.append(f"</{lst}>")
                out.append(f"<{kind}>"); lst = kind
            out.append(f"<li>{inline(m.group(2))}</li>"); continue
        close()
        if l.startswith("# "): out.append(f'<p class="t1">{inline(l[2:])}</p>')
        elif l.startswith("### "): out.append(f'<p class="t3">{inline(l[4:])}</p>')
        elif l.startswith("> "): out.append(f'<p class="note">{inline(l[2:])}</p>')
        else: out.append(f"<p>{inline(l)}</p>")
    close()
    return "".join(out)


def esc(s):
    return html.escape(s, quote=True)


toc, body = [], []
for gid, gname, gsub, sections in GROUPS:
    toc.append(f'<li class="toc-group"><span class="toc-chip {COLORS[gid]}"></span><b>{esc(gname)}</b>'
               + (f' <span>{esc(gsub)}</span>' if gsub else '') + '<ul>')
    for sid, title, pages in sections:
        num = sid[4:] if sid.startswith("muc-") else ""
        label = ("Phụ lục " if gid == "phu-luc" else "Mục ") + num if num else ""
        toc.append(f'<li><a href="#{sid}">' + (f"<b>{num}</b> " if num else "") + f'{esc(title)}</a></li>')
        figs = []
        for n in pages:
            figs.append(
                f'<figure class="pg" id="trang-{n}">'
                f'<img src="so-tay/img/trang-{n:02d}.webp" width="1000" height="1419" loading="lazy" decoding="async" '
                f'alt="Trang {n}: {esc(title)}">'
                f'<figcaption><span>Trang {n}</span>'
                f'<details><summary>Đọc dạng chữ</summary><div class="txt">{page_html(n)}</div></details></figcaption>'
                f'</figure>')
        eyebrow = gname + (f" · {gsub}" if gsub else "") + (f" · {label}" if label else "")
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
