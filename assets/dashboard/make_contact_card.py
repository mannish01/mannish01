from PIL import Image, ImageDraw, ImageFont, ImageOps
import os

W, H = 1400, 1000
OUT_DIR = "/tmp/profile-readme/assets/dashboard"
os.makedirs(OUT_DIR, exist_ok=True)

BG = (13, 17, 23, 255)
TEXT = (201, 209, 217, 255)
MUTED = (139, 148, 159, 255)
GREEN = (63, 185, 80, 255)
WHITE = (240, 246, 252, 255)
ORANGE = (255, 122, 89, 255)
BLUE = (31, 58, 147, 255)

FONT_POWER = "/tmp/power.otf"
FONT_SCRIPT = "/tmp/script12/script 12 pitch bt.ttf"

f_heading = ImageFont.truetype(FONT_POWER, 170)
f_script = ImageFont.truetype(FONT_SCRIPT, 42)
f_small = ImageFont.truetype(FONT_SCRIPT, 34)

img = Image.new("RGBA", (W, H), BG)
draw = ImageDraw.Draw(img)

# subtle grid
for x in range(0, W, 40):
    draw.line([(x, 0), (x, H)], fill=(242, 239, 230, 7), width=1)
for y in range(0, H, 40):
    draw.line([(0, y), (W, y)], fill=(242, 239, 230, 7), width=1)

# heading
draw.text((110, 110), "Contact", font=f_heading, fill=WHITE)
draw.text((120, 330), "let's build something together", font=f_script, fill=ORANGE)

fields = [
    ("/tmp/ic-email.png", "Email", "manishkumar383904@gmail.com"),
    ("/tmp/ic-link.png", "Portfolio", "portfolio-vx8y.onrender.com"),
    ("/tmp/ic-github.png", "GitHub", "github.com/mannish01"),
    ("/tmp/ic-linkedin.png", "LinkedIn", "linkedin.com/in/mannish01"),
    ("/tmp/ic-leetcode.png", "LeetCode", "leetcode.com/u/MANISHX01/"),
]

x0 = 120
y = 470
row_h = 100

for icon_path, label, value in fields:
    # bullet dot
    draw.ellipse([x0, y + 30, x0 + 24, y + 54], fill=ORANGE)

    # icon tile
    tile = [x0 + 60, y - 10, x0 + 160, y + 110]
    draw.rounded_rectangle(tile, radius=24, fill=(18, 22, 29, 255), outline=(48, 54, 64, 255), width=2)

    icon = Image.open(icon_path).convert("RGBA")
    icon = ImageOps.contain(icon, (88, 88))
    white_icon = Image.new("RGBA", icon.size, (240, 246, 252, 255))
    white_icon.putalpha(icon.getchannel("A"))
    icon = white_icon
    icon_x = tile[0] + (100 - icon.width) // 2
    icon_y = tile[1] + (100 - icon.height) // 2
    img.paste(icon, (icon_x, icon_y), icon)

    # body text in script font
    draw.text((x0 + 210, y + 8), label, font=f_script, fill=WHITE)
    lw = draw.textlength(label, font=f_script)
    draw.text((x0 + 210 + int(lw) + 24, y + 8), value, font=f_script, fill=MUTED)

    y += row_h

out = os.path.join(OUT_DIR, "contact-card-2.png")
img.convert("RGB").save(out)
print(out, round(os.path.getsize(out) / 1024, 1), "KB")