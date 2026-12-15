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

f_head = ImageFont.truetype(FONT_BOLD, 240 * S)
f_sub = ImageFont.truetype(FONT_MED, 54 * S)
f_label = ImageFont.truetype(FONT_MONO, 28 * S)
f_tiny = ImageFont.truetype(FONT_MONO, 24 * S)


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
    shadow_w = int(120 * S * (1 - 0.35 * bounce))
    draw.ellipse([cx - shadow_w // 2, cy + 118 * S, cx + shadow_w // 2, cy + 138 * S], fill=(0, 0, 0, 90))

    body_w = 96 * S
    body_h = 112 * S
    top = cy - body_h // 2
    left = cx - body_w // 2

    draw.arc([cx - 18 * S, top - 44 * S, cx + 18 * S, top - 4 * S], 180, 360, fill=(242, 239, 230, 120), width=3 * S)
    draw.ellipse([cx - 9 * S, top - 58 * S, cx + 9 * S, top - 40 * S], fill=ORANGE)

    rounded(draw, [left, top, left + body_w, top + body_h], 42 * S, fill=BLUE, outline=(242, 239, 230, 90), width=2)
    rounded(draw, [left + 20 * S, top + 28 * S, left + body_w - 20 * S, top + body_h - 22 * S], 30 * S, fill=(47, 82, 180, 255))

    draw.ellipse([cx - 34 * S, top + 34 * S, cx - 12 * S, top + 56 * S], fill=(242, 239, 230, 255))
    draw.ellipse([cx + 12 * S, top + 34 * S, cx + 34 * S, top + 56 * S], fill=(242, 239, 230, 255))
    draw.ellipse([cx - 28 * S, top + 40 * S, cx - 18 * S, top + 50 * S], fill=(11, 11, 15, 255))
    draw.ellipse([cx + 18 * S, top + 40 * S, cx + 28 * S, top + 50 * S], fill=(11, 11, 15, 255))
    draw.arc([cx - 24 * S, top + 54 * S, cx + 24 * S, top + 86 * S], 20, 160, fill=(242, 239, 230, 255), width=4 * S)
    draw.ellipse([cx - 54 * S, top + 58 * S, cx - 34 * S, top + 78 * S], fill=(255, 75, 38, 170))
    draw.ellipse([cx + 34 * S, top + 58 * S, cx + 54 * S, top + 78 * S], fill=(255, 75, 38, 170))
    rounded(draw, [left - 20 * S, top + 58 * S, left - 2 * S, top + 82 * S], 9 * S, fill=(47, 82, 180, 255))
    rounded(draw, [left + body_w + 2 * S, top + 58 * S, left + body_w + 20 * S, top + 82 * S], 9 * S, fill=(47, 82, 180, 255))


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

    text_tracking(draw, (70 * S, 48 * S), "MANISH KUMAR — FULL-STACK DEVELOPER", f_label, MUTED, tracking=1.2)
    draw.text((66 * S, 92 * S), "MANISH", font=f_head, fill=TEXT)
    draw.text((60 * S, 300 * S), "KUMAR", font=f_head, fill=TEXT)

    draw.rectangle([70 * S, 566 * S, 240 * S, 578 * S], fill=BLUE)
    draw.rectangle([246 * S, 566 * S, 268 * S, 578 * S], fill=ORANGE)
    draw.text((70 * S, 590 * S), "FULL-STACK DEVELOPER · AI/ML", font=f_sub, fill=TEXT)

    # heatmap panel
    hx, hy = 760 * S, 210 * S
    cell, gap = 20 * S, 6 * S
    cols, rows = 16, 7
    rounded(draw, [hx - 24 * S, hy - 58 * S, hx + cols * cell + (cols - 1) * gap + 24 * S, hy + rows * cell + (rows - 1) * gap + 24 * S], 24 * S, fill=(16, 16, 21, 255), outline=(242, 239, 230, 28), width=1)

    text_tracking(draw, (hx, 150 * S), "BUILD RHYTHM", f_tiny, MUTED, tracking=1.0)
    text_tracking(draw, (hx + cols * cell + (cols - 1) * gap, 150 * S), "VISUAL", f_tiny, (154, 154, 150, 255), tracking=1.0, anchor="ra")
    return img


base = build_base()
frames = []
for i in range(48):
    t = i / 48.0
    frame = base.copy()
    draw = ImageDraw.Draw(frame)

    hx, hy = 760 * S, 210 * S
    cell, gap = 20 * S, 6 * S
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
                # cheap two-pass glow
                rounded(draw, [x - 6 * S, y - 6 * S, x + cell + 6 * S, y + cell + 6 * S], cell * 0.42, fill=(255, 75, 38, 35))
            rounded(draw, [x, y, x + cell, y + cell], cell * 0.28, fill=c)

    bounce = abs(math.sin(t * math.tau * 2.0))
    draw_character(draw, 690 * S, 344 * S, bounce)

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