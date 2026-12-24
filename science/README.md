# A cost for sharing control

The experiment starts with all atoms in zero. Its objective is to produce a GHZ state in stable levels. A time per gate or a probability of losing an atom during a gate leaves two questions open. How many atoms can respond to a single excited control? How much population must the targets carry in the meantime?

## Follow the argument

| Question | Where to look | Main step |
| --- | --- | --- |
| What do we count? | [Model and theorem](model.md) | Separate the maximum local drive, per-pair interaction, degree cap and loss rate. |
| What prevents arbitrarily weak, long pulses? | [Weighted swaps](witness.md) | Bound the total entanglement gained per unit of exposure. |
| Can decay alter the state on surviving trials? | [Unconditional fidelity](loss.md) | Keep the surviving vector unnormalized and bound its progress. |
| Which graph attains the bound? | [Exact construction](construction.md) | Use correlated controls, two integer winding counts and a path that includes the separators. |
| What if distant atoms also interact? | [Spatial tails](geometry.md) | Sum weak pairs by distance and bound the effect of unwanted shifts on a pulse. |

## Three ways to scale up

At **bounded degree**, every additional group needs its own controls. The total exposure grows linearly with the number of atoms.

When the **degree cap grows in proportion to the atom count**, a finite interaction comparable with the drive allows order $`n^{2/3}`$ exposure in drive units. A group uses about $`n^{1/3}`$ correlated controls. Each target spends only a small fraction of the pulse excited. Perfect blockade lowers the order to $`\sqrt n`$. Obtaining that scaling with finite shifts requires a pair strength at least of order $`\Omega\sqrt n`$.

In a **plane at fixed minimum spacing**, many distant pairs may be present. Their combined strength per site stays bounded for inverse-sixth-power interactions. Counting them as full-strength neighbors would overstate what they can accomplish. The cost returns to linear order for a regular grid at fixed drive and interaction scales.

## Read the evidence

The [six-atom example](construction.md#a-six-atom-check) leads to a [direct simulation](../verification/README.md). The [literature comparison](../references/RELATED_WORK.md) separates the collective transfer and gate ingredients from the optimality proof. For a first pass through the background, see the [learning bridge](../learning/BRIDGE.md).

[Project overview](../README.md)
