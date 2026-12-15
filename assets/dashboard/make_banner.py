from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os

W, H = 1200, 420
S = 2
CW, CH = W * S, H * S
OUT_DIR = "/tmp/profile-readme/assets/dashboard"
os.makedirs(OUT_DIR, exist_ok=True)

BG = (11, 11, 15, 255)
TEXT = (242, 239, 230, 255)
MUTED = (154, 154, 150, 255)
BLUE = (31, 58, 147, 255)
ORANGE = (255, 75, 38, 255)

FONT_BOLD = "/usr/share/fonts/OTF/SpaceGrotesk-Bold.otf"
FONT_MED = "/usr/share/fonts/OTF/SpaceGrotesk-Medium.otf"
FONT_REG = "/usr/share/fonts/OTF/SpaceGrotesk-Regular.otf"
FONT_MONO = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFontMono-Bold.ttf"

f_title = ImageFont.truetype(FONT_BOLD, 130 * S)
f_sub = ImageFont.truetype(FONT_MED, 48 * S)
f_small = ImageFont.truetype(FONT_REG, 32 * S)
f_label = ImageFont.truetype(FONT_MONO, 36 * S)
f_tiny = ImageFont.truetype(FONT_MONO, 30 * S)


def text_tracking(draw, xy, text, font, fill, tracking=0, anchor="la"):
    x, y = xy
    if anchor == "ra":
        widths = [draw.textlength(ch, font=font) for ch in text]
        total = sum(widths) + tracking * max(0, len(text) - 1) * S
        x -= total
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking * S


def rounded(draw, box, r, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=r * S, fill=fill, outline=outline, width=width * S)


img = Image.new("RGBA", (CW, CH), BG)

glow = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([1500 * S, -260 * S, 3100 * S, 1400 * S], fill=(31, 58, 147, 115))
gd.ellipse([-700 * S, 1700 * S, 1100 * S, 3200 * S], fill=(255, 75, 38, 65))
glow = glow.filter(ImageFilter.GaussianBlur(180 * S))
img = Image.alpha_composite(img, glow)

draw = ImageDraw.Draw(img)
for x in range(0, CW, 40 * S):
    draw.line([(x, 0), (x, CH)], fill=(242, 239, 230, 7), width=1)
for y in range(0, CH, 40 * S):
    draw.line([(0, y), (CW, y)], fill=(242, 239, 230, 7), width=1)

text_tracking(draw, (64 * S, 44 * S), "MANISH KUMAR · FULL-STACK DEVELOPER", f_label, MUTED, tracking=1.0)

draw.text((56 * S, 80 * S), "MANISH", font=f_title, fill=TEXT)
draw.text((52 * S, 210 * S), "KUMAR", font=f_title, fill=TEXT)

draw.rectangle([64 * S, 350 * S, 210 * S, 354 * S], fill=BLUE)
draw.rectangle([220 * S, 350 * S, 240 * S, 354 * S], fill=ORANGE)
draw.text((64 * S, 365 * S), "FULL-STACK DEVELOPER · AI/ML", font=f_sub, fill=TEXT)
draw.text((66 * S, 400 * S), "B.Tech CSE (AI & ML) · Sitamarhi Institute of Technology", font=f_small, fill=MUTED)

# right heatmap panel
hx, hy = 800 * S, 140 * S
cell, gap = 22 * S, 6 * S
cols, rows = 12, 5
panel_x, panel_y = hx - 28 * S, hy - 72 * S
panel_w = cols * cell + (cols - 1) * gap + 56 * S
panel_h = rows * cell + (rows - 1) * gap + 144 * S
rounded(draw, [panel_x, panel_y, panel_x + panel_w, panel_y + panel_h], 26 * S, fill=(16, 16, 21, 255), outline=(242, 239, 230, 30), width=1)

text_tracking(draw, (hx, 122 * S), "BUILD RHYTHM", f_tiny, MUTED, tracking=1.0)
text_tracking(draw, (hx + cols * cell + (cols - 1) * gap, 122 * S), "VISUAL", f_tiny, (154, 154, 150, 255), tracking=1.0, anchor="ra")

palette = [(27, 27, 34), (31, 58, 147), (58, 96, 190), (255, 75, 38), (255, 122, 89)]
values = [
    [0.18, 0.42, 0.62, 0.35, 0.78, 0.52, 0.9, 0.66, 0.3, 0.7, 0.45, 0.82],
    [0.55, 0.28, 0.7, 0.48, 0.34, 0.85, 0.6, 0.95, 0.52, 0.38, 0.72, 0.4],
    [0.32, 0.66, 0.44, 0.8, 0.58, 0.26, 0.68, 0.42, 0.88, 0.55, 0.36, 0.74],
    [0.72, 0.4, 0.55, 0.3, 0.86, 0.62, 0.48, 0.76, 0.34, 0.92, 0.5, 0.64],
    [0.46, 0.78, 0.36, 0.6, 0.42, 0.84, 0.58, 0.3, 0.68, 0.44, 0.76, 0.5],
]

for row in range(rows):
    for col in range(cols):
        v = values[row][col]
        if v < 0.24:
            c = palette[0]
        elif v < 0.46:
            c = palette[1]
        elif v < 0.68:
            c = palette[2]
        elif v < 0.88:
            c = palette[3]
        else:
            c = palette[4]
        x = hx + col * (cell + gap)
        y = hy + row * (cell + gap)
        if v > 0.86:
            rounded(draw, [x - 5 * S, y - 5 * S, x + cell + 5 * S, y + cell + 5 * S], cell * 0.4, fill=(255, 75, 38, 40))
        rounded(draw, [x, y, x + cell, y + cell], cell * 0.28, fill=c)

# small cute character at bottom right of the panel
cx, cy = 1080 * S, 320 * S
shadow_w = int(90 * S)
draw.ellipse([cx - shadow_w // 2, cy + 70 * S, cx + shadow_w // 2, cy + 92 * S], fill=(0, 0, 0, 90))

body_w, body_h = 72 * S, 82 * S
top = cy - body_h // 2
left = cx - body_w // 2

draw.arc([cx - 12 * S, top - 28 * S, cx + 12 * S, top - 2 * S], 180, 360, fill=(242, 239, 230, 120), width=3 * S)
draw.ellipse([cx - 6 * S, top - 38 * S, cx + 6 * S, top - 28 * S], fill=ORANGE)

rounded(draw, [left, top, left + body_w, top + body_h], 28 * S, fill=BLUE, outline=(242, 239, 230, 90), width=2)
rounded(draw, [left + 13 * S, top + 18 * S, left + body_w - 13 * S, top + body_h - 15 * S], 20 * S, fill=(47, 82, 180, 255))

draw.ellipse([cx - 21 * S, top + 20 * S, cx - 9 * S, top + 35 * S], fill=(242, 239, 230, 255))
draw.ellipse([cx + 9 * S, top + 20 * S, cx + 21 * S, top + 35 * S], fill=(242, 239, 230, 255))
draw.ellipse([cx - 18 * S, top + 25 * S, cx - 12 * S, top + 31 * S], fill=(11, 11, 15, 255))
draw.ellipse([cx + 12 * S, top + 25 * S, cx + 18 * S, top + 31 * S], fill=(11, 11, 15, 255))
draw.arc([cx - 15 * S, top + 33 * S, cx + 15 * S, top + 56 * S], 20, 160, fill=(242, 239, 230, 255), width=3 * S)
draw.ellipse([cx - 33 * S, top + 35 * S, cx - 21 * S, top + 49 * S], fill=(255, 75, 38, 170))
draw.ellipse([cx + 21 * S, top + 35 * S, cx + 33 * S, top + 49 * S], fill=(255, 75, 38, 170))

img = img.resize((W, H), Image.Resampling.LANCZOS).convert("RGB")
out = os.path.join(OUT_DIR, "banner.png")
img.save(out)
print(out, round(os.path.getsize(out) / 1024, 1), "KB")