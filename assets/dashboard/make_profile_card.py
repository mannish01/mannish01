from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1000, 560
OUT_DIR = "/tmp/profile-readme/assets/dashboard"
os.makedirs(OUT_DIR, exist_ok=True)

BG = (13, 17, 23, 255)
BORDER = (63, 185, 80, 255)
TEXT = (201, 209, 217, 255)
MUTED = (139, 148, 159, 255)
GREEN = (63, 185, 80, 255)
WHITE = (240, 246, 252, 255)

FONT_MONO = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFontMono-Regular.ttf"
FONT_MONO_BOLD = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFontMono-Bold.ttf"
FONT_SANS_BOLD = "/usr/share/fonts/OTF/SpaceGrotesk-Bold.otf"

f_title = ImageFont.truetype(FONT_MONO_BOLD, 24)
f_label = ImageFont.truetype(FONT_MONO_BOLD, 22)
f_value = ImageFont.truetype(FONT_MONO, 22)
f_quote = ImageFont.truetype(FONT_MONO, 21)
f_name = ImageFont.truetype(FONT_SANS_BOLD, 40)

img = Image.new("RGBA", (W, H), BG)
draw = ImageDraw.Draw(img)

# terminal title bar
draw.rectangle([0, 0, W, 44], fill=(22, 27, 34, 255))
draw.ellipse([22, 15, 38, 31], fill=(255, 95, 86, 255))
draw.ellipse([48, 15, 64, 31], fill=(255, 189, 46, 255))
draw.ellipse([74, 15, 90, 31], fill=(46, 204, 64, 255))
draw.text((112, 12), "manish01 — profile card", font=f_title, fill=MUTED)

# box
pad = 28
draw.rectangle([pad, 64, W - pad, H - pad], outline=BORDER, width=3)

x0 = pad + 34
y = 64 + 42
line_h = 38

draw.text((x0, y), "MANISH KUMAR / @mannish01", font=f_name, fill=WHITE)
y += 74

rows = [
    ("Work:", "B.Tech CSE (AI & ML) student · Full-stack developer"),
    ("Website:", "portfolio-vx8y.onrender.com"),
    ("GitHub:", "github.com/mannish01"),
    ("LinkedIn:", "linkedin.com/in/mannish01"),
    ("LeetCode:", "leetcode.com/u/MANISHX01/"),
    ("Email:", "manishkumar383904@gmail.com"),
]

for label, value in rows:
    draw.text((x0, y), label, font=f_label, fill=GREEN)
    lw = draw.textlength(label, font=f_label)
    draw.text((x0 + int(lw) + 18, y), value, font=f_value, fill=TEXT)
    y += line_h

y += 18
draw.line([x0, y, W - pad - 34, y], fill=(48, 54, 64, 255), width=1)
y += 30

draw.text((x0, y), "Card:", font=f_label, fill=GREEN)
lw = draw.textlength("Card:", font=f_label)
draw.text((x0 + int(lw) + 18, y), "this profile README", font=f_value, fill=TEXT)
y += line_h + 24

draw.text((x0, y), "I'm curious, enthusiastic and a student most of the time.", font=f_quote, fill=MUTED)
y += 34
draw.text((x0, y), "The rest of the time I write code that others can read.", font=f_quote, fill=MUTED)

out = os.path.join(OUT_DIR, "profile-card.png")
img.convert("RGB").save(out)
print(out, round(os.path.getsize(out) / 1024, 1), "KB")