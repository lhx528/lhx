"""CLI entrypoint for the Amazon Listing COSMO skill (Codex / generic edition).

Usage:
  python main.py \
    --title "iBorn 3-Hook Deck Railing Bird Feeder Hanger, 360 Swivel, 26.7 Inch" \
    --highlights "Rustproof Metal, No-Drill Clamp Mount, for Hummingbird Suet Feeders, Balcony Patio, Tool-Free" \
    --description "<p style=\"text-align: justify;\"><strong>...</strong></p>" \
    --bullets "BP1" "BP2" "BP3" "BP4" "BP5" \
    --keywords "bird feeder hook deck railing hanger ..." \
    --output listing.xlsx

The Excel writer lives in scripts/write_to_excel.py (openpyxl).
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "scripts"))
from write_to_excel import write_listing  # noqa: E402


def main() -> None:
    p = argparse.ArgumentParser(description="Generate an Amazon listing Excel file.")
    p.add_argument("--title", required=True, help="Product title (<=75 chars)")
    p.add_argument("--highlights", required=True, help="Item highlights (<=125 chars)")
    p.add_argument("--description", required=True, help="HTML description")
    p.add_argument(
        "--bullets",
        required=True,
        nargs=5,
        metavar="BULLET",
        help="Exactly 5 bullet point strings (150-250 chars each)",
    )
    p.add_argument("--keywords", required=True, help="Generic keywords (<=500 chars)")
    p.add_argument("--output", "-o", default="listing.xlsx", help="Output xlsx path")
    args = p.parse_args()

    data = {
        "title": args.title,
        "item_highlights": args.highlights,
        "description": args.description,
        "bullet_points": list(args.bullets),
        "generic_keywords": args.keywords,
    }

    write_listing(data, args.output)
    print("SAVED:", args.output)


if __name__ == "__main__":
    main()
