# [Finite bounds for Laver Confluence](finite.zh-CN.md)

[中文](finite.zh-CN.md) · [Definition](README.md) · [Checks](check.py) · [Embedding formulation](embeddings.md)

Let $q(k)$ be the least $s$ for which row 1 of $A_s$ has period $2^k$. Write $Q(r)=q^{[r]}(1)$ for $r$ iterations, with $Q(0)=1$. All functions here can be partial.

**Theorem.** The first two values satisfy

$$
 \mathrm{LC}(1)=3,\qquad \mathrm{LC}(2)\simeq q(q(5)).
$$

The symbol $\simeq$ means that each side is defined if and only if the other is, and their values then agree. More generally, put

$$
 b_0=1,\qquad b_{k+1}=b_k+Q(b_k+1)-1.
$$

Whenever $\mathrm{LC}(n)$ exists, all calls on the right below exist and

$$
 \boxed{\mathrm{LC}(n)\ge Q(b_{n-1}+n).}
$$

For example, $b_1=3$ and $b_2=q(5)+2$, so $\mathrm{LC}(3)\ge q^{[q(5)+5]}(1)$ whenever the left side exists. The proof works in finite tables throughout.

## 1. Heights and two products

Use the [notation of the program](README.md). In $A_s$ define composition and the action of a row on heights by

$$
 a\circ b=a\star(b+1)-1\bmod 2^s,\qquad
 F_a(t)=h(a\star (2^t\bmod 2^s)),\quad 0\le t\le s.
$$

For the underlying finite-table facts, see [Dougherty and Jech](https://arxiv.org/abs/math/9209202) and [the calculation of position actions and composition in sections 2–3](https://github.com/hzyhhzy/laver-table-results/blob/main/blty/finite.md). Reduction to a smaller table preserves $\star$. Row periods are powers of two and stay the same or double when $s$ increases by one. In particular

$$
 h(a\star x)=F_a(h(x)).
$$

Indeed, in every projection the output vanishes precisely when the row period divides the column. Thus $F_a$ is strictly increasing until it reaches $s$. Its first moved height is $h(a)$ for $a\ne0$. Below that height the row projects to zero, the identity row. At $t=h(a)$ its projection to $A_{t+1}$ is $2^t$, whose period divides $2^t$. The action of row zero is the identity.

Composition acts right factor first. Its identity is zero. Left self-distributivity and composition give

$$
\begin{aligned}
 (a\circ b)\star x&=a\star(b\star x),\\
 a\star(b\circ x)&=(a\star b)\circ(a\star x),\\
 (a\star b)\circ a&=a\circ b,\\
 F_{a\circ b}&=F_a\circ F_b,\qquad
 F_{a\star b}\circ F_a=F_a\circ F_b .
\end{aligned}
$$

In particular a nonempty finite application closure is closed under composition. To reduce $a\circ b$, repeatedly replace the pair $(a,b)$ by $(a\star b,a)$ until a zero occurs. While both entries stay nonzero the first entry strictly increases. A zero factor can be deleted.

Recall $K_0=J=1$, $K_{i+1}=J\star K_i$, $c_i=h(K_i)$. Left self-distributivity gives $K_{i+1}=K_i\star K_i$ by induction. Hence $c_i$ strictly increases until $c_H=s$. We have $F_J(c_t)=c_{t+1}$ and, by induction using the last identity above,

$$
 F_{K_i}(c_t)=c_{t+1}\qquad(i\le t<H).
$$

For every $i<H$ the uncapped height satisfies $c_i+1=Q(i)$. In fact a term of height $c_i<s$ first becomes nonzero at exponent $c_i+1$. Then $J\star K_i$ is nonzero precisely when the period of row 1 exceeds $2^{c_i}$. This first happens at $q(c_i+1)$, if it happens at all. Conversely, if an iterate $Q(i)$ exists, projection gives $h(K_i)=Q(i)-1$ in every table of exponent at least $Q(i)$. In particular the initial uncapped heights are $0,1,2,4$, and the next two, when present, are $q(5)-1$ and $q(q(5))-1$.

## 2. Why the rows meet

At width $d$ the pair added at stage $i$ is

$$
 Z_i^d=K_{i+1}^{\,d-i-1}\star K_i,\qquad R_i^d=J\circ Z_i^d ,
$$

where powers denote composition. Since $K_{t+1}\circ K_t=K_t\circ K_t$, reducing adjacent factors from the left gives

$$
 K_{i+1}^{\,d-i-1}=K_{d-1}\circ\cdots\circ K_{i+1}.
$$

An empty product is the identity. Equivalently, to increase width by one, apply $K_d\star$ to each old first row, then append $K_d$. This gives

$$
\begin{aligned}
 h(Z_i^d)&=c_i,& Z_i^d\star Z_i^d&=K_d,\\
 F_{Z_i^d}(c_i)&=c_d,& F_{Z_i^d}(c_t)&=c_{t+1}\quad(d\le t<H).
\end{aligned}
$$

For the square, apply left self-distributivity at each increase of width. For the final identity, the product above takes $c_{i+1+j}$ to $c_{d+j}$. Intertwining its action with that of $K_i$ gives the claim. In particular the first pair alone generates $K_d,K_{d+1},\ldots,K_H$.

Let $B_i^d$ be the cumulative closure after stage $i$. **Failure** at positive width means exactly that there is a chain

$$
 s>z_0>\cdots>z_{d-1}\ge c_d,\qquad z_i\in h[B_i^d].
 \tag{1}
$$

The greedy choices of the program dominate any such chain step by step. Conversely a failed run supplies one. In particular success requires $d>n$, since $c_{H-1},\ldots,c_d$ are available from the start.

## 3. A lower bound for every input

At stage $t<d$ the closure contains every height below $c_{t+1}$. Indeed,

$$
 R_t^d=(J\star Z_t^d)\circ J\equiv J\pmod {2^{c_{t+1}}}.
$$

The first factor has height $c_{t+1}$. In the projection, $J$ generates the whole table by successive applications to column 1. Lift the same terms back to get the indicated heights.

Put $Z=Z_0^d$. For $0\le j\le n-2$ the map $F_Z^{j+1}$ sends $[0,c_d)$ strictly increasingly into $[c_{d+j},c_{d+j+1})$. Application closure lets us use these images as soon as their arguments are available.

In a passing table, begin a chain with $c_{H-1}$. Its length is $b_0=1$. For $k=0,\ldots,n-2$ suppose we have already used $t=b_k$ steps. Necessarily $t<d$, since reaching $d$ would give (1). At stage $t$ take the block

$$
 F_Z^{j+1}(c_{t+1}-1),\ \ldots,\ F_Z^{j+1}(0),
 \qquad j=n-2-k .
$$

The block lies strictly below the preceding one, in the next interval down. Every entry is available at its first stage and stays available. If the chain ever reached length $d$, its first $d$ terms would contradict success. We therefore get length $t+c_{t+1}=b_{k+1}<d$. This also verifies existence of the iterates used at each step. Finally

$$
 s\ge c_{H-1}+1=Q(d+n-1)\ge Q(b_{n-1}+n).
$$

For any passing width, reducing to exponent $c_{H-1}+1$ preserves $H$ and success. A failing chain below that cut would lift by using the same terms. Consequently every defined value is itself an iterate $Q(d+n-1)$ for the least passing width $d$.

**Two consequences.** If $\mathrm{LC}(n+1)$ is defined, project its passing table to exponent $c_{H-1}$. The new first-zero index is $H-1$. Decreasing the input by one preserves the width and the threshold, so a failed chain would lift to the original table. Hence $\mathrm{LC}(n)$ is defined and strictly smaller. Also, totality forces unbounded first-row periods. Indeed $H>n$ gives arbitrarily long initial segments of the strictly increasing iterates $Q(i)$, and the period at $Q(i+1)$ is $2^{Q(i)}$.

## 4. A transport lemma for the first interval

We need two finite facts to show that the bound for $n=2$ is sharp. In $A_s$ put $E_r=2^s-2^r$ for $0\le r<s$. Then

$$
 E_r\circ y=E_r+(y\bmod 2^r),\qquad
 h(x)=r,\quad x\star x=0\quad\Longrightarrow\quad x=E_r.
 \tag{2}
$$

For the first formula row $E_r$ lists $E_r+1,\ldots,2^s-1,0$ periodically. For $0<j<2^r$ row $E_r+j$ has period less than $2^r$, since its nonzero entries before zero strictly increase above the row number. Its entries in columns $E_r+1$ and 1 thus agree. The recursion gives the list, including the case $r=0$ with only zero.

For uniqueness, induct on $s$. If $r=s-1$ there is only one possibility. Otherwise projection leaves one further candidate $a=2^{s-1}-2^r$. For $0<j<2^r$ the period of row $a+j$ in the smaller table is less than $2^r$, hence at most $2^r$ in the larger table. Its entries in columns $a+1$ and 1 agree. Recursion gives $a\star j=a+j$ up to and including $j=2^r$. Thus $a\star 2^r=2^{s-1}$, so $a\star a\ne0$.

Fix $t<d$ with $c_{d+1}\le s$. Read width $d$ in $A_{c_{d+1}}$ and width $t+1$ in $A_{c_{t+2}}$. Closures below mean their projections to these tables. With $P=K_{d-1}\circ\cdots\circ K_{t+1}$ we have

$$
 B_t^d=\{P\star y:y\in B_t^{t+1}\}.
 \tag{3}
$$

Here $F_P(c_{t+2})=c_{d+1}$, so the period divides $2^{c_{t+2}}$ and the lift of $y$ does not matter. Left self-distributivity reduces (3) to checking the generators. Section 2 gives $P\star Z_i^{t+1}=Z_i^d$ for $i\le t$.

For the second rows, $J\star Z_i^d$ has height $r=c_{i+1}$ and sends $r$ to $c_{d+1}$. Hence (2) gives $R_i^d=E_r\circ J=1-2^r$ modulo the table size. The small table gives the same expression. If $t+1=d$ the result follows already. Otherwise put $p=c_{t+1}$ and $b=c_d$. The first moved height of $P$ is $p$ and $F_P(p)=b$, so modulo $2^b$ we have $P=E_p$ and $P\star J=1-2^p$. Transporting $E_r\star E_r=0$ from the small table gives $P\star E_r=E_{F_P(r)}$ in the large table by (2). Consequently

$$
 P\star R_i^{t+1}= E_{F_P(r)}\circ(P\star J)
 =\begin{cases}
 E_r+1 & r<p,\\
 E_b+(2^b-2^p+1)& r=p .
 \end{cases}
$$

Both values are $1-2^r$ modulo the large table size. This proves (3).

## 5. The exact second value

Section 3 forces $d\ge4$ when $n=2$. Thus any passing table sees $c_5$ and has exponent at least $Q(5)=q(q(5))$.

Conversely assume $Q(5)$ exists. At $s=c_5+1$ we have $H=6$, $d=4$. A chain (1) would satisfy

$$
 c_5\ge z_0>z_1>z_2>z_3\ge c_4.
$$

Both $z_1$ and $z_2$ survive projection to $A_{c_5}$. By (3) at $t=1$,

$$
 z_1=F_{K_3}(F_{K_2}(x))\quad\text{for some }x<c_3=4.
$$

In $A_6$ the sequence is $(1,2,12,48,0)$ and $12\star8=32$, so $c_4\ge6$ and $F_{K_2}(3)=5$ in the larger table. Hence $z_1\le F_{K_3}(5)$. At $t=2$, (3) gives $z_2=F_{K_3}(y)$ for $y<c_4$. Thus $y<5$ and $z_2\le F_{K_3}(4)=c_4$, contradicting $z_2>z_3\ge c_4$. This proves the reverse implication and equality. The [worked example](README.md) proves the first value.

The transport in (3) uses precisely the cutoff $c_{d+1}$. It does not give the same description for all higher intervals.
