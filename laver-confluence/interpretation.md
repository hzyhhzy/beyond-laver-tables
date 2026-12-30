# [From the two rows to the rank-model hypotheses](interpretation.zh-CN.md)

> [!NOTE]
> The [finite nontermination proof](nontermination.md) rules out passing tables at arbitrarily large inputs. This note records the earlier conditional argument.

[中文](interpretation.zh-CN.md) · [Definition](README.md) · [Finite identities](finite.md) · [Rank lemma and reflection](reflection.md)

This note records the proposed use of Zhiqiu Cao's [manuscript on uniform arithmetical reflection](https://github.com/ZhiqiuCao/AI-for-googology/blob/main/googology-related-en/09_Yarn_Function_Totality_and_Uniform_Arithmetical_Reflection.pdf). Section numbers below refer to the English version dated 27 December 2026. See also [the exposition of finite labels and whole graphs](https://github.com/hzyhhzy/laver-table-results/blob/main/blty/reflection.md), sections 6–8 and 10. Those sources treat other inputs to the construction. The two-row calculation below is specific to Laver Confluence.

**Scope.** Sections 1–3 work in a single finite table. Section 4 lists the interpretation steps needed from the cited method, including a change of cutoffs. Section 5 derives the rank hypotheses given those steps. The general label construction and its uniform formalization in arithmetic are dependencies. The unconditional [finite bounds](finite.md) do not use this note.

## 1. Stages and columns

Let $n$ be a sufficiently large passing input. Write $d$ for its width, $J=1$, $u_i=c_i$ for $i<d$, $v_j=c_{d+j}$ for $0\le j<n$, $K=K_d$, $X_i=Z_i^d$. Juxtaposition denotes composition. Round $i$ introduces $X_i,JX_i$. We reserve $H$ below for a row.

Use $A_t$ here for the closure after round $t$, and $b_t$ for the bound just **before** round $t$. Positions at stage $t$ are heights of $A_t$ below $b_t$. Since $K=X_0\star X_0$, all $v_j$ are available from the first stage. Thus $d>n$, and $b_t\ge v_{n-t}$ for $1\le t\le n$. Use stages with $b_t>v_0$. In passing to the next stage, at most one old readable height is lost by the greedy cutoff. Keep the original row numbers even when they agree on all positions currently visible.

A transition from stage $t$ to a later or equal stage $a$ uses any row $L\in A_a$. Apply $F_L$ to positions, $L\star$ to named rows and left composition by $L$ to an accumulated factor. A position outside the readable range stays unavailable since bounds decrease and actions never decrease heights. Composition is available by [finite closure](finite.md). The two ways of updating agree because $L U=(L\star U)L$.

Fix a column height $h\ge10$. Set

$$
 f_i=(h+3)2^i-1,\quad r_0=h+2,\quad
 r_i=(h+3)2^{i-1}-1\ (i\ge1),\quad N=\sum_{i=0}^h r_i=f_h-h .
$$

Start at $t_0>h+50N$ with number domain $0,\ldots,\lfloor(t-h-1)/N\rfloor$ at stage $t\ge t_0$. A column has $h+1$ increasing positions. A link $U\to V$ requires $U_h<V_0$ and, for each $1\le a\le h$, a row fixing positions below $U_0$, sending $U_i$ to $V_i$ for $i<a$, and sending $V_{a-1}$ at most to $V_a$.

For a row $T$ acting as successor on $p_0,p_1,\ldots$ with first moved point $p_0$, put $T_0=T$, $T_{i+1}=T_i\star T_i$ and $M=T_0^{r_0}\cdots T_h^{r_h}$. Starting at $(p_0,\ldots,p_h)$, the $a$-th iterate has entries

$$
 C^a_i=p_{f_i+(a-1)N}\qquad(a\ge1).
$$

Indeed $T_i$ fixes the earlier points and acts as successor from $p_i$ on. The first link uses the prefix $T_0^{r_0}\cdots T_{b-1}^{r_{b-1}}$ as witness for length $b$, since $f_{b-1}+\sum_{i<b}r_i\le f_b$. Transport these witnesses by $M\star$ for subsequent links.

* On the low positions use $T=JX_t$. It advances $u_i$ for $i<t$ and first moves $u_0$. The short chain has the required length because $h+N\lfloor(t-h-1)/N\rfloor<t$. For a column $U$ linked from the base $(u_0,\ldots,u_h)$ with $U_0\ge v_0$, omit the last coordinate and transport by the length-$h$ witness. The resulting short chain stays below $U_h$. The images of $u_2,\ldots,u_t$ between $U_1$ and $U_h$ give more than $N$ old positions. Thus the number domain grows by one before $U_1$ disappears. These properties persist under readable images.
* On the high positions use $T=K$ and $p_i=v_i$. To link the base to $C^1$, for prefix length $a$ take $X_0^{e_0}\cdots X_{a-1}^{e_{a-1}}$, where $e_0=h+3$ and $e_i=(h+3)2^{i-1}$ for $i>0$. Each $X_i$ fixes earlier low points, takes $u_i$ to $v_0$ and advances the high points. Hence this product sends $u_i$ to $v_{f_i}$ for $i<a$ and $v_{f_{a-1}}$ to $v_{f_a}$.

## 2. Which positions are named

A cell is a block of seven increasing positions. Its last six positions must admit a row fixing everything below the second position, sending those six to the first six positions of an available column and sending the sixth target at most to the seventh. Use the low cells $z_i=(u_i,\ldots,u_{i+6})$. For these, shift the generator indices in the length-six base witness by $i+1$. On the high chain take the first seven positions of $C^2,C^3,C^{4+j}$ for the guard $c$, the cell $w$ and the cells $y_j$ respectively, $0\le j\le12$.

For admissibility on adjacent high columns, the row $T_1^{r_0-1}T_2^{r_1}\cdots T_6^{r_5}$ sends $v_{i+1}$ to $v_{f_i}$ for $0\le i\le5$ and $v_{f_5}$ at most to $v_{f_6}$. Transport it along $M$ to obtain the desired witnesses. Leave as many further columns as the finite labeling problem requests. Initially transport all the named data by $(JX_{t_0})^{h+3}$ so that low cells start above the base. Subsequent transitions update this factor by left composition. Choose $n$ after fixing the required high indices, with at least $t_0+h+4$ spare positions. The estimate on $b_{t_0}$ makes the initial arrangement readable.

## 3. Equations of rows

Set $\ell=f_0+N+1$. In the common table use the following rows, for indices with $i+1<d$.

$$
\begin{aligned}
 L&=K_{d+\ell},&
 C_i&=K^{N-2}(J\star X_i)=K^{N-2}(K\star X_{i+1}),\\
 D_i&=C_iJ=K^{N-2}(JX_i),&
 S_i&=K^{N-1}X_i,\\
 C&=C_0,\quad D=D_0,& Q&=CL,\quad B=C\star L=K_{d+f_0+2N},\\
 W&=B^N,& R&=(Q\star C)B,\quad R'=Q\star Q,\\
 H&=K_{d+N-1}^{N},& H'&=K_{d+2N-1}^{N}.
\end{aligned}
$$

In these formulas the factor $J$ never needs to be opened on its own. For $C_i$ use $J\star X_i=K\star X_{i+1}$, obtained by shifting each $K$ index in the product for $X_i$ by one. For $D_i$ use the second generator of round $i$. To compute $B$, each $K_d\star$ advances $K_t$ for $t\ge d$, and $J\star X_0$ advances them from $t=d+1$ on.

On the high sequence $C$ advances $N-1$ places from $v_1$ onward and $Q$ advances $N$ from $v_\ell$. Application by a row advancing $p$ places transports the start of another row's action by $p$ places. Thus $D_i,S_i,Q,R,R',W,H,H'$ each advance $N$ places by the start of $y_0$, whose first index is $f_0+3N$. They advance all the designated $y$ cells and later columns by one column. Include also $K_{d+f_0+3N}^N$ to witness the first move at $y_0$. The auxiliary $C$ need not be a rank map.

The equalities needed in the rank lemma already hold as row equalities,

$$
 RD=QD,\qquad R'W=RW.
$$

Indeed $BC=CL=Q$, whence $RC=(Q\star C)Q=QC$. Also $Q\star L=C\star(L\star L)=B\star B$. Therefore $R'=(Q\star C)(B\star B)$ and $(B\star B)B=BB$ proves the second equation. These equalities persist under left application. We do not cancel $W$ in the table.

## 4. The interpretation being used

The following requirements specify where the finite-to-infinite argument depends on Cao's method. They also identify what must be checked in any independent proof of the conditional result.

1. **Labels and numbers.** Use Cao sections 10–18 with the stage and position cutoffs above. Keep a stage coordinate on every transition. At a fixed stage an arrow fixing a time fixes every earlier position. Under a later arrow $E$, an inserted factor fixing below $w$ becomes a factor fixing below $Ew$ by left application. This is the fixed-slot condition for the records. The short chains and number growth in section 1 are used for induction and successor in the number domain.
2. **Simultaneous maps.** Use primitive recursive codes exceeding every index they reference by at least 20. A code present in the number domain has the necessary rows and positions open. Request a name for $z_i$ for every named number $i$. For each finite collection take a common realization including the computations verifying its codes. The collection argument of Cao sections 15–16 and 21–22 must give one set of maps inside the interpreted model for **all its internal indices**. No single finite stage has all indices.
3. **Cuts and graphs.** Use $y_3,y_5$ as record bounds, transported to $y_4,y_6$. Write $\Lambda_j=\operatorname{Cut}(y_j)$ and $Y_j=V_{\Lambda_j}$. The required interpretation gives the successive inaccessible ranks and elementary maps $Y_3\to Y_4$ of the [rank lemma](reflection.md), carrying earlier cuts to their successors. Strictly separated cells give strictly ordered cuts. A synchronized row fixing below the first position of a cell and moving it beyond the whole cell has that cut as critical point. Composition identities must hold on $Y_0$ by the argument of Cao 17.1.
4. **Application to a graph.** For $G=Q\restriction Y_0$ one needs $Q(G)=R'\restriction Y_1$. Use the whole-graph argument of Cao 22.1 and [equations (16)–(17) of the exposition](https://github.com/hzyhhzy/laver-table-results/blob/main/blty/reflection.md). The assertion about $G$ requires a bounded representative for each input and a correct output for **every** such representative. Input and output representative bounds $y_1,y_3$ move to $y_2,y_4$, within the new record bounds. The moved assertion must therefore read the application row on the entire new domain. Agreement on $Q$-images alone would leave a gap.
5. **Arithmetic recovery.** The construction must work uniformly in PA for finite proof data. Use Cao sections 25–27 to read a bounded verification from a common realization containing witness names and the numeral chains for the original input. This is the requirement used at the end of [the reflection proof](reflection.md).

## 5. Checking the remaining rank hypotheses

Assume these interpretation requirements. Write $\xi=\operatorname{Cut}(w)$ and $\rho_i=\operatorname{Cut}(z_i)$. The first move of $W$ sends the first position of $w$ to that of $y_0$, so $W$ fixes $V_\xi$. Each $S_i$ fixes below the first position of $z_i$ and moves it to $v_{N-1}$, beyond the cell. Hence $\rho_i=\operatorname{crit}(S_i)$, and the common set of maps supplies the internal sequence $r$.

For $t>i+6$, $D_t$ sends $z_i$ to $z_{i+1}$. If an adjacent comparison of cuts were nonincreasing, transporting that comparison six times using one sufficiently late $D_t$ would contradict $\rho_i<\rho_{i+7}$. Since $Dz_i=Cz_{i+1}=Qz_{i+1}$ as cells, $D(\rho_i)=Q(\rho_{i+1})$. Both maps fix $V_{\rho_0}$.

Each cell $S_i z_i$ starts at $v_{N-1}$ and ends below $v_N$. The row $H$ fixes everything below its first position and moves that position to $v_{2N-1}$. Thus every such cut is $\mu=\operatorname{crit}(H)$. Both $H S_i z_i$ and $S_i S_i z_i$ start at $v_{2N-1}$ and end below $v_{2N}$. Using $H'$ gives $S_i(\mu)=H(\mu)=\operatorname{crit}(H')$. This identification uses the extra rows, since agreement of first positions alone would not identify the cuts.

Finally $D S_0z_0$ ends below $v_{2N}$, whereas $w$ starts at $v_{2N+f_0}$. Hence $D(\mu)<\xi$ and inaccessibility of $\xi$ gives $D(\mu)+\omega\cdot2<\xi$. This supplies the remaining hypotheses of the [local rank lemma](reflection.md).
