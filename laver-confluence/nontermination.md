# [Laver Confluence is not total](nontermination.zh-CN.md)

[中文](nontermination.zh-CN.md) · [Original rule](README.md) · [Finite-table identities](finite.md) · [Embedding formulations](embeddings.md)

**Theorem.** For every integer $n\ge1024$, no finite binary Laver table passes the original Laver Confluence test. In particular the search for $\mathrm{LC}(1024)$ runs forever. The bound need not be optimal.

This is a paper proof. The column method comes from [Zhiqiu Cao's manuscript on Laver table yarns, sections 7–10 and 18](https://github.com/ZhiqiuCao/AI-for-googology/blob/main/googology-related-en/09_Yarn_Function_Totality_and_Uniform_Arithmetical_Reflection.pdf). We give the needed arguments below. The proof uses only finite tables and a finite recursion. It requires no set model, reflection theorem or large-cardinal hypothesis.

## The idea

Two available rows satisfy $Q=PJ$, where $J$ moves one step along the main sequence. This lets us read a point one step farther back after changing coordinates. A change of coordinates may consume almost all the remaining space. Section 4 shows how to go back many steps while spending just the last column of a block.

We then mark a point if it can exclude marks on all earlier points, allowing for future changes of coordinates. A marked point with the required witness rules out marks farther back. Yet our ability to read the preceding point forces just such a mark.

## 1. Stages and moves

Suppose a table $A_s$ passes at $n\ge1024$. Use [the finite-table notation](finite.md). Write $H$ for the first index with $c_H=s$, $d=H-n>0$ and $v_i=c_{d+i}$ for $0\le i\le n$. Write $AB$ for composition, right factor first, and $Ax$ for the action on a height $x$. Powers mean composition powers. We use

$$
 (A\star B)A=AB,\qquad h(A\star B)=A(h(B)).
$$

Every action is nondecreasing, never lowers a height, and is strictly increasing before saturation. The first moved height of a nonidentity row $A$ is $h(A)$. Thus if $B$ fixes all heights below $x$, then $A\star B$ fixes all heights below $Ax$.

Let $B_t$ be the cumulative closure after adding pair $t$, starting with pair zero. These closures contain the identity and are closed under composition by [section 1 of the finite bounds](finite.md). Write

$$
 b_0=s,\qquad b_{t+1}=\max\{h(R):R\in B_t,\ h(R)<b_t\}.
$$

Keep stages $t<d$ up to and including the round producing a value below $v_0$. At stage $t$ a height is **live** if it is strictly below $b_t$, and **readable** if it is live and equals $h(R)$ for some $R\in B_t$.

A move from $t$ to a retained $u\ge t$ is any row $D\in B_u$, including the identity. It sends a height $x$ to $Dx$ and a row $R$ to $D\star R$. It preserves readability of surviving heights. A product of moves is a move. If the final image is live, all intermediate images were live, since bounds decrease and actions never lower heights.

The two rows added at $t$ are

$$
 X_t=K_{t+1}^{\,d-t-1}\star K_t,\qquad Y_t=JX_t .
$$

Each $X_t$ has height $c_t$, sends $c_t$ to $v_0$ and sends $v_i$ to $v_{i+1}$ for $i<n$. Indeed $K_{t+1}^{d-t-1}$ fixes $c_t$ and translates the sequence starting at $c_{t+1}$ to the one starting at $v_0$. Also $X_t\star X_t=K_d$ by left distributivity. Hence $B_0$ contains all $K_{d+i}$. In particular $b_t\ge v_{n-t}$ for $0\le t\le n$ as long as the rounds exist, and success requires $d>n$.

For $t\ge1$ we have two rows

$$
 P=K_d\star X_1=J\star X_0,\qquad Q=Y_0=PJ .
$$

The middle equality follows by shifting the indices in $X_0$ by one and using $K_d K_2^{d-2}=K_2^{d-1}$. The latter identity follows by iterating $K_{r+1}K_r=K_r^2$. We have $Qv_i=v_{i+2}$ and $Pv_{i+1}=v_{i+2}$ whenever the indicated indices are in range.

## 2. Five heights per column

For increasing columns of readable heights $U,V$, both numbered from 0 to $h$, write $U\to V$ if $U_h<V_0$ and for each $1\le r\le h$ there is a local row $W\in B_t$ fixing everything below $U_0$ with

$$
 WU_i=V_i\quad(i<r),\qquad WV_{r-1}\le V_r. \tag{1}
$$

Call $W$ a witness at $r$. An edge transports along a move $D$ by using $D\star W$ whenever the columns survive. Edges compose. For $U\to V\to Z$ take witnesses $W,L$ at $r$. Then $L\star W$ works because $L$ fixes $U$ and

$$
 (L\star W)Z_{r-1}=LW V_{r-1}\le L V_r<L Z_{r-1}\le Z_r .
$$

Set

$$
 (e_0,e_1,e_2,e_3,e_4)=(5,4,8,16,36),\qquad N=\sum_i e_i=69,
$$

$$
 f_i=i+\sum_{k\le i}e_k,\qquad (f_0,\ldots,f_4)=(5,10,19,36,73).
$$

Take fourteen consecutive columns

$$
 C^j_i=v_{f_i+(j-1)N},\qquad 1\le j\le14,\quad 0\le i\le4 .
$$

At stage 5 all are readable since $73+13\cdot69=970<n-5$. We have edges from $(v_0,\ldots,v_4)$ to $C^1$ and from each $C^j$ to the next. Indeed, take the product $K_d^{e_0}\cdots K_{d+4}^{e_4}$. For the first edge use only its first $r$ factors at $r$. It sends $v_i$ to $v_{f_i}$ for $i<r$, and sends $v_{f_{r-1}}$ at most to $v_{f_r}$ since $2f_{r-1}-(r-1)\le f_r$. Transport by the full product repeatedly. It advances all indices from 4 onward by $N$, and $73<5+N$.

We also need a single row $L_j$ satisfying

$$
 L_j c_i=C^j_i\ (0\le i\le3),\qquad L_j C^j_3\le C^j_4. \tag{2}
$$

Take $L_1=X_0^6 X_1^5 X_2^9 X_3^{17}$. The exponents are $f_0+1$ and $f_i-f_{i-1}$. Since $X_i$ fixes $c_k$ for $k<i$ and sends $c_i$ to $v_0$, this has the stated images. On $v_{36}$ the total shift is $37$, giving $v_{73}$. This last step explains the choice $e_4=36$. For the next column use $L_{j+1}=W\star L_j$ with the witness at 4 from $C^j$ to $C^{j+1}$. It fixes the inputs $c_i$ through $i=3$, and

$$
 L_{j+1} C^{j+1}_3\le W C^j_4<W C^{j+1}_3\le C^{j+1}_4 .
$$

Only (2) is needed at the low end.

## 3. Reading one step farther back

From now on $t\ge5$. Keep a row $F\in B_t$, initially the identity. Under a move $D$ replace $F$ by $DF$. Use the live columns $F C^j$ with $j\ge2$. At this stage allow indices

$$
 0\le m\le M_t=\left\lfloor\frac{t-5}{N}\right\rfloor,\qquad
 a_m(F)=F c_{d-m}.
$$

We also evaluate $a_m$ for future indices when needed. Every index used is at most $d$, and all these points are below the first column under consideration. They need not yet be readable.

Given $U$, let $G_m(F,U)$ say that $a=a_m(F)$ is readable, $a<U_0$, and there is a row $R\in B_t$ fixing all heights below $a$ with

$$
 Ra=U_0,\qquad R U_0\le U_1. \tag{3}
$$

This depends only on the point and the first two coordinates. It transports by $D\star R$ whenever $DU_1$ is live. It also passes unchanged along an edge, by using $W\star R$ for the witness $W$ at 1. Indeed $W$ fixes $a$ and $WRU_0\le WU_1<WV_0\le V_1$. Thus $G_0$ holds on every live $F C^j$ by the first edge in section 2.

The useful pair of rows is

$$
 P'=K_{d+3}^{N-1}P,\qquad Q'=K_{d+3}^{N-2}Q .
$$

Both send $C^1$ to $C^2$. For $0\le i<d$,

$$
 P'c_{d-i}=Q'c_{d-i-1}. \tag{4}
$$

Indeed the common value before padding is at most $Pv_0<Pv_1=v_2$, below $v_3$.

**One-step rule.** Let $U=FC^j$ with $j\ge2$. For every move $D$ to stage $u$ with $DU_3$ live, if $i+1\le M_u$ and $G_i(DF,DU)$ holds, there is a further move $E$ at that same stage such that $EDU_2$ is live and $G_{i+1}(EDF,EDU)$ holds.

Take the witness $W$ at 3 from $F C^1$ to $U$, and put $A=DWF$. Then for $k\le2$,

$$
 A C^1_k=DU_k,\qquad A C^2_2\le DW U_2\le DU_3 .
$$

The rows $A\star P'$ and $E=A\star Q'$ both map the first three coordinates of $DU$ onto those of $A C^2$. Since $W$ fixes the candidate points, (4) gives

$$
 (A\star P')a_i(DF)=A P'c_{d-i}=A Q'c_{d-i-1}=E a_{i+1}(DF).
$$

Transport the witness for $G_i$ along $A\star P'$. Its image is exactly the witness required for $G_{i+1}$ after $E$. This proves the rule.

The rule passes to a later column $V$ along any edge $U\to V$ of four-coordinate prefixes, with $F$ unchanged. Given $D$ keeping $DV_3$ live, let $W$ be the witness at 3. Apply the rule at $U$ to $DW$. We have $DWU_3<DWV_2\le DV_3$, the first three coordinates agree with $DV$, and $W$ fixes all the points $a_i(F)$. Thus the conclusion at $U$ gives exactly the claimed conclusion at $V$.

## 4. Reading any allowed point at the cost of one column

Start at $U=F C^j$ and fix $m\le M_t$. There is a chain of $m$ edges of four-coordinate columns starting at $(U_0,\ldots,U_3)$, all coordinates strictly below $U_4$.

To see this, first use $(c_0,\ldots,c_3)$ as the starting column. The row $Y_t$ sends $c_i$ to $c_{i+1}$ for $i<t$, since $X_t$ fixes $c_i$ there. Repeated self-application starting at $Y_t$ gives rows of heights $c_i$ which shift this sequence from $c_i$ onward, up to $c_t$. Use the first four exponents of section 2 to make the edges on this sequence. The product now has shift $33$. Even the last index is at most $3+33m\le t$. Apply the row $F L_j$ from (2) to this chain. The first column is as claimed. All source coordinates are below $C^j_3$, so all images are below $U_4$.

Call these columns $S^0,\ldots,S^m$. The one-step rule holds at each of them, and $G_0$ holds at the last. Now go backwards. Suppose a move $D$ keeps $DS^{k+1}_2$ live and gives $G_i(DF,DS^{k+1})$. Take the witness $W$ at 2 for $S^k\to S^{k+1}$. Then

$$
 DW S^k_3 < DW S^{k+1}_1\le D S^{k+1}_2.
$$

The first two coordinates match, and $W$ fixes all candidate points. Apply the rule at $S^k$ with $DW$ to get $G_{i+1}$ there after a move retaining coordinate 2. Beginning with the identity and $i=0$, this gives a move retaining $U_2$ and realizing $G_m$ at $U$.

**Compression.** In a live consecutive block of at least two columns $F C^j,\ldots,F C^k$ with $j\ge2$, one can realize $G_m$ at the first column while keeping every column except possibly the last. Indeed apply the preceding result to the last column $V$ and call the resulting move $D$. For the edge from the first column to $V$, take the witness $W$ at 2. The move $DW$ realizes the same condition at the first column. Every earlier column ends below $V_0$, and $DWV_0\le DV_2$ is live. This argument also works on a suffix of a block. Earlier columns then survive as well.

## 5. A finite marking rule

Define a Boolean value $\mathsf{Mark}_m(F;p)$ at a stage $t$ for $m\le M_t$ and a live height $p$. Define the marks simultaneously for all stages in order of **decreasing** $m$. Write $a=a_m(F)$.

The mark holds if $a$ is readable and there are a local row $L$ fixing all heights below $a$ and a height $z$ with

$$
 La\le z<p
$$

such that the following exclusion holds. For every move $D$ to any stage $u\ge t$ keeping $Dz$ live,

$$
 \forall j\ (m<j\le M_u\ \Longrightarrow\
 \neg\mathsf{Mark}_j(DF;DLa)). \tag{5}
$$

All moves in this definition are within our one finite system of retained stages. Even at later stages the indices queried are strictly larger, so this is a finite definition.

Three facts follow directly.

1. Raising $p$ preserves the mark. A move $E$ keeping $Ep$ live also preserves it, with $F$ replaced by $EF$. Use $E\star L$ and $Ez$. A violation after a further move $D$ would violate (5) for $DE$.
2. The dependence on $F$ is only through the points $a_j(F)$ for $j\ge m$, including indices allowed at future stages. This follows by downward induction since applying the same row to equal lists preserves equality.
3. If $R$ fixes everything below $a_m(F)$, replacing $F$ by $RF$ does not affect a mark of index $j>m$ at the same bound, provided $a_m(F)$ is live. All the points used by that mark are strictly below $a_m(F)$.

**Exclusion lemma.** Suppose $G_m(F,U)$ and $\mathsf{Mark}_m(F;U_0)$ both hold. Then for every move $D$ keeping $DU_1$ live, all marks $\mathsf{Mark}_j(DF;DU_0)$ with $j>m$ allowed at the target are false.

Take $R$ from (3) and $L,z$ from the mark. Then

$$
 Rz<RU_0\le U_1,\qquad RLa\ge Ra=U_0 .
$$

If $\mathsf{Mark}_j(DF;DU_0)$ held, then $\mathsf{Mark}_j(DRF;DRLa)$ would hold by the unchanged lower points and the increase of the bound. This contradicts (5) for $DR$, which keeps $DRz$ live.

The exclusion passes to any later column $V$ with $U\to V$. For a move $D$ keeping $DV_1$ live, apply the lemma to $DW$ where $W$ is the witness at 1. We have $DWU_1<DWV_0\le DV_1$, $DWU_0=DV_0$, and $W$ fixes the candidate points. Thus the same exclusion holds at $V$.

## 6. Six columns exclude every mark

Suppose there are six live consecutive columns beginning at $U=FC^k$, $k\ge2$, and $\mathsf{Mark}_m(F;U_0)$ holds.

First advance $N$ stages with no change of coordinates. The first five columns survive. Indeed the two last top coordinates have indices differing by $N$. All $N$ intervening heights, counting the greater endpoint and excluding the smaller, are readable images under $F$ of $v_i$'s. Each round can lose at most one of these old heights by the greedy rule. The fifth top is at least $v_0$, so success cannot intervene. Under the assumption that the table passes, all these stages exist. The allowed index bound has now increased by one.

Use compression on the five columns to obtain $G_m$ at the first, retaining four. Then use compression on columns two through four to obtain $G_{m+1}$ at the second, retaining three. Earlier witnesses and the mark transport along the moves. Denote the resulting first three columns by $U,V,W$ and the updated factor again by $F$.

The exclusion lemma at $U$ gives its conclusion at both $V$ and $W$. But the witness $R$ for $G_{m+1}(F,V)$ gives $\mathsf{Mark}_{m+1}(F;W_0)$. Indeed take $L=R$ and $z=V_1<W_0$. The exclusion at $V$ supplies (5), since $La_{m+1}(F)=V_0$. This contradicts the exclusion at $W$ with the identity move.

## 7. The initial contradiction

Return to stage 5, with $F$ the identity. At $V=C^8$ take the witness $R$ for $G_0$. Try to mark index zero at the first coordinate of $C^9$ using $L=R$ and $z=V_1$.

* If this works, the six columns $C^9,\ldots,C^{14}$ contradict section 6.
* Otherwise (5) fails. There is a move $D$ keeping $DV_1$ live and giving a mark of some allowed index $j>0$ at $DV_0$. Take the witness $W$ at 1 from $C^2$ to $V$. The move $DW$ keeps $C^2,\ldots,C^7$ live because $DWV_0\le DV_1$. It gives the same mark at the first coordinate of the image of $C^2$, since $WC^2_0=V_0$ and $W$ fixes all candidate points. Again section 6 gives a contradiction.

This proves the theorem. In particular the equivalent embedding principles fail in their stated settings. The argument does not refute any of the large-cardinal hypotheses examined as conditional consequences of totality.
