# AGENTS.md — Amazon Listing COSMO (Codex CLI)

This repo is a **self-contained skill** for generating / optimizing Amazon
listing copy (Title · Item Highlights · 5 Bullet Points · Description ·
Generic Keywords) using COSMO intent principles + Amazon V4 rules, then
exporting the result to a styled Excel file.

Codex (CLI) auto-loads this file on startup. Follow it for any task that
involves Amazon listings.

## What to do when asked to generate or optimize a listing

1. **Read the rules first** (do not skip):
   - `references/cosmo_listing_optimization.md` — COSMO user-intent principles.
   - `references/amazon_detail_page_rules_v4.md` — hard format limits.
   Apply both together; never satisfy one at the expense of the other.

2. **Gather inputs** from the user (or infer from a product URL / description):
   - `keywords` — must cover: search terms, function terms, parameter terms,
     scenario terms, audience terms.
   - `target_country` — default `US` (American English + imperial units).
     If missing and not inferable, ask.

3. **Write the listing copy** directly (Title, Item Highlights, 5 Bullet
   Points, Description as HTML, Generic Keywords), respecting the hard limits:
   - Title ≤ 75 chars · Item Highlights ≤ 125 chars
   - Bullets: exactly 5, 150–250 chars each
   - Generic Keywords ≤ 500 chars, each word once, lowercase, no prepositions

4. **Export to Excel** by running the CLI:
   ```bash
   python main.py \
     --title "..." \
     --highlights "..." \
     --description "<html>" \
     --bullets "BP1" "BP2" "BP3" "BP4" "BP5" \
     --keywords "..." \
     --output listing.xlsx
   ```
   (Requires `openpyxl`: `pip install -r requirements.txt`.)

5. **Report** the saved file path plus a short summary.

## Skills-style references (this repo's equivalent of a skill body)
- `SKILL.md` — the canonical task instructions for this skill.
- `scripts/write_to_excel.py` — importable Excel writer
  (`write_listing(data_dict, "listing.xlsx")`).
- `requirements.txt` — `openpyxl>=3.1`.

## Hard constraints
- Do not invent product specs that were not provided.
- No IP-infringing content unless the user supplies rights.
- No medical/therapeutic/safety claims; prefer soft language
  ("supports", "helps", "designed for", "suitable for").
- Localization: US → American English + imperial; UK → British;
  DE/FR/ES/IT → respective language.
