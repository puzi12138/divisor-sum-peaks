# The first eightfold jump in the sum of divisors

**English** · [简体中文](divisor-sums.zh-CN.md)

The smallest integer $k\ge2$ whose positive divisors sum to more than eight times the sum of the positive divisors of $k-1$ is

$$
\boxed{2055672919144099842170790655206115341984000}.
$$

This is $a(8)$ in OEIS A397554. The sequence defines $a(n)$ as the least integer $k\ge2$ with $\sigma(k)>n\sigma(k-1)$, where $\sigma(k)$ is the sum of all positive divisors, including $k$ itself. As checked on November 30, 2026, the published table ended at $a(7)=2194123509006165668131200$, credited to David A. Corneth. His 75-digit upper bound for $a(8)$ was $129536311027333194785285137864168507350612420728744415731028278389982742960$. The result above has 43 digits. [OEIS table](https://oeis.org/A397554/b397554.txt) · [Sequence record and earlier bound](https://github.com/oeis/oeisdata/blob/672832348e69016b7960ac4b6b9a5e51092e73a9/seq/A397/A397554.seq)

## Reducing the search to two candidates

The integer $k=2$ fails directly, since $\sigma(2)=3$ and $\sigma(1)=1$. For $k\ge3$, the distinct divisors $1$ and $k-1$ give $\sigma(k-1)\ge k$. Thus every solution of $\sigma(k)>8\sigma(k-1)$ must satisfy $\sigma(k)/k>8$. Write $B$ for the displayed 43-digit number. The search below checks every integer at most $B$ that meets this necessary condition. The final comparison proves that $B$ itself qualifies.

For a prime $p$ and exponent $e\ge0$, put $f(p,e)=\sum_{i=0}^e p^{-i}$. If $k=\prod_p p^{e_p}$, the choices of exponent in each divisor are independent, so $\sigma(k)/k=\prod_p f(p,e_p)$. The increment formula is

$$
\frac{f(p,e+1)}{f(p,e)}
=1+\frac{1}{p+p^2+\cdots+p^{e+1}}.
$$

For fixed $e$ this factor strictly decreases with $p$. Suppose adjacent primes $p<q$ carry exponents $a<b$. Swapping them decreases $k$ by the factor $(p/q)^{b-a}$ and strictly increases $\sigma(k)/k$, by applying the increment formula for each level from $a$ to $b-1$. Include exponent zero for any unused primes. Sorting the exponent list into nonincreasing order by adjacent swaps therefore takes every eligible integer to another eligible integer no larger than itself. The sorted list uses consecutive primes starting at 2. Reversing the swaps visits only eligible integers bounded by the original integer. It follows that starting from every eligible sorted tuple and exploring reverse swaps covers every possible placement of the exponents, including tuples with missing primes.

The recursion enumerates sorted tuples as follows. Start from the empty tuple, with $k=\sigma(k)=1$. The next exponent on the next consecutive prime ranges from 1 to the last exponent, with initial exponent cap $\lfloor\log_2 B\rfloor$. Stop extending that prime when the product would exceed $B$. At each visited tuple, test $\sigma(k)>8k$ with integers. This traversal visits 8,889,679 tuples including the empty tuple. It retains exactly the following two candidates. [Exact verifier](../code/verify_divisor_sums.py)

| Candidate | $k$ | $\sigma(k)$ |
|:---|---:|---:|
| $A$ | 1897544233056092162003806758651798777216000 | 15182096391519068940469722380032907673600000 |
| $B$ | 2055672919144099842170790655206115341984000 | 16468037324126631494403453978656794214400000 |

The first five exponents of $A$ are $(10,5,3,2,2)$, followed by exponent 1 on each prime from 13 to 89 inclusive. The tuple for $B$ has first six exponents $(8,4,3,2,2,2)$, followed by exponent 1 on each prime from 17 to 89 inclusive. In particular $B/A=13/12$. From $A$, any size-increasing adjacent swap multiplies it by one of $(3/2)^5$, $(5/3)^2$, $7/5$, $13/11$, or $97/89$. Each exceeds $13/12$. Every size-increasing swap from $B$ also exceeds the search bound. Thus the first step of any reverse path away from either seed already exceeds $B$. This rules out all other prime choices, including ones larger than 97.

## Comparing the two candidates with their predecessors

The number $A-1$ is divisible by 347. The four distinct divisors $1$, $347$, $(A-1)/347$, and $A-1$ give

$$
\sigma(A)-8\sigma(A-1)
\le \sigma(A)-8\bigl(A+347+(A-1)/347\bigr)
=-42004890406465869382145101484694043317312<0.
$$

For the second candidate the complete prime factorization is

$$
B-1=6692827\cdot34767361\cdot8834311090071189607316051117 .
$$

Trial division through the integer square root verifies the first two prime factors. To certify the third, write $q=8834311090071189607316051117$ and $r=768641295558811396243$. Their certificates use

$$
\begin{aligned}
q-1&=2^2\cdot7\cdot73\cdot5623\cdot r,\\
r-1&=2\cdot3\cdot19\cdot1299341\cdot5189143962133 .
\end{aligned}
$$

For $q$ use witness 2, and for $r$ use witness 3. For each certificate $(v,w)$, with $v$ the number being certified and $w$ its witness, the program checks $w^{v-1}\equiv1\pmod v$ and $\gcd(w^{(v-1)/\ell}-1,v)=1$ for every prime $\ell$ dividing $v-1$. These checks give $w$ multiplicative order $v-1$ modulo $v$. There are then at least $v-1$ invertible residue classes, so $v$ is prime. The program checks the factorizations by multiplication and proves primality of their smaller factors by trial division. [Lucas primality test](https://webhomes.maths.ed.ac.uk/~chris/NTh/Ch4_Primality_testing.pdf)

The three prime factors of $B-1$ are distinct, so $\sigma(B-1)$ is the product of one plus each prime factor. This gives

$$
\begin{aligned}
\sigma(B-1)&=2055673285416307321318335229598069360344848,\\
\sigma(B)-8\sigma(B-1)&=22651040796172923856772141872239331641216>0.
\end{aligned}
$$

The only smaller candidate $A$ fails, and $B$ satisfies the defining inequality. Thus $a(8)=B$.

## Reproduction

From the repository root, run the following command with Python 3.10 or later. The verifier uses the standard library and integer arithmetic. It first reproduces the published seventh term, then verifies the complete candidate list and the preceding comparisons for the eighth term. [Python verifier](../code/verify_divisor_sums.py)

```bash
python code/verify_divisor_sums.py
```
