---
name: ig-grid
description: >-
  Creative-direct a big grid drop for @basikbitchez: one large image of Aaron
  blown up across 9 or 12 Instagram tiles, with a message built into the
  scene, Berlin and against the grain. Plans the concept, makes or picks the
  master image, cuts the tiles in posting order, writes every caption and alt
  text, and hands off to /ig-publish. Use when the user says "grid drop",
  "blow it up across the grid", "9 tiles", "12 tiles", "puzzle grid", "mosaic",
  "big image of me", or "be my creative director".
---

# ig-grid

One picture, split across the profile so a visitor sees a billboard. Each
tile also has to work alone, because in the feed people see one tile, not the
grid.

```
CONCEPT ──> MASTER IMAGE ──> CUT ──> CAPTIONS + ALT ──> APPROVAL ──> POST IN ORDER
                                                          (one yes for the drop,
                                                           shown tile by tile)
```

## Before anything

Read `creative-direction.md` in this folder. Its hard rules override
everything here. Then read `~/.claude/instagram/log.md` to see what the grid
looks like now.

## 1. Concept

Offer three concepts. Each:

```
DROP: <name>
Message:     <the line, split per tile: max 6 words per tile>
Against:     <the status quo it pokes at>
Photo:       <which real photo of Aaron, by filename>
World:       <main material + contrasting material + one optical move>
Words live:  <stencil / wheatpaste / tape / stamp / neon / receipt>
Tiles:       9 (3 rows) or 12 (4 rows)
Alone test:  <what tile 1 says on its own in the feed>
```

Recommend one. Aaron picks.

## 2. The master image

Start from what exists: the Drive folder "Aaron - Artistic Image Catalogue -
4 Dec 2026", subfolder "04 - Instagram tile packs" already holds tile packs
(zip files). Ask Aaron which pack he likes before making new work. Packs that
Aaron rejected are listed in that folder's `catalogue-readme.md`; never reuse
them.

If making new work:
- Size: 3240 x 4320 for 9 tiles at 3:4, 3240 x 5760 for 12. Smaller gets
  upscaled and goes soft; `slice.py` warns.
- Aaron's face and body: the real photo only, pasted at native scale,
  last. Generated set behind. Never a generated face.
- No tile seam through Aaron's eyes or mouth. Seams fall at x = 1080 and
  2160, and every 1440 px down.

## 3. Cut

```bash
python3 slice.py master.png --rows 4 --out drop-01/
```

Files come out numbered in **posting order**. post-01 is the bottom-right
tile and goes up first; the last file is the top-left tile. `preview.jpg`
shows the finished grid. Show Aaron the preview before anything else.

Grid facts to tell Aaron once:
- The profile grid shows 3:4 tiles, so tiles are cut 1080 x 1440. Check the
  first tile in the app after posting. If the grid crops it, re-cut the rest
  with `--ratio 4:5`.
- Pinned posts sit in front of the grid and push the picture out of line.
  Unpin before the drop, or plan around them.
- After the drop, post in threes to keep the picture lined up, or accept
  that the next single post breaks it.

## 4. Captions and alt text

For every tile:
- Caption: that tile's words, word for word (screen readers cannot read
  words in images), then one line of story. Run `/ig-caption`, then
  `/ig-human`. Max five CamelCase hashtags, only on the last tile.
- Alt text: Aaron, the material, the words. Added in the app after posting.
- AI label on: generated backgrounds count.

## 5. Approval and posting

Show the whole drop as one block:

```
DROP: <name> · 12 tiles · @basikbitchez
preview: drop-01/preview.jpg
 1  post-01_grid-r4c3.jpg  "<tile words>"  caption: "<first line>"
 ...
12  post-12_grid-r1c1.jpg  "<tile words>"  caption: "<first line>"
when: <start time, Australia/Sydney>, then every 2 minutes
PostZen free plan: this uses 12 of your 20 posts this month.

Reply "yes" to post all 12 in this order, or tell me what to change.
```

If PostZen is connected, `/ig-publish` sends them one at a time, in order,
checking each one really published before sending the next. A failed tile
stops the drop. Never skip a tile and carry on, because the picture breaks.

If PostZen is not connected, give Aaron the tiles in order with a caption
under each, ready to post by hand.

Log the drop in `~/.claude/instagram/log.md` as one line per tile.
