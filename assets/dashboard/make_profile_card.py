from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1100, 720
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

f_title = ImageFont.truetype(FONT_MONO_BOLD, 24)
f_label = ImageFont.truetype(FONT_MONO_BOLD, 24)
f_value = ImageFont.truetype(FONT_MONO, 24)
f_quote = ImageFont.truetype(FONT_MONO, 24)
f_name = ImageFont.truetype(FONT_MONO_BOLD, 36)

img = Image.new("RGBA", (W, H), BG)
draw = ImageDraw.Draw(img)

# terminal title bar
draw.rectangle([0, 0, W, 52], fill=(22, 27, 34, 255))
draw.text((34, 14), "manish01 — profile card", font=f_title, fill=MUTED)
draw.line([(0, 52), (W, 52)], fill=(48, 54, 64, 255), width=1)

# box
pad = 36
draw.rectangle([pad, 76, W - pad, H - 20], outline=BORDER, width=3)

x0 = pad + 44
y = 76 + 76

draw.text((x0, y), "MANISH KUMAR / @mannish01", font=f_name, fill=WHITE)
y += 100

rows = [
    ("Work:", "B.Tech CSE (AI & ML) student · Full-stack developer"),
    ("Website:", "portfolio-vx8y.onrender.com"),
    ("GitHub:", "github.com/mannish01"),
    ("LinkedIn:", "linkedin.com/in/mannish01"),
    ("LeetCode:", "leetcode.com/u/MANISHX01/"),
    ("Email:", "manishkumar383904@gmail.com"),
]

line_h = 40
for label, value in rows:
    draw.text((x0, y), label, font=f_label, fill=GREEN)
    lw = draw.textlength(label, font=f_label)
    draw.text((x0 + int(lw) + 20, y), value, font=f_value, fill=TEXT)
    y += line_h

y += 20
draw.line([x0, y, W - pad - 44, y], fill=(48, 54, 64, 255), width=1)
y += 34

draw.text((x0, y), "Card:", font=f_label, fill=GREEN)
lw = draw.textlength("Card:", font=f_label)
draw.text((x0 + int(lw) + 20, y), "this profile README", font=f_value, fill=TEXT)
y += 84

draw.text((x0, y), "I'm curious, enthusiastic and a student most of the time.", font=f_quote, fill=MUTED)
y += 42
draw.text((x0, y), "The rest of the time I write code that others can read.", font=f_quote, fill=MUTED)

out = os.path.join(OUT_DIR, "profile-card-2.png")
img.convert("RGB").save(out)
print(out, round(os.path.getsize(out) / 1024, 1), "KB")