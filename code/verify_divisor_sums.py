"""Verify terms 7 and 8 of OEIS A397554 with exact integer arithmetic.

Run with Python 3.10 or later. No third-party packages or network access needed.
The sequence asks for the smallest k >= 2 with sigma(k) > n * sigma(k-1),
where sigma sums all positive divisors. https://oeis.org/A397554
The published table ends at term 7, which this program checks before term 8.
https://oeis.org/A397554/b397554.txt

For k >= 3, sigma(k-1) >= k, so only k with sigma(k)/k > n can qualify.
The number tested as the upper limit below is itself certified to qualify.

Write f(p,e) = sigma(p**e)/p**e. When p < q, increasing the exponent of
p from e to e+1 multiplies f by 1 + 1/(p + p**2 + ... + p**(e+1)),
which is larger than the same multiplier for q. Therefore swapping
exponents a < b at p < q decreases k and increases sigma(k)/k. Include
exponent zero for unused primes. By adjacent swaps, every qualifying
exponent tuple sorts into a qualifying nonincreasing tuple on consecutive
primes starting at 2. Reversing those swaps visits only qualifying tuples
within the bound. The search enumerates the sorted tuples, then explores
all reverse swaps subject to the bound and the necessary inequality.
"""

from math import gcd, isqrt, prod


# Each entry gives a Lucas witness and the complete factorization of p-1.
LUCAS_CERTIFICATES = {
    1_110_823_187_562_197_113: (5, {2: 3, 3: 1, 523: 1, 92_641: 1, 955_275_791: 1}),
    8_834_311_090_071_189_607_316_051_117: (
        2, {2: 2, 7: 1, 73: 1, 5_623: 1, 768_641_295_558_811_396_243: 1},
    ),
    768_641_295_558_811_396_243: (
        3, {2: 1, 3: 1, 19: 1, 1_299_341: 1, 5_189_143_962_133: 1},
    ),
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def prime_by_trial_division(value):
    return value >= 2 and all(value % divisor for divisor in range(2, isqrt(value) + 1))


def prime_at(index, primes):
    while index >= len(primes):
        candidate = primes[-1] + 1 if primes else 2
        while not prime_by_trial_division(candidate):
            candidate += 1
        primes.append(candidate)
    return primes[index]


def sigma_power(prime, exponent):
    return (prime ** (exponent + 1) - 1) // (prime - 1)


def eligible_candidates(bound, multiplier):
    primes = []
    sorted_candidates = {}
    signature_nodes = 0

    def enumerate_sorted(exponents, maximum_exponent, value, sigma):
        nonlocal signature_nodes
        signature_nodes += 1
        if sigma > multiplier * value:
            sorted_candidates[value] = sigma, exponents

        prime = prime_at(len(exponents), primes)
        prime_power = 1
        for exponent in range(1, maximum_exponent + 1):
            prime_power *= prime
            next_value = value * prime_power
            if next_value > bound:
                break
            enumerate_sorted(exponents + (exponent,), exponent, next_value,
                             sigma * sigma_power(prime, exponent))

    # A power of any prime within the bound has exponent < bound.bit_length().
    enumerate_sorted((), bound.bit_length() - 1, 1, 1)
    eligible = sorted_candidates.copy()
    unexpanded = list(eligible)
    while unexpanded:
        value = unexpanded.pop()
        sigma, exponents = eligible[value]
        padded = exponents + (0,)
        # One trailing zero represents the first unused prime after the last
        # used one. Swapping any two more distant trailing zeros changes nothing.
        for index, (left, right) in enumerate(zip(padded, padded[1:])):
            if left <= right:
                continue
            p = prime_at(index, primes)
            q = prime_at(index + 1, primes)
            difference = left - right
            next_value = (value // p ** difference) * q ** difference
            if next_value > bound or next_value in eligible:
                continue
            before = sigma_power(p, left) * sigma_power(q, right)
            after = sigma_power(p, right) * sigma_power(q, left)
            next_sigma = (sigma // before) * after
            if next_sigma > multiplier * next_value:
                swapped = padded[:index] + (right, left) + padded[index + 2:]
                if swapped[-1] == 0:
                    swapped = swapped[:-1]
                eligible[next_value] = next_sigma, swapped
                unexpanded.append(next_value)

    return sorted_candidates, eligible, signature_nodes


def verify_prime(prime):
    certificate = LUCAS_CERTIFICATES.get(prime)
    if certificate is None:
        require(prime_by_trial_division(prime), f"{prime} is composite")
        return

    witness, factors_of_predecessor = certificate
    require(prod(factor ** exponent for factor, exponent in factors_of_predecessor.items())
            == prime - 1, "Incomplete factorization of the predecessor")
    require(pow(witness, prime - 1, prime) == 1, "Invalid Fermat congruence")
    for factor in factors_of_predecessor:
        verify_prime(factor)
        residue = pow(witness, (prime - 1) // factor, prime)
        require(gcd(residue - 1, prime) == 1, "Failed Lucas primality condition")


def verify_term(multiplier, smaller, result, excluding_divisor, predecessor_primes,
                expected_sorted_count, expected_node_count):
    # The exceptional k=2 fails directly since sigma(2)=3 and sigma(1)=1.
    require(multiplier >= 3, "The search assumes k=2 fails")
    sorted_candidates, all_candidates, nodes = eligible_candidates(result, multiplier)
    require(len(sorted_candidates) == expected_sorted_count, "Unexpected sorted candidates")
    require(set(all_candidates) == {smaller, result}, "Unexpected candidates")
    require(nodes == expected_node_count, "Unexpected number of visited exponent tuples")
    print(f"Sorted exponent tuples visited: {nodes}")
    print(f"All candidates satisfying the necessary condition sigma(k) > {multiplier}*k:")
    for value, (sigma, _) in sorted(all_candidates.items()):
        print(f"k = {value}, sigma(k) = {sigma}")

    previous = smaller - 1
    divisor = excluding_divisor
    cofactor, remainder = divmod(previous, divisor)
    require(remainder == 0 and 1 < divisor < cofactor < previous,
            "Invalid divisor pair of the smaller predecessor")
    lower_sigma_previous = 1 + divisor + cofactor + previous
    smaller_margin = all_candidates[smaller][0] - multiplier * lower_sigma_previous
    require(smaller_margin < 0, "The smaller candidate was not excluded")
    print(f"Smaller candidate: sigma(k) - {multiplier}*sigma(k-1) <= {smaller_margin}")

    require(len(set(predecessor_primes)) == len(predecessor_primes)
            and prod(predecessor_primes) == result - 1,
            "Invalid factorization of the result's predecessor")
    for prime in predecessor_primes:
        verify_prime(prime)
    sigma_previous = prod(prime + 1 for prime in predecessor_primes)
    margin = all_candidates[result][0] - multiplier * sigma_previous
    require(margin > 0, "The proposed term does not qualify")
    print(f"Result: sigma(k-1) = {sigma_previous}")
    print(f"Result: sigma(k) - {multiplier}*sigma(k-1) = {margin}")
    print(f"A397554({multiplier}) = {result}")


def main():
    verify_term(
        7, 1_970_992_304_700_453_905_270_400, 2_194_123_509_006_165_668_131_200,
        103, (1_975_223, 1_110_823_187_562_197_113), 1, 188_176,
    )
    print()
    verify_term(
        8, 1_897_544_233_056_092_162_003_806_758_651_798_777_216_000,
        2_055_672_919_144_099_842_170_790_655_206_115_341_984_000,
        347, (6_692_827, 34_767_361, 8_834_311_090_071_189_607_316_051_117), 2, 8_889_679,
    )


if __name__ == "__main__":
    main()
