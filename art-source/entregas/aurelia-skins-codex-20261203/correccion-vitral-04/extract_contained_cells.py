#!/usr/bin/env python3
"""Extrae las ocho poses Vitral sin reescalar ni filtrar el RGBA generado."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source-sheet.png"
OUT = ROOT / "cells-clean"
CELL_SIZE = 443
MIN_COMPONENT_AREA = 50
MIN_MARGIN_PERCENT = 12


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    image = Image.open(SOURCE).convert("RGBA")
    rgba = np.array(image)
    alpha = rgba[:, :, 3]
    labels, count = ndimage.label(alpha > 8, np.ones((3, 3)))
    objects = ndimage.find_objects(labels)
    components = []

    for component_id, bounds in enumerate(objects, 1):
        if bounds is None:
            continue
        area = int((labels[bounds] == component_id).sum())
        if area < MIN_COMPONENT_AREA:
            continue
        ys, xs = bounds
        components.append(
            {
                "id": component_id,
                "area": area,
                "cx": (xs.start + xs.stop - 1) / 2,
                "cy": (ys.start + ys.stop - 1) / 2,
            }
        )

    dominant = sorted(components, key=lambda item: item["area"], reverse=True)[:8]
    rows = [
        sorted([item for item in dominant if item["cy"] < CELL_SIZE], key=lambda item: item["cx"]),
        sorted([item for item in dominant if item["cy"] >= CELL_SIZE], key=lambda item: item["cx"]),
    ]
    if [len(row) for row in rows] != [4, 4]:
        raise RuntimeError("La hoja no contiene cuatro poses dominantes por fila")

    assigned = [[] for _ in range(8)]
    for component in components:
        row = 0 if component["cy"] < CELL_SIZE else 1
        column = min(range(4), key=lambda index: abs(component["cx"] - rows[row][index]["cx"]))
        assigned[row * 4 + column].append(component)

    OUT.mkdir(exist_ok=True)
    report = []
    for offset, group in enumerate(assigned):
        mask = np.isin(labels, [item["id"] for item in group])
        ys, xs = np.where(mask)
        x0, x1 = int(xs.min()), int(xs.max() + 1)
        y0, y1 = int(ys.min()), int(ys.max() + 1)
        crop = rgba[y0:y1, x0:x1].copy()
        crop[~mask[y0:y1, x0:x1]] = 0

        canvas = np.zeros((CELL_SIZE, CELL_SIZE, 4), dtype=np.uint8)
        height, width = crop.shape[:2]
        dx, dy = (CELL_SIZE - width) // 2, (CELL_SIZE - height) // 2
        canvas[dy : dy + height, dx : dx + width] = crop

        action = f"cast-{offset}" if offset < 4 else f"ultimate-{offset - 4}"
        output = OUT / f"{24 + offset:02d}-{action}.png"
        Image.fromarray(canvas, "RGBA").save(output)
        output_alpha = canvas[:, :, 3]
        out_y, out_x = np.where(output_alpha > 0)
        bbox = [int(out_x.min()), int(out_y.min()), int(out_x.max() + 1), int(out_y.max() + 1)]
        margins = [bbox[0], bbox[1], CELL_SIZE - bbox[2], CELL_SIZE - bbox[3]]
        report.append(
            {
                "index": 24 + offset,
                "file": str(output.relative_to(ROOT)),
                "component_count": len(group),
                "source_bbox": [x0, y0, x1, y1],
                "bbox": bbox,
                "margins_px": margins,
                "min_margin_pct": round(min(margins) / CELL_SIZE * 100, 2),
                "touches_edge": any(value == 0 for value in margins),
                "sha256": sha256(output),
            }
        )

    result = {
        "method": (
            "connected-component cleanup; preserves original RGBA pixels; removes isolated "
            "fragments <50 alpha-connected pixels; centers without scaling or filtering"
        ),
        "source_sheet_sha256": sha256(SOURCE),
        "cells": report,
        "gate": {
            "required_min_margin_pct": MIN_MARGIN_PERCENT,
            "pass_count": sum(item["min_margin_pct"] >= MIN_MARGIN_PERCENT for item in report),
        },
    }
    (ROOT / "SCAN_CLEAN.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if result["gate"]["pass_count"] != 8:
        raise SystemExit("FAIL: una o más poses no cumplen el margen mínimo")


if __name__ == "__main__":
    main()
