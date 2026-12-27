# Scientific verification

## Noise entropy and the high-energy offset

The [offset checks](noise_entropy.py) compare two ways of calculating the complementary entropy. With log-position variance 144, modulation standard deviation 6 and squeeze width 0.8, the spectral variance is $`v=6^2+1/(4\cdot144)`$. The environmental Gaussian has symplectic eigenvalue $`\sqrt{1/4+0.8^2v}`$. Its entropy is 2.572241153512 nats. Diagonalizing the integral kernel with 480 quadrature nodes gives the same value to twelve decimal places. The first auxiliary entropy is 2.572217 nats. Omitting the Fourier smoothing term gives a false upper bound of 2.568616, while the full expression gives 2.574012.

At $`d=\ln(E\sigma)=10`$ the weighted Schur envelope integrates to 28.29405 at the origin. This lies below 31.43565 and exceeds the leading term 20. Direct quadrature and a hyperbolic substitution agree for all four sampled values of $`d`$. At $`d=32`$ and $`\sigma=10^{-18}`$ the shifted packet uses less than two billionths of the available harmonic energy. Centering the same packet at zero instead costs more than ten billion times the budget.

The [saved output](results/noise_entropy.json) records the finite tests and the predicted uniform-noise gain of about 0.255 qubits per use. The [proof](../science/09-noise-entropy.md) handles arbitrary codes and the limiting entropy of singular draws.

## Joint energy and noise revision

The [joint proof](../science/08-weak-noise-crossover.md) provides a uniform additive-constant rate estimate for fixed-axis squeezing and a matched Gaussian physical-input benchmark. The full local suite passed on December 4, 2026, including the source, heat-trace, log-box, Gaussian variance and fixed-width figure checks. The figure was regenerated in a temporary directory for the check.

| New finite check | Observed result |
| --- | --- |
| Six offset log-position boxes | All Gram, generator and energy matrices pass. The largest checked code has dimension 50 including both signs. |
| Six variable-width thermal spectral bins | Direct inversion of the interval lies below the squared-sinc estimate and the analytic majorant in every checked bin. |
| Five thermal Gaussian inputs | The generator second moment obtained from the Fock weights agrees with the closed form. |
| 1,848 energy and noise settings | The finite envelopes obey the claimed additive-constant estimates. On the sampled grid, the unrestricted upper and lower envelope gaps relative to the asymptotic expression were at most 4.853 and 3.492 bits. |

The [exact local output](results/weak_noise_crossover.json) records the parameters and numerical values. The selected checks supplement the analytical proof and give local engineering evidence. Hosted visual review uses separately recorded observations on the final source.

## Fixed-width checks

The analytical account establishes the matching capacity law at fixed positive noise width and the Gaussian-input coherent-information bound. The following finite checks were run on November 13, 2026 with Python 3.12, NumPy 2.3.5, SciPy 1.17.0, and Matplotlib 3.10.8.

| Check | Observed result |
| --- | --- |
| Casimir identity in a 180-level Fock calculation | Interior maximum absolute residual below 4 × 10⁻¹² |
| Three finite-Fock Mehler-trace comparisons | Absolute differences below 4 × 10⁻¹⁵ |
| Heat-trace integral at three inverse temperatures | Numerical integrals lie below the analytic majorants |
| Four log-position subspaces | Gram, generator, and whole-subspace energy checks pass |
| Physical-coordinate/log-coordinate integral comparison | Normalization and quadratic forms agree |
| Protected qubit profile | Mean input photon number agrees with one |
| Normal log-radius variance at six noncentralities | Direct integrals and Poisson-mixture formulas agree within 5 × 10⁻¹⁵ |
| Finite-energy non-Gaussian witness | At sigma=1, E=10²⁰ and K=1/4, the rate lower bound exceeds 2.2420, while the Gaussian-input benchmark is below 1.5798 qubits per use |
| Source structure | Local links, math delimiters/braces, and Python compilation checked |

The exact finite outputs are stored under [results](results/). The [verification guide](README.md) gives the commands and their tested scope.

The scientific review reconstructed the all-block spectral-bin entropy argument, the Casimir form-domain bound, the complementary entropy estimate without a generator second-moment assumption, the whole-subspace energy bound, the constrained coding hypotheses, and the correlated Gaussian-input comparison. No controlling mathematical gap was found in that review. This is not independent expert certification or an exhaustive priority audit.

The computations support selected conventions and finite examples. They do not establish all-input theorems, experimental noise robustness, practical encoding cost, or exact finite-energy capacity. Final hosted mathematical and visual review follows furnishing and is not claimed by this report.
