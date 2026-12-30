# [Beyond Laver Tables](README.md)

[English](README.md) · [MIT 许可证](LICENSE)

> [!IMPORTANT]
> **Laver Confluence（Pair）的全停猜想已被否定。** 对每个 $n\ge1024$，原程序都不停机。[有限表反证见此](laver-confluence/nontermination.zh-CN.md)。首个失败输入仍未知。

在有限 Laver 表上运行的一个短程序，能蕴含多强的集合论原理？

## [Laver Confluence](laver-confluence/README.zh-CN.md)

每轮往集合中加入两行，在 Laver 运算下取闭包，再降到严格低于当前位置的最高可用位置。每对中的第一行将不同的起始位置送到同一目标。**Laver Confluence** 求使下降过程必定跌破这一目标的最小表阶数。

$$
 \mathrm{LC}(1)=3,\qquad
 \mathrm{LC}(2)\simeq q(q(5)).
$$

这里 $q(k)$ 是首行周期首次达到 $2^k$ 的表阶数。$\simeq$ 表示两边同时有定义，且有定义时相等。

| 阅读入口 | 内容 |
|---|---|
| [不停机证明](laver-confluence/nontermination.zh-CN.md) | 只用有限表证明 $n\ge1024$ 时没有任何一张表能通过。 |
| [规则与完整例子](laver-confluence/README.zh-CN.md) · [Python](laver-confluence/confluence.py) · [核验程序](laver-confluence/check.py) | 每轮加入两个生成元的原始构造，此前称为 *Pair*。 |
| [有限表下界](laver-confluence/finite.zh-CN.md) | 第二项的精确值，以及对所有有定义的输入，用 $q$ 迭代给出的一般下界。 |
| [等价的嵌入原理](laver-confluence/embeddings.zh-CN.md) | I3 背景下的临界点刻画，以及 ZFC 中只用自然数递增函数的版本。 |
| [早期的条件推导](laver-confluence/reflection.zh-CN.md) · [有限解释](laver-confluence/interpretation.zh-CN.md) | 这条路线以全停为前提。全停失败对 super Reinhardt 基数的一致性没有给出结论。 |

普通首行周期函数的研究见 [Laver Table Results](https://github.com/hzyhhzy/laver-table-results)。
