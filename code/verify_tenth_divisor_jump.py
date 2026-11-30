"""Certify a(10) of OEIS A397554 with exact integer arithmetic.

Run this file alongside verify_ninth_divisor_jump.py. The two files use the
Python standard library only and require no network access. The ninth-term
verifier contains the shared proof of the prime-exponent search and exact
logarithmic bounds.

The candidate K below also appears in OEIS A134716 as the least integer
whose divisor sum exceeds ten times itself. The code redetermines that
minimality independently. The only exceptional k = 2 fails, and for every
k >= 3 we have sigma(k-1) >= k, so a smaller jump is impossible.

To verify that K itself gives the jump, write K-1 = 10973*37087*R. A sieve
proves the displayed small factors prime and checks that R has no prime
divisor at most 200000. Hence its divisor-sum ratio is at most
(200001/200000)**22. Clearing the denominator proves the strict inequality.

https://oeis.org/A397554
https://oeis.org/A134716/b134716.txt
"""

from verify_ninth_divisor_jump import primes_up_to, verify_jump, verify_minimum


K = int(
    "256355519239205456334281191079196422996187962252347648437334490596200"
    "740269360034014441589386872615171550662223933420801920000"
)
SIGMA_K = int(
    "256456675708068726904415782234731760959267806328193221374741128448694"
    "6790449846420646971352576371185526956359680000000000000000"
)


if __name__ == "__main__":
    limit = 200_000
    small_primes = primes_up_to(limit)
    verify_minimum(small_primes, 10, K, SIGMA_K, 1500)
    verify_jump(small_primes, limit, 10, K, SIGMA_K, (10_973, 37_087))
