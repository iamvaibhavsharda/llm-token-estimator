from token_estimator import estimate_tokens, estimate_cost, fits_in_context


def test_empty_is_zero():
    assert estimate_tokens("") == 0


def test_short_text_is_small():
    n = estimate_tokens("Hello, world!")
    assert 1 <= n <= 10


def test_longer_text_is_bigger():
    short = estimate_tokens("one two three")
    long = estimate_tokens("one two three " * 50)
    assert long > short


def test_cost_scales_with_length():
    cheap = estimate_cost("hi", price_per_1k=0.003)
    pricey = estimate_cost("hi " * 1000, price_per_1k=0.003)
    assert pricey > cheap


def test_fits_in_context():
    assert fits_in_context("short text", context_window=1000)
    assert not fits_in_context("word " * 5000, context_window=10)


if __name__ == "__main__":
    test_empty_is_zero()
    test_short_text_is_small()
    test_longer_text_is_bigger()
    test_cost_scales_with_length()
    test_fits_in_context()
    print("all tests passed")
