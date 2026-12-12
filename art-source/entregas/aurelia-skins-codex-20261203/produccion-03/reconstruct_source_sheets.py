from pathlib import Path
from PIL import Image
import hashlib, json

ROOT = Path(__file__).resolve().parent
manifest = json.loads((ROOT / "manifest.json").read_text())

for skin, spec in manifest["sets"].items():
    widths, heights = spec["columnWidths"], spec["rowHeights"]
    xs = [0]
    for value in widths:
        xs.append(xs[-1] + value)
    ys = [0]
    for value in heights:
        ys.append(ys[-1] + value)
    sheet = Image.new("RGBA", tuple(spec["sourceSize"]), (0, 0, 0, 0))
    for item in spec["cells"]:
        row, col = divmod(item["index"], 4)
        path = ROOT / item["file"]
        data = path.read_bytes()
        assert hashlib.sha256(data).hexdigest() == item["sha256"]
        cell = Image.open(path).convert("RGBA")
        assert cell.size == (widths[col], heights[row])
        sheet.paste(cell, (xs[col], ys[row]))
    out = ROOT / f"reconstructed-{skin}.png"
    sheet.save(out, optimize=False)
    rgba_sha = hashlib.sha256(sheet.tobytes()).hexdigest()
    print(skin, out.name, rgba_sha, spec["reconstructionExactRGBA"])
