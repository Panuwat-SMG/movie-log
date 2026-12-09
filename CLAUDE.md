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

- Poster: Wikipedia summary API image for the film page → resize to **max 400px wide JPEG**.
- People photos: Wikipedia summary image of the person → **max 240px wide JPEG**.
- **Look at every image (Read tool) before uploading** — confirm it is the right film/person, not a logo or wrong page.
- No poster found → use the image the user sent.
- Upload with `upload_asset`, **max 10 files per call**. Use the returned `opaque_id` as `img`.
- Person with no usable photo: still create the people doc only if the page needs it; otherwise skip and mention it in the report.
- Keep downloads in the scratchpad, one fresh dir per batch; run scripts with `python3 -I`.

## db_write limits

- Max **50 ops per call**; wait **2 s** between calls; one call at a time.
- New doc: `set` without `ifVersion`. Existing doc: needs `ifVersion`.

## Scripts (`scripts/`)

```bash
python3 scripts/pid.py "Florence Pugh" "Ari Aster"          # pid per name (self-tests first)
python3 scripts/wiki.py search "Midsommar 2019 film"         # find page titles
python3 scripts/wiki.py summary "Midsommar (film)"           # description/extract/thumbnail
python3 scripts/wiki.py image "Midsommar (film)" out.raw     # download image (retries 429/5xx)
python3 scripts/resize.py out.raw poster.jpg 400             # 240 for people
```

## Workflow (when the user sends a movie name or screenshot + score)

1. Identify the title (screenshot → read it; ambiguous → `wiki.py search`, check year/description).
2. Fill all fields from the Wikipedia summary/extract (+ own knowledge for Thai title, country, genres, cast ≤5).
   Check whether `titles/<id>` already exists (`db_query` where `t` ==, or `db_get`).
3. `db_query` `people` → list of existing names; compute pids for the new directors + cast.
4. Download poster + new people photos, resize, **look at each**, `upload_asset` (≤10/call).
5. `db_write`: `people/<pid>` for new names, then `titles/<id>` (≤50 ops/call, 2 s gap).
6. Verify with `db_query` (title doc + people docs exist, `img` set).
7. Report in Thai: title, year, score, genres, cast added/skipped, anything missing.

Do not add any title unless the user asks.
