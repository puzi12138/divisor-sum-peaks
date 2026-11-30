"""Certify a(9) of OEIS A397554, using only the Python standard library.

For k >= 3, sigma(k-1) >= 1 + (k-1) = k. Any ninefold jump must
therefore have I(k) = sigma(k)/k > 9. The bound K below is the value
listed for this simpler inequality in OEIS A134716. This script proves
its minimality independently and verifies the ninefold jump itself.

To prove minimality, it suffices to check consecutive prime
factorizations with nonincreasing positive exponents. For p < q,
swapping exponents a < b at those primes strictly reduces k and raises
I(k): raising the exponent e to e+1 multiplies I(p**e) by
1 + 1/(p + ... + p**(e+1)), a factor that decreases as p grows.
Treat omitted primes as exponent zero. A qualifying k < K would
therefore produce a sorted qualifying tuple below K.

The ordered tuples can be searched with certified bounds on the
separable score D*log(I(k)) - log(k), where D = 800. Any qualifying
k <= K has score > D*log(9) - log(K). In a partial tuple the future
prime exponents are bounded by the most recent exponent. Summing their
separate possible score maxima bounds the score of any completion.
Each logarithm is enclosed by integer arithmetic using the series
for log(x), x in [1,2], and power-of-two range reduction.

To check the jump, remove the known prime factor 70429 from K-1 and
sieve all primes up through 200000. The remaining cofactor R has no
prime divisor in this range, so I(R) <= (200001/200000)**d, where
d is the largest integer with 200001**d <= R. The resulting upper
bound on sigma(K-1) is enough to verify sigma(K) > 9*sigma(K-1).

Sources
https://oeis.org/A397554
https://oeis.org/A134716
https://users.renyi.hu/~p_erdos/1944-03.pdf

Run: python verify_ninth_divisor_jump.py
"""

from math import isqrt, prod


K = 4_368_924_363_354_820_808_981_210_203_132_513_655_327_781_713_900_627_249_499_856_876_120_704_000
SIGMA_K = 39_325_082_296_088_412_600_842_597_529_675_156_877_258_065_616_976_174_630_987_366_400_000_000_000
SCALE = 10**15
TERMS = 24


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def small_log_interval(numerator, denominator):
    # For 1 <= x <= 2, let u=(x-1)/(x+1) <= 1/3. Then
    # log(x) = 2*(u + u**3/3 + u**5/5 + ...).
    a = numerator - denominator
    b = numerator + denominator
    term_num, term_den = 2 * SCALE * a, b
    lower = 0
    for j in range(TERMS):
        lower += term_num // (term_den * (2 * j + 1))
        term_num *= a * a
        term_den *= b * b
    # The rounding error is less than TERMS; the positive tail is <1.
    return lower, lower + TERMS + 1


def log_interval(numerator, denominator=1):
    shift = numerator.bit_length() - denominator.bit_length()
    if numerator < denominator << shift:
        shift -= 1
    low, high = small_log_interval(numerator, denominator << shift)
    two_low, two_high = small_log_interval(2, 1)
    return low + shift * two_low, high + shift * two_high


def primes_up_to(limit):
    mask = bytearray(b"\x01") * (limit + 1)
    mask[0] = mask[1] = 0
    for prime in range(2, isqrt(limit) + 1):
        if mask[prime]:
            mask[prime * prime::prime] = b"\x00" * ((limit - prime * prime) // prime + 1)
    return [prime for prime, flag in enumerate(mask) if flag]


def verify_minimum(primes, target, bound, expected_sigma, score_multiplier):
    # 2*SCALE * (1/3)**(2*TERMS+1) / (1-1/9) is an upper bound on the tail.
    require(18 * SCALE < 8 * 3 ** (2 * TERMS + 1), "Logarithm tail bound failed")
    lower_threshold = score_multiplier * log_interval(target)[0] - log_interval(bound)[1]

    # The first positive exponent of p contributes at most zero if
    # (1+1/p)**D <= p. Later exponent increments only get smaller.
    max_exponent = bound.bit_length() - 1
    cutoff = None
    primorial = 1
    tables = []
    for index, prime in enumerate(primes):
        primorial *= prime
        if cutoff is None and (prime + 1) ** score_multiplier <= prime ** (score_multiplier + 1):
            cutoff = index
        if cutoff is not None and primorial > bound:
            break

        current = [(1, 1, 0)]
        power = divisor_sum = 1
        prime_log_low = log_interval(prime)[0] if cutoff is None else 0
        for exponent in range(1, max_exponent + 1):
            power *= prime
            if power > bound:
                break
            divisor_sum += power
            score = (score_multiplier * log_interval(divisor_sum, power)[1]
                     - exponent * prime_log_low
                     if cutoff is None else 0)
            current.append((power, divisor_sum, score))
        tables.append(current)
    else:
        raise RuntimeError("The prime sieve did not reach the cutoff and the primorial bound")

    # future[i][e] bounds the total score contribution of primes from i
    # onward, if their exponents are all at most e. Above the cutoff
    # the largest possible score contribution is always zero.
    future = [[0] * (max_exponent + 1) for _ in range(len(tables) + 1)]
    for i in range(cutoff - 1, -1, -1):
        largest = 0
        for e in range(max_exponent + 1):
            if e < len(tables[i]):
                largest = max(largest, tables[i][e][2])
            future[i][e] = largest + future[i + 1][e]

    visited = 0
    candidates = []

    def descend(index, value, divisor_sum, exponent_cap, score_upper):
        nonlocal visited
        visited += 1
        if divisor_sum > target * value:
            candidates.append((value, divisor_sum))
        if score_upper + future[index][exponent_cap] <= lower_threshold:
            return
        if index == len(tables):
            return
        options = tables[index]
        for exponent in range(1, min(exponent_cap, len(options) - 1) + 1):
            power, prime_sum, contribution = options[exponent]
            next_value = value * power
            if next_value > bound:
                break
            descend(index + 1, next_value, divisor_sum * prime_sum, exponent,
                    score_upper + contribution)

    descend(0, 1, 1, max_exponent, 0)
    require(candidates == [(bound, expected_sigma)], "Unexpected candidate list")
    print(f"Visited {visited} ordered exponent tuples. Only K has sigma(k) > {target}*k.")


def verify_jump(primes, trial_limit, target, value, divisor_sum, predecessor_primes):
    product = prod(predecessor_primes)
    cofactor, remainder = divmod(value - 1, product)
    require(remainder == 0 and len(set(predecessor_primes)) == len(predecessor_primes)
            and all(prime in primes for prime in predecessor_primes),
            "Invalid factorization of the small-prime part of K-1")
    require(all(cofactor % p for p in primes), "The cofactor has an unaccounted small factor")
    max_distinct = 0
    while (trial_limit + 1) ** (max_distinct + 1) <= cofactor:
        max_distinct += 1
    left = divisor_sum * trial_limit ** max_distinct
    small_divisor_sum = prod(prime + 1 for prime in predecessor_primes)
    right = target * small_divisor_sum * cofactor * (trial_limit + 1) ** max_distinct
    require(left > right, "The predecessor bound does not prove the desired jump")
    shown_factors = " * ".join(str(factor) for factor in (*predecessor_primes, cofactor))
    print(f"K-1 = {shown_factors}")
    print(f"Checked {len(primes)} primes through {trial_limit}. At most {max_distinct} divide the cofactor.")
    print(f"A397554({target}) = {value}")


if __name__ == "__main__":
    limit = 200_000
    small_primes = primes_up_to(limit)
    verify_minimum(small_primes, 9, K, SIGMA_K, 800)
    verify_jump(small_primes, limit, 9, K, SIGMA_K, (70_429,))
