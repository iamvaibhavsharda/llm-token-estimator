"""llm-token-estimator

A fast, dependency-free *estimate* of how many tokens a piece of text will use
for large language models. This is NOT a real tokenizer (it does not call into
tiktoken or a model's BPE), it's a heuristic for quick budgeting and cost
guesses when you just need a ballpark.

For most English prose the heuristic lands within ~10-15% of real tokenizers,
which is good enough for "will this fit in the context window?" checks.
"""

import re

# Very rough USD prices per 1K tokens for a couple of well-known tiers.
# These are illustrative defaults; pass your own with estimate_cost().
DEFAULT_PRICES = {
    "input": 0.003,
    "output": 0.015,
}

_WORD_RE = re.compile(r"\w+|[^\w\s]")


def estimate_tokens(text):
    """Estimate the number of tokens in ``text``.

    Combines two cheap signals and averages them:
      * characters / 4   (the common rule of thumb)
      * words * 1.3       (words plus punctuation/subword overhead)
    """
    if not text:
        return 0

    char_estimate = len(text) / 4.0

    pieces = _WORD_RE.findall(text)
    word_estimate = len(pieces) * 1.3

    return max(1, round((char_estimate + word_estimate) / 2))


def estimate_cost(text, price_per_1k=None, kind="input"):
    """Estimate USD cost for ``text`` given a price per 1,000 tokens."""
    if price_per_1k is None:
        price_per_1k = DEFAULT_PRICES[kind]
    tokens = estimate_tokens(text)
    return round(tokens / 1000.0 * price_per_1k, 6)


def fits_in_context(text, context_window, reserve_for_output=0):
    """Return True if ``text`` (plus a reserved output budget) fits the window."""
    return estimate_tokens(text) + reserve_for_output <= context_window


def _main():
    import argparse
    import sys

    parser = argparse.ArgumentParser(
        description="Estimate LLM token count and cost for text."
    )
    parser.add_argument("file", nargs="?", help="File to read. Uses stdin if omitted.")
    parser.add_argument("--price", type=float, help="Price per 1K tokens for cost estimate.")
    args = parser.parse_args()

    source = open(args.file, encoding="utf-8") if args.file else sys.stdin
    with source as fh:
        text = fh.read()

    tokens = estimate_tokens(text)
    print(f"Characters: {len(text)}")
    print(f"Estimated tokens: {tokens}")
    if args.price is not None:
        print(f"Estimated cost: ${estimate_cost(text, args.price)}")


if __name__ == "__main__":
    _main()
