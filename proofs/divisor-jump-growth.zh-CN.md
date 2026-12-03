# 因数和跳跃的首次位置有多少位？

[English](divisor-jump-growth.md) · **简体中文**

令 $`\sigma(k)`$ 表示 $`k`$ 的全部正因数之和，$`A(n)`$ 是满足 $`\sigma(k)>n\sigma(k-1)`$ 的最小整数 $`k\ge2`$，$`d(n)`$ 是 $`A(n)`$ 的十进制位数。下文给出一个基于经典素数估计的渐近推论。这里的 $`\log`$ 均为自然对数，$`\gamma`$ 为欧拉常数。[数列定义及已有工作](https://github.com/oeis/oeisdata/blob/672832348e69016b7960ac4b6b9a5e51092e73a9/seq/A397/A397554.seq)

**定理。** 当整数 $n\to\infty$ 时，

$$
\log\log A(n)=e^{-\gamma}n+O(1/n),\qquad
d(n)\sim \frac{\exp(e^{-\gamma}n)}{\log 10}.
$$

特别地，$`d(n+1)/d(n)\to \exp(e^{-\gamma})\approx1.75322944`$。这个极限描述的是阈值每增加 1 时**位数**之间的比例。

### 用到的素数估计

记 $`I(m)=\sigma(m)/m`$、$`D_y=\mathrm{lcm}(1,\ldots,y)`$，其中 $`y`$ 是正整数。以下三条经典无条件估计已足够：

$$
\prod_{p\le y}\frac{p}{p-1}=e^\gamma\log y+O(1/\log y),\qquad
\log D_y=y+O(y/\log y),\qquad
I(m)\le e^\gamma\log\log m+O(1/\log\log m).
$$

前两式分别来自 Rosser–Schoenfeld 的定理 8 和 11。第三式由同一文中的 $m/\varphi(m)$ 上界及 $I(m)\le m/\varphi(m)$ 得到，这里 $\varphi$ 是欧拉函数。这些估计只在变量充分大时使用。[Rosser 与 Schoenfeld 原文，定理 8、11、15](https://doi.org/10.1215/ijm/1255631807)

### 让 $k$ 的因数和大

对每个不超过 $y$ 的素数 $p$，取满足 $p^{a_p}\le y$ 的最大整数 $a_p$，则

$$
I(D_y)=\prod_{p\le y}\frac p{p-1}\prod_{p\le y}(1-p^{-a_p-1})
       =e^\gamma\log y+O(1/\log y).
$$

为说明最后一步，把素数分成两组。对 $p\le\sqrt y$，有 $p^{-a_p-1}<1/y$，这一组总和至多 $1/\sqrt y$。对 $\sqrt y<p\le y$，有 $a_p=1$，这一组总和至多 $\sum_{j>\sqrt y}j^{-2}=O(y^{-1/2})$。所以第二个乘积在 $1-O(y^{-1/2})$ 与 1 之间。任取 $k=jD_y$，则 $I(k)\ge I(D_y)$，因为增加素因子或其指数都会增大或保持 $I$。

### 同时让前一个数的因数和小

考察 $m_j=jD_y-1$，其中 $1\le j\le y$。它们都没有小于等于 $y$ 的素因子，且

$$
0\le\log I(m_j)\le\sum_{p\mid m_j}\log\frac{p}{p-1}
                \le\sum_{p\mid m_j}\frac1{p-1}.
$$

若 $y<p\le y^2$，同一个素数至多出现在一个 $m_j$ 中。否则它整除 $(j-i)D_y$，但它与 $D_y$ 互质且 $0<|j-i|<p$。所以平均到一个 $j$ 上，这些素数至多贡献 $y^{-1}\sum_{y<r\le y^2}(r-1)^{-1}=O(\log y/y)$，这里扩大到了所有整数 $r$。对 $p>y^2$，每个 $m_j$ 至多有 $\log(m_j)/\log 2=O(y)$ 个不同的素因子，每个贡献至多 $O(y^{-2})$。这组对每个 $j$ 的贡献都是 $O(1/y)$。

因此至少有一个 $j$ 满足 $I(m_j)=1+O(\log y/y)$。取对应的 $k=jD_y$，就有某个与 $y$ 无关的常数 $C>0$，使充分大的 $y$ 都满足

$$
\frac{\sigma(k)}{\sigma(k-1)}
=\frac{k}{k-1}\frac{I(k)}{I(k-1)}
\ge e^\gamma\log y-\frac C{\log y},
\qquad k\le yD_y.
$$

### 确定首次出现的位置

取 $y=\lceil\exp(e^{-\gamma}n+K/n)\rceil$，其中 $K$ 是充分大的固定常数。上式的右边严格大于 $n$，故 $A(n)\le yD_y$。又因 $\log D_y=y+O(y/\log y)$，可得

$$
\log\log A(n)\le\log\log(yD_y)=\log y+O(1/\log y)=e^{-\gamma}n+O(1/n).
$$

反过来，$`k\ge3`$ 时有 $`\sigma(k-1)\ge 1+(k-1)=k`$。对 $`k=A(n)`$，必有 $`I(k)>n`$。$`n\to\infty`$ 时 $`A(n)\to\infty`$，因为有限多个位置的比值有有限上界。令 $`u=\log\log A(n)`$，前述第三条估计给出 $`n<e^\gamma u+O(1/u)`$。先得到 $`u`$ 至少是 $`n`$ 的一个固定正倍数，再代回即得 $`u\ge e^{-\gamma}n-O(1/n)`$。与上界合并，第一式成立。

最后，$`d(n)=\lfloor\log A(n)/\log 10\rfloor+1`$。对第一式取指数可得位数渐近式，分别对 $`n+1`$ 和 $`n`$ 使用该式并相除，即得位数增长因子的极限。

### 两侧同时跳跃也有相同的增长律

令 $B(n)$ 为同时满足 $\sigma(k)>n\sigma(k-1)$ 和 $\sigma(k)>n\sigma(k+1)$ 的最小整数 $k\ge2$。这是 OEIS A397578。关于它的一个公开项目给出了存在性证明，并把最小位置的增长率列为待解决的问题。[数列定义](https://oeis.org/A397578) · [项目的存在性结果与问题说明](https://www.trureturing.org/research/oeis-a397578-sigma-neighbour-peaks/)

有 $B(n)\ge A(n)$，故原来的下界仍成立。为得上界，对 $m_j^-=jD_y-1$ 和 $m_j^+=jD_y+1$ 同时取平均。两类数都没有小于等于 $y$ 的素因子。对每个符号分别使用前面的估计，得到

$$
\frac1y\sum_{j=1}^y \bigl(\log I(m_j^-)+\log I(m_j^+)\bigr)
=O(\log y/y).
$$

所有项都非负，故存在**同一个** $j$，两项都为 $O(\log y/y)$。对 $k=jD_y$，左右归一化因子 $k/(k\pm1)=1+O(1/D_y)$ 一致成立，因此两个比值都至少为 $e^\gamma\log y-O(1/\log y)$。记 $B(n)$ 的十进制位数为 $d_B(n)$。使用同样的 $y$，得

$$
\log\log B(n)=e^{-\gamma}n+O(1/n),\qquad
\frac{d_B(n)}{d(n)}\longrightarrow 1.
$$

两侧条件可以改变具体的最小整数，却保留位数的渐近主项。这篇笔记给出该结论的推导；项目的问题状态和这里的推导均不足以认定发表优先权。

### 具体项的精确核验

单侧首次九倍跳跃出现在一个 73 位整数，首次十倍跳跃出现在一个 126 位整数。两份程序分别输出完整整数，排除所有更小的数，并核验前一个数的因数和满足所需的不等式。[九倍跳跃](../code/verify_ninth_divisor_jump.py) · [十倍跳跃](../code/verify_tenth_divisor_jump.py)

双侧首次八倍跳跃出现在 $B(8)=2240452507381771738096254983763968406432000$。在不超过这个数的范围内，只有三个整数满足必要条件 $\sigma(k)>8k$。第一个在左邻数处失效，第二个在右邻数处失效，第三个通过两侧检验。[双侧八倍跳跃核验](../code/verify_two_sided_divisor_sums.py)
