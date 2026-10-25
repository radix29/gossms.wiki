#!/usr/bin/env python3
"""Linux port of generate_proposals.ps1, reduced to two images.

Renders the generic goSSMS LinkedIn banner (1200 x 627), "01 dark veil":

  proposal_01_veil.png  - with the version number
  gossms_logo.png       - identical, minus the version number

    python3 linkedin/generate_proposals.py
    python3 linkedin/generate_proposals.py --version v0.1.1

Needs Pillow. Background is screenshots/08_exec_plan_graph.png; the icon is the
shipping app icon from the gossms checkout (docs/ico/linux/.../512x512). Fonts
are looked up on the system: Montserrat if installed, else Noto Sans / DejaVu
Sans (Bold) and DejaVu Sans Mono / Liberation Mono.
"""
import argparse
import glob
import os
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
WIKI = os.path.dirname(HERE)
SHOT = os.path.join(WIKI, "screenshots", "08_exec_plan_graph.png")
ICON_CANDIDATES = [
    os.path.join(WIKI, "ico", "14_breakout_ssms_1024.png"),
    os.path.join(os.path.dirname(WIKI), "gossms", "docs", "ico", "linux",
                 "hicolor", "512x512", "apps", "gossms.png"),
]

W, H = 1200, 627

BLUE = "#1668D8"
SKY = "#5FA8FF"
NAVY = "#07111F"
GREEN = "#3FD37A"
WHITE = "#FFFFFF"
PALE = "#C9DBF2"

TAGLINE = "SQL Server management, right in your terminal."
PLATFORMS = ["macOS", "Linux", "Windows"]
URL = "github.com/radix29/gossms"
DOT = "   ·   "


# ---------------------------------------------------------------- fonts ------
def find_font(patterns):
    for pat in patterns:
        hits = sorted(glob.glob(pat, recursive=True))
        if hits:
            return hits[0]
    sys.exit("no font found for: " + ", ".join(patterns))


FONT_DIRS = ["/usr/share/fonts", os.path.expanduser("~/.local/share/fonts"),
             os.path.expanduser("~/.fonts")]


def fpat(name):
    return [os.path.join(d, "**", name) for d in FONT_DIRS]


BOLD_FILE = find_font(fpat("Montserrat-Bold.ttf") + fpat("NotoSans-Bold.ttf") +
                      fpat("DejaVuSans-Bold.ttf"))
REG_FILE = find_font(fpat("Montserrat-Regular.ttf") + fpat("NotoSans-Regular.ttf") +
                     fpat("DejaVuSans.ttf"))
MONO_FILE = find_font(fpat("DejaVuSansMono.ttf") + fpat("LiberationMono-Regular.ttf"))


def font(path, pt):
    # The .ps1 sizes are GDI points at 96 dpi.
    return ImageFont.truetype(path, round(pt * 96 / 72))


def bold(pt): return font(BOLD_FILE, pt)
def reg(pt): return font(REG_FILE, pt)
def mono(pt): return font(MONO_FILE, pt)


# --------------------------------------------------------------- helpers -----
def rgba(hexcol, alpha=255):
    h = hexcol.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def say(draw, s, f, color, x, y):
    draw.text((x, y), s, font=f, fill=color)


def say_right(draw, s, f, color, xr, y):
    say(draw, s, f, color, xr - text_w(draw, s, f), y)


def tracked_w(draw, s, f, track):
    return sum(text_w(draw, ch, f) + track for ch in s) - track


def say_tracked(draw, s, f, color, x, y, track):
    for ch in s:
        draw.text((x, y), ch, font=f, fill=color)
        x += text_w(draw, ch, f) + track


def composite(base, layer):
    return Image.alpha_composite(base, layer)


def fill_rect(base, box, color):
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rectangle(box, fill=color)
    return composite(base, layer)


def gradient(base, x, y, w, h, c1, c2, horizontal):
    """Linear c1 -> c2 over a box; horizontal runs left->right, else top->bottom."""
    n = w if horizontal else h
    ramp = Image.new("RGBA", (n, 1))
    ramp.putdata([tuple(round(a + (b - a) * i / max(n - 1, 1)) for a, b in zip(c1, c2))
                  for i in range(n)])
    ramp = ramp.resize((w, h)) if horizontal else ramp.transpose(
        Image.Transpose.TRANSPOSE).resize((w, h))
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    layer.paste(ramp, (x, y))
    return composite(base, layer)


def glow(base, cx, cy, rx, ry, color):
    """Soft elliptical glow, transparent at the rim."""
    mask = Image.new("L", base.size, 0)
    ImageDraw.Draw(mask).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(min(rx, ry) / 2.2))
    mask = mask.point(lambda v: v * color[3] // 255)
    layer = Image.new("RGBA", base.size, color[:3] + (0,))
    layer.putalpha(mask)
    return composite(base, layer)


def pill(base, text, f, fill, text_color, x, y, h, pad_x, track=0):
    d = ImageDraw.Draw(base)
    tw = tracked_w(d, text, f, track) if track else text_w(d, text, f)
    pw = tw + 2 * pad_x
    d.rounded_rectangle((x, y, x + pw, y + h), radius=h / 2, fill=fill)
    asc, desc = f.getmetrics()
    ty = y + (h - (asc + desc)) / 2
    if track:
        say_tracked(d, text, f, text_color, x + pad_x, ty, track)
    else:
        say(d, text, f, text_color, x + pad_x, ty)
    return pw


def draw_icon(base, icon, x, y, size, shadow_alpha=16):
    ic = icon.resize((size, size), Image.Resampling.LANCZOS)
    pad = round(size * 0.12)
    sh = Image.new("L", base.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle(
        (x + size * 0.04, y + size * 0.04 + size * 0.05,
         x + size * 0.96, y + size * 0.96 + size * 0.05),
        radius=size * 0.2, fill=255)
    sh = sh.filter(ImageFilter.GaussianBlur(pad / 2)).point(lambda v: v * shadow_alpha * 4 // 255)
    layer = Image.new("RGBA", base.size, rgba("#00050F", 0))
    layer.putalpha(sh)
    base = composite(base, layer)
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    layer.paste(ic, (round(x), round(y)))
    return composite(base, layer)


def cover(img, w, h):
    """Scale and centre-crop img to fill w x h."""
    scale = max(w / img.width, h / img.height)
    r = img.resize((round(img.width * scale), round(img.height * scale)),
                   Image.Resampling.LANCZOS)
    left, top = (r.width - w) // 2, (r.height - h) // 2
    return r.crop((left, top, left + w, top + h))


# ------------------------------------------------------------------ banner ---
def render(shot, icon, version):
    """01 dark veil. Pass version=None for the logo variant (no version text)."""
    base = cover(shot.convert("RGBA"), W, H)
    navy = rgba(NAVY)

    # Navy veil on the right carries right-aligned brand; the Object Explorer
    # tree and the left of the plan graph stay visible.
    base = fill_rect(base, (0, 0, 261, H), rgba(NAVY, 120))
    base = gradient(base, 261, 0, 380, H, rgba(NAVY, 120), rgba(NAVY, 246), True)
    base = fill_rect(base, (640, 0, W, H), rgba(NAVY, 246))
    base = gradient(base, 0, 430, W, 197, rgba(NAVY, 0), rgba(NAVY, 200), False)
    base = glow(base, 1080, 120, 220, 180, rgba(BLUE, 70))

    xr = 1136
    base = draw_icon(base, icon, xr - 116, 60, 116)
    d = ImageDraw.Draw(base)

    bf = bold(68)
    go_w, ssms_w = text_w(d, "go", bf), text_w(d, "SSMS", bf)
    bx = xr - (go_w + ssms_w)
    say(d, "go", bf, rgba(SKY), bx, 188)
    say(d, "SSMS", bf, rgba(WHITE), bx + go_w, 188)
    say_right(d, TAGLINE, reg(20), rgba(PALE), xr, 300)

    pl, plf = DOT.join(PLATFORMS), bold(18)
    plw = text_w(d, pl, plf)
    of = bold(13)
    ow = tracked_w(d, "OPEN SOURCE", of, 1.6) + 32
    pill(base, "OPEN SOURCE", of, rgba(GREEN), rgba(NAVY), xr - plw - 16 - ow, 352, 36, 16, 1.6)
    say(d, pl, plf, rgba(WHITE), xr - plw, 359)

    if version:
        say_right(d, version, bold(56), rgba(WHITE), xr + 4, 456)
    say_right(d, URL, mono(15), rgba(PALE), xr, 580)
    return base.convert("RGB")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--version", default="v0.1.0")
    args = ap.parse_args()

    icon_path = next((p for p in ICON_CANDIDATES if os.path.exists(p)), None)
    if not icon_path:
        sys.exit("app icon not found; tried:\n  " + "\n  ".join(ICON_CANDIDATES))
    shot = Image.open(SHOT)
    icon = Image.open(icon_path).convert("RGBA")

    for name, version in (("proposal_01_veil.png", args.version),
                          ("gossms_logo.png", None)):
        render(shot, icon, version).save(os.path.join(HERE, name))
        print("wrote", name)


if __name__ == "__main__":
    main()
