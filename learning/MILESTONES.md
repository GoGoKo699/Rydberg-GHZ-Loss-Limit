# From one excited atom to the cost of a GHZ state

Start with the [reading bridge](BRIDGE.md) to Saffman, Walker and Mølmer. The first ten milestones assemble the physics of a conditional gate and the quantities needed to judge a whole array. The next twenty follow two independent arguments for the same cost, then examine what survives decay and realistic spatial constraints.

## Background and preliminaries

### M01. Which motion does the laser drive?

Separate the two stable logical states from the excited state r. A resonant pulse can move population from logical one to r while zero stays dark. The bound Ω limits the speed of this transfer, even when detuning is free.

Start with [the local controls](../science/model.md#system-and-allowed-controls).

### M02. How does one excited atom affect another?

Identify the energy shift that occurs when both ends of an edge are excited. In the model a stable spectator turns off the action of that edge automatically. This fact will let the preparation use fixed interactions throughout.

From M01 · [Review §II.B](https://arxiv.org/abs/0909.4777v3) · [Pair model](../science/model.md#system-and-allowed-controls)

### M03. What does blockade remove?

A large finite shift changes the frequency seen by a target. Exact hard blockade removes every configuration with adjacent excitations from the allowed space. Keep both descriptions available because the proof must respect the space on which each drive acts.

From M02 · [Review §§III.A–B](https://arxiv.org/abs/0909.4777v3) · [Hard blockade](../science/model.md#system-and-allowed-controls)

### M04. What remains after a complete rotation?

Follow a bright state through a pulse that returns its excitation to zero. Its amplitude can acquire a phase. Comparing the phases with the control stable and excited reveals the sign that can entangle the pair.

From M01–M03 · [Detuned gates](../references/RELATED_WORK.md#which-part-of-the-pulse-is-inherited)

### M05. How much does a pulse cost?

Compare holding one atom excited for a whole interval with holding two excited for half of it. The integrated mean number excited is the same. This exposure charges a shared control once during a simultaneous pulse and includes each target separately.

From M01, M04 · [Two objectives](../science/model.md#two-objectives)

### M06. How can one control create a coherent choice across an ensemble?

Trace the two branches of a control in a superposition. If all targets respond differently on the two branches and the control returns to stable levels, the same choice can appear at every site. Collective transfer in a fully blockaded cluster supplies an early example.

From M03–M05 · [Review §V.F.2](https://arxiv.org/abs/0909.4777v3) · [Collective transfer](../references/RELATED_WORK.md#collective-transfer-and-ghz-preparation)

### M07. What does one atom reveal about the whole state?

A single atom has purity one in the initial product and one half in the pure GHZ state. Recover purity by swapping that atom between two mathematical copies. The copies give an accounting method without requiring a second physical array.

From M06 · [Local purity](../science/witness.md#a-local-measure-of-progress)

### M08. What does survival tell us about success?

The squared norm of the surviving vector gives the probability of no loss. Even a surviving branch can miss the target. Keeping its weight inside the squared target overlap counts all trials when any decay permanently rules out success.

From M05–M06 · [Loss and fidelity](../science/model.md#two-objectives)

### M09. Which resources can a larger graph supply?

Distinguish the degree cap D from the pair strength B and the per-site drive cap Ω. More neighbors can share a control, but a disconnected graph still leaves a cut across which the state factors. Its overlap squared with GHZ cannot exceed one half.

From M02, M06–M07 · [Graph assumptions](../science/model.md#theorem)

### M10. What would settle the optimal cost?

Combine the exposure, target and graph constraints. A lower bound must cover every permitted graph and pulse duration. One family of graphs with an explicit preparation can supply the matching upper bound. For loss, the two arguments must also account for the survival probability.

From M05–M09 · [The theorem](../science/model.md#theorem)

## Narrative and innovation

### M11. Why change the swap when neighbors are excited?

An incident interaction can move ordinary purity rapidly. Reduce the swap weight when the chosen atom and its neighbors carry excitations across the two copies. Subtracting this weighted swap from the identity gives positive progress with the original stable endpoints.

From M07, M10 · [The weight and cutoff q](../science/witness.md#a-local-measure-of-progress)

### M12. Which interactions can still change progress?

An edge away from the chosen atom preserves every excitation flag and commutes with the swap. For incident edges, count the occupied neighbor positions in both copies. The weight suppresses their contribution entirely at q = 1 and limits it at larger q.

From M02, M11 · [Incident edges](../science/witness.md#1-interactions)

### M13. What does it cost to excite the chosen site?

Only the first excitation of the site across the two copies changes its part of the weight. The two possible outputs are orthogonal. Combining their amplitudes with the probability of excited neighbors relates this local change to the total excitation budget.

From M01, M11 · [Drive at the chosen site](../science/witness.md#2-the-drive-at-the-chosen-site)

### M14. How can many neighbors drive the same change?

Count how many unused positions can gain an excitation and how many occupied positions could have supplied the previous configuration. The square root of the product bounds the transition strength. This explains the square root of the degree in the collective drive estimate.

From M09, M13 · [Neighboring drives](../science/witness.md#3-the-neighboring-drives)

### M15. Where does the cube root enter?

Increasing q makes the weight change more gently under local drives while admitting more interaction effects. Balance the drive term proportional to Ω√(D/q) with the interaction term bounded by a constant times Bq. When B reaches Ω√D, choosing one as the cutoff removes the interaction term.

From M12–M14 · [Choosing the cutoff](../science/witness.md#choosing-the-cutoff)

### M16. Why does the projected drive need a separate proof?

Swapping between two allowed configurations can produce a forbidden adjacent pair. At cutoff one the offending swap has zero weight. Use the two-site example to see why a softer weight can give the wrong derivative before projection.

From M03, M11, M15 · [Projection example](../science/witness.md#why-exact-blockade-needs-its-own-step)

### M17. Which shifts must a common target pulse handle?

If k controls share a GHZ state, promoting every logical one presents either no shift or the combined shift kB to each target. This reduces the pulse design to two trajectories. A control string with intermediate weight could present another shift.

From M02, M06 · [Two branches](../science/construction.md#a-conditional-sign-with-two-closed-trajectories)

### M18. How can two closed trajectories give opposite signs?

Track both the integer number of rotations and the phase from detuning. In the six-atom example the trajectories wind twice and five times. Their relative sign survives the common phase correction, which lets a Hadamard write the control bit into each target.

From M04, M17 · [Six atoms](../science/construction.md#a-six-atom-check) · [Phase calculation](../science/construction.md#a-conditional-sign-with-two-closed-trajectories)

### M19. Why spend longer on the target pulse?

With at least m cycles on either branch, the mean bright-state excitation is at most 1/m. The pulse lasts on the scale of √m in inverse drive units. More cycles reduce the target cost while the excited controls continue to accumulate exposure.

From M05, M18 · [Pulse cost](../science/construction.md#pulse-cost)

### M20. Who prepares the controls?

Grow a GHZ state along a path of alternating controls and separators. The separators stay stable during the group pulse, so adjacent path edges cannot shift the controls. Include partial groups and spare sites when checking that every atom joins the state and respects the degree cap.

From M09, M17–M19 · [Path and groups](../science/construction.md#making-the-controls)

### M21. What changes when the blocked target cannot move?

One excited control now keeps all its targets stationary. Set the unblocked trajectory to return with a minus sign. The unblocked exposure and the cost of holding the control together give a square-root cost per group.

From M03, M16, M18–M20 · [Hard-blockade pulse](../science/construction.md#exact-hard-blockade)

### M22. How do the two cost estimates meet?

Choose enough controls to support the desired winding count. Add path preparation, transfers, waiting and target exposure across all groups. The resulting cost matches the rate bound in both regimes. The physical control count k and the proof cutoff q have separate roles.

From M15–M16, M19–M21 · [Total exposure](../science/construction.md#adding-up-all-the-atoms)

### M23. What progress is forced by an imperfect GHZ state?

At a cut separating one atom, keep the two logical rows and the two uniform strings on the remaining sites. The determinant of this small amplitude matrix bounds progress from below. High target overlap forces a large determinant even with population outside those four entries.

From M07, M11 · [Imperfect endpoints](../science/loss.md#progress-at-an-imperfect-endpoint)

### M24. How does decay affect the lower bound?

For two copies of the unnormalized surviving vector, damping contributes a nonpositive term to progress. Integrate the remaining drive bound using the decrease in survival probability. This ties the progress required for high fidelity directly to the probability of loss.

From M08, M15, M23 · [All decay rates](../science/loss.md#a-bound-at-every-decay-rate)

### M25. Why can the ideal preparation still certify performance under decay?

Evolve the same controls with and without decay. Their Hamiltonian contributions cancel in the derivative of the overlap. The ideal exposure and the actual lost probability then bound the unconditional error, including changes to the surviving state.

From M08, M22, M24 · [Overlap comparison](../science/loss.md#the-same-controls-give-an-upper-bound)

### M26. What fidelity remains possible under severe loss?

Vary the final survival probability subject to the progress bound and the fact that success requires survival. As scaled loss grows, the best fidelity approaches one half. Leaving every atom in zero already attains that value.

From M23–M25 · [Fidelity envelope](../science/loss.md#what-happens-under-severe-loss)

### M27. Can a large number of weak pairs evade the converse?

Split the interactions into a main graph and a residual part. Bound the sum of residual strengths incident on each atom. This gives an additive correction to the progress rate even when the full graph has a very large degree.

From M12, M15 · [Weak interactions](../science/geometry.md#a-graph-with-a-weak-tail)

### M28. How does planar spacing constrain the gain?

Double the distance from an atom. The number of possible neighbors in a ring grows at most quadratically while each shift falls as the sixth power. Balance nearby drives against distant interactions to recover linear exposure at fixed hardware parameters. A square-grid path attains that order in atom count.

From M20, M27 · [Planar arrays](../science/geometry.md#planar-arrays-with-van-der-waals-interactions)

### M29. How sensitive is the designed pulse to unwanted edges?

Estimate the extra Hamiltonian acting on the ideal trajectory over the full schedule. Its effect can accumulate coherently. The root mean square excitation count bounds that accumulation and gives a sufficient tolerance for the preparation, separate from the bound on entanglement growth.

From M19, M25, M27 · [Stability estimate](../science/geometry.md#stability-of-a-designed-finite-shift-pulse)

### M30. When can many atoms share the cost of an excitation?

Connect the maximum entanglement growth per unit exposure to the preparation that attains it. For designed graphs, explain why an eightfold degree increase halves the exposure scale at fixed strength in the cube-root regime, while a fourfold increase suffices under hard blockade. Carry the comparison through permanent loss and explain why fixed planar spacing limits the gain.

From M10, M22, M24–M29 · [Main result](../README.md) · [Scope and geometry](../science/geometry.md)
