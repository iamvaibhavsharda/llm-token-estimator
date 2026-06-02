# llm-token-estimator

A fast, zero-dependency Python helper that **estimates** how many tokens a piece
of text will use for large language models — handy for prompt budgeting and rough
cost guesses.

> ⚠️ This is a heuristic, not a real tokenizer. It does not run BPE or call
> `tiktoken`. For English prose it's usually within ~10–15% of the real count,
> which is plenty for "will this fit in the context window?" checks. If you need
> exact counts, use the official tokenizer for your model.

## Use as a library

```python
from token_estimator import estimate_tokens, estimate_cost, fits_in_context

estimate_tokens("Hello, world! This is a quick test.")   # -> ~9

# Rough cost in USD given a price per 1,000 tokens
estimate_cost(open("prompt.txt").read(), price_per_1k=0.003)

# Will it fit, leaving room for a 1,000-token answer?
fits_in_context(long_text, context_window=8000, reserve_for_output=1000)
```

## Use from the command line

```bash
python token_estimator.py prompt.txt
python token_estimator.py prompt.txt --price 0.003
cat prompt.txt | python token_estimator.py
```

## Output

```
Characters: 1240
Estimated tokens: 305
Estimated cost: $0.000915
```

## License

MIT
