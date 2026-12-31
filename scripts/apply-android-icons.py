from pathlib import Path
from PIL import Image, ImageDraw

res = Path("android/app/src/main/res")
src = Image.open("icons/icon-512.png").convert("RGBA")
src_mask = Image.open("icons/icon-maskable-512.png").convert("RGBA")

densities = {
    "mipmap-mdpi": (48, 108),
    "mipmap-hdpi": (72, 162),
    "mipmap-xhdpi": (96, 216),
    "mipmap-xxhdpi": (144, 324),
    "mipmap-xxxhdpi": (192, 432),
}

def make_round(img):
    size = img.size[0]
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    return out

def make_rounded_rect(img, radius_ratio=0.18):
    size = img.size[0]
    r = int(size * radius_ratio)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius=r, fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    return out

for folder, (legacy_sz, fg_sz) in densities.items():
    d = res / folder
    make_rounded_rect(src.resize((legacy_sz, legacy_sz), Image.LANCZOS)).save(d / "ic_launcher.png", "PNG")
    make_round(src.resize((legacy_sz, legacy_sz), Image.LANCZOS)).save(d / "ic_launcher_round.png", "PNG")
    fg = Image.new("RGBA", (fg_sz, fg_sz), (0, 0, 0, 0))
    inner = int(fg_sz * 0.72)
    fg.alpha_composite(src_mask.resize((inner, inner), Image.LANCZOS), ((fg_sz - inner) // 2, (fg_sz - inner) // 2))
    fg.save(d / "ic_launcher_foreground.png", "PNG")

(res / "values" / "ic_launcher_background.xml").write_text(
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<resources>\n'
    '    <color name="ic_launcher_background">#F97316</color>\n'
    '</resources>\n'
)

for splash_path in sorted(res.glob("drawable*/splash.png")):
    with Image.open(splash_path) as existing:
        sw, sh = existing.size
    canvas = Image.new("RGB", (sw, sh), (15, 23, 42))
    logo_sz = max(64, int(min(sw, sh) * 0.28))
    logo = make_rounded_rect(src.resize((logo_sz, logo_sz), Image.LANCZOS), radius_ratio=0.22)
    canvas.paste(logo, ((sw - logo_sz) // 2, (sh - logo_sz) // 2), logo)
    canvas.save(splash_path, "PNG", optimize=True)

print("Applied SpiceCraft Android icons and splash screens.")
