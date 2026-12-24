# Which gains survive unwanted interactions?

The optimal [construction](construction.md) assigns equal shifts to selected pairs and zero to the rest. Two different questions arise in a real array. Can many weak pairs defeat the lower bound? Can they spoil a particular pulse? The first question concerns every protocol, the second concerns accumulated coherent error.

## A graph with a weak tail

Keep a graph of maximum degree $`D`$ for the main interactions. Add Hermitian terms $`V_{ij}(t)`$, each acting only on its two sites and supported on double excitation. Assume the uniform bound

```math
\max_i\sum_{j\ne i}\lVert V_{ij}(t)\rVert\le\eta.
```

In the [swap calculation](witness.md), the difference between the original and swapped incident terms has norm at most $`2a\eta`$ in each excitation pattern. For a chosen neighbor, at most two of its copy legs are excited. Each can see at most $`a`$ contributing center legs. The mask never increases the bound. Taking the expectation and summing adds at most $`4\eta E`$ to the rate.

Thus all lower bounds, including the [fidelity envelope](loss.md), hold with $`C_q+4\eta`$ in place of $`C_q`$. This comparison is one-sided. It says nothing by itself about reaching the ideal output.

## Planar arrays with van der Waals interactions

Retain the assumption that the pair cap is at least the drive limit. Suppose sites in a plane have minimum separation $`a_0`$ and the pair norm at distance $`r`$ is bounded by $`B(a_0/r)^6`$. Draw the main graph out to radius $`L a_0`$, with $`L\ge1`$. Disjoint disks of radius $`a_0/2`$ about sites give at most $`O(L^2)`$ neighbors. In the annulus from $`2^j L a_0`$ to $`2^{j+1} L a_0`$, the count grows at most as $`4^j L^2`$, while a single interaction is at most $`B/(2^j L)^6`$. Summing gives $`\eta=O(B/L^4)`$.

Use cutoff one on the main graph. Its contribution is at most order $`\Omega L`$. Taking $`L=(B/\Omega)^{1/5}`$ shows that for an absolute positive constant $`c`$,

```math
\Lambda\ge c\,\frac{n}{\Omega(B/\Omega)^{1/5}}
```

for exact preparation. The infidelity is at least a constant times the smaller of one and $`\Gamma n/[\Omega(B/\Omega)^{1/5}]`$.

**At fixed hardware parameters the cost is extensive.** A square grid with spacing $`a_0`$ and exact positive inverse-sixth-power shifts illustrates tightness in atom count. Follow a serpentine nearest-neighbor path using the single-edge operation. Only two adjacent sites can be excited during any ideal step. Every spectator is stable, so all other shifts vanish on that trajectory. This gives linear exposure and the corresponding loss upper bound by the ideal-path comparison. The power of $`B/\Omega`$ in the geometric lower bound need not be optimal.

## Stability of a designed finite-shift pulse

Let $`\phi`$ be an ideal exact path of exposure $`\Lambda`$ under $`H`$. Under the extra Hamiltonian $`V=\sum_{i\lt j} V_{ij}`$ and absorbing decay, write $`u`$ for the no-loss vector. Define

```math
J=\int_0^T\lVert V(t)\phi(t)\rVert\,dt.
```

We claim $`1-F\le(\sqrt{\Gamma\Lambda}+J)^2`$. To see this, associate a trajectory $`y`$ with the direct sum of its final vector and the time-dependent function $`\sqrt{\Gamma N}\,y(t)`$, using the integrated squared norm for the function. For $`u`$ the norm of this pair is one by the survival identity. Squared distance to the subspace spanned by the target in the final-vector component is exactly $`1-F`$.

Let $`G=-i(H+V)-\Gamma N/2`$ and solve $`\dot z=Gz+iV\phi`$ from the same initial condition. The difference $`u-z`$ is a superposition of impulses of size $`\lVert V\phi\rVert\,dt`$. Propagation of each impulse under $`G`$, extended by zero before injection, preserves its norm in the direct sum by the same survival identity. The triangle inequality bounds the difference of the two output pairs by $`J`$.

For the output of $`z`$ compare directly with the pair $`(\phi(T),0)`$. Their squared distance is

```math
X^2=\lVert z(T)-\phi(T)\rVert^2+
\Gamma\int_0^T\langle z|N|z\rangle\,dt.
```

The forcing cancels the extra Hamiltonian on the ideal path. Differentiating the squared difference and integrating gives

```math
X^2=\Gamma\int_0^T\mathrm{Re}\langle z|N|\phi\rangle\,dt
\le X\sqrt{\Gamma\Lambda}.
```

This proves the claim by another triangle inequality.

In a pattern with $`l`$ excitations the tail norm is at most $`\eta l/2`$ by counting each pair twice. Thus $`J`$ costs at most $`\eta/2`$ times the integrated root mean square of $`N`$. During a path operation at most two atoms can be excited. During a group operation condition on the two orthogonal control branches. In each branch at most $`k`$ controls are excited and the target occupations during the hold are independent Bernoulli variables with mean sum at most $`2d/m\le4k`$. Their variance is bounded by their mean. During either transfer all targets are stable. The root mean square is therefore $`O(k)`$ throughout one group.

Processing groups sequentially and using the same duration count as in the construction gives $`J=O(\eta n/R)`$. Hence a sufficient error bound for that schedule is

```math
1-F=O\!\left(\Gamma n/R+(\eta n/R)^2\right).
```

A small row sum on the scale of the rate protects the converse. Keeping the accumulated pulse error small can demand a much smaller row sum. This estimate allows coherent accumulation and provides no necessity claim for calibration precision.

[Scientific guide](README.md) · [Return to the model](model.md)
