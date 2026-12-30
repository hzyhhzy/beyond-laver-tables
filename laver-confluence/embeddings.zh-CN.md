# [Laver Confluence 的嵌入刻画](embeddings.md)

[English](embeddings.md) · [定义](README.zh-CN.md) · [有限表下界](finite.zh-CN.md) · [算术反射](reflection.zh-CN.md)

**核心问题。** 从第 $d$ 个临界点往上走，每次取下一个能生成的临界点，走完一步就撤掉最后一对生成元。总共走 $d-1$ 步，终点记作 $\rho_d$。相对原始嵌入 $j$ 的临界序列，这样能前进无界多个位置吗？

**不能。** 在给定 I3 嵌入的背景下，由下文的等价刻画和[有限表反证](nontermination.zh-CN.md)可知，每个 $d\ge1$ 都满足 $\rho_d\le\kappa_{d+1023}$。第 4 节在 ZFC 中只用自然数上的递增映射提出的等价存在断言也随之被否定。

## 1. 用一个 I3 嵌入表述

在 ZFC 中，设 $j:V_\lambda\to V_\lambda$ 是非平凡的初等嵌入。它保持集合语言的一阶真值，把某些序数送到更高处。记第一个被移动的序数为 $\kappa_0=\operatorname{crit}(j)$，令

$$
\kappa_{i+1}=j(\kappa_i),\qquad
\lambda=\sup_{i<\omega}\kappa_i .
$$

取临界序列共尾的通常表示。用 $\circ$ 表示函数复合，$\star$ 表示初等嵌入的应用

$$
a\star b=\bigcup_{\xi<\lambda} a(b\restriction V_\xi).
$$

应用把第二张嵌入的临界点送到它在第一张嵌入下的像，即 $\operatorname{crit}(a\star b)=a(\operatorname{crit}b)$。关于这些运算，见 [Laver，第 1 节和定理 11–12](https://arxiv.org/pdf/math/9204204)。

令 $k_0=j$，$k_{i+1}=k_i\star k_i$。从空列 $L_0$ 出发，按原顺序逐项作用，再追加末项，递归定义

$$
L_{d+1}=\langle k_d\star x:x\in L_d\rangle
 {}^{\frown}\langle k_d\rangle .
$$

例如 $L_1=(j)$，$L_2=(k_1\star j,k_1)$。固定 $d\ge1$，写 $L_d=(x_0,\ldots,x_{d-1})$。对每个 $1\le r\le d$，从前 $r$ 对

$$
(x_0,j\circ x_0),\ \ldots,\ (x_{r-1},j\circ x_{r-1})
$$

出发，允许对这些嵌入反复做有限次 $\star$，括号任意。所有所得映射的临界点组成集合 $C_{d,r}$。每次改变 $r$ 都从相应的生成元重新取闭包。

从 $\alpha_d=\kappa_d$ 开始，按 $r=d-1,d-2,\ldots,1$ 的顺序取

$$
\alpha_r=\min\{\xi\in C_{d,r}:\xi>\alpha_{r+1}\},
\qquad \rho_d=\alpha_1 .
$$

对于 $d=1$ 约定 $\rho_1=\kappa_1$。所有最小值都存在，理由见下一节。

**定理。** 对每个正整数 $n$ 都有

$$
\boxed{\quad \mathrm{LC}(n)\downarrow\quad\Longleftrightarrow\quad
 \exists d\ge1\ \rho_d>\kappa_{d+n-1}.\quad}
$$

这里 $\downarrow$ 表示计算最终给出结果。因此

$$
\boxed{\quad \operatorname{Tot}(\mathrm{LC})
 \quad\Longleftrightarrow\quad
 \forall m<\omega\ \exists d\ge1\quad \rho_d>j^m(\kappa_d).\quad} \tag{P}
$$

$j^m$ 是普通复合的 $m$ 次幂。右边要求领先的步数无界，允许 $d$ 随 $m$ 变化。并未要求所有充分大的 $d$ 都成功。

## 2. 为什么可以从下面往上取最小值

左分配律给出 $k_{i+1}=j\star k_i$。这是因为起始情形成立，且
$j\star(k_i\star k_i)=(j\star k_i)\star(j\star k_i)$。所以 $\operatorname{crit}(k_i)=\kappa_i$。

令 $x_0^{(d)}$ 表示 $L_d$ 的首项。由归纳，

$$
x_0^{(d)}\star x_0^{(d)}=k_d .
$$

$d=1$ 时直接成立。增加一列时，等式左边按左分配律变成 $k_d\star (x_0^{(d)}\star x_0^{(d)})=k_{d+1}$。再反复自应用就得到 $k_{d+1},k_{d+2},\ldots$。所以每个非空前缀都能生成所有 $\kappa_{d+t}$。每次取最小值都有候选，且

$$
 \kappa_d\le \rho_d\le \kappa_{2d-1}.
$$

固定一个上界 $\theta$。考虑长度恰为 $d$ 的下降列

$$
 \theta\ge \beta_1>\beta_2>\cdots>\beta_d\ge\kappa_d,
 \qquad \beta_r\in C_{d,r}. \tag{1}
$$

这样的列存在，当且仅当 $\rho_d\le\theta$。一方面，若存在，从末端倒着归纳可得 $\alpha_r\le\beta_r$。另一方面，$\alpha_1,\ldots,\alpha_d$ 本身就是所需的列。

这解释了为何原程序从上方往下取最大值，等价表述却可以从下方往上取最小值。两个方向都在判断同一条受限下降列能不能放得下。

## 3. 与原程序精确对接

### 有限投影

按递增顺序列出 $j$ 单独生成的应用代数中的临界点，记为 $\gamma_0,\gamma_1,\ldots$。$\kappa_i$ 是这列中的若干项，通常不能把 $\kappa_i$ 写成 $\gamma_i$。

由 [Laver 定理 11–12](https://arxiv.org/pdf/math/9204204#page=12) 和 [Dougherty–Jech 第 7–8 节](https://arxiv.org/pdf/math/9209202#page=28)，在 $\gamma_s$ 处截断，得到普通 $2^s$ 元 Laver 表 $A_s$，其生成元为 $1$，单位用 $0$ 表示。投影保应用，也保复合。复合对应

$$
 a\circ_s b=a\star_s(b+1)-1\pmod {2^s}.
$$

若临界点是 $\gamma_t$，则投影的高度是 $\min(t,s)$。非零行的高度为二进制尾零数，零行的高度为 $s$。加入复合不会带来另外的临界点，因复合的临界点为两者的较小者，应用对复合满足分配和结合形式的恒等式。

### 两个生成元

$k_i$ 的投影正是程序的 $K_i$。对任意 $i<d$ 都有

$$
 x_i=(k_{d-1}\circ\cdots\circ k_{i+1})\star k_i
 =(k_{i+1})^{d-i-1}\star k_i .
$$

空复合取恒等映射。第一式由 $(a\circ b)\star c=a\star(b\star c)$ 得出。第二式反复使用 $k_{t+1}\circ k_t=k_t\circ k_t$，从最左边的相邻两项开始化简。因此 $x_i$ 投影为程序第 $i$ 轮的 $z$，$j\circ x_i$ 投影为 $1\star_s(z+1)-1$。每一步的有限闭包恰为相应真实应用闭包的像，因为任一有限表中的生成过程都可以照原括号提升。

### 截到恰当的高度

令 $H$ 为 $K_H$ 首次为零的下标。对输入 $n$，程序使用宽度 $d=H-n$。宽度恰为 $d$ 的表必须满足

$$
 \kappa_{d+n-1}<\gamma_s\le\kappa_{d+n}.
$$

最小的这种表，其最后一个未饱和临界点恰是 $\gamma_{s-1}=\kappa_{d+n-1}$。

原程序在每一步取当时闭包中严格低于上一步的最大高度。只要还没有成功，第一项 $x_0$ 的临界点 $\kappa_0<\kappa_d$ 保证这一步有候选。失败等价于存在一条长 $d$ 的合法下降列始终不低于 $\kappa_d$。若有这样的列，从第一步起归纳，按最大值选出的每一步都至少和该列的相应项一样高。反之失败时贪心本身便给出该列。

取 $\theta=\kappa_{d+n-1}$。如果式 (1) 成立，它在该宽度的任何表里都完整可见，故所有这些表都失败。反过来，如果式 (1) 不成立，最小的那张表就成功。由第 2 节即得定理。临界点上端必须包含 $\kappa_{d+n-1}$，否则会丢掉恰好以该点开头的失败见证。

## 4. 在 ZFC 中去掉 I3 前提

若把 (P) 写成“存在一个真正的 I3 嵌入 $j$ 满足右式”，得到的正是 $I3\land\operatorname{Tot}(\mathrm{LC})$。只量化真正的嵌入，不能凭空去掉它们存在的要求。下面只需自然数上的严格递增函数。

取由一个非恒等函数 $j$ 生成的嵌入代数 $A$，具体条件如下。

* 每个成员都是从 $\mathbb N$ 到 $\mathbb N$ 的严格递增非恒等函数，$c(a)$ 记它移动的最小自然数。
* $A$ 有左分配运算 $\star$，即 $a\star(b\star c)=(a\star b)\star(a\star c)$，满足 $c(a\star b)=a(c(b))$。只用 $j$ 和 $\star$ 即生成整个 $A$。
* 每个自然数都是某个成员的 $c$ 值。

另添恒等函数 $e$，令 $e\star a=a,\ a\star e=e,\ c(e)=+\infty$。按第 1 节定义 $\kappa_i,k_i,L_d$，此时 $\kappa_0=c(j)=0$。

为避免假定 $A$ 对普通复合封闭，直接用有序对表示两个因子的复合。把每一列 $x_i$ 换成两个有序对 $(e,x_i)$ 和 $(j,x_i)$。只用下面的运算取闭包

$$
 (a,b)\diamond(u,v)=
 \big(a\star(b\star u),\,a\star(b\star v)\big),
 \qquad h(a,b)=\min(c(a),c(b)).
$$

在前 $r$ 列的闭包中取全部 $h$ 值作为 $C_{d,r}$，再按第 1 节定义 $\rho_d$。

**无条件的等价式。** ZFC 中，Laver Confluence 全停等价于存在上述 $A,j$，使

$$
 \forall m\in\mathbb N\ \exists d\ge1\quad
 \rho_d>j^m(\kappa_d).
$$

**证明。** 若 $\mathrm{LC}$ 全停，程序中 $K_H$ 首次为零的下标 $H$ 无界，因为输入 $n$ 成功必有 $H>n$。所以对每个 $i$，都有一张表使 $K_i\ne 0$。这就是 [Dougherty–Jech 定理 4.4 (vii)](https://arxiv.org/pdf/math/9209202#page=14) 中的条件。由该文 第 7 节的构造得到如上的单生成嵌入代数，所有自然数均为临界点。

反方向，任一满足三个条件的代数，由[同文定理 8.1(a) 及证明](https://arxiv.org/pdf/math/9209202#page=29)，都给出标准单生成代数的投影。生成元对应行 $1$。若 $c(a)=t$，则 $a$ 在 $A_s$ 中的投影高度为 $\min(t,s)$。该对应对任意选定的生成元按其项值给出。

记普通投影为 $\pi_s$，令 $\pi_s(e)=0$。给有序对取值

$$
 \widehat\pi_s(a,b)=\pi_s(a)\circ_s\pi_s(b).
$$

由 $a\star(u\circ v)=(a\star u)\circ(a\star v)$ 及 $(a\circ b)\star u=a\star(b\star u)$ 的有限表版本，$\widehat\pi_s$ 把 $\diamond$ 变成 $\star_s$。在任一有限表中，复合为单位当且仅当两因子都为单位。事实上，若第一因子非零，该行在任何一列的输出都不可能为 $1$，故复合公式不可能给出 $0$。若第一因子为零，复合等于第二因子。再向所有更小的表投影，便得有序对的高度恰为 $\min(h(a,b),s)$。

因此第 2、3 节的推导逐项适用。此时 $\gamma_t=t$，最小表的阶数就是 $\kappa_{d+n-1}+1$。这既证明了正向构造的代数满足右式，也证明了存在这样的代数就能推出 $\mathrm{LC}$ 全停。$\square$

甚至可以读出精确返回值。若下面的集合非空，令

$$
 d_n=\min\{d\ge1:\rho_d>\kappa_{d+n-1}\}.
$$

由固定宽度的最小表公式和 $\kappa_i$ 的严格递增性，在这个自然数版本中有

$$
 \mathrm{LC}(n)=\kappa_{d_n+n-1}+1 .
$$

例如 $n=1$ 时，$d=1$ 有 $\rho_1=\kappa_1$，并未严格超过。取 $d=2$ 后，$\rho_2$ 是严格大于 $\kappa_2$ 的第一个可选临界点，所以 $d_1=2$。标准代数里 $\kappa_2=2$，于是 $\mathrm{LC}(1)=3$。
