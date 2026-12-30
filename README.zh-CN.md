# [Beyond Laver Tables](README.md)

[English](README.md) · [MIT 许可证](LICENSE)

在有限 Laver 表上运行的一个短程序，能蕴含多强的集合论原理？

## [Laver Confluence](laver-confluence/README.zh-CN.md)

每轮往集合中加入两行，在 Laver 运算下取闭包，再降到严格低于当前位置的最高可用位置。每对中的第一行将不同的起始位置送到同一目标。**Laver Confluence** 求使下降过程必定跌破这一目标的最小表阶数。

$$
 \mathrm{LC}(1)=3,\qquad
 \mathrm{LC}(2)\simeq q(q(5)).
$$

这里 $q(k)$ 是首行周期首次达到 $2^k$ 的表阶数。$\simeq$ 表示两边同时有定义，且有定义时相等。**$\mathrm{LC}$ 是否对所有正整数都停机，仍然未知。**

| 阅读入口 | 内容 |
|---|---|
| [规则与完整例子](laver-confluence/README.zh-CN.md) · [Python](laver-confluence/confluence.py) · [核验程序](laver-confluence/check.py) | 每轮加入两个生成元的原始构造，此前称为 *Pair*。 |
| [有限表下界](laver-confluence/finite.zh-CN.md) | 第二项的精确值，以及对所有有定义的输入，用 $q$ 迭代给出的一般下界。 |
| [等价的嵌入原理](laver-confluence/embeddings.zh-CN.md) | I3 背景下的临界点刻画，以及 ZFC 中只用自然数递增函数的版本。 |
| [有条件的反射下界](laver-confluence/reflection.zh-CN.md) · [有限解释](laver-confluence/interpretation.zh-CN.md) | 一枚 super Reinhardt 基数的秩模型推导，以及读回算术反射所需的解释步骤。 |

普通首行周期函数的研究见 [Laver Table Results](https://github.com/hzyhhzy/laver-table-results)。
