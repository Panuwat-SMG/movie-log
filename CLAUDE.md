# movie-log — คลังหนังของออฟ

This repo exists to add titles to the artifact **"คลังหนังของออฟ"**.

- Artifact: https://claude.ai/artifact/G7Ht6FJLKouqMgN4JToBw6
- slug: `7a59f21b-1256-4f4b-af90-3705841c6459`
- **Private.** Never pass `shared_live`, never change its sharing.
- Always reply to the user in **Thai**.

## Tools

claude-artifacts MCP: `db_query`, `db_get`, `db_write`, `upload_asset` (deferred — load with
ToolSearch `select:mcp__claude-artifacts__db_query,mcp__claude-artifacts__db_write,mcp__claude-artifacts__upload_asset`).

Network: the cloud environment **movie-log** allows `en.wikipedia.org` and `upload.wikimedia.org`.
If a fetch gets a proxy 403 (`CONNECT tunnel failed`), the session is on the wrong environment.

## Database

### `titles/<id>`
id = slug of title + year, e.g. `midsommar-2019`, `14-no-yoru-2016` (lowercase, ascii, `-`).

| field | meaning |
|---|---|
| `t` | original/English title |
| `th` | Thai title, or `""` |
| `ty` | `"หนัง"` \| `"ซีรีส์"` \| `"อนิเมะ"` |
| `y` | year (number), `0` if unknown |
| `c` | country in Thai (อเมริกา, ญี่ปุ่น, เกาหลีใต้, ไทย, อังกฤษ, ...) |
| `g` | genres[] in Thai, only from: แอ็กชัน ตลก สยองขวัญ ระทึกขวัญ ดราม่า ไซไฟ แฟนตาซี ผจญภัย อาชญากรรม |
| `dr` | directors[] |
| `a` | main cast[], up to 5 |
| `r` | score 1–10 (from the user) |
| `date` | `YYYY-MM-DD` watched; today if not given |
| `note` | `""` unless given |
| `img` | poster asset `opaque_id` (from `upload_asset`) |
| `at` | `Date.now()` ms at write time |
| `st` | `"d"` done \| `"w"` watching |
| `sn` | seasons `[{n, e}]` (season no., episode count) for ซีรีส์/อนิเมะ, else `[]` |
| `pg` | progress `{s, e}`; films: `{s:1, e:0}` |

### `people/<pid>`
`{n: name, img: assetId}` — one per director/cast member.

- Run `db_query` on `people` first, and **skip names that already exist**.
- A doc that already exists needs `ifVersion` (from the query) on any write.
- `pid` must match this JS exactly (implemented in `scripts/pid.py`):
  ```js
  n=>{let a=0,b=7;for(const ch of String(n)){const v=ch.codePointAt(0);a=(a*31+v)>>>0;b=(b*131+v)>>>0}return 'p'+a.toString(36)+b.toString(36)}
  ```
  Test: `pid("Mark Wahlberg") = p1axrw1llpltwa`, `pid("Jack Reynor") = p12ahaz053uqxt`.

## Images

**Store images inline, NOT as `/_blob/` asset ids.** The Claude mobile app cannot load uploaded
files (`/_blob/<id>`) or bundled files (`covers/x.jpg`) — only `data:image/jpeg;base64,...` in the
doc itself shows on the phone (tested 2026-12-09). So `img` = a data URL.

- Poster: Wikipedia summary API image of the film page → **160px wide, JPEG q55** (~10–12 KB base64).
- **People photos: do NOT fetch them** (user's choice, 2026-12-10: too slow, Wikimedia rate-limits).
  New directors/cast are created as `{n, img: ""}`; the user adds photos in the page (it stores them inline).
  Only if the user asks for a photo: Wikipedia image → 120×120 centre/top crop, JPEG q55.
- No poster found → use the image the user sent.
- **Posters the user sends** (one or many): inline them too, never `upload_asset` + computer migration
  (user, 2026-12-10: they won't open a computer). Make each 140px wide, JPEG q50 (~7–9 KB base64), and
  write it with the chunked method below (~2500–3000-char chunks, 3 calls per poster). For a batch,
  create all title docs first with `img: ""`, then fill posters one by one, verifying in pairs.
- **Look at every image (Read tool) before writing it.**
- Make the data URL with `python3 scripts/inline.py <in> poster|person` (prints base64 to a .b64 file + sha).
- **Copying base64 by hand is error-prone** (long or repetitive strings get garbled). Write it in pieces:
  1. `db_write` set/update with `img` = `data:image/jpeg;base64,` + first ~1500 chars + `@@END@@`
  2. for each next ~1500-char chunk: `db_str_replace` field `img`, old `@@END@@` → chunk + `@@END@@`
     (last chunk: without the marker). Print chunks with `B=$(cat x.b64); echo "${B:0:1500}"` etc.
  3. `db_query` as_file → `scripts/inline.py --check <file> <id> <x.b64>`; on MISMATCH run
     `scripts/b64fix.py <file> <id> <x.b64>` and apply each pair with `db_str_replace`, then check again.
  Person photos (~4 KB) can go in one write, then check/fix the same way.
- Optional backup: also `upload_asset` the full-size file (≤10 per call); record nothing in the DB.
- Person with no usable photo: create `{n, img: ""}`, mention it in the report.
- Keep downloads in the scratchpad, one fresh dir per batch; run scripts with `python3 -I`.

The page also has a one-off migration: when opened where `/_blob/` loads (computer), it converts any
remaining 32-hex `img` (titles + people) into inline data. Original asset ids are in `backup/`.

## Wikipedia fetching

- `wiki.py image` uses the pageimages API thumbnail and rewrites `thumb.wikimedia.org` → `upload.wikimedia.org`
  (only the latter is on the environment allowlist).
- Wikimedia rate-limits this container (HTTP 429, sometimes "robot policy"). Space requests ~20–40 s apart;
  if a person photo still fails, create `{n, img: ""}` and say so; the user can add a photo later.

## db_write limits

- Max **50 ops per call**; wait **2 s** between calls; one call at a time.
- New doc: `set` without `ifVersion`. Existing doc: needs `ifVersion`.

## Scripts (`scripts/`)

```bash
python3 scripts/pid.py "Florence Pugh" "Ari Aster"          # pid per name (self-tests first)
python3 scripts/wiki.py search "Midsommar 2019 film"         # find page titles
python3 scripts/wiki.py summary "Midsommar (film)"           # description/extract/thumbnail
python3 scripts/wiki.py image "Midsommar (film)" out.raw     # download image (retries 429/5xx)
python3 scripts/resize.py out.raw poster.jpg 400             # full-size copy (optional upload)
python3 scripts/inline.py out.raw poster                      # -> out.poster.jpg + out.poster.b64 (data URL body)
python3 scripts/inline.py --check <query.txt> <doc-id> <file.b64>  # verify what the DB stored
```

## Workflow (when the user sends a movie name or screenshot + score)

1. Identify the title (screenshot → read it; ambiguous → `wiki.py search`, check year/description).
2. Fill all fields from the Wikipedia summary/extract (+ own knowledge for Thai title, country, genres, cast ≤5).
   Check whether `titles/<id>` already exists (`db_query` where `t` ==, or `db_get`).
3. `db_query` `people` → list of existing names; compute pids for the new directors + cast.
4. Download the poster only, make the inline JPEG (`scripts/inline.py`), **look at it**. No people photos.
5. `db_write`: `titles/<id>` (first poster chunk) + `people/<pid>` `{n, img: ""}` for new names in one call; then the poster chunks.
6. Verify with `db_query` as_file: docs exist and each stored base64 matches its `.b64` file.
7. Report in Thai: title, year, score, genres, cast added/skipped, anything missing.

Do not add any title unless the user asks.
