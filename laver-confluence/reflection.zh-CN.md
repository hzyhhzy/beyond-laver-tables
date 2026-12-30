# [一个有条件的算术反射下界](reflection.md)

> [!NOTE]
> 这份早期推导以全停为前提。[有限表反证](nontermination.zh-CN.md)已否定这个前提，无法据此推出目标理论不一致。

[English](reflection.md) · [定义](README.zh-CN.md) · [有限表下界](finite.zh-CN.md) · [等价原理](embeddings.zh-CN.md) · [有限解释](interpretation.zh-CN.md)

数值下界只用有限表。本篇研究另一个问题。**假如 Laver Confluence 对所有正整数都停机，可以由此推知哪些强集合论的证明具有算术可靠性？**

第 2 至 4 节在无选择的集合论中，从明确列出的映射条件证明一个秩模型引理。从程序得到这些条件，再从模型读回算术见证，依赖[有限解释](interpretation.zh-CN.md)。将有限标签构造用于本程序是研究中的推导，下面的算术结论以这套解释成立且能统一处理证明码为条件。有限表下界本身没有给出大基数的存在性或程序全停。

## 1. 目标

令 $T$ 是不含集合选择、全局选择和类选择的 Gödel–Bernays 集合论，加一枚 super Reinhardt 基数。所有序数目标共用同一个临界点。

$$
 \exists\kappa\ \forall\alpha\in\mathrm{Ord}\ \exists j\quad
 j:V\prec V,\qquad \operatorname{crit}(j)=\kappa,\qquad j(\kappa)>\alpha.
$$

$j$ 是类，初等性只对集合语言要求。取递归公理化时，可用共尾且保持有界公式的嵌入表述，应用共尾嵌入的初等性判据。下文的模型直接给出完全初等性。这里不要求有一个类函数为所有 $\alpha$ 同时选出 $j$。

记 $P=\operatorname{Tot}(\mathrm{LC})$。在上述解释条件下，目标蕴含为

$$
 \mathsf{PA}+P\ \vdash\ \operatorname{RFN}_{\Sigma^0_1}(T).
 \tag{1}
$$

这里的统一反射指，只要 $T$ 证明了一个用有界条件检验的算术存在命题，就确实有通过检验的见证。公式码、数值输入和证明码都可以变化。特别地，如果 (1) 成立且 $T$ 一致，则 $T$ 无法证明 $P$。这里比较的是全停断言的可证性。

## 2. 局部秩模型引理

在一个 ZF 模型内工作，下面的序列、满足关系和量词全部按内部理解。此处称极限序数 $\theta>\omega$ **不可达**，指不存在从秩低于 $\theta$ 的集合到 $\theta$ 的共尾函数。这一无选择版本足够用于模型构造。

令 $Y_j=V_{\Lambda_j}$，其中 $0\le j\le4$，各高度严格递增且不可达，$Y_0\prec Y_1\prec Y_2\prec Y_3$。记 $\Lambda=\Lambda_0$。假设有收在同一个集合里的初等映射

$$
 D,Q,R,R',W,H,H',S_i:Y_3\longrightarrow Y_4\qquad(i<\omega).
$$

每张映射将 $\Lambda_j$ 送到 $\Lambda_{j+1}$，其中 $j<3$。并置表示复合，右侧先作用。假设满足下列条件。

**1.** 存在 $\xi<\Lambda$ 使 $W$ 逐点固定 $V_\xi$。在 $Y_0$ 上有 $RD=QD$ 和 $R'W=RW$。令 $G=Q\restriction Y_0$，要求**整张图**满足 $Q(G)=R'\restriction Y_1$。

**2.** $r=\langle\rho_i:i<\omega\rangle$ 严格递增。令 $\mu=\operatorname{crit}(H)<\xi$，有

$$
 \operatorname{crit}(S_i)=\rho_i,\qquad S_i(\rho_i)=\mu,\qquad
 S_i(\mu)=H(\mu)=\operatorname{crit}(H').
 \tag{2}
$$

**3.** $D,Q$ 都逐点固定 $V_{\rho_0}$。对所有 $i$ 有 $D(\rho_i)=Q(\rho_{i+1})$，且 $D(\mu)+\omega\cdot2<\xi$。

**结论。** 在 $(V_\mu,\mathcal P(V_\mu),\in)$ 中，除有限个指标之外的 $\rho_i$ 都是 super Reinhardt 基数。幂集取自外层工作模型。

先看 $\mu$。这样的秩嵌入的临界点是大于 $\omega$ 的极限序数。若存在从更低秩集合到 $\mu$ 的共尾函数，沿 $H$ 取像，定义域和值逐点固定，却应共尾于更大的 $H(\mu)$。所需函数和核验对象都处于这些秩段内。所以 $\mu$ 不可达，特别有 $\sigma=\sup_i\rho_i<\mu$。由条件 3，

$$
 D(r)=\langle Q(\rho_{i+1}):i<\omega\rangle,\qquad D(\sigma)=Q(\sigma).
 \tag{3}
$$

若 $x\in Y_0$ 且 $z=D(x)\in V_\xi$，则

$$
 Q(z)=R(z)=R'(z)=Q(G)(z)\in Q(\operatorname{ran}G).
$$

第一个等号用 $QD=RD$，第二个用 $W(z)=z$，第三个用整图等式。此时尚不知道 $z$ 是否落在 $Q$ 的值域内。由 $Q$ 的初等性得到

$$
 D(x)\in V_\xi\quad\Longrightarrow\quad D(x)\in\operatorname{ran}G
 \qquad(x\in Y_0).
 \tag{4}
$$

## 3. 删去首项不变的最小反例

记 $A(\eta,a,b)$ 为存在初等自嵌入 $j:V_\eta\prec V_\eta$ 满足 $\operatorname{crit}j=a,\ j(a)\ge b$。这是关于集合结构的固定公式。若 $\rho_i$ 在 $V_\mu$ 上不是 super Reinhardt，所有此临界点的首像有最小非严格上界 $\gamma_i<\mu$，空集取零。该界只由 $\mu,\rho_i$ 定义。由 (2)，$S_{i+1},H$ 同送这两个参数，故

$$
 S_{i+1}(\gamma_i)=H(\gamma_i)=\gamma_i .
$$

但 $S_{i+1}(\rho_{i+1})=\mu$，故 $\gamma_i<\rho_{i+1}$，即 $\neg A(\mu,\rho_i,\rho_{i+1})$。

若有无穷多个这样的 $i$，写

$$
 \Psi(\eta,p)\quad\Longleftrightarrow\quad
 \forall m<\omega\ \exists i\ge m\ \neg A(\eta,p_i,p_{i+1}).
$$

取

$$
 \delta=\min\{\eta>\sigma:\eta\text{ 不可达且 }\Psi(\eta,r)\}.
$$

$\mu$ 是见证，故 $\delta\le\mu$。**定义式里不写上界 $\mu$**。由 (3) 和删去首项不改变 $\Psi$，$D,Q$ 搬出的最小值相同。由条件 3 就有

$$
 D(\delta)=Q(\delta),\qquad
 D(\delta+\omega\cdot 2)=Q(\delta+\omega\cdot 2)<\xi .
 \tag{5}
$$

此处不要求 $D(\mu)=Q(\mu)$，也不需要把存在见证的公式从 $V_{\Lambda_3}$ 反射到 $V_\xi$。

## 4. 反算并迭代一张集合图

置 $\tau=\delta+\omega\cdot 2$。由 (4)、(5)，$f=G^{-1}D\restriction V_\tau$ 是总函数。其值属于 $V_\tau$，因为 $D(x)\in V_{Q(\tau)}$ 且 $G$ 是 $Q$ 的限制。$D,Q$ 从 $V_\tau$ 到同一 $V_{D(\tau)}$ 初等，$Qf=D$，所以 $f:V_\tau\prec V_\tau$。由单射性和 (3)、(5)，

$$
 f(\delta)=\delta,\qquad
 \operatorname{crit}f=\rho_0,\qquad f(\rho_i)=\rho_{i+1}.
$$

令 $j_0=f\restriction V_\delta$，递归取 $j_{i+1}=f(j_i)$。图 $j_0$ 和检验其初等性的集合满足关系都在 $V_\tau$ 内。用函数图给有限赋值编码，编码秩有与长度无关的有限余量。这里多留一段 $\omega$ 也避免临界编码问题。因 $f$ 固定 $\delta$，内部归纳给出 $j_i$ 全部是 $V_\delta$ 的初等自嵌入，临界点 $\rho_i$，首像 $\rho_{i+1}$。与 $\Psi(\delta,r)$ 矛盾，所称结论成立。

## 5. 从秩模型读回算术

结构 $\mathcal S=(V_\mu,\mathcal P(V_\mu),\in)$ 满足所需的无选择类理论。外层模型提供全部内部子类以验证理解公理。带类参数的函数在任何 $V_\mu$ 中的集合上，值的秩都有小于 $\mu$ 的上界，否则违反不可达性。由此得到带类参数的替代。自嵌入的图在类域中，第 4 节保证附加公理。这里的存在量词在模型内部解释，无须指定某个外部标准下标 $i$。

现在假设[有限解释和见证读回](interpretation.zh-CN.md)成立。把给定的证明、公式和数值输入按数词编码送入工作模型。在内部用集合结构 $\mathcal S$ 的满足关系逐行归纳，得到算术见证。将它的名称、有界核验证书和输入的数词后继链放进同一份有限实现，从中读回外部见证。这一步需要解释中的算术部分，仅仅得到模型内部的存在性还不够。

有了统一读回就得到式 (1)。若 $T$ 证明 $P$，则 $T$ 可将反射用于矛盾命题，从而证明自身一致性。若 $T$ 一致，哥德尔第二不完备定理排除这一点。另见直接否定 $P$ 的[有限表反证](nontermination.zh-CN.md)。
