"""Нарезает фото блюд из афиш меню MIXICE в images/menu/.
Запуск из папки проекта:  python tools/crop_menu.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "menu"
OUT.mkdir(parents=True, exist_ok=True)

def src(name):
    if name.startswith("13."):  # афиши Комбо 1–6 — ставим целиком
        return ROOT / f"WhatsApp Image 2026-12-15 at {name}.jpeg"
    return ROOT / f"WhatsApp Image 2026-11-29 at {name}.jpeg"

# Рамки (x0, y0, x1, y1) берутся с запасом, чтобы блюдо попадало в кадр целиком
CROPS = {
    "12.01.23": {  # основное меню: завтраки, супы, вторые, салаты
        "eggs": (5, 195, 282, 398), "boorsok": (110, 375, 320, 495),
        "chuchvara": (640, 185, 895, 330), "shorpo": (612, 300, 802, 448),
        "borsch": (676, 390, 906, 554), "manty-poster": (322, 620, 540, 740),
        "lagman": (322, 735, 545, 860), "plov-poster": (322, 845, 545, 980),
        "kuurdak": (326, 965, 572, 1156), "eggplant": (12, 865, 312, 1108),
    },
    "12.01.24 (4)": {  # пицца, роллы, крылышки, наггетсы
        "pizza-julien": (450, 165, 636, 275), "pizza-mushroom": (848, 165, 1034, 275),
        "rolls-tempura": (172, 343, 427, 484), "rolls-baked": (566, 345, 846, 484),
        "rolls-classic": (1022, 340, 1260, 508),
        "wings": (25, 700, 308, 884), "nuggets": (480, 705, 770, 884),
    },
    "12.01.24 (3)": {  # сеты
        "set-1": (330, 150, 853, 462), "set-2": (338, 468, 853, 800), "set-3": (298, 815, 853, 1250),
    },
    "13.45.48": {"combo-1": (0, 0, 853, 1280), "pizza-margarita": (0, 600, 600, 1030)},
    "13.45.48 (1)": {"combo-2": (0, 0, 853, 1280)},
    "13.45.48 (2)": {"combo-3": (0, 0, 853, 1280)},
    "13.45.48 (3)": {"combo-4": (0, 0, 853, 1280)},
    "13.45.48 (4)": {"combo-5": (0, 0, 853, 1280)},
    "13.45.49": {"combo-6": (0, 0, 853, 1280)},
    "12.01.26 (1)": {  # фри, шаурма, бургер, добавки, чай
        "fries-std": (25, 205, 290, 420), "fries-big": (294, 190, 613, 443),
        "fries-country": (617, 185, 906, 432), "shaurma": (0, 585, 304, 806),
        "shaurma-cheese": (309, 575, 608, 806), "burger": (610, 600, 906, 810),
        "jalapeno": (5, 975, 222, 1135), "sauces": (230, 975, 460, 1112),
        "tea": (470, 967, 682, 1108), "tea-sugar": (692, 967, 900, 1108),
    },
    "12.01.26": {  # напитки
        "pepsi-can": (8, 310, 236, 512), "pepsi-05": (250, 290, 450, 510),
        "lipton-05": (470, 290, 690, 510), "flash": (698, 283, 926, 497),
        "pepsi-1": (10, 608, 238, 830), "lipton-1": (245, 608, 466, 830),
        "pepsi-15": (475, 600, 690, 830), "pepsi-2": (700, 600, 920, 830),
        "water": (10, 914, 262, 1140), "compot": (270, 924, 564, 1142),
    },
    "12.01.24 (2)": {"logo": (110, 30, 460, 255)},
    # настоящие фото
    "12.01.23 (1)": {"real-tempura-cream": (0, 180, 608, 780)},
    "12.01.24": {"real-sushi-board": (0, 0, 1254, 660), "real-pizza-wings": (0, 670, 1254, 1254)},
    "12.01.24 (1)": {"real-roll": (100, 540, 720, 920)},
}

# Надписи афиш, попавшие в кадр, закрашиваем тёмным (координаты афиши)
MASKS = {
    "set-1": [[(330, 140), (645, 140), (610, 172), (450, 222), (352, 256), (352, 408), (330, 408)]],
    "set-3": [[(290, 805), (345, 805), (345, 930), (303, 940), (290, 940)]],
    "rolls-tempura": [[(70, 330), (262, 330), (240, 372), (200, 386), (183, 408), (130, 420), (70, 432)]],
    "rolls-baked": [[(430, 330), (742, 330), (738, 348), (695, 362), (645, 384), (625, 394), (580, 404), (430, 408)]],
    "rolls-classic": [[(850, 330), (1175, 330), (1150, 354), (1110, 372), (1080, 386), (1032, 402), (850, 408)], [(850, 488), (948, 488), (948, 515), (850, 515)]],
    "wings": [[(15, 690), (315, 690), (210, 707), (130, 714), (90, 728), (15, 744)]],
    "pizza-margarita": [[(558, 826), (610, 795), (610, 1040), (465, 1040), (500, 935), (532, 880)]],
    "fries-big": [[(285, 180), (478, 180), (478, 201), (285, 201)]],
    "kuurdak": [[(550, 955), (580, 955), (580, 1026), (550, 1026)]],
    "shorpo": [[(600, 318), (626, 318), (619, 350), (621, 395), (640, 427), (668, 443), (672, 460), (600, 460)]],
    "nuggets": [[(470, 695), (775, 695), (735, 708), (620, 718), (540, 730), (470, 742)]],
}
# Для пиццы оставляем только саму пиццу: эллипс (x0, y0, x1, y1)
ELLIPSES = {"pizza-margarita": (-14, 616, 582, 1024), "pizza-julien": (458, 170, 628, 267), "pizza-mushroom": (857, 170, 1025, 265)}
# Подпись закрывает правый край пиццы — берём зеркально левый: (x0, y0, x1, y1), ось x
MIRROR = {"pizza-julien": ((574, 244, 632, 275), 543), "pizza-mushroom": ((984, 244, 1034, 275), 941)}
DARK = (12, 10, 9)

def clean(img, name):
    if name not in ELLIPSES and name not in MASKS:
        return img
    if name in MIRROR:
        (x0, y0, x1, y1), ax = MIRROR[name]
        img = img.copy()
        img.paste(img.crop((2 * ax - x1, y0, 2 * ax - x0, y1)).transpose(Image.FLIP_LEFT_RIGHT), (x0, y0))
    if name in ELLIPSES:
        keep = Image.new("L", img.size, 0)
        ImageDraw.Draw(keep).ellipse(ELLIPSES[name], fill=255)
    else:
        keep = Image.new("L", img.size, 255)
    for poly in MASKS.get(name, []):
        ImageDraw.Draw(keep).polygon(poly, fill=0)
    keep = keep.filter(ImageFilter.GaussianBlur(2))
    return Image.composite(img, Image.new("RGB", img.size, DARK), keep)

for name, boxes in CROPS.items():
    img = Image.open(src(name)).convert("RGB")
    for out, box in boxes.items():
        clean(img, out).crop(box).save(OUT / f"{out}.jpg", quality=90)
print("готово:", len(list(OUT.glob("*.jpg"))), "файлов")
