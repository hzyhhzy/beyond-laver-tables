# [Laver Confluence](README.zh-CN.md)

[中文](README.zh-CN.md) · [Repository](../README.md) · [Python](confluence.py) · [Checks](check.py)

> [!IMPORTANT]
> **The original search never halts for $n\ge1024$.** [Finite proof](nontermination.md). The program below retains its original rule.

In each ordinary binary Laver table, build a sequence of pairs of rows. Each new pair gives more choices for the next step of a strictly descending sequence. Can the sequence stay above a designated height for the entire run?

**Laver Confluence**, written $\mathrm{LC}$, returns the first table exponent for which the answer is **no**. The name refers to the first row of each pair. These rows move different starting heights to one common height. The working name was *Pair*.

## The rule

Fix a positive input $n$. Try $s=1,2,\ldots$ in order. Write $m=2^s$ and use the residues $0,\ldots,m-1$ in the ordinary Laver table $A_s$. The last row and column are numbered zero. The third clause below applies for $a,b>0$.

$$
 0\star b=b,\qquad a\star 0=0,\qquad
 a\star b=(a\star(b-1))\star ((a+1)\bmod m).
$$

The height $h(x)$ of a positive residue is the number of trailing zeros in its binary expansion. Set $h(0)=s$. Form

$$
 J=1,\quad K_0=J,\quad K_{i+1}=J\star K_i,\quad c_i=h(K_i).
$$

Stop at the first $K_H=0$. Set $d=H-n$. Skip this table if $d\le0$.

Begin with an empty set $B$ and a bound $b=s$. For $i=0,\ldots,d-1$, perform three steps.

1. Start at $z=K_i$. Replace $z$ by $K_{i+1}\star z$ exactly $d-i-1$ times.
2. Add $z$ and $1\star(z+1)-1$ to $B$, taking arithmetic modulo $m$. Close $B$ under $\star$, keeping every previous row.
3. Set $b$ to the **largest** height in $B$ strictly below the old $b$. If $b<c_d$, return $s$.

If all $d$ steps finish without returning, try the next table. The first pair supplies height zero, so the maximum always exists when needed. [The finite proof](finite.md) explains why the heights $c_i$ increase and why greedy descent works.

## A complete run

For $n=1$, the table $A_1$ is skipped. In $A_2$ there is one step. The bound reaches the threshold $1$, so it does not pass. In $A_3$ we have $K=(1,2,4,0)$, $d=2$ and threshold $c_2=2$.

| Step | New pair | Heights available after closure | New bound |
|---|---|---|---|
| 0 | $(3,7)$ | $0,2,3$ | 2 |
| 1 | $(2,5)$ | $0,1,2,3$ | 1 |

The bound first falls below $2$ on the second step. Thus $\mathrm{LC}(1)=3$.

## What is known

* [Finite lower bounds](finite.md) give $\mathrm{LC}(2)\simeq q(q(5))$ and a general lower bound by iterating the first-row period function $q$. Here $\simeq$ includes simultaneous definedness.
* [An equivalent principle](embeddings.md) describes totality by successive choices of critical points. It has both a rank-embedding formulation under I3 and an algebraic formulation in ZFC.
* [A reflection argument](reflection.md) studies the consequences of totality for a theory with a super Reinhardt cardinal. The argument identifies the additional finite-interpretation assumptions it uses.

**Open question.** What is the first input with no passing table? By [projection](finite.md), the inputs that do pass form an initial segment.

## Running the definition

From the repository root, with Python 3.8 or later and no dependencies, run

```sh
python laver-confluence/confluence.py
python laver-confluence/check.py
```

The first command prints `3`. The second checks small tables independently. In the program `x & -x` stores $2^{h(x)}$ for positive $x$. The definition uses mathematical recursion. Even the second input is beyond a direct search with this implementation.
