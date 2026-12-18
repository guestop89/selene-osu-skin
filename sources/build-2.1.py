"""Python 3, Pillow with FreeType. Pass the path to GrenzeGotisch[wght].ttf."""
import json
import math
import sys
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from PIL import Image, ImageDraw, ImageFont

downloads = Path(__file__).resolve().parents[1] / "downloads"
with ZipFile(downloads / "SELENE-V2.0.osk") as source:
    files = {n: source.read(n) for n in source.namelist() if not n.startswith("selene-prism-")}

files["skin.ini"] = files["skin.ini"].replace(b"V2.0", b"V2.1").replace(
    b"Release: 2.0", b"Release: 2.1").replace(b"HitCirclePrefix: selene-prism", b"HitCirclePrefix: default")

def write_json(name, data):
    files[name] = (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()

hud = json.loads(files["MainHUDComponents.json"])
hud["DrawableInfo"]["osu"].append({
    "Type": "osu.Game.Skinning.LegacyPerformancePointsCounter, osu.Game",
    "Position": {"X": 12, "Y": -76}, "Scale": {"X": .62, "Y": .62},
    "Rotation": 0, "Anchor": "BottomLeft", "Origin": "BottomLeft",
    "UsesFixedAnchor": True, "Settings": {}, "Children": []
})
write_json("MainHUDComponents.json", hud)
release = json.loads(files["release.json"])
release.update(version="2.1", name="SELENE V2.1", changes="Cercles numérotés multicolores et compteur de PP dans osu!lazer", score_font="Grenze Gotisch Bold")
write_json("release.json", release)

def png(image):
    buf = BytesIO()
    image.save(buf, "PNG")
    return buf.getvalue()


def pastel_ring():
    # Coordinates in SD pixels. Supersample the two concentric strokes.
    palette = [(117, 222, 232), (151, 174, 255), (196, 146, 242),
               (245, 153, 200), (255, 197, 149), (149, 226, 204)]
    canvas = Image.new("RGBA", (1024, 1024))
    pixels = canvas.load()
    for y in range(1024):
        for x in range(1024):
            dx, dy = x - 511.5, y - 511.5
            radius = math.hypot(dx, dy) / 8
            if not (56 <= radius < 60 or 53 <= radius < 54):
                continue
            phase = ((math.atan2(dy, dx) / math.tau + 0.375) % 1) * len(palette)
            i = int(phase)
            t = phase - i
            a, b = palette[i], palette[(i + 1) % len(palette)]
            rgb = tuple(round(u + (v - u) * t) for u, v in zip(a, b))
            pixels[x, y] = (*rgb, 255 if radius >= 56 else 150)
    return canvas


outline_hd = pastel_ring()
font = ImageFont.truetype(sys.argv[1], 160)
font.set_variation_by_axes([700])
for scale, suffix in [(1, ".png"), (2, "@2x.png")]:
    size = (128 * scale,) * 2
    outline = png(outline_hd.resize(size, Image.Resampling.LANCZOS))
    for prefix in ("hitcircleoverlay", "sliderstartcircleoverlay"):
        files[prefix + suffix] = outline
    files["sliderb-spec" + suffix] = png(Image.new("RGBA", size))

    for label in [*'0123456789', 'pp']:
        unit = label == 'pp'
        width = 44 if unit else 29
        canvas = Image.new("RGBA", (width*4, 168))
        draw = ImageDraw.Draw(canvas)
        x, y = font.getbbox(label, anchor="mm")[:2]
        _, _, right, bottom = font.getbbox(label, anchor="mm")
        draw.text((width*2-(x+right)/2, 84-(y+bottom)/2), label,
                  font=font, anchor="mm", fill="#ccbaff" if unit else "#fffaff",
                  stroke_width=2, stroke_fill="#231831")
        buf = BytesIO()
        canvas.resize((width*scale, 42*scale), Image.Resampling.LANCZOS).save(buf, "PNG")
        files["score-" + label + suffix] = buf.getvalue()

files["LISEZ-MOI.txt"] = """SELENE V2.1 • AzuRT
Dans osu!lazer, activer le HUD du skin en mode osu! pour voir les PP au-dessus du combo.
Dans osu!stable, les cercles sont numérotés mais le compteur natif est indisponible.
""".encode()
files["FONT-CREDITS.txt"] += "\nV2.1 — Score et PP : Grenze Gotisch Bold (SIL OFL 1.1), glyphes rasterisés. https://fonts.google.com/specimen/Grenze+Gotisch\n".encode()
with ZipFile(downloads / "SELENE-V2.1.osk", "w", ZIP_DEFLATED) as out:
    for name, data in files.items():
        out.writestr(name, data)
