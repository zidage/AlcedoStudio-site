# Instructions for agents

The README describes the layout, the build, and the release steps. Follow it. The rules
below are design and copy bans from the maintainer. They apply to every page, every
string in `copy/en.md` and `copy/zh-CN.md`, and the generated text files.

## Design bans

1. **No badges or pills.** No small bordered or filled labels, chips, or tags, such as a
   "Stable" or "Preview" badge. Write the word as text instead, for example in the
   heading: "Alcedo Studio 0.3.7 稳定版". Exception: the maintainer explicitly approves
   a specific badge.
2. **No "·".** Do not use the middle dot as a separator, in copy or in markup. Separate
   links with CSS spacing (for example `a + a { margin-left: ... }`).
3. **No descriptive copy.** Do not add intro lines, subtitles, summaries under headings,
   taglines, or other text that only describes. Add text only when the reader needs it
   to act, for example a requirement, a warning, or a limit. When in doubt, leave it out.
4. **No gold.** No gold, amber, or yellow color schemes or accents. Exception: the
   maintainer explicitly approves it.

Decided in the same review: no gradients, and every download button uses the one blue
primary button style (`.action--primary`). Do not mark sections or release channels
with their own colors.

## Copy rules

5. Sentences may have no subject. "Download the model in Settings > AI Models." is fine.
   - Do not use "stay" as a verb ("0.3.7 stays the stable version", "the grain scale
     stays the same"). Say it another way: "0.3.7 is still the stable version", "the
     grain scale does not change".
   - No em dash (—).
   - Do not make features the subject that does the work. Write "Organize the library
     with nested collections, star ratings, and edit marks.", not "Nested collections,
     star ratings, and edit marks organize the library."

## Before you finish

- Edit `copy/*.md`, then run `python scripts/build_pages.py`. Do not edit the generated
  pages in `site/` by hand.
- `copy/*.md`, `scripts/*.py`, `src/worker.js`, `wrangler.jsonc`, and `README.md` use
  CRLF line endings. Keep them CRLF.
- Run `npm run verify` and `npm test`.
