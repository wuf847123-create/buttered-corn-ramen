"""One-line ramen recipe for the make.fun bounty.

Final pick after cross-judging: Muse drafted 20 candidates, then
GPT-6.3 Astra (ChatGPT Work mode) produced 20 of its own and
cross-judged Muse's top 10. Its fused winner was butter-browned
corn used two ways -- half mashed into the chicken-stock broth,
half kept whole as the topping -- with miso stirred in off the
heat as the tare. This revision keeps that structure and spends
the spare characters on scallions, so the topping reads as a
finished bowl rather than corn alone. 196 characters, under the
200-character cap; broth, noodles with cook time, tare, toppings
and the trick are all named in one line.
"""

import os
from pathlib import Path

LINE = (
    "Brown 1/2 cup canned corn in 1 tbsp butter 4 min, reserve "
    "half, mash rest, add 400ml chicken stock, boil 100g fresh "
    "ramen 2 min, stir in 1 tbsp miso off heat, top with "
    "reserved corn and scallions."
)

MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"
EXPECTED_CHARS = 196


def check_line(line: str) -> None:
    """Guard the bounty rules: one plain line, 1-200 characters."""
    assert "\n" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have outer whitespace"
    assert len(line) == EXPECTED_CHARS, (
        f"expected {EXPECTED_CHARS} characters, got {len(line)}"
    )
    assert 1 <= len(line) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    # The brief names five required parts; fail loudly if an edit
    # ever drops one of them.
    for part in ("chicken stock", "fresh ramen 2 min", "miso",
                 "reserved corn", "mash rest"):
        assert part in line, f"missing required part: {part}"


def main() -> None:
    check_line(LINE)
    print(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_NAME
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read the file back and verify it matches byte for byte.
    written = target.read_text(encoding="utf-8")
    assert written == LINE + "\n", "written entry does not match LINE"
    raw = target.read_bytes()
    assert raw == (LINE + "\n").encode("utf-8"), "entry.txt bytes differ"
    print(f"Wrote {target} ({len(raw)} bytes, verified identical)")


if __name__ == "__main__":
    main()
