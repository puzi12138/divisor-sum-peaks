# The first divisor-sum peak over a finite set of shifts

**English** · [简体中文](divisor-peaks-finite-shifts.zh-CN.md)

Let $\sigma(m)$ be the sum of the positive divisors of $m$ and put $I(m)=\sigma(m)/m$. Fix a nonempty finite set $H$ of nonzero integers. For real $t>0$, let $A_H(t)$ be the least positive integer $k$ for which every $k+h$ is positive and $\sigma(k)>t\sigma(k+h)$ for every $h\in H$. All logarithms are natural and $\gamma$ is Euler's constant.

**Theorem.** Write $M=\max_{h\in H} I(|h|)$ and $b=e^{-\gamma}M$. Then $A_H(t)$ exists for every $t>0$, and as $t\to\infty$,

$$
\log\log A_H(t)=bt+O_H(1/t).
$$

For example, $`H=\{-1,1\}`$ gives $`M=1`$. For $`H=\{-1,2\}`$ it is $`M=3/2`$, since $`\sigma(2)=3`$. The sign of a shift affects finite comparisons, while its absolute value determines its contribution to the leading constant. [The adjacent-integer cases](divisor-jump-growth.md)

### A lower bound for the first position

For $`h\in H`$ let $`d=|h|`$. The prime-power formula for $`I`$ gives $`I(\gcd(k,d))I(\mathrm{lcm}(k,d))=I(k)I(d)`$ and makes $`I`$ increasing under divisibility. Since $`\gcd(k,d)`$ divides $`k+h`$,

```math
\frac{I(k)}{I(k+h)}\le\frac{I(\mathrm{lcm}(k,d))}{I(d)}.
```

Choose $`h`$ attaining $`M`$. Write $`u=\log\log k`$. The classical inequality $`I(m)\le m/\varphi(m)\le e^\gamma\log\log m+O(1/\log\log m)`$, with $`\varphi`$ Euler's totient, applies to $`\mathrm{lcm}(k,d)`$, which lies between $`k`$ and $`dk`$. Hence $`\log\log\mathrm{lcm}(k,d)=u+O_H(1/\log k)`$. Multiplying by $`k/(k+h)=1+O_H(1/k)`$ yields

$$
\min_{h\in H}\frac{\sigma(k)}{\sigma(k+h)}
\le \frac{e^\gamma}{M}u+O_H(1/u).
$$

As $t\to\infty$, any qualifying $k$ tends to infinity because finitely many positions have bounded ratios. The displayed inequality first gives $u\gg_H t$ and then $u\ge bt-O_H(1/t)$. [Rosser and Schoenfeld, Theorem 15](https://doi.org/10.1215/ijm/1255631807)

### One position for all the shifts

For real $`y`$ sufficiently large, put $`D=\mathrm{lcm}(1,\ldots,\lfloor y\rfloor)`$, $`J=\lceil y^2\rceil`$ and $`k=jD`$ with $`1\le j\le J`$. For each $`d=|h|`$, every prime $`p\le y`$ divides $`D/d`$. Indeed, the finitely many $`p`$ dividing a member $`d`$ eventually satisfy $`p^{v_p(d)+1}\le y`$. It follows that

```math
m_h(j)=jD/d+\mathrm{sgn}(h)
```

is positive and has no prime factor at most $y$. Also $\gcd(m_h(j),d)=1$, so $I(k+h)=I(d)I(m_h(j))$.

Write $X=JD+\max_{h\in H}|h|$. For $p>y$, the congruence $p\mid m_h(j)$ selects a single class of $j$ modulo $p$, since every prime dividing $D$ is at most $y$. As $\log I(m)\le\sum_{p\mid m}1/(p-1)$, averaging gives

```math
\frac1J\sum_{j=1}^J\sum_{h\in H}\log I(m_h(j))
\le |H|\sum_{y\lt p\le X}\frac{1/p+1/J}{p-1}
=O_H\left(\frac1y+\frac{\log X}{J}\right)=O_H(1/y).
```

The first sum is bounded using $\sum_{r>y}1/[r(r-1)]=O(1/y)$, and the second by the harmonic sum up to $X$. Here $\log X=O(y)$ since $\log D=y+O(y/\log y)$. All terms are nonnegative, so one $j$ simultaneously gives $I(m_h(j))=1+O_H(1/y)$ for every shift.

For $a_p=\lfloor\log y/\log p\rfloor$ we have

$$
I(jD)\ge I(D)=\prod_{p\le y}(1-1/p)^{-1}\prod_{p\le y}(1-p^{-a_p-1})
=e^\gamma\log y+O(1/\log y).
$$

Indeed, $\sum_{p\le y}p^{-a_p-1}=O(y^{-1/2})$ by splitting at $\sqrt y$. Each term up to $\sqrt y$ is at most $1/y$, and beyond $\sqrt y$ we may sum $r^{-2}$ over all integers $r>\sqrt y$. The remaining product estimate and the estimate for $\log D$ are classical. [Rosser and Schoenfeld, Theorems 8 and 11](https://doi.org/10.1215/ijm/1255631807)

For the selected $j$, the factor $k/(k+h)=1+O_H(1/D)$ uniformly in $h$. Thus the minimum ratio is at least $(e^\gamma/M)\log y-C_H/\log y$, while $\log\log(jD)=\log y+O(1/\log y)$. Set $\log y=bt+K_H/t$ with a fixed $K_H$ large enough that the minimum ratio strictly exceeds $t$. This proves the upper bound on the first position. It also gives existence at every smaller threshold.

### A sharper unconditional error

Set $G(v)=v^{3/5}(\log v)^{-1/5}$ for large $v$. The same argument gives some $c_H>0$ for which

$$
\log\log A_H(t)=bt+O_H\bigl(\exp(-c_H G(t))\bigr).
$$

Here are the changes in the prime estimates. Put $`\theta(x)=\sum_{p\le x}\log p`$ and $`\psi(x)=\log\mathrm{lcm}(1,\ldots,\lfloor x\rfloor)`$. For both functions the error from $`x`$ is $`O(x\exp(-cG(\log x)))`$ for some $`c>0`$. Partial summation of $`\int_{2^-}^x (s\log s)^{-1}\,d\theta(s)`$ gives $`\sum_{p\le x}1/p=\log\log x+C+O(\exp(-c'G(\log x)))`$. Indeed, the error after removal of its limiting constant is bounded by the endpoint error and a constant times $`\int_{\log x}^{\infty}\exp(-cG(v))\,dv/v`$. Since $`G'(v)/G(v)\asymp1/v`$, substitution gives the asserted bound. Terms of order at least two in the logarithm of the Euler product have tail $`O(1/x)`$. Mertens' product theorem fixes the constant after exponentiation. Absorbing a factor $`\log x`$ into a smaller exponent gives

$$
\prod_{p\le x}(1-1/p)^{-1}=e^\gamma\log x+O(\exp(-c''G(\log x))).
$$

To bound $I(m)$ for arbitrary $m$, set $u=\log\log m$ and $x=(\log m)(1+\exp(-aG(u)))$ with $a>0$ sufficiently small. The bound for $\theta$ gives $\theta(x)>\log m$. Thus $m$ has fewer distinct prime factors than the number of primes up to $x$. The largest Euler product with any prescribed number of factors uses the smallest primes. This yields $I(m)\le e^\gamma u+O(\exp(-a'G(u)))$ for some $a'>0$. [Johnston and Yang, Theorem 1.4](https://arxiv.org/pdf/2204.01980#page=2)

For the witnesses, the errors $O_H(1/y)$ and $O(y^{-1/2})$ above remain negligible, and the sharper estimate for $\psi(y)$ controls $\log\log(jD)$. Since $G(bt)/G(t)\to b^{3/5}$, adding $K\exp(-c_H G(t))$ to $bt$ in the choice of $\log y$, with $c_H$ small and $K$ large, preserves the strict inequality. The sharper bound for arbitrary $m$ gives the other side.

Wang and later Erdős and Schinzel studied simultaneous values of ratios at consecutive integers. Those results give existence information for fixed targets. Here the variable is the threshold, and the quantity estimated is the least integer satisfying all comparisons. [Wang, Theorem 2](https://amss.cas.cn/dnwy/xscj/202105/P020210516454580777598.pdf#page=10) · [Erdős and Schinzel, pp. 473–474](https://users.renyi.hu/~p_erdos/1960-03.pdf)
