# First divisor-sum peaks over finite shift sets

[简体中文](README.zh-CN.md)

This repository contains a general asymptotic theorem for the first integer whose divisor sum dominates the divisor sums at a prescribed finite set of shifts, together with two related adjacent-integer results.

## Main theorem

Let $`\sigma(m)`$ be the sum of positive divisors and put $`I(m)=\sigma(m)/m`$. For a nonempty finite set $`H\subset\mathbb Z\setminus\{0\}`$ and a real $`t>0`$, let $`A_H(t)`$ be the least positive integer $`k`$ for which every $`h\in H`$ satisfies $`k+h>0`$ and

```math
\sigma(k)>t\,\sigma(k+h).
```

If $`M=\max_{h\in H}I(|h|)`$, then

```math
\log\log A_H(t)=e^{-\gamma}Mt+O_H(1/t)
```

as $`t\to\infty`$. The proof also gives an unconditional sharper error term. The leading constant depends on the absolute shift sizes, while the signs affect the finite comparisons.

Taking $`H=\{-1\}`$ compares each integer with its predecessor and yields the digit-growth theorem for the first one-sided divisor-sum jump. Taking $`H=\{-1,1\}`$ requires the divisor sum to exceed $`t`$ times each neighbor's divisor sum. The repository also includes the exact finite certificate for the eighth term of OEIS A397554, along with the ninefold, tenfold, and two-sided eightfold checks.

The asymptotic statements are proved from divisor-sum identities, Euler products, least-common-multiple constructions, and classical prime estimates. The programs verify finite candidate reductions and primality certificates with exact integer arithmetic.

## Contents

- [Finite-shift theorem](proofs/divisor-peaks-finite-shifts.md)
- [有限移位定理](proofs/divisor-peaks-finite-shifts.zh-CN.md)
- [Digit growth for adjacent jumps](proofs/divisor-jump-growth.md)
- [相邻跳跃的位数增长](proofs/divisor-jump-growth.zh-CN.md)
- [The eighth divisor-sum jump](proofs/divisor-sums.md)
- [第八项的精确核验](proofs/divisor-sums.zh-CN.md)
- [Verification programs](code)

More topics and results are listed in the [mathematics research catalog](https://github.com/puzi12138/math-research).

## Verification

All programs use the Python standard library.

```text
python code/verify_divisor_sums.py
python code/verify_two_sided_divisor_sums.py
python code/verify_ninth_divisor_jump.py
python code/verify_tenth_divisor_jump.py
```

The finite searches are accompanied by the necessary divisor bounds and exact certificates in the notes. The repository does not claim that every original recreational question about divisor-sum jumps has been settled.
