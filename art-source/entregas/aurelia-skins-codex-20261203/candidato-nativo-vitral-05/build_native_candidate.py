#!/usr/bin/env python3
"""Candidato nativo 112×112 de Vitral; no instala ni modifica el consumidor."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image


ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
PAINTER = ROOT / "tools" / "art" / "painter"
sys.path.insert(0, str(PAINTER))
import painter  # noqa: E402


CELL = 112
COLS = 4
ROWS = 9
OUT = HERE / "out"

INK = np.array([24, 15, 20, 255], np.uint8)
LEAD = np.array([44, 38, 48, 255], np.uint8)
CYAN = [np.array(x, np.uint8) for x in ([16, 82, 88, 255], [32, 166, 170, 255], [139, 244, 232, 255])]
PINK = [np.array(x, np.uint8) for x in ([96, 24, 64, 255], [214, 55, 137, 255], [255, 163, 214, 255])]
AMBER = [np.array(x, np.uint8) for x in ([102, 57, 12, 255], [224, 145, 36, 255], [255, 224, 128, 255])]


def cell(atlas: np.ndarray, index: int) -> np.ndarray:
    row, column = divmod(index, COLS)
    return atlas[row * CELL : (row + 1) * CELL, column * CELL : (column + 1) * CELL]


def put(target: np.ndarray, x: int, y: int, color: np.ndarray, *, transparent_only: bool = False) -> None:
    if not (0 <= x < CELL and 0 <= y < CELL):
        return
    if transparent_only and target[y, x, 3] != 0:
        return
    target[y, x] = color


def diamond(target: np.ndarray, cx: int, cy: int, palette: list[np.ndarray]) -> None:
    rows = {0: range(0, 1), 1: range(-1, 2), 2: range(-2, 3), 3: range(-1, 2), 4: range(0, 1)}
    for dy, xs in rows.items():
        y = cy + dy - 2
        for dx in xs:
            edge = abs(dx) == max(abs(v) for v in xs) or dy in (0, 4)
            shade = 2 if dx < 0 and dy < 3 else 1
            put(target, cx + dx, y, INK if edge else palette[shade], transparent_only=True)
    put(target, cx, cy - 1, palette[2], transparent_only=True)


def compass(target: np.ndarray, cx: int, cy: int) -> None:
    # Aro pixelado de equipo, detrás de la cabeza; no es glow ni VFX.
    points = []
    for y in range(cy - 9, cy + 10):
        for x in range(cx - 9, cx + 10):
            d2 = (x - cx) ** 2 + (y - cy) ** 2
            if 48 <= d2 <= 82:
                points.append((x, y))
    for x, y in points:
        put(target, x, y, INK, transparent_only=True)
    for x, y in points:
        if (x + y) % 3:
            put(target, x, y, AMBER[1], transparent_only=True)
    for dx, dy in ((0, -12), (0, 12), (-12, 0), (12, 0)):
        put(target, cx + dx, cy + dy, INK, transparent_only=True)
        put(target, cx + dx // 2, cy + dy // 2, AMBER[2], transparent_only=True)


def glass_panels(target: np.ndarray, neck_x: int, neck_y: int, direction: str) -> None:
    # Paneles pequeños autorados sobre la túnica existente; sólo reemplazan píxeles opacos.
    width = 5 if direction != "side" else 3
    for y in range(neck_y + 5, min(CELL, neck_y + 28)):
        rel_y = y - neck_y
        half = max(2, min(width + rel_y // 7, 9))
        for x in range(neck_x - half, neck_x + half + 1):
            if target[y, x, 3] == 0:
                continue
            if (x - neck_x) % 5 == 0 or rel_y in (8, 15, 22):
                target[y, x] = LEAD
                continue
            band = ((x - neck_x + 12) // 4 + rel_y // 7) % 3
            palette = (CYAN, PINK, AMBER)[band]
            target[y, x] = palette[2 if (x + y) % 4 == 0 else 1]


def decorate(atlas: np.ndarray, frame_info: dict[int, dict]) -> np.ndarray:
    out = atlas.copy()
    for index in range(COLS * ROWS):
        target = cell(out, index)
        info = frame_info.get(index) or {}
        neck_x = int(info.get("neckX", CELL // 2))
        neck_y = int(info.get("neckY", 55))
        direction = info.get("dir", "down")
        if index < 32:
            glass_panels(target, neck_x, neck_y, direction)
        side_sign = -1 if direction == "side" else 1
        compass(target, neck_x - 16 * side_sign, neck_y - 12)
        base_x = neck_x + (21 if direction != "side" else 17)
        base_y = neck_y - 8
        bob = (index % 4) - 1
        diamond(target, base_x, base_y + bob, CYAN)
        diamond(target, base_x + 7, base_y + 5 - bob, PINK)
        diamond(target, base_x + 13, base_y - 1 + (bob // 2), AMBER)
    return out


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    spec = json.loads((HERE / "spec.json").read_text(encoding="utf-8"))
    atlas, report = painter.assemble(spec)
    atlas = decorate(atlas, report["frameInfo"])
    OUT.mkdir(exist_ok=True)
    atlas_path = OUT / "atlas.png"
    Image.fromarray(atlas, "RGBA").save(atlas_path)
    painter.preview(atlas, OUT / "sheet.png")
    Image.fromarray(cell(atlas, 0), "RGBA").save(OUT / "preview.png")
    alpha = atlas[:, :, 3]
    result = {
        "status": ["NATIVE_SOURCE_CANDIDATE", "FIX_NOT_APPROVED", "NO_INTEGRAR"],
        "dimensions": list(Image.open(atlas_path).size),
        "frames": 36,
        "cell": [112, 112],
        "alpha_partial_pixels": int(((alpha > 0) & (alpha < 255)).sum()),
        "sha256": sha256(atlas_path),
        "runtime_installed": False,
    }
    (OUT / "report.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
