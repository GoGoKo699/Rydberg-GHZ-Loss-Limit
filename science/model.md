# How much excitation must a GHZ state cost?

A single excited atom can change the evolution of several neighbors. Multiplying the error of a two-atom gate by the number of targets would charge that atom many times. Counting it just once, however, still leaves a cost for the targets and for holding the control while they respond.

## System and allowed controls

There are $`n\ge 3`$ sites on a fixed simple graph of maximum degree at most $`D`$, with $`2\le D\le n-1`$. Site $`i`$ has a finite stable space containing orthogonal logical states $`|0\rangle,|1\rangle`$ and a finite nonzero excited space with projector $`R_i`$. All levels belong to one of these two spaces. Write

```math
N=\sum_i R_i,\qquad
H(t)=\sum_i h_i(t)+\sum_{\{i,j\}} W_{ij}(t).
```

Use angular frequencies with $`\hbar=1`$. The local excitation block satisfies $`\lVert R_i h_i(I-R_i)\rVert\le\Omega/2`$ at each site. Stable rotations, excited-sector rotations and detunings have no common strength cap. Each edge acts on its two sites and satisfies

```math
W_{ij}=R_iR_j W_{ij}R_iR_j,\qquad
\lVert W_{ij}\rVert\le B,\qquad B\ge\Omega\gt0.
```

Take Hermitian, piecewise continuous controls, with arbitrary finite duration and no bandwidth or total laser power constraint. For a path that is stable during local basis changes, finite-duration stable rotations add no ideal exposure. The loss comparison applies to these rotations too, although the actual fidelity may depend on their duration. No pre-existing entanglement, measurement, replenishment or conditioning on success is supplied.

In the separate **hard blockade** model, project the sum of local terms onto the space with no adjacent pair excited. This projection changes the permitted dynamics. No limit in pulse duration or interchange of limits is needed.

## Two objectives

Start in the all-zero product state. The target is

```math
|g\rangle=(|0\rangle^{\otimes n}+|1\rangle^{\otimes n})/\sqrt2.
```

The first objective minimizes $`\Lambda=\int_0^T\langle N\rangle_t\,dt`$ for **exact** preparation up to global phase without decay. It counts each excited atom once per unit time. The second minimizes $`1-F`$ when each excited atom is lost at rate $`\Gamma\ge0`$. Every loss is permanent and orthogonal to the target. The surviving vector is unnormalized and satisfies

```math
\dot u=(-iH-\Gamma N/2)u,\qquad
F=|\langle g|u(T)\rangle|^2.
```

This is unconditional fidelity. Normalizing the surviving vector changes the task. Each objective takes its own infimum over the graph and controls.

## Theorem

Define the rate $`R`$ by the table. The unsubscripted rate is a frequency, distinct from the site projectors.

| Model | Rate |
| --- | --- |
| Finite pair strength | $`\min\{\Omega\sqrt D,(B\Omega^2 D)^{1/3}\}`$ |
| Hard blockade | $`\Omega\sqrt D`$ |

Uniformly over these parameters, with absolute multiplicative constants,

```math
\Lambda_*=\Theta(n/R),\qquad
(1-F)_*=\Theta\bigl(\min\{1,\Gamma n/R\}\bigr).
```

The [lower bound](witness.md) holds for each admissible graph. A [family of graphs](construction.md) with identical static shifts on its edges attains the orders. The [loss argument](loss.md) compares the ideal and dissipative evolutions for all rates. It also shows that optimal fidelity tends to one half at large scaled loss. The large-error order estimate alone would miss this limit.

The graph choice matters. A disconnected graph factors across a cut, so the squared overlap cannot exceed one half. In particular a degree cap of one would preclude exact preparation for the stated sizes. [Spatial tails](geometry.md) impose another restriction on realizable gains.

[Return to the scientific guide](README.md)
