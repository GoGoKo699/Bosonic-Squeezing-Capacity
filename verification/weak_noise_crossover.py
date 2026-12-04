#!/usr/bin/env python3
"""Finite diagnostics of the weak-squeeze crossover and Gaussian benchmark."""

import json
import math

import numpy as np
from scipy.integrate import quad

from capacity_bounds import g2
from heat_trace import exact_trace
from log_box import check_box


SINC_FACTOR = (0.5 / math.sin(0.5)) ** 2
HOMODYNE_ENTROPY = 0.5 * math.log2(2 * math.pi * math.e * (2.5 + 1 / 12))
BOX_FLOOR_FACTOR = math.log(2) / (4 * math.pi * (1 + math.log(3)))
RATE_LOSS_LOWER = 2 - math.log2(BOX_FLOOR_FACTOR)
RATE_LOSS_UPPER = (
    1 / math.log(2) + HOMODYNE_ENTROPY
    + math.log2(SINC_FACTOR * math.log(5 * math.e ** 2 + 1))
)


def box_parameters(energy, sigma):
    bandwidth = min(energy / 4, 1 / sigma)
    length = math.log((energy + 0.5) / (bandwidth + 0.5))
    center = 0.5 * math.log(bandwidth + 0.5)
    return length, bandwidth, center


def check_offset_boxes():
    cases = []
    for energy, sigma in [(20, 0.4), (50, 0.08), (300, 0.12),
                          (1000, 1), (230, 0.008), (2000, 0.12)]:
        length, bandwidth, center = box_parameters(energy, sigma)
        box = check_box(length, bandwidth, center)
        assert math.isclose(box["safe_H_bound"], energy + 0.5, rel_tol=1e-12)
        cases.append({"mean_photon_budget": energy, "sigma": sigma,
                      "log_position_center": center, **box})
    return cases


def harmonic_bin_mass(beta, width, center):
    def integrand(time):
        # Fourier inversion of the interval itself, independent of the majorant.
        return width / math.pi * (
            np.sinc(width * time / (2 * math.pi))
            * math.cos(center * time) * exact_trace(beta, time)
        )

    intervals = [(0.0, beta), (beta, 1.0), (1.0, 80.0)]
    parts = [quad(integrand, left, right, epsabs=1e-10, limit=1000)
             for left, right in intervals]
    mass = sum(value for value, _ in parts)
    error = sum(error for _, error in parts) + width / math.pi * 4 * math.exp(-40)
    return mass, error


def check_heat_bins():
    cases = []
    for beta, width, bin_index in [
        (0.3, 1, 0), (0.01, 3, 0), (0.01, 8, 1),
        (0.0001, 20, 0), (0.005, 32, 2), (0.001, 64, -1),
    ]:
        center = (bin_index + 0.5) * width
        mass, error = harmonic_bin_mass(beta, width, center)
        sinc_integral, _ = quad(
            lambda u: (1 - width * beta * math.sinh(u) / 2)
            * exact_trace(beta, beta * math.sinh(u)) * beta * math.cosh(u),
            0, math.asinh(2 / (beta * width)), epsabs=1e-11,
        )
        majorant = SINC_FACTOR * width * sinc_integral
        upper = SINC_FACTOR * width * math.asinh(2 / (beta * width))
        assert mass > 0
        assert mass + error < majorant
        assert majorant <= upper + 1e-10
        cases.append({
            "beta": beta, "width": width, "bin_index": bin_index,
            "fourier_bin_mass": mass, "estimated_quadrature_error": error,
            "sinc_majorant_integral": majorant, "analytic_upper": upper,
        })
    return cases


def check_thermal_moments():
    results = []
    for photons in [1, 2, 4, 20, 100]:
        number = np.arange(80 * (photons + 1))
        weights = np.exp(-number * math.log1p(1 / photons)) / (photons + 1)
        from_fock = float(weights @ ((number ** 2 + number + 1) / 2))
        expected = photons ** 2 + photons + 0.5
        assert math.isclose(from_fock, expected, rel_tol=1e-12)
        results.append({"thermal_mean_photons": photons,
                        "generator_second_moment": from_fock})
    return results


def check_envelopes():
    maximum_upper_gap = -math.inf
    maximum_lower_gap = -math.inf
    maximum_gaussian_upper_gap = -math.inf
    maximum_gaussian_lower_gap = -math.inf
    energies = np.geomspace(2, 1e9, 44)
    widths = np.geomspace(1e-10, 1, 42)
    for energy in energies:
        for sigma in widths:
            w = 1 / sigma
            length, bandwidth, _ = box_parameters(energy, sigma)
            dimension = math.floor(bandwidth * length / math.pi)
            lower = 1.0
            if dimension:
                lower = max(lower, math.log2(2 * dimension) - g2((sigma * bandwidth) ** 2))
            output_h = math.exp(2 * sigma ** 2) * (energy + 0.5)
            upper = min(g2(energy), 1 / math.log(2) + HOMODYNE_ENTROPY
                        + math.log2(SINC_FACTOR * w * math.asinh(2 * output_h / w)))
            m = min(energy, w)
            crossover = math.log2(m * (1 + max(0, math.log(energy / w))))
            gaussian_center = math.log2(m)
            gaussian_lower = max(0.0, g2(m) - g2(sigma ** 2 * (m ** 2 + m + 0.5)))
            gaussian_upper = min(g2(energy),
                                 1 + 0.5 * math.log2(1 + math.pi ** 2 / (8 * sigma ** 2)))
            assert lower <= upper
            assert crossover - RATE_LOSS_LOWER <= lower + 1e-10
            assert upper <= crossover + RATE_LOSS_UPPER + 1e-10
            assert gaussian_lower <= min(gaussian_upper, upper) + 1e-10
            maximum_upper_gap = max(maximum_upper_gap, upper - crossover)
            maximum_lower_gap = max(maximum_lower_gap, crossover - lower)
            maximum_gaussian_upper_gap = max(maximum_gaussian_upper_gap,
                                             gaussian_upper - gaussian_center)
            maximum_gaussian_lower_gap = max(maximum_gaussian_lower_gap,
                                             gaussian_center - gaussian_lower)
    return {
        "parameter_pairs": len(energies) * len(widths),
        "energy_range": [float(energies[0]), float(energies[-1])],
        "sigma_range": [float(widths[0]), float(widths[-1])],
        "max_upper_minus_crossover": maximum_upper_gap,
        "max_crossover_minus_lower": maximum_lower_gap,
        "max_gaussian_upper_minus_log_scale": maximum_gaussian_upper_gap,
        "max_log_scale_minus_gaussian_lower": maximum_gaussian_lower_gap,
    }


if __name__ == "__main__":
    print(json.dumps({
        "status": "passed",
        "scope": "Finite energy, heat-trace, thermal-moment and bound checks.",
        "offset_boxes": check_offset_boxes(),
        "heat_bins": check_heat_bins(),
        "thermal_moments": check_thermal_moments(),
        "finite_rate_envelopes": check_envelopes(),
    }, indent=2))
