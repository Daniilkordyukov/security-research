"""Illustrative search-space timing model.

Rates are educational assumptions only. They are not attack instructions or forecasts.
"""
import math

SCENARIOS = {
    "Illustrative online throttled scenario": 1.0,
    "Illustrative protected-hash scenario": 1000.0,
    "Illustrative fast-hash scenario": 1_000_000.0,
}

def estimate_search_space(password: str) -> dict:
    from core.entropy import character_pool
    pool = max(1, character_pool(password)["estimated_pool_size"])
    bits = len(password) * math.log2(pool) if password else 0.0
    return {"pool_size": pool, "search_space_bits": bits}

def estimate_time(password: str, rates=None) -> dict:
    rates = rates or SCENARIOS
    bits = estimate_search_space(password)["search_space_bits"]
    # The expected position in a uniformly ordered exhaustive search is half the space.
    log10_space = bits * math.log10(2)
    results = {}
    for name, guesses_per_second in rates.items():
        if guesses_per_second <= 0:
            raise ValueError("Rates must be positive.")
        log10_seconds = log10_space - math.log10(guesses_per_second)
        results[name] = {
            "log10_seconds_full_search": round(log10_seconds, 2),
            "log10_seconds_average_search": round(log10_seconds - math.log10(2), 2),
            "assumed_checks_per_second": guesses_per_second,
        }
    return {"search_space_bits": round(bits, 2), "scenarios": results,
            "warning": "Illustrative mathematics only. Real results depend on password choice, hashing scheme, hardware, throttling, and attacker strategy."}
