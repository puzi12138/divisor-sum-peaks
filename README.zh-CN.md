# 有限移位集上的首次因数和峰值

[English](README.md)

本仓库给出一个一般渐近定理，并收录两个相邻整数特例。研究的是第一个整数 $`k`$，使它的因数和超过预先指定的有限个移位位置的因数和。

## 主定理

令 $`\sigma(m)`$ 为正因数之和，$`I(m)=\sigma(m)/m`$。给定非空有限集 $`H\subset\mathbb Z\setminus\{0\}`$ 和实数 $`t>0`$，令 $`A_H(t)`$ 为满足以下条件的最小正整数 $`k`$。对每个 $`h\in H`$，均有 $`k+h>0`$ 且

```math
\sigma(k)>t\,\sigma(k+h).
```

若 $`M=\max_{h\in H}I(|h|)`$，则当 $`t\to\infty`$ 时有

```math
\log\log A_H(t)=e^{-\gamma}Mt+O_H(1/t).
```

证明还给出无条件的更快误差项。主项常数只由移位的绝对值决定，移位的正负会影响有限位置上的比较。

取 $`H=\{-1\}`$，即与前一个整数比较，可得到单侧因数和跳跃的位数增长定理。取 $`H=\{-1,1\}`$ 时，则需同时超过左右两个邻点的因数和乘以 $`t`$ 所得的阈值。仓库还包括 OEIS A397554 第八项的完整有限候选证书，以及首次九倍、十倍和双侧八倍跳跃的核验程序。

渐近结论来自因数和恒等式、欧拉乘积、最小公倍数构造以及经典素数估计。程序用精确整数运算核验有限候选筛选和素性证书。

## 文件

- [有限移位定理](proofs/divisor-peaks-finite-shifts.zh-CN.md)
- [Finite-shift theorem](proofs/divisor-peaks-finite-shifts.md)
- [相邻跳跃的位数增长](proofs/divisor-jump-growth.zh-CN.md)
- [Digit growth for adjacent jumps](proofs/divisor-jump-growth.md)
- [第八项的精确核验](proofs/divisor-sums.zh-CN.md)
- [The eighth divisor-sum jump](proofs/divisor-sums.md)
- [核验程序](code)

更多课题与成果见[数学研究目录](https://github.com/puzi12138/math-research/blob/main/README.zh-CN.md)。

## 复核

程序只使用 Python 标准库。

```text
python code/verify_divisor_sums.py
python code/verify_two_sided_divisor_sums.py
python code/verify_ninth_divisor_jump.py
python code/verify_tenth_divisor_jump.py
```

有限搜索所需的因数和上界和精确证书都记录在证明稿中。仓库没有声称解决所有关于因数和跳跃的原始趣题。
