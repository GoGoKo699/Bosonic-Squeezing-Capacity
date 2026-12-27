#!/usr/bin/env python3
"""Independent normalization and failure checks for the sharp capacity offset."""
import json
import math

import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre, xlogy


def require(ok, what):
    if not ok:
        raise AssertionError(what)


def gaussian_entropy(determinant):
    """One oscillator, angular Fourier coordinate and vacuum variance 1/2."""
    n = math.sqrt(determinant) - 0.5
    return math.log1p(n) + n * math.log1p(1 / n)


def environment():
    # Use a Gaussian log-position packet here to obtain an exact covariance
    # reference. The asymptotic photon construction uses a compact window.
    tau, b, sigma = 12.0, 6.0, 0.8
    var_g = b**2 + 1 / (4 * tau**2)
    reference = gaussian_entropy(0.25 + sigma**2 * var_g)

    # Integrate the kernel over squeeze realizations. The characteristic
    # function factors into modulation and translated-packet overlaps.
    x, w = roots_legendre(480)
    r = 9 * sigma * x
    prob = 9 * w * np.exp(-0.5 * (r / sigma)**2) / math.sqrt(2 * math.pi)
    t = r[:, None] - r[None, :]
    kernel = np.sqrt(np.outer(prob, prob))
    kernel *= np.exp(-0.5 * (b * t)**2) * np.exp(-(t / tau)**2 / 8)
    eig = np.linalg.eigvalsh(kernel)
    require(abs(eig.sum() - 1) < 1e-11 and eig.min() > -1e-12, "Gram spectrum")
    eig = np.maximum(eig, 0)
    measured = float(-xlogy(eig, eig).sum())
    require(abs(measured - reference) < 1e-10, "complement entropy")

    first = gaussian_entropy(0.25 + sigma**2 * b**2)
    second = gaussian_entropy(0.25 + sigma**2 / (4 * tau**2))
    smooth = math.log(math.e * b * math.sqrt(sigma**2 + 1 / (4 * b**2)))
    wrong = math.log(math.e * b * sigma)
    require(wrong < first <= smooth, "missing Fourier smoothing should fail")
    require(measured <= first + second, "subadditivity")
    receiver = math.log(2) + gaussian_entropy((tau**2 + sigma**2) * var_g)
    lower = math.log(2 * math.e * tau * b) - smooth - second
    require(receiver - measured >= lower, "coherent information")
    return dict(gram=measured, covariance=reference, first_register=first,
                with_smoothing=smooth, without_smoothing=wrong,
                coherent_information=receiver - measured, lower_bound=lower)


def weighted_integral(d):
    # Integrate the envelope for the Schur test at r=0. The substitution
    # t=beta*sinh(u) removes the narrow peak. The substitution v=tanh(u)
    # yields the independent closed form used for comparison.
    ratio = math.exp(d) * d**1.5
    edge = math.asinh(ratio)
    integral, error = quad(lambda u: 2 / (1 + (math.sinh(u) / ratio)**2),
                           0, edge + 30, points=[edge], epsabs=1e-11, epsrel=1e-12)
    a = math.sqrt(1 - ratio**-2)
    closed = 2 * math.log(ratio * (1 + a)) / a
    bound = 2 * edge + math.pi
    require(error < 1e-8 and abs(integral - closed) < 1e-9, "weighted integral")
    require(2 * d < integral < bound, "leading term alone should fail")
    return dict(d=d, integral=integral, upper=bound, leading_term=2 * d)


def packet_energy(d, sigma):
    # A smooth bump supported on [-0.45,0.45]. Evaluate the physical form
    # directly before applying any supremum bounds on the weights.
    x, weights = roots_legendre(360)
    width = 0.45
    weights *= width
    phi = np.exp(-1 / (1 - x*x))
    phi /= math.sqrt(weights @ (phi**2))
    derivative = -2*x*phi / (width * (1 - x*x)**2)
    length, b = d - 4 * math.log(d), d / sigma
    energy = math.exp(d) / sigma + 0.5

    def mean_h(center):
        y = center + length * width * x
        q2 = np.exp(2*y) * phi**2
        p2 = np.exp(-2*y) * ((derivative/length - phi/2)**2 + (b * phi)**2)
        return float(weights @ (q2 + p2)) / 2

    actual = mean_h(0.5 * math.log(b))
    centered = mean_h(0)
    upper = math.exp(length) * (b + (weights @ derivative**2 / length**2 + 0.25)/(2*b))
    require(actual < upper < energy, "modulated packet budget")
    if sigma == 1e-18:
        require(centered > energy, "unshifted packet should exceed the budget")
    return dict(d=d, sigma=sigma, shifted_fraction=actual/energy,
                upper_fraction=upper/energy, unshifted_fraction=centered/energy)


if __name__ == "__main__":
    print(json.dumps({
        "environment_nats": environment(),
        "schur_envelope": [weighted_integral(d) for d in (5, 10, 25, 50)],
        "harmonic_energy": [packet_energy(32, s) for s in (1.0, 0.01, 1e-18)],
        "uniform_gain_bits": 0.5 * math.log2(2 * math.pi * math.e / 12),
        "status": "passed",
    }, indent=2))
