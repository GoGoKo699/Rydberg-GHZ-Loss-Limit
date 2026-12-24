# Reproduce the pulse and loss checks

Use Python 3.10 or later with NumPy and SciPy. From the repository root, run

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/verify.py
```

The [script](verify.py) sets the maximum Rabi frequency to one. A successful run prints 2,520 site derivative checks, 42 pulse pairs, 2,292 graph partitions and 16 six-atom simulations. The finite tests supplement the [proofs](../science/README.md).

## What each check measures

- The [rate tests](rates.py) form two-copy tangent vectors from direct matrix dynamics. They check the separate local, neighbor and edge bounds and their sum on a triangle, star and path. Two excited levels allow mixing within the doubly excited space. In hard blockade they compare the projected derivative at cutoff one with its full-space calculation. A fixed seed and an absolute tolerance of 1e-12 make discrepancies reproducible.

- Direct two-level matrix exponentials test return and the complex phase on both control branches. The largest allowed amplitude residual is 1e-9.
- The partition tests count every site and edge, check the degree cap and ensure that no two promoted controls are adjacent. Cases include paths, incomplete groups and systems of up to 4,097 sites.
- The state simulation evolves all 729 amplitudes of six three-level atoms. Every finite edge retains the same shift B throughout. The rows marked `inf` instead remove transitions into doubly occupied edges, implementing exact blockade on the allowed states.

## Read the six-atom example

The seed path runs through sites 0, 1 and 2. Each of the three leaves couples to both 0 and 2. This small illustration drops the unused trailing separator and uses two loops on the unshifted branch. It tests a shared target pulse with two controls in both models. The partition tests separately check the general parameter prescription.

The fidelity column gives the squared overlap of the unnormalized surviving vector with the plus GHZ state. It counts every decay as failure. Survival alone measures the probability that no atom decays. For B equal to one and decay rate 0.01, expect fidelity near 0.645933 and survival near 0.663037.

The final column is the exposure along the ideal trajectory. The calculation counts both transfers of each control, its hold time and each bright target's mean excitation in both branches. An independent check propagates the derivative of the surviving vector with respect to decay rate at zero. The negative derivative of survival must reproduce the exposure to relative tolerance 1e-9. At positive rates the script checks the infidelity against the ideal-exposure upper bound and the degree-four lower bound with mask cutoff one.
