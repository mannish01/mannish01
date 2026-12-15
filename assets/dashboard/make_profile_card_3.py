from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1400, 1100
OUT_DIR = "/tmp/profile-readme/assets/dashboard"
os.makedirs(OUT_DIR, exist_ok=True)

BG = (13, 17, 23, 255)
BORDER = (63, 185, 80, 255)
TEXT = (201, 209, 217, 255)
MUTED = (139, 148, 159, 255)
GREEN = (63, 185, 80, 255)
WHITE = (240, 246, 252, 255)
ORANGE = (255, 122, 89, 255)

FONT_MONO = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFontMono-Regular.ttf"
FONT_MONO_BOLD = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFontMono-Bold.ttf"
FONT_SCRIPT = "/tmp/script12/script 12 pitch bt.ttf"
FONT_POWER = "/tmp/power.otf"

f_title = ImageFont.truetype(FONT_MONO_BOLD, 26)
f_label = ImageFont.truetype(FONT_MONO_BOLD, 26)
f_heading = ImageFont.truetype(FONT_POWER, 64)
f_script = ImageFont.truetype(FONT_SCRIPT, 34)
f_script_sub = ImageFont.truetype(FONT_SCRIPT, 48)
f_quote = ImageFont.truetype(FONT_SCRIPT, 34)

img = Image.new("RGBA", (W, H), BG)
draw = ImageDraw.Draw(img)

# terminal title bar
draw.rectangle([0, 0, W, 64], fill=(22, 27, 34, 255))
draw.text((40, 18), "manish01 — profile card", font=f_title, fill=MUTED)
draw.line([(0, 64), (W, 64)], fill=(48, 54, 64, 255), width=1)

# box
pad = 40
draw.rectangle([pad, 100, W - pad, H - 40], outline=BORDER, width=3)

x0 = 130
y = 210

draw.text((x0, y), "MANISH KUMAR / @mannish01", font=f_heading, fill=WHITE)
y += 125

draw.text((x0, y), "full-stack developer", font=f_script_sub, fill=ORANGE)
y += 130

rows = [
    ("Work:", "B.Tech CSE (AI & ML) student · Full-stack developer"),
    ("Website:", "portfolio-vx8y.onrender.com"),
    ("GitHub:", "github.com/mannish01"),
    ("LinkedIn:", "linkedin.com/in/mannish01"),
    ("LeetCode:", "leetcode.com/u/MANISHX01/"),
    ("Email:", "manishkumar383904@gmail.com"),
]

line_h = 54
for label, value in rows:
    draw.text((x0, y), label, font=f_label, fill=GREEN)
    lw = draw.textlength(label, font=f_label)
    draw.text((x0 + int(lw) + 24, y - 4), value, font=f_script, fill=TEXT)
    y += line_h

y += 24
draw.line([x0, y, W - pad - 50, y], fill=(48, 54, 64, 255), width=2)
y += 60

draw.text((x0, y), "I'm curious, enthusiastic and a student most of the time.", font=f_quote, fill=MUTED)
y += 62
draw.text((x0, y), "The rest of the time I write code that others can read.", font=f_quote, fill=MUTED)

out = os.path.join(OUT_DIR, "profile-card-4.png")
img.convert("RGB").save(out)
print(out, round(os.path.getsize(out) / 1024, 1), "KB")