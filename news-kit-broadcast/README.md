# OSU News TV package (standard look for the daily news posts from Dec 5, 2026)
Setup: copy this folder to a work dir; `npm i playwright simple-icons` and symlink node_modules.
1. Copy make_data_example.py to make_data.py, replace every value with today's verified facts (same keys), run it to write data.js.
   Vary D["bg"] (style, pal, el, side, seed) each post. Chart points must be real market data; label the time range and as-of time.
2. `node render-broadcast.js <outPrefix>` writes <prefix>-1..5.png (feed, 2160x2700) and <prefix>-story-1..4.jpg (native 1080x1920).
   Any OVERFLOW or page error printed means shorten text and re-render. Open every image before posting.
Rules: OSU News branding only (never another network's name, logo or copied design). Positive green, negative red.
Headline max 2 lines; timeline max 4 rows; 3 tiles, 3 money cards, 3 questions. No "follow" wording.
