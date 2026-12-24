# Many targets from one coherent choice

A branch carrying several excited controls adds their energy shifts at a common target. The larger shift permits a cyclic pulse that spends less time excited on the target. Increasing the number of controls also makes each unit of waiting time more expensive. Balancing these costs explains the cube root.

We construct a fixed graph using only levels $`0,1,r`$. Each finite edge has the same positive shift $`B|rr\rangle\langle rr|`$ throughout. A logical zero is dark. Local stable gates supply basis changes and phase corrections. All frequencies use the [model conventions](model.md).

## A conditional sign with two closed trajectories

Suppose $`k`$ control atoms already share a coherent choice between all zero and all one. They have no edges among themselves. Simultaneously drive each $`1\leftrightarrow r`$ transition with a resonant pulse of area $`\pi`$ and Rabi frequency $`\Omega`$. The all-one branch now shifts each common target by $`V=kB`$. The other branch gives zero shift. The targets have no mutual edges. Any additional neighbor stays stable.

Use one square pulse for all targets. In the ordered basis $`1,r`$, its Hamiltonian for shift $`v`$ is

```math
H_v=\begin{pmatrix}0&\omega/2\\ \omega/2&v-\delta\end{pmatrix},
\qquad v\in\{0,V\}.
```

Choose an integer $`m\ge1`$ with $`V\ge\Omega\sqrt m`$. Put

```math
L=\left\lceil 2(V/\Omega)\sqrt m\right\rceil,\qquad
x=m-1+\frac{2m-1}{2L},
```

```math
T=2\pi L/V,\qquad \delta=Vx/L,\qquad
\omega=(V/L)\sqrt{m^2-x^2}.
```

These choices specialize the [detuned closed-loop conditions](../references/RELATED_WORK.md) to two unequal winding counts. In units of $`2\pi/T`$, the two generalized Rabi frequencies are $`m`$ and $`L-m+1`$, because

```math
(L-x)^2+m^2-x^2=(L-m+1)^2.
```

For $`j`$ complete cycles the return amplitude is $`(-1)^j\exp[-i(v-\delta)T/2]`$. Thus both branches close, and the shifted amplitude divided by the unshifted amplitude is

```math
(-1)^{L-m+1-m}e^{-i\pi L}=-1.
```

Invert the control promotion with the opposite pulse phase. This removes its phase as well as its population. Correct each bright target by the inverse of $`(-1)^m e^{i\pi x}`$. Starting each target in the plus state now gives plus and minus states on the two branches. A Hadamard turns them into zero and one. Every target has joined the same GHZ superposition. Intermediate control weights would see different shifts, so this argument requires the correlated controls.

### Pulse cost

Since $`L\ge2m`$, we have $`m-1\le x\lt m`$ and $`m^2-x^2\le2m`$. Hence $`\omega\le\Omega`$ and $`T\le6\pi\sqrt m/\Omega`$. For a bright input, letting $`\nu_v=\sqrt{\omega^2+(v-\delta)^2}`$, the instantaneous excitation is

```math
p_v(t)=(\omega/\nu_v)^2\sin^2(\nu_v t/2).
```

Both winding counts are at least $`m`$. Thus the peak is at most $`2/m`$ and the mean over the pulse at most $`1/m`$. Dark components reduce the cost further. The detuning may grow with $`m`$. The bound constrains excitation strength, with no fixed detuning cap.

## Making the controls

For $`D\ge4`$, choose a group capacity and control count by

```math
d=\lfloor D/2\rfloor,\qquad
k=\left\lceil(d\Omega^2/B^2)^{1/3}\right\rceil,\qquad
m=\lfloor d/k\rfloor.
```

Here $`1\le k\le d`$ and $`k^3B^2\ge d\Omega^2`$, which guarantees $`V\ge\Omega\sqrt m`$. The cutoff in the [lower bound](witness.md) is independent of this choice.

1. Allocate as many groups of $`d+2k`$ atoms as fit. Each group has $`d`$ targets and $`k`$ controls alternating with $`k`$ separator atoms on a path. Join the path segments end to end.
2. If the remainder exceeds $`2k`$, use another group with the same controls and separators and the remaining targets. Otherwise append the leftover sites to the path as ordinary path sites. If there is no full group, $`n\ge D+1\gt2k`$ ensures that a partial group exists.
3. Connect each target to all controls in its own group. There are no other edges. Each control has degree at most $`d+2\le D`$. Each target has degree $`k`$. Each separator has degree at most two.
4. Make the first path site a plus state. Grow the GHZ state by one path edge at a time. Use the preceding conditional sign with one control, one fresh target and $`m=1`$, surrounded by target Hadamards. All other sites stay stable. An edge therefore costs at most a constant times $`1/\Omega`$ in exposure.
5. Expand the groups one at a time with the common pulse. The separators carry the coherent bit but stay in stable levels. No interaction needs to be switched off. The final state includes every separator and every leftover path site.

For $`D=2,3`$, simply use a path on all sites. Its linear cost has the required order for bounded degree.

## Adding up all the atoms

The two transfers, control hold and targets in a group together cost at most a constant times

```math
\frac{k+k\sqrt m+d/\sqrt m}{\Omega}
=O\!\left(\frac{\sqrt{kd}}{\Omega}\right).
```

Indeed $`d/(2k)\le m\le d/k`$. There are $`O(n/D)`$ groups including the last partial group, and the path uses $`O(nk/D)`$ sites. Its cost is covered by the same total since $`k\le d`$. Substituting the ceiling for the control count yields

```math
\Lambda=O\!\left(\frac n\Omega
\max\left\{D^{-1/2},(\Omega/(DB))^{1/3}\right\}\right).
```

The sequential schedule takes at most order $`(n/D)(k+\sqrt m)/\Omega`$ in pulse time, apart from stable rotations. Time and exposure are different objectives. The construction can use order $`nk`$ edges and up to $`d`$ simultaneous target drives. It assumes precise known shifts and phases.

## Exact hard blockade

Keep the graph recipe with $`k=1`$ and $`m=d`$, using one cycle for a single path edge. The excited control now blocks its targets completely. For the other branch use

```math
\omega=\Omega,\qquad T=2\pi\sqrt{2m-1}/\Omega,\qquad
\delta T=2\pi(m-1).
```

The unblocked branch winds $`m`$ times, accruing the sign $`(-1)^m(-1)^{m-1}=-1`$. The blocked amplitude stays at one, so the same correction rule applies with the unblocked sign. The bright mean excitation is $`(2m-1)/(2m^2)\le1/m`$. Including control and path costs gives $`O(n/(\Omega\sqrt D))`$.

## A six-atom check

On the path 0–1–2, use 0 and 2 as controls for targets 3, 4 and 5. Every target sees both controls. With $`B=\Omega=1`$ and $`m=2`$, we have $`V=2`$, $`L=6`$ and $`x=5/4`$. The two branches wind twice and five times. Their phase ratio is minus one even though the second rotates faster. This illustrative group drops a final unused separator and uses two controls in the hard-blockade test as well. See the [full state simulation](../verification/README.md) and the [loss comparison](loss.md).
