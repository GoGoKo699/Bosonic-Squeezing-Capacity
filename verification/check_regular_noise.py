"""Finite Cantor sampling of the normalized thermal comparison kernel."""

from math import cosh, fsum, sinh, sqrt


def cantors(depth):
    values = [0.5]
    for _ in range(depth):
        values = [(z + digit) / 3 for z in values for digit in (0, 2)]
    return values


def row_bound(level):
    energy = 3**level
    beta = 1 / energy
    grid = cantors(level + 2)

    def kernel(t):
        # Use half-angle identities to avoid cancellation near zero.
        return sinh(beta / 2) / sqrt(sinh(beta / 2)**2 + cosh(beta) * sinh(t / 2)**2)

    assert abs(kernel(0) - 1) < 1e-12
    return max(fsum(kernel(x - y) for y in grid) / len(grid) for x in grid)


levels = range(2, 8)
raw = [row_bound(k) for k in levels]
regular = [v * 2**k for v, k in zip(raw, levels)]
smooth = [v * 3**k for v, k in zip(raw, levels)]
assert all(a > b for a, b in zip(raw, raw[1:]))
assert max(regular) < 2 * min(regular)
assert smooth[-1] > 5 * smooth[0]
print(f"Regular scaling {regular[0]:.4f} to {regular[-1]:.4f}, smooth ratio {smooth[-1]/smooth[0]:.3f}. OK")
