# amazon-listing-cosmo (Codex / CLI edition)

Generate or optimize **Amazon listing copy** (Title · Item Highlights · 5 Bullet
Points · Description · Generic Keywords) using COSMO listing-optimization
principles and Amazon detail page rules **V4 (2026-06-12)**, then export the
result to a styled Excel file.

This edition is platform-agnostic: any coding agent or shell that can read
Markdown context and run Python can use it — e.g. **OpenAI Codex**, GitHub
Copilot, a local agent, or a plain `python` call.

## Features
- Follows COSMO intent principles (optimize for *user intent*, not just attributes).
- Enforces Amazon V4 hard limits: Title ≤75 chars, Item Highlights ≤125,
  Bullets 150–250 chars ×5, Generic Keywords ≤500.
- Outputs a styled `.xlsx` (blue header, wrapped cells, frozen header row).
- Pure-Python, only one dependency (`openpyxl`).

## Project structure
```
.
├── SKILL.md                      # task instructions for the coding agent
├── main.py                       # CLI entrypoint
├── requirements.txt             # openpyxl
├── scripts/
│   └── write_to_excel.py         # Excel writer (importable + CLI)
└── references/
    ├── cosmo_listing_optimization.md   # COSMO intent knowledge
    └── amazon_detail_page_rules_v4.md  # Amazon V4 format rules
```

## Install
```bash
python -m venv .venv && source .venv/bin/activate   # or: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage
```bash
python main.py \
  --title "iBorn 3-Hook Deck Railing Bird Feeder Hanger, 360 Swivel, 26.7 Inch" \
  --highlights "Rustproof Metal, No-Drill Clamp Mount, for Hummingbird Suet Feeders, Balcony Patio, Tool-Free" \
  --description "<p style=\"text-align: justify;\"><strong>...</strong></p>" \
  --bullets "BP1" "BP2" "BP3" "BP4" "BP5" \
  --keywords "bird feeder hook deck railing hanger outdoor balcony patio" \
  --output listing.xlsx
```

Or import the writer directly:
```python
from scripts.write_to_excel import write_listing
write_listing(data_dict, "listing.xlsx")
```

## Using with OpenAI Codex
1. Put this folder in a git repo / working directory.
2. Hand Codex the task, e.g.:
   > Follow `SKILL.md`. Read `references/`. Generate a US-market listing for
   > a deck-railing hummingbird feeder hook, then run `python main.py ...`
   > to save `listing.xlsx`.
3. Codex reads the references for the rules and runs `main.py` / the writer
   to produce the spreadsheet.

## Notes
- Do not invent product specs that were not provided.
- No IP-infringing content unless you supply rights to use it.
- Localization: US → American English + imperial units; UK → British;
  DE → German; FR → French; ES → Spanish; IT → Italian.
