# Amazon Listing COSMO (Codex Edition)

Generate or optimize Amazon listing copy using COSMO listing optimization
principles and Amazon detail page rules (V4 2026-06-12), then save the
results to an Excel file.

This edition is platform-agnostic: it runs inside any coding agent or
CI that can read Markdown context and execute Python (e.g. OpenAI Codex,
GitHub Copilot, a local agent, or a plain `python` call).

## Knowledge Base (read both before writing)
- `references/cosmo_listing_optimization.md` — COSMO intent principles:
  user intent over attributes, search-buy semantic chain, high-value
  relation types (function / scenario / audience / season / location /
  body part / complementary / interest), 5 quality standards, and the
  final checklist.
- `references/amazon_detail_page_rules_v4.md` — hard format rules:
  Title (75 char), Item Highlights (125 char), Bullet Points
  (BENEFIT-CAPS pattern, 150-250 char), Description (5-part HTML),
  Generic Keywords (500 char).

Apply COSMO intent principles together with Amazon's hard format rules.
Do not satisfy one at the expense of the other.

## Workflow
1. Gather inputs:
   - `keywords` — must cover: search terms, function terms, parameter
     terms, scenario terms, audience terms.
   - `target_country` — default `US` (American English + imperial units).
   If either is missing, ask the user (or infer from product info /
   a provided product URL) before writing.
2. Confirm the keyword set covers all five categories above.
3. Generate the listing copy directly. Do not over-explain the process.
4. Save to Excel:
   - Preferred: `python main.py --title "..." --highlights "..." \
       --description "<html>" --bullets "b1" "b2" "b3" "b4" "b5" \
       --keywords "..." --output listing.xlsx`
   - Or import: `from scripts.write_to_excel import write_listing`
5. Report the saved file path plus a short summary.

## Output sections (in this order)
```
Title:
Item Highlights:
Bullet Points:
1.
2.
3.
4.
5.
Description:
Generic Keywords:
```
Use `Generic Keywords` as the visible label unless the user asks for
`generic_keywords`.

## Hard Format Constraints (quick reference)
- **Title**: ≤ 75 chars (incl. spaces). Same word ≤ 2× (prepositions /
  articles / conjunctions exempt). No `! $ ? _ { } ^ ¬ ¦`. Title-case
  every word except prepositions/conjunctions/articles. Use digits,
  abbreviate units (cm, oz, in, kg). Include product type, key
  features, scenario/audience, key specs.
- **Item Highlights**: ≤ 125 chars. Comma-separated phrases, not full
  sentences. Do not repeat title content.
- **Bullet Points**: Exactly 5. Pattern
  `BENEFIT IN CAPS: explanation with features/params/scenarios`.
  150-250 chars each (English). Cover intent, capability, scenario,
  audience, differentiating attributes.
- **Description**: 5 parts — (1) problem solved + benefit, (2) feature/
  parameter support, (3) target users/scenarios, (4) specs,
  (5) package contents. Output as HTML with
  `<p style="text-align: justify;">`, `<strong>`, `<ul>/<li>`.
  Use `&amp;` for ampersands. Do not invent unprovided specs.
- **Generic Keywords**: ≤ 500 chars. Each word once, no repetition, no
  prepositions/filler, no commas/semicolons. Lowercase. Drop duplicate
  singular/plural variants. No brand/competitor/ASIN/false claims.

## Localization
- US → American English + imperial units. UK → British English.
  DE → German. FR → French. ES → Spanish. IT → Italian.
- No IP-infringing content (brand/character/celebrity/patent/competitor)
  unless the user supplies clear rights.
- Avoid medical/therapeutic/safety claims; prefer soft language
  ("supports", "helps", "designed for", "suitable for").
