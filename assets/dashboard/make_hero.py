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
FONT_MONO = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFontMono-Bold.ttf"

f_head = ImageFont.truetype(FONT_BOLD, 160 * S)
f_sub = ImageFont.truetype(FONT_MED, 40 * S)
f_label = ImageFont.truetype(FONT_MONO, 34 * S)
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


def draw_character(draw, cx, cy, bounce):
    shadow_w = int(100 * S * (1 - 0.35 * bounce))
    draw.ellipse([cx - shadow_w // 2, cy + 96 * S, cx + shadow_w // 2, cy + 112 * S], fill=(0, 0, 0, 90))

    body_w = 82 * S
    body_h = 94 * S
    top = cy - body_h // 2
    left = cx - body_w // 2

    draw.arc([cx - 14 * S, top - 34 * S, cx + 14 * S, top - 2 * S], 180, 360, fill=(242, 239, 230, 120), width=3 * S)
    draw.ellipse([cx - 7 * S, top - 44 * S, cx + 7 * S, top - 34 * S], fill=ORANGE)

    rounded(draw, [left, top, left + body_w, top + body_h], 34 * S, fill=BLUE, outline=(242, 239, 230, 90), width=2)
    rounded(draw, [left + 16 * S, top + 22 * S, left + body_w - 16 * S, top + body_h - 18 * S], 24 * S, fill=(47, 82, 180, 255))

    draw.ellipse([cx - 27 * S, top + 26 * S, cx - 11 * S, top + 44 * S], fill=(242, 239, 230, 255))
    draw.ellipse([cx + 11 * S, top + 26 * S, cx + 27 * S, top + 44 * S], fill=(242, 239, 230, 255))
    draw.ellipse([cx - 23 * S, top + 32 * S, cx - 15 * S, top + 40 * S], fill=(11, 11, 15, 255))
    draw.ellipse([cx + 15 * S, top + 32 * S, cx + 23 * S, top + 40 * S], fill=(11, 11, 15, 255))
    draw.arc([cx - 19 * S, top + 44 * S, cx + 19 * S, top + 70 * S], 20, 160, fill=(242, 239, 230, 255), width=3 * S)
    draw.ellipse([cx - 42 * S, top + 46 * S, cx - 28 * S, top + 62 * S], fill=(255, 75, 38, 170))
    draw.ellipse([cx + 28 * S, top + 46 * S, cx + 42 * S, top + 62 * S], fill=(255, 75, 38, 170))
    rounded(draw, [left - 15 * S, top + 44 * S, left - 2 * S, top + 66 * S], 7 * S, fill=(47, 82, 180, 255))
    rounded(draw, [left + body_w + 2 * S, top + 44 * S, left + body_w + 15 * S, top + 66 * S], 7 * S, fill=(47, 82, 180, 255))


def build_base():
    img = Image.new("RGBA", (CW, CH), BG)

    glow = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([1450 * S, -180 * S, 2850 * S, 1250 * S], fill=(31, 58, 147, 105))
    gd.ellipse([-500 * S, 1500 * S, 900 * S, 2900 * S], fill=(255, 75, 38, 55))
    glow = glow.filter(ImageFilter.GaussianBlur(160 * S))
    img = Image.alpha_composite(img, glow)

    draw = ImageDraw.Draw(img)
    for x in range(0, CW, 40 * S):
        draw.line([(x, 0), (x, CH)], fill=(242, 239, 230, 7), width=1)
    for y in range(0, CH, 40 * S):
        draw.line([(0, y), (CW, y)], fill=(242, 239, 230, 7), width=1)

    text_tracking(draw, (64 * S, 42 * S), "MANISH KUMAR — FULL-STACK DEVELOPER", f_label, MUTED, tracking=1.0)
    draw.text((58 * S, 80 * S), "MANISH", font=f_head, fill=TEXT)
    draw.text((54 * S, 190 * S), "KUMAR", font=f_head, fill=TEXT)

    draw.rectangle([64 * S, 352 * S, 184 * S, 356 * S], fill=BLUE)
    draw.rectangle([190 * S, 352 * S, 204 * S, 356 * S], fill=ORANGE)
    draw.text((64 * S, 366 * S), "FULL-STACK DEVELOPER · AI/ML", font=f_sub, fill=TEXT)

    hx, hy = 760 * S, 210 * S
    cell, gap = 18 * S, 5 * S
    cols, rows = 16, 7
    panel_x, panel_y = hx - 24 * S, hy - 58 * S
    panel_w = cols * cell + (cols - 1) * gap + 48 * S
    panel_h = rows * cell + (rows - 1) * gap + 96 * S
    rounded(draw, [panel_x, panel_y, panel_x + panel_w, panel_y + panel_h], 22 * S, fill=(16, 16, 21, 255), outline=(242, 239, 230, 28), width=1)

    text_tracking(draw, (hx, 166 * S), "BUILD RHYTHM", f_tiny, MUTED, tracking=1.0)
    text_tracking(draw, (hx + cols * cell + (cols - 1) * gap, 166 * S), "VISUAL", f_tiny, (154, 154, 150, 255), tracking=1.0, anchor="ra")
    return img


base = build_base()

d = ImageDraw.Draw(base)
print("MANISH bbox", d.textbbox((58 * S, 80 * S), "MANISH", font=f_head))
print("KUMAR bbox", d.textbbox((54 * S, 190 * S), "KUMAR", font=f_head))
print("subtitle bbox", d.textbbox((64 * S, 366 * S), "FULL-STACK DEVELOPER · AI/ML", font=f_sub))

frames = []
for i in range(40):
    t = i / 40.0
    frame = base.copy()
    draw = ImageDraw.Draw(frame)

    hx, hy = 760 * S, 210 * S
    cell, gap = 18 * S, 5 * S
    cols, rows = 16, 7
    palette = [(27, 27, 34), (31, 58, 147), (58, 96, 190), (255, 75, 38), (255, 122, 89)]

    for row in range(rows):
        for col in range(cols):
            base_v = 0.28 + 0.72 * ((col * 0.37 + row * 0.53) % 1.0)
            wave = 0.5 + 0.5 * math.sin(t * math.tau * 1.4 - (col * 0.62 + row * 0.38))
            v = min(1.0, max(0.0, base_v * 0.72 + wave * 0.48))
            if v < 0.22:
                c = palette[0]
            elif v < 0.44:
                c = palette[1]
            elif v < 0.68:
                c = palette[2]
            elif v < 0.88:
                c = palette[3]
            else:
                c = palette[4]

            x = hx + col * (cell + gap)
            y = hy + row * (cell + gap)
            if v > 0.82:
                rounded(draw, [x - 5 * S, y - 5 * S, x + cell + 5 * S, y + cell + 5 * S], cell * 0.4, fill=(255, 75, 38, 35))
            rounded(draw, [x, y, x + cell, y + cell], cell * 0.28, fill=c)

    bounce = abs(math.sin(t * math.tau * 2.0))
    draw_character(draw, 690 * S, 300 * S, bounce)

    frame = frame.resize((W, H), Image.Resampling.LANCZOS).convert("RGB")
    frames.append(frame)

out = os.path.join(OUT_DIR, "hero-animated.gif")
frames[0].save(
    out,
    save_all=True,
    append_images=frames[1:],
    duration=50,
    loop=0,
    optimize=True,
    disposal=2,
)
print(out, round(os.path.getsize(out) / 1024 / 1024, 2), "MB", len(frames), "frames")