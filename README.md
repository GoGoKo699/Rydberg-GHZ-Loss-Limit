# How many atoms can share one Rydberg excitation?

Preparing a GHZ state requires a coherent choice between all zeros and all ones. A single laser-excited control can influence many targets at once. How much total time must the atoms spend in short-lived Rydberg levels?

**The gain from more neighbors depends on the interaction strength.** In the cube-root regime, increasing the degree cap eightfold halves the exposure scale. With perfect blockade, a fourfold increase suffices.

Let $`n`$ count atoms, $`D`$ bound the number of neighbors per atom, $`\Omega`$ bound each local Rabi frequency and $`B\ge\Omega`$ bound the angular frequency of each pair interaction. For three or more atoms and a degree cap from two through the atom count minus one, optimize over fixed graphs and coherent controls. The infimum of the integrated mean excitation count for exact preparation satisfies

```math
\Lambda_*=\Theta(n/R),\qquad
R=\min\{\Omega\sqrt D,(B\Omega^2 D)^{1/3}\}.
```

| Regime | Exposure scale |
| --- | --- |
| Pair strength equals the drive limit | $`n/(\Omega D^{1/3})`$ |
| Pair strength at least $`\Omega\sqrt D`$ | $`n/(\Omega\sqrt D)`$ |
| Exact hard blockade | $`n/(\Omega\sqrt D)`$ |

These are scaling laws. The multiplicative constants need not be equal. When each excitation decays at rate $`\Gamma`$ and a single loss permanently rules out success, the best **unconditional** infidelity satisfies

```math
\inf(1-F)=\Theta\bigl(\min\{1,\Gamma n/R\}\bigr).
```

For hard blockade set $`R=\Omega\sqrt D`$. As the scaled loss grows without bound, the best fidelity approaches one half, the value of simply keeping all atoms in zero.

## How the two bounds meet

- **Lower bound.** A two-copy swap measures how strongly one atom is entangled with the rest. Weighting that swap by the number of excited neighbors controls how fast all sites can gain entanglement per unit exposure. The [proof](science/witness.md) allows arbitrary pulse duration.
- **Preparation.** First grow a small GHZ state along a path. Promote separated controls together on one branch. Their shifts add, so a single [detuned pulse](science/construction.md) can give every target the right conditional sign while keeping its excitation small. The cost includes creating and holding the controls.
- **Loss.** The [surviving state](science/loss.md) retains its probability weight throughout the proof. Fidelity counts every trial. Any loss contributes zero.

The lower bounds hold for every allowed graph. The construction chooses the edges, with one identical static shift on every edge. A dense graph drawn on paper need not describe an array. In a [plane with fixed minimum spacing](science/geometry.md) and inverse-sixth-power interactions of fixed strength, even the weak distant pairs together cannot give sublinear exposure.

## Read or reproduce

Start with the [scientific guide](science/README.md) or go directly to the [model and theorem](science/model.md). The [literature comparison](references/RELATED_WORK.md) identifies the earlier gate protocols and two-atom bounds. For a guided route, use the [30 milestones](learning/MILESTONES.md), the [bridge from Rydberg blockade to the loss law](learning/BRIDGE.md) or the [LLM reading guide](llms.txt).

From the repository root with Python 3.10 or later, run

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/verify.py
```

The [verification guide](verification/README.md) explains the pulse, graph and six-atom checks. The analytical proofs establish the large-system behavior.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
