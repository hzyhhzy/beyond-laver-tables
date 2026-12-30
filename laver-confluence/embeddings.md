# [An embedding principle for Laver Confluence](embeddings.zh-CN.md)

[中文](embeddings.zh-CN.md) · [Definition](README.md) · [Finite bounds](finite.md) · [Reflection](reflection.md)

Start at the $d$-th point of a critical sequence. At each step, remove the last pair of generators and go up to the least critical point above the current one that the remaining generators can produce. After $d-1$ steps, call the result $\rho_d$.

**Can this process advance arbitrarily many places along the original critical sequence?** No. Combining the equivalence below with the [finite nontermination proof](nontermination.md) gives $\rho_d\le\kappa_{d+1023}$ for every $d\ge1$ under I3. The equivalent existence statement of section 4, using only increasing maps of the natural numbers, is false in ZFC.

## 1. A formulation under I3

Work in ZFC and suppose $j:V_\lambda\to V_\lambda$ is a nontrivial elementary embedding. Use the usual presentation with cofinal critical sequence

$$
 \kappa_0=\operatorname{crit}(j),\qquad
 \kappa_{i+1}=j(\kappa_i),\qquad \lambda=\sup_{i<\omega}\kappa_i .
$$

The critical point is the least ordinal moved. Use $\circ$ for ordinary composition and $\star$ for application of embeddings,

$$
 a\star b=\bigcup_{\xi<\lambda}a(b\restriction V_\xi).
$$

In particular $\operatorname{crit}(a\star b)=a(\operatorname{crit}(b))$. See [Laver, section 1 and Theorems 11–12](https://arxiv.org/pdf/math/9204204).

Set $k_0=j$, $k_{i+1}=k_i\star k_i$. Start with the empty list $L_0$. Apply $k_d$ to each entry in order and append $k_d$,

$$
 L_{d+1}=\langle k_d\star x:x\in L_d\rangle
 {}^{\frown}\langle k_d\rangle .
$$

For instance $L_1=(j)$ and $L_2=(k_1\star j,k_1)$. Write $L_d=(x_0,\ldots,x_{d-1})$. For $1\le r\le d$, let $C_{d,r}$ be the set of critical points of all finite application terms in the first $r$ pairs

$$
 (x_0,j\circ x_0),\ \ldots,\ (x_{r-1},j\circ x_{r-1}).
$$

At each new $r$, form the closure using just that prefix. Set $\alpha_d=\kappa_d$, then for $r=d-1,d-2,\ldots,1$ set

$$
 \alpha_r=\min\{\xi\in C_{d,r}:\xi>\alpha_{r+1}\},
 \qquad \rho_d=\alpha_1 .
$$

In particular $\rho_1=\kappa_1$.

**Theorem.** For every positive integer $n$,

$$
 \boxed{\mathrm{LC}(n)\downarrow\quad\Longleftrightarrow\quad
 \exists d\ge1\quad \rho_d>\kappa_{d+n-1}.}
$$

The down arrow means that the computation returns a value. In particular

$$
 \boxed{\operatorname{Tot}(\mathrm{LC})\quad\Longleftrightarrow\quad
 \forall m<\omega\ \exists d\ge1\quad \rho_d>j^m(\kappa_d).}
 \tag{P}
$$

Here $j^m$ denotes ordinary iteration. The width $d$ can depend on $m$.

## 2. Why backward minimization works

Left self-distributivity gives $k_{i+1}=j\star k_i$ by induction. Thus $\operatorname{crit}(k_i)=\kappa_i$. The first entry $x_0$ of $L_d$ satisfies $x_0\star x_0=k_d$. This holds at $d=1$, and increasing the width applies $k_d\star$ to both sides. Repeated self-application now generates $k_{d+1},k_{d+2},\ldots$. Every nonempty prefix therefore supplies all $\kappa_{d+t}$. The minima exist and

$$
 \kappa_d\le\rho_d\le\kappa_{2d-1}.
$$

For a given ceiling $\theta$, consider a chain

$$
 \theta\ge\beta_1>\cdots>\beta_d\ge\kappa_d,
 \qquad \beta_r\in C_{d,r}.
 \tag{1}
$$

It exists exactly when $\rho_d\le\theta$. Any such chain satisfies $\beta_r\ge\alpha_r$ by backward induction. Conversely the $\alpha_r$ themselves give the required chain if the ceiling permits it. The program maximizes from above and this argument minimizes from below. Both test the existence of the same chain.

## 3. Passing between embeddings and finite tables

Enumerate the critical points generated from $j$ under application in increasing order as $\gamma_0,\gamma_1,\ldots$. The sequence $\kappa_i$ picks out some of these points. Its indices generally differ from the $\gamma$ indices.

By [Laver, Theorems 11–12](https://arxiv.org/pdf/math/9204204#page=12) and [Dougherty–Jech, sections 7–8](https://arxiv.org/pdf/math/9209202#page=28), the quotient at $\gamma_s$ is the ordinary $2^s$-element table $A_s$ with generator 1. Projection preserves application and sends composition to $a\circ_s b=a\star_s(b+1)-1$ modulo $2^s$. A term with critical point $\gamma_t$ has projected height $\min(t,s)$. Adding composition introduces no further critical points. The application identities reduce a mixed term to a composition of application terms, and the critical point of a composition is the smaller of the two critical points.

The image of $k_i$ is $K_i$. Moreover

$$
 x_i=(k_{d-1}\circ\cdots\circ k_{i+1})\star k_i
 =k_{i+1}^{\,d-i-1}\star k_i .
$$

The first equality follows by applying a composite. The second repeatedly uses $k_{t+1}\circ k_t=k_t\circ k_t$ starting on the left. Thus $x_i$ projects to the program's $z$, and $j\circ x_i$ to its companion $1\star_s(z+1)-1$. Every finite closure is exactly the image of the corresponding application closure. To lift a generated row, keep the same term and parentheses.

For width $d=H-n$ the cutoff satisfies

$$
 \kappa_{d+n-1}<\gamma_s\le\kappa_{d+n}.
$$

The smallest such table has $\gamma_{s-1}=\kappa_{d+n-1}$. If (1) holds with $\theta=\kappa_{d+n-1}$, the chain remains visible at every cutoff of this width, so all these tables fail by the [greedy criterion](finite.md). Conversely if the smallest table fails, lifting its unsaturated heights gives (1) with precisely this ceiling. Hence at least one table passes at width $d$ exactly when $\rho_d>\kappa_{d+n-1}$. This proves the theorem, including the strict inequality.

## 4. An equivalent principle in ZFC

Asking for a **genuine** I3 embedding satisfying the right side of (P) would assert both I3 and totality. The following version quantifies over an algebra on natural numbers.

Take an algebra $A$ generated by a single map $j$ with these properties.

* Its elements are strictly increasing nonidentity maps of $\mathbb N$ to itself. Let $c(a)$ be the least natural number moved by $a$.
* The operation $\star$ is left self-distributive, $a\star(b\star x)=(a\star b)\star(a\star x)$, and $c(a\star b)=a(c(b))$. Every element is a finite application term in $j$.
* Every natural number occurs as a critical point $c(a)$.

Adjoin the identity $e$ with $e\star a=a$, $a\star e=e$, $c(e)=+\infty$. Define $\kappa_i,k_i,L_d$ as in section 1. Here $\kappa_0=c(j)=0$.

We can represent a composition of two factors by an ordered pair, so $A$ need not be closed under composition. For each $x_i$ use the two generators $(e,x_i)$ and $(j,x_i)$. Close the first $r$ pairs of generators under the operation

$$
 (a,b)\diamond(u,v)=
 \big(a\star(b\star u),\,a\star(b\star v)\big),
 \qquad h(a,b)=\min(c(a),c(b)).
$$

Use the resulting $h$-values for $C_{d,r}$ and define $\rho_d$ as before.

**Theorem in ZFC.** Laver Confluence is total if and only if such an $A,j$ exists with

$$
 \forall m\in\mathbb N\ \exists d\ge1\quad\rho_d>j^m(\kappa_d).
$$

**Proof.** Totality gives arbitrarily large $H$ since a passing table has $H>n$. Thus for each $i$ some finite table has $K_i\ne0$. This is [Dougherty–Jech, Theorem 4.4(vii)](https://arxiv.org/pdf/math/9209202#page=14). Their section 7 constructs the required monogenic embedding algebra with every natural number a critical point.

For any algebra satisfying the three conditions, [their Theorem 8.1(a) and its proof](https://arxiv.org/pdf/math/9209202#page=29) give the standard monogenic projections $\pi_s$ with generator 1 and projected height $\min(c(a),s)$. Put $\pi_s(e)=0$ and

$$
 \widehat{\pi}_s(a,b)=\pi_s(a)\circ_s\pi_s(b).
$$

The two application identities of [section 1 of the finite proof](finite.md) show that $\widehat{\pi}_s$ sends $\diamond$ to $\star_s$. A composition in a finite table is the identity exactly when both factors are. A nonzero left factor cannot output 1 in any column, and a zero left factor acts as the identity. Projecting to every smaller table therefore gives height $\min(h(a,b),s)$ for the pair.

Sections 2 and 3 now apply with $\gamma_t=t$. They show that the algebra obtained from totality satisfies the displayed condition and that an algebra satisfying it yields totality. This proves both directions.

There is also an exact value formula in this natural-number presentation. Whenever the set is nonempty, put

$$
 d_n=\min\{d\ge1:\rho_d>\kappa_{d+n-1}\}.
$$

The least passing exponent is then

$$
 \mathrm{LC}(n)=\kappa_{d_n+n-1}+1 .
$$

For instance $d=1$ gives equality $\rho_1=\kappa_1$. At width two, $\rho_2$ is strictly above $\kappa_2$. Hence $d_1=2$ and $\mathrm{LC}(1)=\kappa_2+1=3$.
