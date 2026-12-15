"""Встраивает фото в index.html, чтобы сайт был одним файлом.
Запуск из папки проекта:  python tools/embed_images.py
Берёт фото из images/menu/ (+ несколько из images/), уменьшает и вставляет
в блок <script id="images"> в конце index.html. Повторный запуск обновляет фото.
"""
import base64, io, json, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "index.html"
MAX_W = {"real-sushi-board": 1600, "real-table": 1200}  # фоны первого экрана — в полном размере
HERO = {"real-sushi-board", "real-table", "hero-rolls-m"}
DEFAULT_W = 720
MAX_W.update({f"combo-{i}": 853 for i in range(1, 7)})  # афиши комбо — в полном размере

files = {p.stem: p for p in sorted((ROOT / "images" / "menu").glob("*.jpg"))}
files["real-manty"] = ROOT / "images" / "manty.jpeg"
files["real-tripe"] = ROOT / "images" / "tripe-stirfry.jpeg"
files["real-table"] = ROOT / "images" / "hero-table.jpeg"
files["hero-rolls-m"] = ROOT / "WhatsApp Image 2026-11-29 at 12.01.23 (1).jpeg"  # фон первого экрана на телефоне
MAX_W["hero-rolls-m"] = 1200
files.pop("logo", None)
# логотип и значок — PNG с прозрачным фоном
PNG = {"brand-logo": ROOT / "images" / "brand-logo.png", "brand-icon": ROOT / "images" / "brand-icon.png"}
files.update(PNG)

html = HTML.read_text(encoding="utf-8")
used = set(re.findall(r'(?:img|data-img|data-bg|data-bg-m)[:=] ?"([\w-]+)"', html)) | set(PNG)

images = {}
for name, path in files.items():
    if name not in used:
        continue
    if name in PNG:
        buf = io.BytesIO()
        Image.open(path).convert("RGBA").save(buf, "PNG", optimize=True)
        images[name] = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
        continue
    im = Image.open(path).convert("RGB")
    w = MAX_W.get(name, DEFAULT_W)
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=90 if name in HERO else 80, optimize=True, progressive=True)
    images[name] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

missing = sorted(used - images.keys())
block = '<script id="images">\nwindow.IMAGES = ' + json.dumps(images, separators=(",", ":")) + ";\n</script>"
html, n = re.subn(r'<script id="images">.*?</script>', lambda m: block, html, flags=re.S)
assert n == 1, "не найден блок <script id=\"images\">"
HTML.write_text(html, encoding="utf-8")
print(f"встроено фото: {len(images)}, размер index.html: {HTML.stat().st_size / 1e6:.1f} МБ")
if missing:
    print("нет файлов для:", ", ".join(missing))
