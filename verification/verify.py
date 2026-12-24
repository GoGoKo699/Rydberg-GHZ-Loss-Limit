"""Finite tests of the GHZ preparation, in units with maximum Rabi frequency 1."""

from collections import Counter
from itertools import pairwise, product
from math import ceil, inf, pi, sqrt

import numpy as np
from scipy.linalg import expm
from scipy.sparse import bmat, coo_matrix, diags
from scipy.sparse.linalg import expm_multiply

from rates import check_rates


def pulse(m, V):
    """Return duration, detuning and drive for the common leaf pulse."""
    if V == inf:
        T = 2 * pi * sqrt(2 * m - 1)
        return T, 2 * pi * (m - 1) / T, 1.0
    L = ceil(2 * V * sqrt(m))
    assert L >= 2 * m
    x = m - 1 + (2 * m - 1) / (2 * L)
    return 2 * pi * L / V, V * x / L, V * sqrt(m * m - x * x) / L


def check_cycles():
    worst = 0.0
    count = 0
    for m in (1, 2, 3, 7, 13, 60, 211):
        for ratio in (1, 1.3, pi, 10, 77, inf):
            V = sqrt(m) * ratio
            T, delta, omega = pulse(m, V)
            assert 0 < omega <= 1 and T <= 6 * pi * sqrt(m)
            phase = (-1) ** m * np.exp(0.5j * delta * T)
            for shift, target in ((0, phase), (V, -phase)):
                if shift == inf:
                    output = np.array([1, 0])
                else:
                    h = np.array([[0, omega / 2], [omega / 2, shift - delta]])
                    output = expm(-1j * T * h)[:, 0]
                    mean = omega**2 / (2 * (omega**2 + (shift - delta) ** 2))
                    assert mean <= 1 / m
                worst = max(worst, abs(output[0] - target), abs(output[1]))
            count += 1
    assert worst < 1e-9
    print(f"{count} pulse pairs, maximum amplitude residual {worst:.3g}")


def partition(n, D, B):
    """Return seed path length and groups of controls, leaves and loop count."""
    if D <= 3:
        return n, []
    d, k = D // 2, 1
    while k**3 * B**2 < d:
        k += 1
    full, rest = divmod(n, d + 2 * k)
    sizes = [d] * full
    if rest > 2 * k:
        sizes.append(rest - 2 * k)
    seed = n - sum(sizes)
    first = seed
    groups = []
    for j, size in enumerate(sizes):
        controls = range(2 * j * k, 2 * (j + 1) * k, 2)
        groups.append((controls, range(first, first + size), d // k))
        first += size
    return seed, groups


def check_graphs():
    cases = [(n, D) for n in range(3, 36) for D in range(2, n)]
    cases += [(n, D) for n in (101, 1024, 4097) for D in (4, 13, n // 2, n - 1)]
    count = 0
    for (n, D), B in product(cases, (1, 1.2, 4, inf)):
        seed, groups = partition(n, D, B)
        edges = list(pairwise(range(seed)))
        used, controls = set(range(seed)), set()
        for ctrl, leaves, m in groups:
            assert 0 < len(leaves) <= D // 2 and m >= 1
            assert len(ctrl) * B >= sqrt(m)
            assert set(ctrl) <= set(range(seed)) and controls.isdisjoint(ctrl)
            assert used.isdisjoint(leaves)
            used.update(leaves)
            controls.update(ctrl)
            edges.extend(product(ctrl, leaves))
        assert all(i not in controls or j not in controls for i, j in edges)
        degree = Counter(i for edge in edges for i in edge)
        assert used == set(degree) == set(range(n))
        assert max(degree.values()) <= D and len(set(edges)) == len(edges)
        count += 1
    print(f"{count} graph partitions passed")


# Six qutrits. The seed path is 0--1--2 and the leaves are 3, 4, 5.
# Each stage specifies the promoted sites, the target sites and the loop count.
STAGES = [([0], [1], 1), ([1], [2], 1), ([0, 2], [3, 4, 5], 2)]
EDGES = [(0, 1), (1, 2)] + list(product((0, 2), (3, 4, 5)))


def analytic_exposure(B):
    total = 0.0
    for controls, targets, m in STAGES:
        V = len(controls) * B
        T, delta, omega = pulse(m, V)
        # Each control is bright on one branch. Count both transfers and the hold.
        total += len(controls) * (pi + T) / 2
        for shift in (0, V):
            if shift != inf:
                mean = omega**2 / (2 * (omega**2 + (shift - delta) ** 2))
                total += len(targets) * T * mean / 4  # branch and bright weights
    return total


def simulate(B, gamma):
    basis = np.array(list(np.ndindex((3,) * 6)))
    excited = (basis == 2).astype(float)
    number = excited.sum(axis=1)
    pairs = sum(excited[:, i] * excited[:, j] for i, j in EDGES)
    allowed = pairs == 0 if B == inf else np.ones(len(basis), dtype=bool)
    interaction = np.zeros_like(pairs) if B == inf else B * pairs

    # A drive in the projected model connects only allowed basis states.
    flips = []
    for j in range(6):
        rows = np.flatnonzero((basis[:, j] == 1) & allowed)
        cols = rows + 3 ** (5 - j)
        a = coo_matrix((allowed[cols].astype(float), (rows, cols)),
                       shape=(len(basis), len(basis))).tocsr()
        flips.append(a + a.T)

    def segment(state, sites, T, omega, delta=0):
        energy = interaction - delta * excited[:, sites].sum(axis=1)
        h = diags(energy) + (omega / 2) * sum(flips[j] for j in sites)
        A = -1j * h - (gamma / 2) * diags(number)
        if gamma == 0:
            # Propagate u and its rate derivative s using s' = A s - N u / 2.
            A = bmat([[A, None], [-diags(number) / 2, A]], format="csr")
        return expm_multiply(T * A, state.ravel()).reshape(state.shape)

    def rotate(state, site, correction=1):
        # Stable-state phase correction followed by a Hadamard, leaving r alone.
        a = np.moveaxis(state.reshape((-1,) + (3,) * 6), site + 1, 0)
        lo, hi = a[0].copy(), correction * a[1]
        a[0], a[1] = (lo + hi) / sqrt(2), (lo - hi) / sqrt(2)

    state = np.zeros((2 if gamma == 0 else 1, len(basis)), dtype=complex)
    state[0, 0] = 1
    rotate(state, 0)
    for controls, targets, m in STAGES:
        for j in targets:
            rotate(state, j)
        state = segment(state, controls, pi, 1)
        T, delta, omega = pulse(m, len(controls) * B)
        state = segment(state, targets, T, omega, delta)
        state = segment(state, controls, pi, -1)
        correction = (-1) ** m * np.exp(-0.5j * T * delta)
        for j in targets:
            rotate(state, j, correction)

    u = state[0]
    assert np.linalg.norm(u[~allowed]) < 1e-12
    F = abs((u[0] + u[(len(u) - 1) // 2]) / sqrt(2)) ** 2
    survival = np.vdot(u, u).real
    if gamma == 0:
        slope = -2 * np.vdot(u, state[1]).real
        np.testing.assert_allclose(slope, analytic_exposure(B), rtol=1e-9)
        np.testing.assert_allclose([F, survival], 1, atol=1e-10, rtol=0)
    else:
        # Use the k = 1 converse at maximum degree four in both models.
        lower = min(0.25, 6 * gamma / (8 * 4 * sqrt(2) * sqrt(4)))
        assert lower <= 1 - F <= gamma * analytic_exposure(B) + 1e-10
        assert 0 <= F <= survival + 1e-10 and survival < 1
    print(f"{B:6g} {gamma:8g} {F:14.10f} {survival:14.10f} {analytic_exposure(B):15.9f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization so all tests execute")
    check_rates()
    check_cycles()
    check_graphs()
    print("     B    gamma       fidelity       survival  ideal exposure")
    for shift, rate in product((1, 1.57, 7, inf), (0, 1e-4, 1e-2, 0.1)):
        simulate(shift, rate)
