# 同时超过有限组移位的首次因数和峰值

[English](divisor-peaks-finite-shifts.md) · **简体中文**

记 $`\sigma(m)`$ 为 $`m`$ 的正因数之和，$`I(m)=\sigma(m)/m`$。固定一个由非零整数组成的非空有限集 $`H`$。对实数 $`t>0`$，用 $`A_H(t)`$ 表示满足下述条件的最小正整数 $`k`$：对每个 $`h\in H`$，都有 $`k+h>0`$ 且 $`\sigma(k)>t\sigma(k+h)`$。所有对数均取自然对数，$`\gamma`$ 为欧拉常数。

**定理。** 记 $`M=\max_{h\in H}I(|h|)`$，$`b=e^{-\gamma}M`$。每个 $`t>0`$ 都有相应的 $`A_H(t)`$，且当 $`t\to\infty`$ 时，

$$
\log\log A_H(t)=bt+O_H(1/t).
$$

例如，$`H=\{-1,1\}`$ 对应 $`M=1`$。改为 $`H=\{-1,2\}`$ 后，由于 $`\sigma(2)=3`$，得到 $`M=3/2`$。移位的符号影响具体位置上的比较，其绝对值决定它对主项常数的贡献。[相邻整数的两个特例](divisor-jump-growth.zh-CN.md)

### 首次出现位置的下界

对 $`h\in H`$ 记 $`d=|h|`$。把 $`I`$ 写成素数幂因子的乘积，可得 $`I(\gcd(k,d))I(\mathrm{lcm}(k,d))=I(k)I(d)`$，并且 $`I`$ 对整除关系单调。由于 $`\gcd(k,d)`$ 整除 $`k+h`$，

```math
\frac{I(k)}{I(k+h)}\le\frac{I(\mathrm{lcm}(k,d))}{I(d)}.
```

选取使 $`I(d)=M`$ 的移位，并记 $`u=\log\log k`$。对 $`m=\mathrm{lcm}(k,d)`$ 应用 $`I(m)\le m/\varphi(m)\le e^\gamma\log\log m+O(1/\log\log m)`$，其中 $`\varphi`$ 为欧拉函数。因为 $`k\le m\le dk`$，所以 $`\log\log m=u+O_H(1/\log k)`$。再乘以 $`k/(k+h)=1+O_H(1/k)`$，得到

$$
\min_{h\in H}\frac{\sigma(k)}{\sigma(k+h)}
\le \frac{e^\gamma}{M}u+O_H(1/u).
$$

当 $t\to\infty$ 时，可行的 $k$ 必趋于无穷，因为有限个位置的比值有界。上式先给出 $u\gg_H t$，代回误差项即得 $u\ge bt-O_H(1/t)$。[Rosser 与 Schoenfeld，定理 15](https://doi.org/10.1215/ijm/1255631807)

### 用同一个位置满足所有移位

取充分大的实数 $`y`$，令 $`D=\mathrm{lcm}(1,\ldots,\lfloor y\rfloor)`$、$`J=\lceil y^2\rceil`$，在 $`1\le j\le J`$ 中选取 $`k=jD`$。对每个 $`d=|h|`$，每个素数 $`p\le y`$ 都整除 $`D/d`$。这是因为整除某个 $`d`$ 的素数只有有限个，只须使 $`y\ge p^{v_p(d)+1}`$。因此正整数

```math
m_h(j)=jD/d+\mathrm{sgn}(h)
```

的全部素因子都大于 $y$，且 $\gcd(m_h(j),d)=1$。于是 $I(k+h)=I(d)I(m_h(j))$。

记 $X=JD+\max_{h\in H}|h|$。若 $p>y$，则 $p$ 与 $D$ 互素，条件 $p\mid m_h(j)$ 恰好指定模 $p$ 的一个剩余类。利用 $\log I(m)\le\sum_{p\mid m}1/(p-1)$ 取平均，可得

```math
\frac1J\sum_{j=1}^J\sum_{h\in H}\log I(m_h(j))
\le |H|\sum_{y\lt p\le X}\frac{1/p+1/J}{p-1}
=O_H\left(\frac1y+\frac{\log X}{J}\right)=O_H(1/y).
```

前一部分用 $\sum_{r>y}1/[r(r-1)]=O(1/y)$ 估计，后一部分用截至 $X$ 的调和和估计。又由 $\log D=y+O(y/\log y)$ 得 $\log X=O(y)$。求平均的各项都非负，故存在同一个 $j$，对每个移位都有 $I(m_h(j))=1+O_H(1/y)$。

令 $a_p=\lfloor\log y/\log p\rfloor$。分子满足

$$
I(jD)\ge I(D)=\prod_{p\le y}(1-1/p)^{-1}\prod_{p\le y}(1-p^{-a_p-1})
=e^\gamma\log y+O(1/\log y).
$$

事实上，$`\sum_{p\le y}p^{-a_p-1}=O(y^{-1/2})`$。在 $`p\le\sqrt y`$ 的部分，各项至多为 $`1/y`$；其余部分可用所有整数 $`r>\sqrt y`$ 的 $`r^{-2}`$ 之和估计。第一个乘积与 $`\log D`$ 的估计均为经典结论。[Rosser 与 Schoenfeld，定理 8、11](https://doi.org/10.1215/ijm/1255631807)

对选出的 $j$，每个 $h$ 都满足 $k/(k+h)=1+O_H(1/D)$。故最小的比值至少为 $(e^\gamma/M)\log y-C_H/\log y$，同时 $\log\log(jD)=\log y+O(1/\log y)$。取 $\log y=bt+K_H/t$，其中常数 $K_H$ 足够大，便能使最小比值严格大于 $t$。这给出首次出现位置的上界，也同时保证每个更小阈值都有解。

### 更精细的无条件误差界

对充分大的 $v$，令 $G(v)=v^{3/5}(\log v)^{-1/5}$。上述证明还给出某个 $c_H>0$，使得

$$
\log\log A_H(t)=bt+O_H\bigl(\exp(-c_HG(t))\bigr).
$$

记 $`\theta(x)=\sum_{p\le x}\log p`$，$`\psi(x)=\log\mathrm{lcm}(1,\ldots,\lfloor x\rfloor)`$。两个函数与 $`x`$ 之差都是 $`O(x\exp(-cG(\log x)))`$，其中 $`c>0`$。对 $`\int_{2^-}^x(s\log s)^{-1}\,d\theta(s)`$ 作分部求和，得到 $`\sum_{p\le x}1/p=\log\log x+C+O(\exp(-c'G(\log x)))`$。具体地，从误差中减去其极限常数后，只须估计端点项和尾积分 $`\int_{\log x}^{\infty}\exp(-cG(v))\,dv/v`$。由于 $`G'(v)/G(v)\asymp1/v`$，作变量代换即可得到所述的界。欧拉乘积取对数后，二次及更高次项在 $`x`$ 以外的尾和为 $`O(1/x)`$。由 Mertens 乘积定理确定常数，再取指数，把出现的 $`\log x`$ 因子吸收到稍小的指数常数中，得到

$$
\prod_{p\le x}(1-1/p)^{-1}=e^\gamma\log x+O(\exp(-c''G(\log x))).
$$

对任意 $m$，令 $u=\log\log m$，并取 $x=(\log m)(1+\exp(-aG(u)))$，其中 $a>0$ 足够小。对 $\theta$ 的估计给出 $\theta(x)>\log m$，故 $m$ 的不同素因子数少于截至 $x$ 的素数个数。给定个数的素数中，取最小的一组使欧拉乘积最大，从而 $I(m)\le e^\gamma u+O(\exp(-a'G(u)))$，其中 $a'>0$。[Johnston 与 Yang，定理 1.4](https://arxiv.org/pdf/2204.01980#page=2)

构造 $jD$ 时的 $O_H(1/y)$ 与 $O(y^{-1/2})$ 误差都更小，对 $\psi(y)$ 的加强估计则控制了 $\log\log(jD)$。由于 $G(bt)/G(t)\to b^{3/5}$，取 $\log y=bt+K\exp(-c_HG(t))$，让 $c_H$ 足够小且 $K$ 足够大，依然能使所有比值严格越过阈值。对任意 $m$ 的加强估计给出相应的下界。

王元以及后来的 Erdős 与 Schinzel 研究过相邻整数上多个比值的同时取值，给出了固定目标下的存在性结果。这里让阈值增大，估计同时满足各项比较的首个整数。[王元，定理 2](https://amss.cas.cn/dnwy/xscj/202105/P020210516454580777598.pdf#page=10) · [Erdős 与 Schinzel，第 473–474 页](https://users.renyi.hu/~p_erdos/1960-03.pdf)
