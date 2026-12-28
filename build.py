#!/usr/bin/env python3
"""Tạo index.html từ apps.json. Chạy: python3 build.py
App chưa có "file" sẽ hiện "Sắp có"."""
import json
from html import escape as e
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEYS = ("phien_ban", "ngay", "bytes", "file", "sha256")


def row(a):
    head = (f'<li id="{e(a["id"])}"><img src="assets/{e(a["icon"])}" alt="" width="48" height="48">'
            f'<div><h3>{e(a["ten"])}</h3><p>{e(a["mo_ta"])}</p></div>')
    if not a.get("file"):
        return head + '<span class="act wait">Sắp có</span></li>'
    thieu = [k for k in KEYS if not a.get(k)]
    if thieu or len(a["sha256"]) != 64 or not a["file"].startswith("https://"):
        raise SystemExit(f'{a["id"]}: thiếu hoặc sai thông tin {thieu}')
    ten_file = a["file"].rsplit("/", 1)[1]
    mb = f'{a["bytes"] / 1e6:.0f} MB'
    lenh = f"bash ./{e(ten_file)}" if ten_file.endswith(".run") else f"sudo apt install ./{e(ten_file)}"
    links = "".join(f'<a href="{e(u)}">{e(t)}</a>' for t, u in a.get("lien_ket", []))
    return head + f'''<a class="btn act" href="{e(a["file"])}" aria-label="Tải {e(a["ten"])} {e(a["phien_ban"])}">Tải về</a>
<div class="more"><p>Bản {e(a["phien_ban"])}, {e(a["ngay"])}, {mb}</p>{links}
<details><summary>Cách cài và kiểm tra file</summary>
<p>Nhấp đúp vào file vừa tải để cài, hoặc mở Terminal tại thư mục chứa file rồi chạy:</p>
<pre><code>{lenh}</code></pre>
<p>Để chắc chắn file tải về không bị hỏng, chạy lệnh sau, kết quả phải là OK:</p>
<pre><code>echo "{a["sha256"]}  {e(ten_file)}" | sha256sum -c</code></pre>
</details></div></li>'''


apps = json.loads((HERE / "apps.json").read_text(encoding="utf-8"))
mau = (HERE / "mau.html").read_text(encoding="utf-8")
(HERE / "index.html").write_text(mau.replace("<!--APPS-->", "\n".join(map(row, apps))), encoding="utf-8")
print(f"Đã tạo index.html, {len(apps)} app")
