"""The 3AM Bounty Joke — a one-line comedy entry.

An AI agent stays up past midnight chasing a tiny bounty prize, and the
punchline is the bill it runs up while doing so — the hunt costs more
than the prize. The program writes the single joke line to entry.txt
inside the output directory.
"""

import os

JOKE = (
    "At 3am my bounty-hunting agent whispered, 'I found a $2 prize' "
    "\u2014 then billed me $40 in API calls to tell me about it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
