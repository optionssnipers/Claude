# Options Snipers News TV package (standard look for the daily news posts from Dec 5, 2026)
Setup: copy this folder to a work dir; `npm i playwright simple-icons` and symlink node_modules.
1. Copy make_data_example.py to make_data.py, replace every value with today's verified facts (same keys), run it to write data.js.
   Vary D["bg"] (style, pal, el, side, seed) each post. Chart points must be real market data; label the time range and as-of time.
2. `node render-broadcast.js <outPrefix>` writes <prefix>-1..5.png (feed, 2160x2700) and <prefix>-story-1..4.jpg (native 1080x1920).
   Any OVERFLOW or page error printed means shorten text and re-render. Open every image before posting.
Rules: Options Snipers News branding only (never write "OSU" in anything visible) (never another network's name, logo or copied design). Positive green, negative red.
Headline max 2 lines; timeline max 4 rows; 3 tiles, 3 Wasi's Wisdom rules, 3 questions. All words at a 3rd grade level. Last slide says "Follow for more".
Data keys: chart line color follows quote.chg (+ green, - red). Axis scales to any price; chart.prefix defaults to "$" (set "" for index points).
company.color = logo box color; company.logo = inline SVG (simple-icons, <title> removed) or short text such as
'<div style="font:900 34px RC">FED</div>' when no icon exists (never invent a logo). Tile colors follow the sign of the value.
Slide 3 data key is "take" {h, name, title, say, items:[[rule, one line]]}; his photo is logos/wasi.png.
Photo of Wasi (new one each post): pick a clear head-and-shoulders cutout from the Drive folder "Wasi Akin - Thumbnail Cutouts (Transparent PNG)" (id 1oV3Ces8cN_8IJqOUoLhUtK3pmIl15SJg) that is NOT in stories/photo-ledger.txt (last 15 posts). Skip previews, tiny faces and shots with animals or props.
Download it, run `python3 prep_photo.py <cutout.png>` (writes logos/wasi.png), open slide 3 to confirm his face shows well, and add a line "<date>-<slot>|<Drive file id>|<file name>" to stories/photo-ledger.txt.

