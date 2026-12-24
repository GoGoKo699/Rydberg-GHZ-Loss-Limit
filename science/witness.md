# How fast can excitation create entanglement?

Consider two mathematical copies of the evolving state. Swapping only atom $`i`$ between copies measures its purity. This gives a way to count the atoms entangled with the rest. A strong interaction can change the ordinary swap very quickly. We reduce its weight precisely on configurations in which both the atom and its neighborhood are excited.

## A local measure of progress

Use the [model](model.md). Let $`S_i`$ swap site $`i`$ and let superscripts mark copies. Define the commuting counts

```math
a=R_i^{(1)}+R_i^{(2)},\qquad
M=\sum_{j\sim i}(R_j^{(1)}+R_j^{(2)}).
```

Write $`A`$ for the projection onto $`a\gt0`$. Choose an integer cutoff $`q\ge1`$ and put

```math
f(m)=\min\{m/q,1\},\qquad
O_i=S_i(I-Af(M)),\qquad Q_i=I-O_i.
```

The swap preserves both counts. Its eigenvalues are plus and minus one, so $`Q_i`$ is positive and commutes with the total excitation count across copies. On stable states the weight is one. Contracting the two copies in a product basis gives $`\langle S_i\rangle=\mathrm{Tr}(\rho_i^2)`$ for a normalized pure state with marginal $`\rho_i`$. Thus progress $`\langle Q_i\rangle`$ goes from zero on the initial product to one half at the exact GHZ target. The copies are a proof device.

## Rate inequality

For a normalized vector $`\psi`$, use expectations on $`\psi^{\otimes2}`$ for two-copy operators. Write $`p_i=\langle\psi|R_i|\psi\rangle`$, $`E=\sum_i p_i`$ and $`H_2=H^{(1)}+H^{(2)}`$. We prove

```math
\sum_i |\langle i[H_2,Q_i]\rangle|\le C_q E,
\qquad C_q=4\sqrt{2D/q}\,\Omega+2B\mu_q,
```

where $`\mu_q=\max_{m=0,\ldots,q}m(1-m/q)`$. In particular $`\mu_1=0`$ and $`\mu_q\le q/4`$. The absolute value is outside the expectation. The proof bounds contributions that cross a boundary between excitation sectors.

### 1. Interactions

An edge away from the chosen site preserves every excitation flag and commutes with its swap. For the incident edges, call the sum in both copies $`W`$. The commutator reduces, up to a swap and sign, to $`(W-S_i W S_i)(I-Af(M))`$.

Work in a joint sector of all excitation flags. Each excited neighbor in one copy can couple to the same-copy site before the swap and the opposite-copy site after it. At most $`a`$ of these two terms act, each with norm at most $`B`$. Thus the difference has norm at most $`B a M`$ in this sector. Multiplication by the weight reduces this to $`B a\mu_q`$. The final swap is unitary and preserves the counts, so summing by count sectors costs at most $`2B\mu_q p_i`$ in expectation. This argument allows both copies to carry simultaneous excitations.

### 2. The drive at the chosen site

Local terms summed over both copies commute with the swap. The mask changes only on the transition between zero and one local excitation. The raising block has norm at most $`\sqrt2\,\Omega/2`$ because the two output flags are orthogonal. Let $`P_{b,m}`$ denote the probability of $`a=b,M=m`$. Including the reverse transition, the contribution is bounded by

```math
\sqrt2\,\Omega\sum_m f(m)\sqrt{P_{0,m}P_{1,m}}
\le \sqrt2\,\Omega\sqrt{\langle M\rangle\langle a\rangle/q}.
```

Here $`f(m)^2\le m/q`$ and Cauchy–Schwarz pairs the weighted zero sector with the one sector. Summing over sites uses $`\sum_i\langle M\rangle\le2DE`$ and $`\sum_i\langle a\rangle=2E`$. The result is at most $`2\sqrt{2D/q}\,\Omega E`$.

### 3. The neighboring drives

For a site with $`d_i`$ neighbors, a pattern with $`m`$ excited neighbor legs has $`2d_i-m`$ possible raises. Each resulting pattern has $`m+1`$ possible predecessors. The block between the two count sectors has norm at most

```math
\frac{\Omega}{2}\sqrt{(m+1)(2d_i-m)}.
```

Indeed, bound the norm of each output component by the sum of its incoming norms times the single-leg bound. Square by Cauchy–Schwarz, then sum over outputs. Each input norm squared occurs at most $`2d_i-m`$ times. This works with arbitrarily many levels per leg.

The mask changes by $`1/q`$ only for $`a\gt0`$ and $`m\lt q`$. Write $`w_m=\Pr(a\gt0,M=m)`$. Using the reverse transitions as well, the cost is at most

```math
\Omega\sqrt{2d_i/q}\sum_m\sqrt{w_m w_{m+1}}
\le 2\Omega\sqrt{2d_i/q}\,p_i.
```

The sum of adjacent products is at most the total weight on $`a\gt0`$. These three contributions exhaust the commutator and prove the claimed rate.

## Choosing the cutoff

For $`B\ge\Omega\sqrt D`$ take $`q=1`$. The entire interaction contribution vanishes. Below this threshold take

```math
q=\left\lceil(\Omega\sqrt D/B)^{2/3}\right\rceil .
```

The unrounded value is at least one, so rounding costs at most a factor of two. Both terms in the bound now have order at most $`(B\Omega^2D)^{1/3}`$. In either regime $`C_q\le(4\sqrt2+1)R`$. Integrating from product to GHZ gives $`\Lambda\ge n/(2C_q)`$. Longer pulses do not evade this bound.

## Why exact blockade needs its own step

Let $`P`$ project onto allowed configurations in both copies. At cutoff one, $`O_i`$ vanishes if the chosen site and any neighbor are excited across the two copies. Otherwise the swap cannot create a forbidden edge. Hence $`[P,O_i]=0`$, and the physical commutator is exactly the compression of the full one. Use only the local-drive calculation with $`C_1=4\sqrt{2D}\,\Omega`$.

This step can fail for a softer weight. On a single edge take $`X=|0\rangle\langle r|+|r\rangle\langle0|`$ and

```math
|\psi\rangle=\frac{|00\rangle}{\sqrt2}
-\frac{i}{2}(|0r\rangle+|r0\rangle),\qquad H=(X_1+X_2)/2.
```

In the allowed subspace the crossed terms with one excitation in each copy swap into forbidden pairs. The compressed observable has the same expectation as the ordinary swap, with purity $`1-2|\psi_{0r}\psi_{r0}|^2`$. Under the projected drive its derivative is $`-1/\sqrt8`$. In the full space the extra derivative from creating $`rr`$ cancels that slope for the ordinary swap. At cutoff two half of this cancellation remains, giving $`-1/(2\sqrt8)`$ before projection. Only the cutoff-one calculation removes the problematic terms entirely.

Next, [translate progress into a bound on unconditional fidelity](loss.md).
