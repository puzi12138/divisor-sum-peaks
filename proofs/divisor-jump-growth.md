# The digit count of the first divisor-sum jump

**English** · [简体中文](divisor-jump-growth.zh-CN.md)

Let $\sigma(k)$ be the sum of the positive divisors of $k$. Write $A(n)$ for the least $k\ge2$ such that $\sigma(k)>n\sigma(k-1)$, and $d(n)$ for the number of decimal digits of $A(n)$. We derive an asymptotic consequence of classical prime estimates. All logarithms are natural and $\gamma$ denotes Euler's constant. [Sequence definition and prior work](https://github.com/oeis/oeisdata/blob/672832348e69016b7960ac4b6b9a5e51092e73a9/seq/A397/A397554.seq)

**Theorem.** As the integer $n$ tends to infinity,

$$
\log\log A(n)=e^{-\gamma}n+O(1/n),\qquad
d(n)\sim \frac{\exp(e^{-\gamma}n)}{\log 10}.
$$

In particular the ratio of successive digit counts tends to $\exp(e^{-\gamma})\approx1.75322944$.

### Prime estimates

Put $I(m)=\sigma(m)/m$ and $D_y=\operatorname{lcm}(1,\ldots,y)$ for positive integers $y$. We use three unconditional estimates as the arguments tend to infinity:

$$
\prod_{p\le y}\frac{p}{p-1}=e^\gamma\log y+O(1/\log y),\qquad
\log D_y=y+O(y/\log y),\qquad
I(m)\le e^\gamma\log\log m+O(1/\log\log m).
$$

The first two follow from Theorems 8 and 11 of Rosser and Schoenfeld. Their bound on $m/\varphi(m)$ gives the third since $I(m)\le m/\varphi(m)$, where $\varphi$ is Euler's totient. [Rosser and Schoenfeld, Theorems 8, 11 and 15](https://doi.org/10.1215/ijm/1255631807)

### Making the numerator large

For each prime $p\le y$, let $p^{a_p}$ be the largest power of $p$ at most $y$. The prime-power factorization gives

$$
I(D_y)=\prod_{p\le y}\frac p{p-1}\prod_{p\le y}(1-p^{-a_p-1})
       =e^\gamma\log y+O(1/\log y).
$$

For $p\le\sqrt y$, the sum of $p^{-a_p-1}$ is at most $\sqrt y/y$, since every next prime power exceeds $y$. For $\sqrt y<p\le y$ the exponent is one, and the omitted sum is at most $\sum_{r>\sqrt y}r^{-2}=O(y^{-1/2})$. Thus the second product lies between $1-O(y^{-1/2})$ and 1. Also $I(jD_y)\ge I(D_y)$, by monotonicity of each prime-power factor under divisibility.

### Keeping the preceding divisor sum small

Consider the $y$ integers $m_j=jD_y-1$ for $1\le j\le y$. None has a prime divisor at most $y$. For each of them,

$$
0\le\log I(m_j)\le\sum_{p\mid m_j}\log\frac{p}{p-1}
                \le\sum_{p\mid m_j}\frac1{p-1}.
$$

A prime $y<p\le y^2$ divides at most one $m_j$. Otherwise it divides $(j-i)D_y$ for $0<|j-i|<p$ and is coprime to $D_y$. The average contribution of all these primes is at most $y^{-1}\sum_{y<r\le y^2}(r-1)^{-1}=O(\log y/y)$, even when summing over all integers $r$. Each individual $m_j$ has at most $\log(m_j)/\log 2=O(y)$ distinct prime factors. Those larger than $y^2$ contribute at most $O(1/y)$ in total for that $j$.

It follows that at least one $j$ satisfies $I(m_j)=1+O(\log y/y)$. The corresponding $k=jD_y$ satisfies $k\le yD_y$ and, for an absolute constant $C>0$ and all sufficiently large $y$,

$$
\frac{\sigma(k)}{\sigma(k-1)}
=\frac{k}{k-1}\frac{I(k)}{I(k-1)}
\ge e^\gamma\log y-\frac C{\log y}.
$$

### Locating the first jump

Take $y=\lceil\exp(e^{-\gamma}n+K/n)\rceil$ for a sufficiently large fixed constant $K$. The last lower bound is then strictly greater than $n$, giving $A(n)\le yD_y$. Since $\log D_y=y+O(y/\log y)$,

$$
\log\log A(n)\le\log\log(yD_y)=\log y+O(1/\log y)=e^{-\gamma}n+O(1/n).
$$

Conversely, $\sigma(k-1)\ge k$ for $k\ge3$, so $I(A(n))>n$ for all sufficiently large $n$. The first position $A(n)$ tends to infinity because any finite set of positions has bounded ratios. Writing $u=\log\log A(n)$, the third prime estimate gives $n<e^\gamma u+O(1/u)$. Thus $u$ is at least a positive constant times $n$, and substitution gives $u\ge e^{-\gamma}n-O(1/n)$. This proves the first formula.

Finally $d(n)=\lfloor\log A(n)/\log 10\rfloor+1$. Exponentiating the first formula proves the digit-count asymptotic, whose values at $n+1$ and $n$ give the ratio limit.

### The first peak over both neighbours

Let $B(n)$ be the least integer $k\ge2$ such that both $\sigma(k)>n\sigma(k-1)$ and $\sigma(k)>n\sigma(k+1)$. This is OEIS A397578. A public project proves existence and lists the growth rate of its least witness as an open question. [Sequence definition](https://oeis.org/A397578) · [Project's existence result and question](https://www.trureturing.org/research/oeis-a397578-sigma-neighbour-peaks/)

Since $B(n)\ge A(n)$, the lower bound carries over. For the upper bound, average over $m_j^-=jD_y-1$ and $m_j^+=jD_y+1$ together. Neither family has a prime divisor at most $y$. Applying the preceding estimate once for each sign gives

$$
\frac1y\sum_{j=1}^y \bigl(\log I(m_j^-)+\log I(m_j^+)\bigr)=O(\log y/y).
$$

Every term is nonnegative, so for a **single** $j$ both logarithms are $O(\log y/y)$. For $k=jD_y$ the factors $k/(k\pm1)$ are uniformly $1+O(1/D_y)$. Both divisor-sum ratios are therefore at least $e^\gamma\log y-O(1/\log y)$. Write $d_B(n)$ for the number of decimal digits of $B(n)$. The same choice of $y$ gives

$$
\log\log B(n)=e^{-\gamma}n+O(1/n),\qquad
\frac{d_B(n)}{d(n)}\longrightarrow 1.
$$

The second neighbour can change the first integer that qualifies while leaving the leading term of its digit count unchanged. We give the derivation without claiming priority.

### Exact checks for individual terms

The first one-sided ninefold jump occurs at a 73-digit integer, and the first tenfold jump at a 126-digit integer. Each verifier prints the full integer, proves that no smaller integer can qualify, and checks the divisor sum of its predecessor. [Ninefold jump](../code/verify_ninth_divisor_jump.py) · [Tenfold jump](../code/verify_tenth_divisor_jump.py)

For a two-sided eightfold jump, the first qualifying integer is $B(8)=2240452507381771738096254983763968406432000$. Of the three integers up to that bound with $\sigma(k)>8k$, one fails at its left neighbour and one at its right. The third passes both comparisons. [Two-sided check](../code/verify_two_sided_divisor_sums.py)
