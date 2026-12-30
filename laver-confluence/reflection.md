# [A conditional reflection lower bound](reflection.zh-CN.md)

> [!NOTE]
> This earlier argument assumes totality. The [finite proof](nontermination.md) refutes that premise. No inconsistency of the target theory follows.

[中文](reflection.zh-CN.md) · [Definition](README.md) · [Finite bounds](finite.md) · [Equivalent principle](embeddings.md) · [Finite interpretation](interpretation.md)

The numerical results in this repository use only finite tables. This note asks a different question. **If Laver Confluence is total, what can one infer about proofs in a strong set theory?**

The proof has two parts. Sections 2–4 prove a rank-model implication in choiceless set theory from explicit hypotheses. Passing from the program to those hypotheses and reading back arithmetic requires the [finite interpretation](interpretation.md). That application of the finite-label construction is a research argument. The arithmetic conclusion below is conditional on that interpretation, including its uniformity in proof codes. No large-cardinal existence or termination claim is assumed as a conclusion of the finite bounds.

## 1. The target

Let $T$ be Gödel–Bernays set theory with **no choice axioms**, augmented by one super Reinhardt cardinal. The same critical point must work for every ordinal target,

$$
 \exists\kappa\ \forall\alpha\in\mathrm{Ord}\ \exists j\quad
 j:V\prec V,\qquad \operatorname{crit}(j)=\kappa,\qquad j(\kappa)>\alpha.
$$

Here $j$ is a class and elementarity concerns the language of sets. For a recursive presentation one can require a cofinal embedding preserving bounded formulas, using the cofinality criterion for elementarity. The model below supplies full elementarity. There is no requirement of a class choosing $j$ for all $\alpha$.

Write $P=\operatorname{Tot}(\mathrm{LC})$. The proposed arithmetic implication, subject to the interpretation just stated, is

$$
 \mathsf{PA}+P\ \vdash\ \operatorname{RFN}_{\Sigma^0_1}(T).
 \tag{1}
$$

Uniform reflection here says that whenever a $T$-proof establishes a coded existential arithmetic assertion with a bounded check, a witness passing that check exists. The formula, input and proof all vary. In particular (1) would rule out a proof of $P$ in consistent $T$. The comparison concerns the provability of totality.

## 2. A local rank lemma

Work inside a model of ZF. All sequences, satisfaction predicates and quantifiers below are internal. Call a limit ordinal $\theta>\omega$ *inaccessible* here if no function from a set of rank below $\theta$ to $\theta$ has cofinal range. This choiceless condition suffices for the model construction.

Use ranks $Y_j=V_{\Lambda_j}$ for $0\le j\le4$, with increasing inaccessible heights and $Y_0\prec Y_1\prec Y_2\prec Y_3$. Write $\Lambda=\Lambda_0$. Suppose we have elementary maps

$$
 D,Q,R,R',W,H,H',S_i:Y_3\longrightarrow Y_4\qquad(i<\omega)
$$

in a common set of maps. Each sends $\Lambda_j$ to $\Lambda_{j+1}$ for $j<3$. Use ordinary composition, right factor first. Assume the following data.

**1.** For some $\xi<\Lambda$, $W$ fixes $V_\xi$ pointwise. On $Y_0$ the equations $RD=QD$ and $R'W=RW$ hold. For $G=Q\restriction Y_0$ we have the **whole graph** identity $Q(G)=R'\restriction Y_1$.

**2.** The sequence $r=\langle\rho_i:i<\omega\rangle$ is strictly increasing. For $\mu=\operatorname{crit}(H)<\xi$ we have

$$
 \operatorname{crit}(S_i)=\rho_i,\qquad S_i(\rho_i)=\mu,\qquad
 S_i(\mu)=H(\mu)=\operatorname{crit}(H').
 \tag{2}
$$

**3.** Both $D$ and $Q$ fix $V_{\rho_0}$ pointwise. We have $D(\rho_i)=Q(\rho_{i+1})$ for every $i$, and $D(\mu)+\omega\cdot2<\xi$.

**Conclusion.** In $(V_\mu,\mathcal P(V_\mu),\in)$, all but finitely many of the $\rho_i$ are super Reinhardt. The power set is taken in the surrounding work model.

First, $\mu$ is inaccessible in the stated sense. A critical point of such a rank embedding is a limit above $\omega$. A cofinal function from a lower-rank set to $\mu$ would have its domain and all its values fixed by $H$, yet its image would have to be cofinal in $H(\mu)>\mu$. The ranks here contain the function and all sets needed to check this. In particular $\sigma=\sup_i\rho_i<\mu$. The shift in hypothesis 3 gives

$$
 D(r)=\langle Q(\rho_{i+1}):i<\omega\rangle,\qquad D(\sigma)=Q(\sigma).
 \tag{3}
$$

We will need the following range inclusion. If $x\in Y_0$ and $z=D(x)\in V_\xi$, then

$$
 Q(z)=R(z)=R'(z)=Q(G)(z)\in Q(\operatorname{ran}G).
$$

The first equality uses $QD=RD$. The second uses $W(z)=z$. The third uses the whole graph identity, at a point whose membership in the range of $Q$ has yet to be proved. By elementarity of $Q$ we get

$$
 D(x)\in V_\xi\quad\Longrightarrow\quad D(x)\in\operatorname{ran}G
 \qquad(x\in Y_0).
 \tag{4}
$$

## 3. A least counterexample invariant under removing the first entry

Let $A(\eta,a,b)$ mean that some elementary self-embedding of the **set** $V_\eta$ has critical point $a$ and sends $a$ to at least $b$. This is a fixed formula using satisfaction for a set structure.

If $\rho_i$ fails to be super Reinhardt in the two-sorted structure at $\mu$, its possible first images have a least upper bound $\gamma_i<\mu$, taking zero for the empty set. This ordinal is definable from $\mu,\rho_i$. By (2), $S_{i+1}$ and $H$ agree on those two parameters, so

$$
 S_{i+1}(\gamma_i)=H(\gamma_i)=\gamma_i.
$$

Since $S_{i+1}(\rho_{i+1})=\mu$, this forces $\gamma_i<\rho_{i+1}$. Thus $\neg A(\mu,\rho_i,\rho_{i+1})$.

Suppose there are infinitely many such failures. Write $\Psi(\eta,p)$ for the assertion that $\neg A(\eta,p_i,p_{i+1})$ holds for infinitely many $i$. Define

$$
 \delta=\min\{\eta>\sigma:\eta\text{ is inaccessible and }\Psi(\eta,r)\}.
$$

The witness $\mu$ ensures $\delta\le\mu$. Crucially, **$\mu$ is absent from the defining formula**. Removing one entry does not affect infinitely many failures. Equation (3) thus gives the same least ordinal after applying $D$ or $Q$. With $\tau=\delta+\omega\cdot2$ we obtain

$$
 D(\delta)=Q(\delta),\qquad D(\tau)=Q(\tau)<\xi .
 \tag{5}
$$

The argument only requires satisfaction and the bounded-rank objects used to check these formulas, all present below the relevant high ranks.

## 4. Recovering and iterating one graph

By (4) and (5), $f=G^{-1}D\restriction V_\tau$ is well defined. Its values lie in $V_\tau$ because $D(x)\in V_{Q(\tau)}$ and $G$ is a restriction of $Q$. The restrictions of $D$ and $Q$ are elementary from $V_\tau$ into the same rank. Since $Qf=D$ on this domain, $f:V_\tau\prec V_\tau$. Injectivity, (3) and (5) give

$$
 f(\delta)=\delta,\qquad\operatorname{crit}(f)=\rho_0,\qquad
 f(\rho_i)=\rho_{i+1}.
$$

Take $j_0=f\restriction V_\delta$ and recursively let $j_{i+1}=f(j_i)$. Here $f$ acts on each **graph as a set**. The graph and satisfaction relation used to check elementarity fit in $V_\tau$. The two extra blocks of length $\omega$ allow coding of formulas and finite assignments. Because $f$ fixes $\delta$, induction gives elementary self-embeddings $j_i$ of $V_\delta$ with critical point $\rho_i$ and first image $\rho_{i+1}$. This contradicts $\Psi(\delta,r)$ and proves the local lemma.

## 5. From the rank model to arithmetic

The structure $\mathcal S=(V_\mu,\mathcal P(V_\mu),\in)$ satisfies the required choiceless class theory. The surrounding model supplies all internal subclasses for comprehension. For replacement with class parameters, the ranks of the images of any set in $V_\mu$ are bounded below $\mu$ by its inaccessibility. Graphs of the self-embeddings are classes in $\mathcal S$. Section 4 gives the additional axiom. Its existential quantifier is internal and singles out no particular external index $i$.

Assume now the [finite interpretation and witness recovery](interpretation.md). Transfer the given proof, formula and numerical inputs to the work model using their numeral codes. Its set satisfaction relation for $\mathcal S$ validates each proof line by induction. The resulting arithmetic witness is a natural number of the work model. Recover an external witness by putting its name, a bounded verification certificate and the numeral chains for the input in one finite realization. This is the step that requires the arithmetic part of the interpretation. Merely knowing that the work model has some internal witness would not suffice.

With this uniform recovery we obtain (1). A proof of $P$ in $T$ would now give $T$ a proof of its own consistency by applying reflection to a contradiction. Gödel's second incompleteness theorem excludes this if $T$ is consistent. The separate [finite proof](nontermination.md) settles $P$ directly.
