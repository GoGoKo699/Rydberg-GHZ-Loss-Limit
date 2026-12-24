# From the blockade gate to the cost of a GHZ state

Read selected parts of M. Saffman, T. G. Walker and K. Mølmer, [*Quantum information with Rydberg atoms*, arXiv:0909.4777v3](https://arxiv.org/abs/0909.4777v3). The central idea is already visible in the review. An atom can control an ensemble by changing which excitations are available. To get from there to the [theorem](../science/model.md#theorem), follow the population during the entire operation.

## Three stops in the review

| Read | Question to bring back | Where it enters |
| --- | --- | --- |
| [II.B, pp. 7–9](https://arxiv.org/pdf/0909.4777v3#page=7) | Why can a pair shift fall as the inverse sixth power of separation? | [Distance and graph degree](../science/geometry.md) |
| [III.A–B, pp. 12–14](https://arxiv.org/pdf/0909.4777v3#page=12) | How can a target that returns to its starting level still implement a gate? | [Closure and relative sign](../science/construction.md#a-conditional-sign-with-two-closed-trajectories) |
| [V.F.2, pp. 36–38](https://arxiv.org/pdf/0909.4777v3#page=36) | How does the control in Eq. (49) steer an entire ensemble? | [Preparing the controls](../science/construction.md#making-the-controls) |

The review discusses physical shifts, blockade strengths, lifetimes and collective enhancement in several different settings. Here $`B`$ bounds an individual pair Hamiltonian in angular frequency units. The drive cap $`\Omega`$ applies separately to each site, and the off-diagonal matrix element has size at most $`\Omega/2`$. A lifetime $`\tau`$ gives $`\Gamma=1/\tau`$ when every decay is an absorbing failure. The graph cap $`D`$ counts possible neighbors even while they are stable.

## Start with one returned atom

In a resonant two-level system a full rotation returns the population but changes the sign of the state. A spectator in the dark logical level keeps its sign. That makes a phase observable. A shifted transition can also close, but its phase includes the detuning accumulated over the pulse.

In the [six-atom example](../science/construction.md#a-six-atom-check), each target winds twice if the controls are stable and five times if they are excited. The detuning difference contributes a phase of six times $`\pi`$. The parity of $`5-2-6`$ is odd. Removing the common phase therefore leaves opposite signs. A Hadamard converts them into different logical outputs. This connects [M01–M06](MILESTONES.md#m01-which-motion-does-the-laser-drive) to the pulse design in [M17–M22](MILESTONES.md#m17-which-shifts-must-a-common-target-pulse-handle).

## Count population, then count connections

Imagine one excited control held for one microsecond while eight targets each spend one eighth of that interval excited on average. The exposure is two atom-microseconds. Charging the control separately to each target would count it eight times. Ignoring the targets would miss half the exposure.

The review's ensemble can pass through a single collective excitation. The finite-shift construction here instead arranges separated targets around several correlated controls. During a hold of order $`\sqrt m/\Omega`$, each bright target has mean population at most $`1/m`$. With $`k`$ controls and $`d`$ targets, balancing the two costs suggests $`m`$ near $`d/k`$. To support those rotations the combined shift must reach $`\Omega\sqrt m`$. Thus $`kB\ge\Omega\sqrt{d/k}`$ is sufficient before integer rounding. Cubing the control count enters through this balance.

## Why no better pulse can change the order

The [next part of the map](MILESTONES.md#m11-why-change-the-swap-when-neighbors-are-excited) changes perspective. Look at one site's reduced state. A pure product gives a definite state, while a perfect GHZ state gives an equal mixture. An ordinary swap between mathematical copies detects that change, but a large interaction makes its derivative hard to bound.

Give less weight to configurations in which the site and its neighbors are excited. A sharp cutoff removes interaction effects entirely. A gradual cutoff charges less for a laser transition between neighboring occupation counts. The [rate proof](../science/witness.md) makes both costs explicit. Its cutoff is an analytical choice. The number of promoted controls is a separate experimental choice. Their similar scaling explains why the two arguments meet.

## Translate the result back to a measured probability

In the [simulation](../verification/README.md), with equal drive and pair limits and decay rate one percent of the drive, about 66.3% of trials survive. The unconditional GHZ fidelity is about 64.6%. Dividing those numbers would report a conditional fidelity near 97.4%. The [loss proof](../science/loss.md) keeps the failed trials in the denominator.

Finish [M23–M30](MILESTONES.md#m23-what-progress-is-forced-by-an-imperfect-ghz-state) by drawing the same number of atoms twice, first as a designed graph and then on a square grid. On the grid the weak edges are still present, yet their strengths sum to a bounded amount per atom. This is why simply counting all pairs can predict the wrong scaling.

[All milestones](MILESTONES.md) · [Scientific guide](../science/README.md) · [Related work](../references/RELATED_WORK.md)
