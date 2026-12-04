# Bosonic Squeezing Capacity

**How much quantum information can extra oscillator energy protect against a fluctuating squeezing drive?** For independent, unobserved Gaussian squeezing along a known axis, quantum capacity is unbounded but grows only as the double logarithm of the input photon budget.

For every fixed noise width $`\sigma>0`$, the ordinary unassisted capacity satisfies

```math
\boxed{\displaystyle
Q_\sigma(E)=\log_2\!\ln E+O_\sigma(1),
\qquad E\to\infty.}
```

The [joint energy and noise law](science/08-weak-noise-crossover.md) holds with a universal additive constant for $`E\ge2`$ and $`0\lt\sigma\le1`$:

```math
Q_\sigma(E)=
\log_2\!\left[\min\{E,\sigma^{-1}\}
             \bigl(1+\max\{0,\ln(E\sigma)\}\bigr)\right]+O(1).
```

The crossover occurs at $`E\sigma\asymp1`$. Below it, the capacity tracks the identity-channel rate within a constant. Above it, increasing energy expands the available code dimension logarithmically at the scale set by the squeezing width.

The input constraint is an unconditional mean photon budget across the complete coding block. The upper bound covers arbitrary encoders, nonuniform energy allocation, unbounded photon-number tails, and collective decoding. A finite-energy non-Gaussian input construction attains the same leading coefficient.

## What the result establishes

| Result | Consequence |
| --- | --- |
| [Matching capacity bounds](science/01-model.md#principal-result) | A fixed-strength squeezing channel has an unbounded double-logarithmic energy-capacity regime. |
| [Weak-noise crossover](science/08-weak-noise-crossover.md) | An offset log-position code and a converse at the environmental resolution match throughout the transition. |
| [Finite-energy log-position subspaces](science/02-achievability.md) | Increasing the number of orthogonal input modes keeps environmental entropy bounded while growing the achievable rate. |
| [Arbitrary-block converse](science/03-converse.md) | High-frequency encodings and correlations between uses cannot improve the leading growth law. |
| [Gaussian physical-input benchmark](science/08-weak-noise-crossover.md#gaussian-physical-inputs-and-charged-resources) | Its joint scale is $`\log_2\min\{E,\sigma^{-1}\}`$ up to a constant, including correlated Gaussian block inputs. |
| [Inherited protected qubit](science/04-protected-qubit.md) | A quadrature-sign/parity subsystem preserves one logical qubit exactly with one mean input photon in the ideal model. |

The protected subsystem, random-squeezing model, and logarithmic-coordinate reduction have prior sources. The new account supplies the matched harmonic-energy capacity law and its Gaussian-input comparison; [related work](science/06-related-work.md) separates these contributions and dependencies.

![Proven upper and lower bounds for squeezing-noise capacity, with a bounded Gaussian-input coherent-information benchmark.](figures/capacity_bounds.svg)

The figure evaluates analytical bounds at $`\sigma=1`$. Its shaded region brackets the capacity; neither curve is an exact finite-energy capacity evaluation. The constants and sampled bandwidth choices are not optimized, so the horizontal scale is not a practical crossover prediction. [Data and reproduction](verification/README.md).

## Read the argument

Start with the [scientific route](science/README.md) and [model](science/01-model.md). The main proof combines [achievability](science/02-achievability.md) with the [spectral-bin and heat-trace converse](science/03-converse.md). The [Gaussian-input proof](science/05-gaussian-inputs.md) explains the role of non-Gaussian states, and the [interpretation](science/07-interpretation.md) connects the rate to oscillator energy and the fluctuating drive.

The [reference guide](references/README.md) identifies primary sources. The [LLM reading guide](llms.txt) maps questions to authoritative proofs. The [verification guide](verification/README.md) gives runnable checks and their limits.

## Learn the project

The selected foundation is Holevo’s *Quantum Systems, Channels, Information*, second revised and expanded edition (2019). The [source-to-project bridge](learning/anchor-and-bridge.md) connects its channel, entropy, energy-constraint and Gaussian-system language to the proofs here. The [30-milestone map](learning/milestones.md) builds from the oscillator model to the complete capacity law and its physical limits.

## Scope

The squeezing axis and Gaussian law are known, each use has a fresh unobserved draw, and encoding and decoding occur outside each use. The model isolates fixed-axis squeezing, with no loss, angle drift or additional phase or displacement noise. The fixed-width law applies to every $`\sigma>0`$, and the joint law controls the limit toward zero noise.

The fluctuating drive increases mean harmonic energy by the factor $`e^{2\sigma^2}`$. Counting this supplied energy preserves the leading law at fixed variance. Preparation complexity, recovery work, finite-block errors, and robustness to other noise are separate questions.

The Gaussian restriction concerns the physical input states in a coherent-information optimization. It is not a universal claim about circuits that contain Gaussian components.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
