"""Draw click guidance onto the tutorial screenshots.

Reads the raw captures in docs/tutorial-shots/ (never modified) plus the
`<name>.boxes.json` files recorded during capture, and writes annotated WebP.

The tutorial itself lives in the GitHub wiki, so point this at a wiki clone to
write straight into the pages' images:

    TUTORIAL_SHOTS=<masters-dir> python annotate-tutorial-shots.py [shot-name ...]

Without a path it writes beside the masters. Re-run it any time the styling
changes; the masters mean the world never has to be re-shot.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
RAW = Path(os.environ.get("TUTORIAL_SHOTS", ROOT / "tutorial-shots"))

_arg = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") and (Path(sys.argv[1]).exists() and Path(sys.argv[1]).is_dir()) else None
IMAGES = (Path(_arg).expanduser().resolve() / "images") if _arg else RAW
if _arg:
    sys.argv.pop(1)

ACCENT = (255, 86, 48)      # badge fill and outline
ACCENT_EDGE = (120, 30, 10)  # badge rim
WHITE = (255, 255, 255)

# Which boxes get numbered, in reading order, per shot.
SPECS: dict[str, list[str]] = {
    "01-01-importers-footer": ["oggdude"],
    "02-01-actors-header": ["pcWizard", "hyperdrive"],
    "01-02-oggdude-importer": ["chooseFile", "loadFile", "selectAll", "deleteExisting", "startImport"],
    "04-02-group-manager": ["bulkXp"],
    "06-01-sheet-options": ["editMode"],
    "12-06-apply-parry": ["toggle", "supreme"],
    "09-06-optional-buffs-dialog": ["buffTick"],
    "09-07-roll-options-card": ["twoWeapons", "gunsBlazing", "footer", "foldTab"],
    "09-08-roll-options-chat": ["line"],
    "16-01-optional-buffs-classic": ["addBuff", "buffName", "addRow"],
    "16-02-optional-buffs-codex": ["addBuff", "buffName", "addRow"],
    "16-03-carried-toggle": ["carried"],
    "16-04-roll-option-links": ["link", "open", "drop"],
}


def font(size: int) -> ImageFont.FreeTypeFont:
    for name in ("segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def annotate(name: str) -> None:
    raw = RAW / f"{name}.png"
    boxes_path = RAW / f"{name}.boxes.json"
    if not raw.exists() or not boxes_path.exists():
        print(f"skip {name}: no raw image or boxes")
        return

    image = Image.open(raw).convert("RGBA")
    boxes = json.loads(boxes_path.read_text(encoding="utf-8"))
    container = boxes.get("_container", {})
    # The capture runs at a device pixel ratio above 1, so CSS boxes need scaling.
    scale = image.width / container["w"] if container.get("w") else 1.0

    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    radius = max(14, int(13 * scale))
    label_font = font(int(radius * 1.35))

    for number, key in enumerate(SPECS[name], start=1):
        box = boxes.get(key)
        if not box:
            print(f"  {name}: no box for {key}")
            continue
        x0, y0 = box["x"] * scale, box["y"] * scale
        x1, y1 = x0 + box["w"] * scale, y0 + box["h"] * scale
        pad = 3 * scale
        draw.rounded_rectangle(
            [x0 - pad, y0 - pad, x1 + pad, y1 + pad],
            radius=6 * scale,
            outline=ACCENT,
            width=max(2, int(2.5 * scale)),
        )

        # Badge on the highlight's top-left corner, so it never covers the
        # neighbouring control. Nudged inwards when the corner is off-image.
        cx, cy = x0 - pad, y0 - pad
        cx = min(max(cx, radius + 1), image.width - radius - 1)
        cy = min(max(cy, radius + 1), image.height - radius - 1)
        draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=ACCENT, outline=ACCENT_EDGE, width=2)
        draw.text((cx, cy), str(number), font=label_font, fill=WHITE, anchor="mm")

    out = Image.alpha_composite(image, overlay).convert("RGB")
    # The published copies are WebP: same pixels, a fraction of the bytes.
    out.save(IMAGES / f"{name}.webp", "WEBP", quality=82, method=6)
    print(f"annotated {name} ({len(SPECS[name])} marks)")


def main() -> None:
    wanted = sys.argv[1:] or list(SPECS)
    for name in wanted:
        if name not in SPECS:
            print(f"skip {name}: no spec")
            continue
        annotate(name)


if __name__ == "__main__":
    main()
