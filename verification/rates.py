"""Small matrix tests of the weighted swap inequalities, with drive cap one."""

from itertools import product

import numpy as np


def hermitian(rng, size):
    x = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
    h = x + x.conj().T
    return h / np.linalg.norm(h, ord=2)


def embed(states, sites, operator, dim):
    """Embed a small operator by holding the other sites fixed."""
    labels = np.zeros(len(states), dtype=int)
    for site in sites:
        labels = dim * labels + states[:, site]
    others = np.delete(states, sites, axis=1)
    equal = (others[:, None] == others[None, :]).all(axis=2)
    return operator[np.ix_(labels, labels)] * equal


def trial(rng, states, edges, dim, B):
    # Local level zero is stable. All other levels are excited.
    drives = []
    for site in range(states.shape[1]):
        h = hermitian(rng, dim)
        h[1:, 0] *= 0.5 / np.linalg.norm(h[1:, 0])
        h[0, 1:] = h[1:, 0].conj()
        h[1:, 1:] *= 9
        drives.append(embed(states, [site], h, dim))
    W = np.zeros_like(drives[0])
    rr = [i * dim + j for i, j in product(range(1, dim), repeat=2)]
    for edge in edges:
        pair = np.zeros((dim**2, dim**2), dtype=complex)
        pair[np.ix_(rr, rr)] = B * hermitian(rng, len(rr))
        W += embed(states, edge, pair, dim)
    u = rng.normal(size=len(states)) + 1j * rng.normal(size=len(states))
    return np.array(drives), W, u


def check_graph(rng, n, dim, edges):
    states = np.array(list(product(range(dim), repeat=n)))
    flags = (states > 0).astype(int)
    allowed = ~np.any([flags[:, i] * flags[:, j] > 0 for i, j in edges], axis=0)
    data = []
    for i in range(n):
        neighbors = [u + v - i for u, v in edges if i in (u, v)]
        digit = states[:, i] * dim**(n - 1 - i)
        # Change the local digit of the first copy to that of the second copy.
        left = np.arange(len(states))[:, None] - digit[:, None] + digit[None, :]
        active = (flags[:, i, None] + flags[None, :, i]) > 0
        count = flags[:, neighbors].sum(axis=1)
        data.append((neighbors, left, active, count[:, None] + count[None, :]))
    D = max(len(entry[0]) for entry in data)
    checks = 0
    for _ in range(35):
        B = rng.uniform(1, 30)
        h, W, u = trial(rng, states, edges, dim, B)
        H = h.sum(axis=0) + W
        for hard in (False, True):
            state = u * allowed if hard else u
            state = state / np.linalg.norm(state)
            p = abs(state)**2 @ flags
            for q in ((1,) if hard else (1, 2, 3, 4, 7)):
                mu = max(m * (1 - m / q) for m in range(q + 1))
                total = 0.0
                for i, (neighbors, left, active, count) in enumerate(data):
                    weight = 1 - active * np.minimum(count / q, 1)
                    swapped = state[left] * state[left.T] * weight

                    def slope(generator):
                        du = -1j * (generator @ state)
                        tangent = np.outer(du, state) + np.outer(state, du)
                        return 2 * np.vdot(tangent, swapped).real

                    terms = [slope(h[i]), slope(h[neighbors].sum(axis=0)), slope(W)]
                    limits = [np.sqrt(8 * p[i] * p[neighbors].sum() / q),
                              2 * p[i] * np.sqrt(2 * len(neighbors) / q),
                              2 * B * mu * p[i]]
                    assert all(abs(x) <= y + 1e-12 for x, y in zip(terms, limits))
                    full = slope(H)
                    assert abs(full - sum(terms)) < 1e-12
                    if hard:
                        physical = slope(H * allowed[:, None] * allowed[None, :])
                        assert abs(full - physical) < 1e-12
                    total += abs(full)
                    checks += 1
                assert total <= (4 * np.sqrt(2 * D / q) + 2 * B * mu) * p.sum() + 1e-12
    return checks


def check_rates():
    rng = np.random.default_rng(314159265)
    checks = check_graph(rng, 3, 3, [(0, 1), (0, 2), (1, 2)])
    checks += check_graph(rng, 5, 2, [(0, i) for i in range(1, 5)])
    checks += check_graph(rng, 4, 3, [(0, 1), (1, 2), (2, 3)])
    print(f"{checks} site derivative checks passed")
