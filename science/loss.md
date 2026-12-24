# Loss without postselection

An atom that decays is permanently lost in the [model](model.md). Even in the trials with no loss, damping can alter the output state. This is why simply inserting the ideal exposure into an exponential survival formula would need an extra assumption.

## Progress at an imperfect endpoint

Let $`u`$ be the unnormalized no-loss vector, $`p=\lVert u\rVert^2`$ and $`F=|\langle g|u\rangle|^2`$. For one site and the remaining sites, compress the amplitudes of $`u`$ to a two-by-two matrix $`C`$. Keep rows zero and one, and columns the all-zero and all-one strings. The two-copy projection onto this rectangle in each copy commutes with the [weighted swap](witness.md). On the rectangle the weight is one.

Write $`\chi=u^{\otimes2}`$. Positivity on the complement gives

```math
\langle\chi|Q_i|\chi\rangle
\ge (\mathrm{Tr}\, CC^\dagger)^2
-\mathrm{Tr}[(CC^\dagger)^2]=2|\det C|^2.
```

The squared trace modulus $`2F=|\mathrm{Tr}\,C|^2`$ is bounded by the square of the sum of the singular values, at most $`p+2|\det C|`$. Consequently

```math
\langle\chi|Q_i|\chi\rangle\ge \tfrac12(2F-p)_+^2,
\qquad x_+=\max\{x,0\}.
```

At zero decay this also proves an exposure lower bound of $`n(2F-1)_+^2/(2C_q)`$ for approximate preparation. Any fixed fidelity above one half costs the same order as exact preparation.

## A bound at every decay rate

For $`\Gamma\gt0`$ write $`e=\langle u|N|u\rangle`$ and $`K=N^{(1)}+N^{(2)}`$. The survival probability obeys $`\dot p=-\Gamma e`$. Differentiate the progress in both copies. The Hamiltonian bound scales to $`C_q p e`$ after summation, since the two-copy expectation is homogeneous of degree four. The dissipative term at each site is

```math
-\Gamma\langle\chi|KQ_i|\chi\rangle\le0.
```

This sign follows from commutation and positivity. It would be unsafe to discard damping after normalizing the surviving state. For example, with no drive the normalized superposition of $`|r0\rangle`$ and $`|01\rangle`$ with excited weight $`x\gt1/2`$ becomes more entangled at first as loss brings the two weights closer.

Integrating from the initial product, using terminal values for $`p,F`$, gives

```math
\frac n2(2F-p)_+^2
\le C_q\int_0^T p e\,dt
=\frac{C_q}{2\Gamma}(1-p^2).
```

If $`F\ge3/4`$, this implies $`1-F\ge n\Gamma/(8C_q)`$. Otherwise the error already exceeds one quarter. This proves the required lower order with the cutoff chosen in the [rate proof](witness.md).

### What happens under severe loss?

Put $`s=n\Gamma/C_q`$. We have both $`F\le p`$ and $`2F\le p+\sqrt{(1-p^2)/s}`$. Maximizing the smaller upper bound over survival probability yields

```math
F\le
\begin{cases}
1/\sqrt{1+s},&0\lt s\le1,\\
\sqrt{1+1/s}/2,&s\ge1.
\end{cases}
```

The bounds intersect at $`p=1/\sqrt{1+s}`$. Above this intersection the second bound controls, with its unconstrained maximum at $`p=\sqrt{s/(1+s)}`$. This proves both cases. Doing nothing attains fidelity one half. Thus the optimal fidelity tends to one half as $`\Gamma n/R`$ diverges. We make no claim of sharp constants in the transition region.

## The same controls give an upper bound

Let $`\phi`$ be any ideal trajectory reaching the exact target up to phase with exposure $`\Lambda`$. Run its controls with decay. The derivative of the overlap is $`-\Gamma\langle\phi|N|u\rangle/2`$, since the two Hamiltonian contributions cancel. Cauchy–Schwarz in the excited subspace and in time yields

```math
|1-\langle\phi(T)|u(T)\rangle|
\le \tfrac12\sqrt{\Gamma\Lambda(1-p)}.
```

The left side is at least $`1-\sqrt F`$. Since $`F\le p`$, we obtain $`1-F\le\sqrt{\Gamma\Lambda(1-F)}`$ and hence $`1-F\le\Gamma\Lambda`$. Together with the trivial unit bound and the [exact preparation](construction.md), this proves the claimed order uniformly in the decay rate. No small-loss expansion enters the proof.

[Return to the guide](README.md) · [Unwanted interactions](geometry.md)
