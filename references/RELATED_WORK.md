# What earlier Rydberg protocols already give

The [model](../science/model.md) charges every excited atom for the time it spends excited. An atom that controls several targets contributes once during their common pulse. Each target adds its own exposure. That distinction matters when comparing the following results. Section and equation numbers refer to the linked preprint versions. The [bibliography](references.bib) includes all authors.

## Collective transfer and GHZ preparation

Start with [Saffman, Walker and Mølmer](https://arxiv.org/abs/0909.4777v3). Section II.B explains how the interaction changes from resonant exchange to van der Waals behavior. Section III develops blockade gates. Section V.F.2, especially Eqs. (49)–(51), describes a control atom and a fully blockaded ensemble.

**The square-root upper bound for a single ideal cluster already follows from collective transfer.** In a group of m targets, step j of the [Lukin et al. sequence](https://arxiv.org/abs/quant-ph/0011028v1) uses the two pulse areas given after Eq. (4). With j atoms already transferred, the enhancements are the square roots of m − j and j + 1. Summing both pulse durations over j gives a time of order √m in inverse drive units. At most one atom, including the control, is excited at a time. The same order therefore bounds exposure. This observation uses exact blockade throughout the cluster.

Several other schemes let many atoms respond together.

- [Müller et al.](https://arxiv.org/abs/0811.1155v2), Eq. (1), use electromagnetically induced transparency to condition an ensemble transfer on one control atom.
- [Khazali and Mølmer](https://arxiv.org/abs/2006.07035v1), Sections II.A and IV, analyze fan-out using adiabatic passage and estimate the spontaneous emission contributions of the control and targets separately.
- [Young et al.](https://arxiv.org/abs/2006.02486v1), p. 5, grow GHZ states by using boundary atoms as controls for the next layer. [Stein et al.](https://arxiv.org/abs/2504.15282v2), Fig. 1 and Table 2, optimize geometry and pulses for two and three targets.
- [Jin and Jing](https://arxiv.org/abs/2504.18074v2), p. 10, count the steps in an off-resonant preparation on ground levels. To infer exposure from a step count one also needs the populations and durations.

## Which part of the pulse is inherited?

[Cole, Buchemmavari and Saffman](https://arxiv.org/abs/2512.22767v3), Section III and III.A, give the detuned gate and the conditions for integer rotations on both branches. Equations (11)–(16) already allow unequal loop counts. Closure alone leaves a relative phase to set.

The [construction](../science/construction.md) chooses those integers together with the number of controls. On the two populated branches, every target sees either zero shift or the sum of all the control shifts. That choice produces the conditional sign and keeps the mean target excitation small. The exposure account includes the initial GHZ path, the control transfers and the waiting time. The pulse need only work on the two branches of that path.

## What a two-atom bound can establish

[Jandura and Pupillo](https://arxiv.org/abs/2202.00903v2) optimize duration in Sections 3–4 and change the objective to decay robustness in Section 5. A longer pulse can be favorable if the excited population is smaller.

[Doultsinos, Delakouras and Petrosyan](https://arxiv.org/abs/2512.13379v3), Section II, Eq. (9), bound the decay cost of making a maximally entangled pair in terms of the inverse interaction strength. [Norrell et al.](https://arxiv.org/abs/2605.19245v3), Eqs. (5)–(8), show how the coefficient changes with access to the states of a Förster resonance.

[Zhao et al.](https://arxiv.org/abs/2611.07388v2), Eq. (32), confine the optimum drive-scaled exposure to the interval from 2.9312 to below 2.9359 for a global controlled-Z gate under perfect blockade, averaged over computational inputs. Their Theorem 4 allows separate drives for different input sectors. Addressing atoms individually still forces the drive on an atom to act across input sectors. The present model retains that constraint.

Applying an isolated gate cost to every edge could count the same control many times. The [lower bound](../science/witness.md) instead sums changes in one-site entanglement. It weights each local swap by the number of excited neighbors and balances the effects of the drive and the pair interaction. This gives a degree-dependent converse and locates the crossover at which finite shifts can match the hard-blockade scaling.

## From population to loss

The ordinary two-copy purity identity appears in [Ekert et al.](https://arxiv.org/abs/quant-ph/0203016v1), Eq. (2). [Plenio and Knight](https://arxiv.org/abs/quant-ph/9702007v1), Eq. (56), describe how the remaining weight of a trajectory gives the probability of no emission. Here every decay permanently excludes the GHZ target. The [loss proof](../science/loss.md) retains that weight while bounding entanglement growth, so its fidelity refers to all attempts. A model with recovery after emission would need a different argument.

## Time and distance

[Tran et al.](https://arxiv.org/abs/2010.02930v2) study how fast power-law interactions can encode a qubit into a GHZ-like state. [Ueno and Cooper](https://arxiv.org/abs/2506.19228v1) study end-to-end transport of a single excitation in a Rydberg chain. A bound on elapsed time alone does not control the integral of a population that can be small or spread over many sites. The [array result](../science/geometry.md) bounds that integral with nonlocal terms supported only on double excitations.

## Related calculations

- [Parallel Rydberg phase crosstalk](https://github.com/GoGoKo699/Parallel-Rydberg-Phase-Crosstalk/blob/6cb30f63f0f4f7b12da8f360b3ceebd251e1d2bf/science/phase.md) predicts a four-atom phase from two overlapping gates. The [spatial bound](../science/geometry.md) here asks how distant interactions affect the total cost.
- [Leakage-limited gate speed](https://github.com/GoGoKo699/Leakage-Limited-Gate-Speed/blob/172f59e179c8d6e791b76e82df781f8842b89361/science/model.md) bounds gate duration under a ceiling on instantaneous auxiliary population.
- [GHZ stabilization speed limit](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit/blob/bb8057aaf31f7c5a1422777d88df507a94f631cc/science/model.md) studies convergence from arbitrary inputs under a stationary reservoir. Here the initial state is a known product and the controls can vary in time.

[Scientific guide](../science/README.md) · [Overview](../README.md)
