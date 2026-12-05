#!/usr/bin/env python3
"""Cut one big image into an Instagram grid drop.

    python3 slice.py master.png --rows 4 --out drop-01/
    python3 slice.py master.png --rows 3 --ratio 4:5 --out drop-01/

Instagram's profile grid is 3 columns. Newest post sits top-left, so tiles
must be posted bottom-right first. Files are numbered in POSTING order:
post-01 goes up first, post-12 last. preview.jpg shows the finished grid.
"""
import argparse
import os
import sys

from PIL import Image, ImageDraw

COLS = 3
TILE_W = 1080


def parse_ratio(text):
    w, h = text.split(":")
    return int(w), int(h)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("image")
    ap.add_argument("--rows", type=int, choices=(1, 2, 3, 4), required=True,
                    help="3 rows = 9 tiles, 4 rows = 12 tiles")
    ap.add_argument("--ratio", default="3:4",
                    help="tile shape. 3:4 matches the current profile grid (default)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--quality", type=int, default=92)
    a = ap.parse_args()

    rw, rh = parse_ratio(a.ratio)
    tile_h = round(TILE_W * rh / rw)
    grid_w, grid_h = TILE_W * COLS, tile_h * a.rows

    src = Image.open(a.image).convert("RGB")
    sw, sh = src.size
    # cover-fit, centred: scale so the grid is fully covered, then crop.
    scale = max(grid_w / sw, grid_h / sh)
    if scale > 1.0:
        print(f"WARN  source {sw}x{sh} is upscaled {scale:.2f}x to {grid_w}x{grid_h}. "
              f"Expect softness. Supply at least {grid_w}x{grid_h}.", file=sys.stderr)
    big = src.resize((round(sw * scale), round(sh * scale)), Image.LANCZOS)
    left = (big.width - grid_w) // 2
    top = (big.height - grid_h) // 2
    canvas = big.crop((left, top, left + grid_w, top + grid_h))
    cropped_x = big.width - grid_w
    cropped_y = big.height - grid_h

    os.makedirs(a.out, exist_ok=True)
    n = COLS * a.rows
    rows_out = []
    for r in range(a.rows):
        for c in range(COLS):
            grid_pos = r * COLS + c + 1          # 1 = top-left
            post_no = n - grid_pos + 1           # bottom-right is posted first
            box = (c * TILE_W, r * tile_h, (c + 1) * TILE_W, (r + 1) * tile_h)
            name = f"post-{post_no:02d}_grid-r{r + 1}c{c + 1}.jpg"
            canvas.crop(box).save(os.path.join(a.out, name), "JPEG",
                                  quality=a.quality, optimize=True)
            rows_out.append((post_no, name))

    # preview with 6 px gutters, like the app
    g = 6
    pw = TILE_W // 3
    ph = tile_h // 3
    prev = Image.new("RGB", (COLS * pw + (COLS - 1) * g, a.rows * ph + (a.rows - 1) * g), "white")
    small = canvas.resize((COLS * pw, a.rows * ph), Image.LANCZOS)
    for r in range(a.rows):
        for c in range(COLS):
            prev.paste(small.crop((c * pw, r * ph, (c + 1) * pw, (r + 1) * ph)),
                       (c * (pw + g), r * (ph + g)))
    prev.save(os.path.join(a.out, "preview.jpg"), "JPEG", quality=88)

    print(f"GRID DROP  {n} tiles  {TILE_W}x{tile_h} each ({a.ratio})  from {sw}x{sh}")
    print(f"cropped off: {cropped_x}px width, {cropped_y}px height (centred)")
    print("POST IN THIS ORDER (first to last):")
    for post_no, name in sorted(rows_out):
        print(f"  {post_no:2d}  {name}")
    print(f"preview: {os.path.join(a.out, 'preview.jpg')}")


if __name__ == "__main__":
    main()
