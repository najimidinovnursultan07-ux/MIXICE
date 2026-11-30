"""Нарезает фото блюд из афиш меню MIXICE в images/menu/.
Запуск из папки проекта:  python tools/crop_menu.py
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "menu"
OUT.mkdir(parents=True, exist_ok=True)

def src(name):
    return ROOT / f"WhatsApp Image 2026-11-29 at {name}.jpeg"

CROPS = {
    "12.01.23": {  # основное меню: завтраки, супы, вторые, салаты
        "eggs": (15, 215, 275, 390), "boorsok": (110, 375, 320, 495),
        "chuchvara": (650, 190, 885, 335), "shorpo": (620, 305, 800, 445),
        "borsch": (685, 395, 880, 545), "manty-poster": (322, 620, 540, 740),
        "lagman": (322, 735, 545, 860), "plov-poster": (322, 845, 545, 980),
        "kuurdak": (335, 990, 545, 1145), "eggplant": (10, 870, 320, 1110),
    },
    "12.01.24 (4)": {  # пицца, роллы, крылышки, наггетсы
        "pizza-margarita": (22, 172, 150, 245), "pizza-pepperoni": (236, 172, 360, 245),
        "pizza-julien": (460, 172, 580, 245), "pizza-bbq": (668, 172, 795, 245),
        "pizza-mushroom": (870, 165, 1020, 240),
        "rolls-tempura": (180, 395, 425, 470), "rolls-baked": (585, 400, 845, 472),
        "rolls-classic": (1025, 385, 1262, 500),
        "wings": (20, 725, 290, 880), "nuggets": (485, 728, 760, 880),
    },
    "12.01.24 (3)": {  # сеты
        "set-1": (355, 225, 853, 440), "set-2": (330, 470, 853, 780), "set-3": (300, 820, 853, 1250),
    },
    "12.01.25 (3)": {"combo-1": (0, 620, 853, 1030)},
    "12.01.25 (2)": {"combo-2": (0, 620, 853, 1020)},
    "12.01.25": {"combo-3": (0, 700, 853, 1030)},
    "12.01.25 (1)": {"combo-4": (0, 700, 853, 1060)},
    "12.01.26 (1)": {  # фри, шаурма, бургер, добавки, чай
        "fries-std": (25, 205, 290, 420), "fries-big": (300, 218, 615, 420),
        "fries-country": (620, 190, 890, 420), "shaurma": (0, 590, 300, 800),
        "shaurma-cheese": (305, 590, 605, 800), "burger": (610, 600, 906, 810),
        "jalapeno": (15, 980, 215, 1110), "sauces": (230, 980, 460, 1110),
        "tea": (480, 965, 680, 1105), "tea-sugar": (710, 965, 905, 1105),
    },
    "12.01.26": {  # напитки
        "pepsi-can": (25, 290, 215, 510), "pepsi-05": (250, 290, 450, 510),
        "lipton-05": (470, 290, 690, 510), "flash": (700, 280, 920, 495),
        "pepsi-1": (30, 600, 230, 830), "lipton-1": (250, 600, 460, 830),
        "pepsi-15": (475, 600, 690, 830), "pepsi-2": (700, 600, 920, 830),
        "water": (40, 910, 240, 1140), "compot": (290, 910, 540, 1140),
    },
    "12.01.24 (2)": {"logo": (110, 30, 460, 255)},
    # настоящие фото
    "12.01.23 (1)": {"real-tempura-cream": (0, 180, 608, 780)},
    "12.01.24": {"real-sushi-board": (0, 0, 1254, 660), "real-pizza-wings": (0, 670, 1254, 1254)},
    "12.01.24 (1)": {"real-roll": (100, 540, 720, 920)},
}

for name, boxes in CROPS.items():
    img = Image.open(src(name)).convert("RGB")
    for out, box in boxes.items():
        img.crop(box).save(OUT / f"{out}.jpg", quality=88)
print("готово:", len(list(OUT.glob("*.jpg"))), "файлов")
