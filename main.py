"""Perfect iced matcha latte recipe entry.

Writes the recipe to /output/entry.txt, falling back to a file
beside this script when /output is not available.
"""

from pathlib import Path

ENTRY = """Perfect Iced Matcha Latte

Whisk 4 g ceremonial matcha with 50 g water at 75°C until smooth and foamy, no lumps.
Fill a glass with 100 g ice. Pour in 150 g cold milk and 10 g honey or sugar syrup; stir once.
Slowly pour matcha over the milk for clean green and white layers. Serve at once, stir before drinking.
Tip: keep water at 75°C, hotter water makes matcha bitter; 4 g matcha to 200 g liquid gives a strong, balanced latte."""


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry length {len(text)} outside 1..500")

    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
