import os
from PIL import Image, ImageDraw, ImageFont

out_dir = '/opt/data/work/pushchat/static/brand/monochrome_fresh'

# Muat 3 PNG individu (512x512)
img_a = Image.open(f"{out_dir}/concept_a.png").convert("RGBA")
img_b = Image.open(f"{out_dir}/concept_b.png").convert("RGBA")
img_c = Image.open(f"{out_dir}/concept_c.png").convert("RGBA")

# Resize ke ukuran display di showcase (220x220)
thumb_size = (220, 220)
thumb_a = img_a.resize(thumb_size, Image.Resampling.LANCZOS)
thumb_b = img_b.resize(thumb_size, Image.Resampling.LANCZOS)
thumb_c = img_c.resize(thumb_size, Image.Resampling.LANCZOS)

# Buat Canvas Showcase Besar (1200 x 540)
W, H = 1200, 540
canvas = Image.new("RGBA", (W, H), "#090A0F")
draw = ImageDraw.Draw(canvas)

# Gambar Header
# Coba load font default atau DejaVuSans
try:
    font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
    font_sub = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
    font_card_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
    font_tag = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 12)
    font_desc = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
except:
    font_title = font_sub = font_card_title = font_tag = font_desc = ImageFont.load_default()

# Header Text
draw.text((W//2, 45), "PushDM — 3 Konsep Baru Simbol Monokrom Flat 2D", fill="#FFFFFF", font=font_title, anchor="mm")
draw.text((W//2, 78), "Standar PushNotif DNA: Dark Squircle #111111, Solid #FFFFFF, Celah Presisi 10px", fill="#94A3B8", font=font_sub, anchor="mm")

# 3 Cards
cards = [
    {
        "tag": "OPSI A",
        "title": "The Dispatch Bolt",
        "desc": "Balon chat tebal dengan rongga\npetir tajam (Push + Chat).",
        "img": thumb_a
    },
    {
        "tag": "OPSI B",
        "title": "The Double Dialogue",
        "desc": "Dua balon chat bersilangan rapi\ndengan celah presisi 10px.",
        "img": thumb_b
    },
    {
        "tag": "OPSI C",
        "title": "The Direct Flight",
        "desc": "Pesawat kertas origami monokrom.\nSimbol universal Direct Message.",
        "img": thumb_c
    }
]

card_w = 320
card_h = 370
gap = 40
total_grid_w = (card_w * 3) + (gap * 2)
start_x = (W - total_grid_w) // 2
start_y = 115

for i, card in enumerate(cards):
    cx = start_x + i * (card_w + gap)
    cy = start_y
    
    # Card Background & Border
    draw.rounded_rectangle([cx, cy, cx + card_w, cy + card_h], radius=16, fill="#12151E", outline="#252A38", width=1)
    
    # Tag Pill
    tag_w, tag_h = 80, 24
    tag_x = cx + (card_w - tag_w) // 2
    tag_y = cy + 18
    draw.rounded_rectangle([tag_x, tag_y, tag_x + tag_w, tag_y + tag_h], radius=6, fill="#232938")
    draw.text((tag_x + tag_w//2, tag_y + tag_h//2), card["tag"], fill="#E2E8F0", font=font_tag, anchor="mm")
    
    # Icon Paste
    icon_x = cx + (card_w - thumb_size[0]) // 2
    icon_y = cy + 54
    canvas.paste(card["img"], (icon_x, icon_y), card["img"])
    
    # Card Title
    draw.text((cx + card_w//2, cy + 295), card["title"], fill="#FFFFFF", font=font_card_title, anchor="mm")
    
    # Card Desc
    draw.multiline_text((cx + card_w//2, cy + 330), card["desc"], fill="#94A3B8", font=font_desc, anchor="mm", align="center", spacing=4)

canvas.save(f"{out_dir}/showcase_native.png", "PNG")
print("Native showcase generated!")
