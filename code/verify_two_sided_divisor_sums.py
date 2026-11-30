"""Verify A397578(8), the first divisor-sum peak eight times both neighbors.

Run: python verify_two_sided_divisor_sums.py
Keep verify_divisor_sums.py in the same directory. Both use the standard library.
https://oeis.org/A397578
"""

import sys
from math import gcd, prod

sys.dont_write_bytecode = True
from verify_divisor_sums import eligible_candidates, prime_by_trial_division, require


MULTIPLIER = 8
FIRST = 1_897_544_233_056_092_162_003_806_758_651_798_777_216_000
SECOND = 2_055_672_919_144_099_842_170_790_655_206_115_341_984_000
PEAK = 2_240_452_507_381_771_738_096_254_983_763_968_406_432_000
PREDECESSOR_PRIMES = (3_547, 2_464_853, 7_235_939, 20_097_691, 1_762_148_353_020_916_361)

# Each Lucas witness is paired with a complete factorization of p - 1.
LUCAS_CERTIFICATES = {
    PEAK + 1: (
        89, {2: 8, 3: 4, 5: 3, 7: 2, 11: 2, 13: 2, 17: 1, 19: 1, 23: 1,
             29: 1, 31: 1, 37: 1, 41: 1, 43: 1, 47: 1, 53: 1, 59: 1, 61: 1,
             67: 1, 71: 1, 73: 1, 79: 1, 83: 1, 97: 1},
    ),
    1_762_148_353_020_916_361: (3, {2: 3, 5: 1, 53: 1, 109: 1, 7_625_706_911_117: 1}),
    7_625_706_911_117: (2, {2: 2, 7: 1, 127: 1, 773: 1, 2_774_207: 1}),
    20_097_691: (2, {2: 1, 3: 1, 5: 1, 669_923: 1}),
}


def verify_prime(prime):
    certificate = LUCAS_CERTIFICATES.get(prime)
    if certificate is None:
        require(prime_by_trial_division(prime), f"{prime} is composite")
        return

    witness, factorization = certificate
    require(prod(factor ** exponent for factor, exponent in factorization.items()) == prime - 1,
            f"Incomplete factorization for {prime} - 1")
    require(pow(witness, prime - 1, prime) == 1, f"Failed Fermat congruence for {prime}")
    for factor in factorization:
        verify_prime(factor)
        residue = pow(witness, (prime - 1) // factor, prime)
        require(gcd(residue - 1, prime) == 1, f"Failed Lucas condition for {prime}")


def exclude_candidate(value, sigma, shift, divisor):
    neighbor = value + shift
    cofactor, remainder = divmod(neighbor, divisor)
    require(remainder == 0 and 1 < divisor < cofactor < neighbor,
            f"Four distinct divisors were not certified for {neighbor}")
    margin_bound = sigma - MULTIPLIER * (1 + divisor + cofactor + neighbor)
    require(margin_bound < 0, f"Could not rule out {value}")
    print(f"Excluded {value}: margin for shift {shift:+d} is at most {margin_bound}")


def main():
    # k = 2 fails since sigma(2) = 3 < 8*sigma(1).
    # For k >= 3, sigma(k - 1) >= k, so only sigma(k) > 8*k can qualify.
    sorted_candidates, candidates, nodes = eligible_candidates(PEAK, MULTIPLIER)
    require(nodes == 8_951_360 and len(sorted_candidates) == 2,
            "Unexpected number of ordered exponent tuples")
    require(set(candidates) == {FIRST, SECOND, PEAK}, "Unexpected candidate set")
    print(f"Checked {nodes} ordered exponent tuples and {len(candidates)} necessary candidates")

    exclude_candidate(FIRST, candidates[FIRST][0], -1, 347)
    exclude_candidate(SECOND, candidates[SECOND][0], 1, 277)

    require(len(set(PREDECESSOR_PRIMES)) == len(PREDECESSOR_PRIMES)
            and prod(PREDECESSOR_PRIMES) == PEAK - 1,
            "Invalid factorization for the predecessor")
    for prime in PREDECESSOR_PRIMES:
        verify_prime(prime)
    verify_prime(PEAK + 1)

    sigma = candidates[PEAK][0]
    sigma_previous = prod(prime + 1 for prime in PREDECESSOR_PRIMES)
    sigma_next = PEAK + 2
    for shift, neighbor_sigma in ((-1, sigma_previous), (1, sigma_next)):
        margin = sigma - MULTIPLIER * neighbor_sigma
        require(margin > 0, f"Peak failed at shift {shift:+d}")
        print(f"Peak margin for shift {shift:+d}: {margin}")
    print(f"A397578(8) = {PEAK}")


if __name__ == "__main__":
    main()
