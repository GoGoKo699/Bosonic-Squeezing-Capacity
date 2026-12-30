# Bosonic Squeezing Capacity

**How much quantum information survives a fluctuating squeezing drive?** Even at fixed positive variance, the shape of the noise matters. Replacing a Gaussian draw by a uniform draw of the same variance increases the high-energy capacity by about **0.255 qubits per use**.

Take a fresh unobserved squeeze $`\sigma Z`$ on each use, along a known axis. Fix the law of $`Z`$, with $`\mathbb E e^{2\sigma_0|Z|}\lt\infty`$ for some $`\sigma_0\gt0`$. For $`0\lt\sigma\le\sigma_0`$, as the product of the mean input photon budget $`E`$ and the noise scale $`\sigma`$ tends to infinity, the [capacity offset](science/09-noise-entropy.md) satisfies

```math
\boxed{\displaystyle
Q_{\sigma Z}(E) - \log_2\!\frac{\ln(E\sigma)}{\sigma}
\longrightarrow 1-h_2(Z).}
```

Here $`h_2`$ is differential entropy in bits. The offset diverges to positive infinity for any singular component or infinite relative entropy to a standard Gaussian. This general offset theorem leaves the speed of divergence open. The [regular singular case](science/10-regular-noise.md) below has a definite growth law.

For **standard Gaussian** $`Z`$, the offset is $`1-\tfrac12\log_2(2\pi e)`$. The capacity grows doubly logarithmically in energy at each fixed positive width. The [Gaussian crossover](science/08-weak-noise-crossover.md) also covers the transition near $`E\sigma=1`$. For $`E\ge2`$ and $`0\lt\sigma\le1`$,

```math
Q_\sigma(E)=\log_2\!\left[
\min\{E,\sigma^{-1}\}\bigl(1+\ln_+(E\sigma)\bigr)
\right]+O(1),
```

where $`\ln_+ x=\max\{0,\ln x\}`$ and the error is bounded independently of both parameters.

The capacity is unassisted. The unconditional mean input photon constraint applies to the entire block, allowing correlated inputs, nonuniform energy allocation, unbounded photon tails and joint decoding. A frequency-modulated wavepacket in logarithmic position attains the sharp offset through coherent-information coding.

## What the result establishes

| Result | Consequence |
| --- | --- |
| [Noise entropy law](science/09-noise-entropy.md) | At equal variance the limiting capacity gain over Gaussian noise equals relative entropy to the matched Gaussian. |
| [Fixed-width Gaussian bounds](science/01-model.md#principal-result) | Explicit lower and upper bounds apply at finite energy. |
| [Weak-noise crossover](science/08-weak-noise-crossover.md) | An offset log-position code and a converse at the environmental resolution match throughout the transition. |
| [Finite-energy log-position subspaces](science/02-achievability.md) | Increasing the number of orthogonal input modes keeps environmental entropy bounded while growing the achievable rate. |
| [Arbitrary-block converse](science/03-converse.md) | High-frequency encodings and correlations between uses cannot improve the leading growth law. |
| [Gaussian physical-input benchmark](science/08-weak-noise-crossover.md#gaussian-physical-inputs-and-charged-resources) | Its joint scale is $`\log_2\min\{E,\sigma^{-1}\}`$ up to a constant, including correlated Gaussian block inputs. |
| [Inherited protected qubit](science/04-protected-qubit.md) | A quadrature-sign/parity subsystem preserves one logical qubit exactly with one mean input photon in the ideal model. |

The [related-work comparison](science/06-related-work.md) credits the protected subsystem, random-squeezing model and logarithmic-coordinate reduction.

![Proven upper and lower bounds for squeezing-noise capacity, with a bounded Gaussian-input coherent-information benchmark.](figures/capacity_bounds.svg)

The figure evaluates Gaussian-noise bounds at $`\sigma=1`$. Its shaded region brackets the capacity; neither curve is an exact finite-energy capacity evaluation. The constants and sampled bandwidth choices are not optimized, so the horizontal scale is not a practical crossover prediction. [Data and reproduction](verification/README.md).

## How much capacity survives a fractal distribution of squeezes?

For a regular distribution of dimension $`\alpha\lt1`$ and fixed nonzero scale, capacity grows as $`(1-\alpha)\log_2 E+O(1)`$. The argument also covers noise shrinking with input energy. [Proof and example](science/10-regular-noise.md)

## Read the argument

Start with the [scientific route](science/README.md) and [model](science/01-model.md). For the exact offset, follow the [thermal comparison and modulated packet](science/09-noise-entropy.md). The finite Gaussian bounds combine [achievability](science/02-achievability.md) with the [spectral-bin and heat-trace converse](science/03-converse.md). The [Gaussian-input proof](science/05-gaussian-inputs.md) explains the role of non-Gaussian states, and the [interpretation](science/07-interpretation.md) connects the rate to oscillator energy and the fluctuating drive.

The [reference guide](references/README.md) identifies primary sources. The [LLM reading guide](llms.txt) maps questions to authoritative proofs. The [verification guide](verification/README.md) gives runnable checks and their limits.

## Learn the project

The selected foundation is Holevo’s *Quantum Systems, Channels, Information*, second revised and expanded edition (2019). The [source-to-project bridge](learning/anchor-and-bridge.md) connects its channel, entropy, energy-constraint and Gaussian-system language to the proofs here. The [30-milestone map](learning/milestones.md) builds from the oscillator model to the complete capacity law and its physical limits.

## Scope

The squeezing axis and noise law are known, each use has a fresh unobserved draw, and encoding and decoding occur outside each use. The model isolates fixed-axis squeezing, with no loss, angle drift or additional phase or displacement noise. The Gaussian-input benchmark assumes Gaussian draws.

For centered Gaussian draws the drive increases mean harmonic energy by the factor $`e^{2\sigma^2}`$. Counting this supplied energy preserves the leading law at fixed variance. Preparation complexity, recovery work, finite-block errors, and robustness to other noise are separate questions.

The benchmark restricts physical input states in a coherent-information optimization. Hardware built from Gaussian components can involve other input states.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
