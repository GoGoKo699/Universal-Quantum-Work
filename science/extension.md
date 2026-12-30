# Uniform work extraction and the exact energy-tail deficit

## What is minimized

Let $`H=\Delta_S N`$ be the source oscillator with positive spacing, ground energy zero and Gibbs state $`\tau=e^{-\beta H}/Z`$ at fixed positive inverse temperature. Use the [same thermal operations and battery](model_theorem.md), with battery spacing $`\Delta_W>0`$. The input consists of n independent copies of one unknown state, and the battery starts in its ground state. Denote the random battery energy by $`X_n`$. All logs are natural.

Let $`\mathcal F`$ be any nonempty family with mean energies at most $`E_*\lt \infty`$. Write $`Q_K`$ for the projection on number levels K and higher. Define

```math
T_K(\rho)=\mathrm{Tr}(H Q_K\rho),\qquad
L=\lim_{K\to\infty}\sup_{\rho\in\mathcal F}T_K(\rho).
```

The decreasing limit exists between zero and the energy bound. By [the oscillator entropy bound](oscillator.md), all these sources have finite

```math
f(\rho)=\beta^{-1}D(\rho\Vert\tau)
=\mathrm{Tr}(H\rho)+\beta^{-1}(\ln Z-S(\rho)).
```

**Theorem.** For each n, allow any one thermal processor for the whole family. Then

```math
\lim_{n\to\infty}\inf_{\mathcal E_n}
\sup_{\rho\in\mathcal F}
\mathbb E_{\rho,\mathcal E_n}\left|X_n/n-f(\rho)\right|=L .
```

The same limit holds with the nonnegative shortfall $`(f(\rho)-X_n/n)_+`$. Even the infimum over processors informed of the family cannot improve this constant. The [existing universal sequence](universal_protocol.md) attains it without being told the family, the energy bound or any tail function. Thus uniform convergence in mean absolute error is equivalent to uniform integrability of the energy distributions.

## The entropy terms are uniformly harmless

For $`q=\mathrm{Tr}(Q_K\rho)`$ one has $`q\le E_*/(K\Delta_S)`$. Write A and B for the normalized low and high diagonal blocks, omitting any zero-weight term. Pinching the two blocks increases entropy by a number between zero and the binary entropy $`h(q)`$. Indeed pinching is a mixture of two unitaries, and the isometry copying the block flag to a qubit bounds the increase by the entropy of that qubit via the triangle inequality for entropy. The pinched entropy equals

```math
h(q)+(1-q)S(A)+qS(B).
```

The [Gibbs replacement](thermal_cutoff.md) has output $`\sigma_K=(1-q)A+q\tau_K`$. Its entropy lies between the average of the two component entropies and that average plus $`h(q)`$, by the entropy-of-mixing inequalities. Consequently

```math
|S(\rho)-S(\sigma_K)|
\le h(q)+qS(B)+qS(\tau_K).
```

The Gibbs states on truncated ladders have uniformly bounded energy and entropy, since removing the upper tail cannot increase the mean energy. The bound (O4) of [the oscillator account](oscillator.md) gives

```math
 qS(B)\le q\,g(E_*/(q\Delta_S)),\qquad
 g(x)=(1+x)\ln(1+x)-x\ln x .
```

This tends uniformly to zero since $`g(x)\le1+\ln(1+x)`$. Thus the finite-dimensional continuous functions $`S(\sigma_K)`$ converge uniformly to $`S(\rho)`$ on the energy ball. In particular the entropy is continuous there, even for coherent source states. Compare the general energy-constrained continuity framework of [Winter](https://arxiv.org/abs/1507.07775).

The energy of the compressed state is precisely

```math
\mathrm{Tr}(H\rho)-T_K(\rho)+q\,\mathrm{Tr}(H_K\tau_K).
```

Since $`Z_K\to Z`$, subtraction now shows, uniformly on the energy ball,

```math
 f(\rho)-f_K(\rho)=T_K(\rho)+o(1),\qquad
 f_K(\rho)=\beta^{-1}D(\sigma_K\Vert\tau_K).
```

Only the tail **energy** can leave a nonvanishing deficit. A small tail probability alone does not control it.

## Achievability by the same sequence

[Equations (U35)–(U40)](universal_protocol.md) give a deterministic cutoff $`K(n)\to\infty`$ and a source-uniform error $`r_n\to0`$ such that

```math
\mathbb E_\rho |X_n/n-f_{K(n)}(\rho)|\le r_n .
```

This is the estimate at the retained rate. The finite Gibbs ancillas, consumed training inputs and ground-state battery are all counted as there. The preceding uniform identity and the triangle inequality bound the worst-case absolute error by $`\sup_{\rho\in\mathcal F} T_{K(n)}+o(1)`$, tending to L. Shortfall is bounded by absolute error.

## A family can hide the full deficit

Choose states $`\rho_j\in\mathcal F`$ at increasing cutoffs $`K_j\to\infty`$ whose tail energies approach L. A subsequence converges in trace norm to a state $`\rho_*`$ in the energy ball, possibly outside the family. For compactness, the high block has trace at most $`E_*/(K\Delta_S)`$ and the off-diagonal blocks have trace norms at most $`\sqrt{q(1-q)}`$ by factoring through the square root of the state. Finite blocks are totally bounded, and the energy bound is closed by lower semicontinuity. For any fixed J, eventually

```math
\mathrm{Tr}(H\rho_j)\ge
\mathrm{Tr}(H(I-Q_J)\rho_j)+T_{K_j}(\rho_j).
```

Take the lower limit, then send J to infinity. The uniform entropy argument gives

```math
\liminf_j f(\rho_j)\ge f(\rho_*)+L.
```

The limiting state is a physically valid input to every processor regardless of the performance promise on the family.

### A bounded test for an unbounded battery

Set $`C=E_*+\ln Z/\beta`$ and $`Y_n=\min(X_n/n,C)`$. The cap dominates all target rates, so the actual shortfall is at least $`f(\rho)-Y_n`$. Use the [battery relative-entropy budget (V2)](converse.md) for the limiting state, followed by measurement of battery energy. Put $`\lambda_n=\beta(1-n^{-1/2})`$ for $`n>1`$. Relative entropy to the exponentially tilted Gibbs law gives

```math
\lambda_n n\,\mathbb E_{\rho_*}Y_n
\le n\beta f(\rho_*)+\ln Z_W+
\ln\mathbb E_{\tau_W}\exp(\lambda_n nY_n).
```

The last expectation is at most
$`[Z_W(1-e^{-(\beta-\lambda_n)\Delta_W})]^{-1}`$
by summing the geometric series. Its logarithm is $`O(\ln n)`$. Thus uniformly over processors $`\mathbb E_{\rho_*}Y_n\le f(\rho_*)+o(1)`$. This argument needs neither an output entropy assumption nor a strong converse.

For each n choose j so large that $`f(\rho_j)\ge f(\rho_*)+L-1/n`$ and the one-copy trace distance to the limit is at most $`1/n^2`$. Tensor telescoping and data processing give at most $`1/n`$ total variation between the two battery readouts. Boundedness of Y transfers the expectation bound with loss at most $`C/n`$. The worst-case mean shortfall is therefore at least $`L-o(1)`$ for every allowed processor. This completes both minimax claims.

## Examples and interpretation

- On the whole energy ball take a mixture of the ground state and level m, with upper population $`E_*/(m\Delta_S)`$ for m sufficiently large. Its tail above any smaller cutoff carries the full energy bound, so L equals $`E_*`$. The same holds for pure superpositions with these populations.
- A common bound B on the moment $`\mathrm{Tr}(H^{1+s}\rho)`$ for fixed positive s gives $`T_K\le B/(K\Delta_S)^s`$. Uniform convergence follows. No moment beyond the first is required if the energy distributions are already uniformly integrable.
- Knowing the family permits an ordinary estimator to compromise between nearby rate values. A work processor must also satisfy the thermodynamic budget on the limiting input. That constraint accounts for the entire one-sided loss.

[Watanabe and Takagi](https://pmc.ncbi.nlm.nih.gov/articles/PMC12957447/) and the [related-work comparison](../references/related_work.md) give the background on universal extraction. The formula here uses the exact uniform retained-rate bound and determines the remaining minimax error for arbitrary energy-bounded oscillator families. It is a statement about battery-energy error per copy, with no claim of computational efficiency or uniform exact-level concentration.

Run `python3 verification/check_extension.py` for a rare-excitation example with a limiting state outside the family.

[Overview](../README.md) · [Learning route](../learning/README.md) · [Check the examples](../verification/check_extension.py)
