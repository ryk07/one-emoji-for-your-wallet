"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the low-battery sign.

The wallet is not rich, not dead, not crying -- it is simply drained.
Like a phone at 1% that is still somehow on, still checking the chart.
"""

from pathlib import Path


EMOJI = "\U0001faab"  # LOW BATTERY: the wallet, drained to 1% and still checking the chart.


def main() -> None:
    # Exactly one emoji, nothing else: one code point, no words, no newline.
    assert len(EMOJI) == 1 and EMOJI.strip() == EMOJI and len(EMOJI.encode("utf-8")) <= 280
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EMOJI, encoding="utf-8")


if __name__ == "__main__":
    main()
