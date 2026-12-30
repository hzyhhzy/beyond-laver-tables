# [Beyond Laver Tables](README.zh-CN.md)

[中文](README.zh-CN.md) · [MIT License](LICENSE)

> [!IMPORTANT]
> **Laver Confluence (Pair) is not total.** For every $n\ge1024$, the original search runs forever. [Read the finite proof](laver-confluence/nontermination.md). The first failing input is unknown.

How much set theory can be encoded in a short computation on finite Laver tables?

## [Laver Confluence](laver-confluence/README.md)

Each round adds two rows to a growing set, closes it under the Laver operation, and descends to the highest available position strictly below the current one. The first rows of the pairs send different starting positions to a common target. **Laver Confluence** asks for the least table exponent at which the descent is forced below that target.

$$
 \mathrm{LC}(1)=3,\qquad
 \mathrm{LC}(2)\simeq q(q(5)).
$$

Here $q(k)$ is the first table exponent at which row 1 has period $2^k$. The two sides of $\simeq$ are defined together and agree whenever defined.

| Read | What it covers |
|---|---|
| [Nontermination](laver-confluence/nontermination.md) | A finite proof that no table passes at $n\ge1024$. |
| [Rule and worked example](laver-confluence/README.md) · [Python](laver-confluence/confluence.py) · [Checks](laver-confluence/check.py) | The original two-generator construction, previously called *Pair*. |
| [Finite lower bounds](laver-confluence/finite.md) | The exact second value and a bound for every defined input by iterating $q$. |
| [Equivalent embedding principle](laver-confluence/embeddings.md) | A critical-point formulation under I3 and a version using increasing maps of $\mathbb N$ in ZFC. |
| [Earlier conditional argument](laver-confluence/reflection.md) · [Finite interpretation](laver-confluence/interpretation.md) | The argument assumed totality. Its failure has no implication for the consistency of super Reinhardt cardinals. |

For work on the ordinary period function, see [Laver Table Results](https://github.com/hzyhhzy/laver-table-results).
