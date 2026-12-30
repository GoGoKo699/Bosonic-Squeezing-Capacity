# How much capacity survives a fractal distribution of squeezes?

Use the [unassisted block mean photon constraint](01-model.md). The unitary is $`e^{-iRG}`$ with known axis $`G=(QP+PQ)/2`$. Draw $`R=\sigma Z`$ afresh on each use. Neither end learns the draw. Suppose the fixed law $`\mu`$ of $`Z`$ has compact support and is Ahlfors regular of dimension $`0\le\alpha\lt1`$, meaning that there are constants $`c,C\gt0`$ such that

```math
c t^\alpha\le\mu([z-t,z+t])\le C t^\alpha
\qquad (z\in\mathrm{supp}\,\mu,\ 0\lt t\le1).
```

For $`E\ge2`$ and $`0\le\sigma\le\sigma_0`$,

```math
\boxed{Q_{\sigma Z}(E)=\log_2 E-\alpha\log_2(1+E\sigma)+O(1).}
```

The bounded remainder can depend on the law and $`\sigma_0`$. This resolves a class in which the [differential entropy offset](09-noise-entropy.md) diverges. A thermal input attains the growth law. The proof uses nats until the final conversion.

## A comparison for every correlated input

With $`H=\hat n+1/2`$ put $`M=\mathbb E e^{2\sigma_0|Z|}`$. Mean harmonic energy at the output is at most $`M`$ times that at the input. Thus the oscillator Gibbs bound gives finite input and output entropies at each blocklength, and purification gives finite complementary entropy. The [Wilde–Qi coding result](https://arxiv.org/abs/1609.01997v2) applies as in the [channel argument](09-noise-entropy.md). It suffices to upper bound every block coherent information and lower bound one single-use value.

Write the isometry as $`\psi\mapsto(z\mapsto e^{-i\sigma zG}\psi)`$ with environment $`L^2(\mu)`$. Its complement $`A`$ measures $`G`$ and prepares the function $`z\mapsto e^{-i\sigma zu}`$ for outcome $`u`$. The receiver preserves this spectral measure. Thus receiver and environment states satisfy $`C^m=A^{\otimes m}(B^m)`$ even for correlated inputs.

Compare $`B^m`$ to the product thermal reference $`\gamma_\beta=e^{-\beta H}/Z_\beta`$ with $`\beta=1/E`$. For $`T=A(\gamma_\beta)`$ the [oscillator heat trace](03-converse.md) gives the kernel relative to $`\mu`$

```math
T(z,z')=\frac{1}{Z_\beta\sqrt{2(\cosh\beta\cosh(\sigma(z-z'))-1)}}
\le C_0\min\left(1,\frac{1}{E\sigma|z-z'|}\right).
```

Take the bound to be $`C_0`$ at zero denominator. Here $`Z_\beta=1/[2\sinh(\beta/2)]`$. If $`a=E\sigma\ge1`$, the ball of radius $`1/a`$ in each row contributes at most $`C_1 a^{-\alpha}`$ to the integral. The annulus with distances between $`2^j/a`$ and $`2^{j+1}/a`$ contributes at most $`C_2 a^{-\alpha}2^{-(1-\alpha)j}`$. The ball upper bound extends to radii above one after increasing its constant. Summing and applying the symmetric Schur test gives

```math
\|T\|\le C_3(1+E\sigma)^{-\alpha}.
```

The small-$`a`$ case follows from trace one. Relative entropy data processing gives $`D(B^m\Vert\gamma_\beta^{\otimes m})\ge D(C^m\Vert T^{\otimes m})`$. The left side is finite and the marginal log expectations are therefore well defined. Expanding, then using $`\ln T\le(\ln(\Vert T\Vert))I`$ on its support, yields

```math
\frac{S(B^m)-S(C^m)}m
\le\beta M(E+1/2)+\ln Z_\beta+\ln(\Vert T\Vert)
\le\ln E-\alpha\ln(1+E\sigma)+O(1).
```

## A thermal input and the number of resolvable squeezes

Use a thermal state of mean photon number $`E`$ with purification $`|\Omega\rangle`$. The random-unitary receiver has entropy at least the thermal entropy $`g(E)=(E+1)\ln(E+1)-E\ln E`$ by concavity. The environment entropy equals that of the mixture of purified vectors

```math
|\Omega_z\rangle=(e^{-i\sigma zG}\otimes I)|\Omega\rangle,\qquad z\sim\mu.
```

They are Lipschitz with constant $`\sigma\sqrt{\langle G^2\rangle}`$ in Hilbert norm, by the spectral theorem. In oscillator notation $`G=i((a^\dagger)^2-a^2)/2`$. The thermal factorial moments give $`\langle G^2\rangle=(2E^2+2(E+1)^2)/4=O(E^2)`$.

Set $`\ell=1/(1+E\sigma)`$. A maximal $`\ell`$-separated support set has at most $`C_4\ell^{-\alpha}`$ points by the lower mass bound on disjoint radius-$`\ell/3`$ balls. Nearest-point cells thus partition the support into that many pieces of diameter at most $`2\ell`$. Their label entropy is at most $`\alpha\ln(1+E\sigma)+O(1)`$.

The conditional mixture inside any cell has bounded entropy uniformly. Cover its containing interval by $`k`$ equal subintervals and span the $`k`$ vectors at their midpoints. Every vector in the cell has squared distance to the span at most $`C_5/k^2`$ by the Lipschitz estimate. The ordered eigenvalues of the cell mixture therefore satisfy $`\sum_{j\gt k}\lambda_j\le C_5/k^2`$ by the variational principle. In particular $`\lambda_j\le C_5/(j-1)^2`$ for $`j\ge2`$, which bounds the entropy tail by a constant times $`\sum_{j\ge2}j^{-2}\ln j`$ beyond a fixed index. This step controls infinitely many small eigenvalues.

The entropy of a finite mixture is at most its label entropy plus its averaged component entropy. Subtraction from $`g(E)`$ matches the converse, proving the formula in bits.

## Examples and scope

Take independent fair ternary digits zero or two. A level-$`j`$ Cantor interval has length $`3^{-j}`$ and mass $`2^{-j}`$. At radii between $`3^{-j}`$ and $`3^{1-j}`$ the ball centered on the support contains at least one such interval and meets at most a constant number. Thus $`\alpha=\ln2/\ln3`$. A fixed positive scale leaves about $`0.3691\log_2 E`$ qubits per use up to bounded terms. With $`\sigma=E^{-1/2}`$ the coefficient becomes $`1-\alpha/2`$.

At dimension zero the regularity condition forces finite support, consistent with a bounded entropy penalty. At dimension one the annular sum loses its geometric decay. The [smooth-noise law](09-noise-entropy.md) then allows doubly logarithmic growth for fixed scale. There is no uniform claim as $`\alpha\uparrow1`$, and the result does not classify arbitrary mixtures of singular and smooth laws.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_regular_noise.py) with `python3 verification/check_regular_noise.py`. Its final line ends in `OK`. The sampled kernel checks the scale on finite Cantor grids. Neither the spectrum nor capacity is evaluated exactly by this finite check.

[Learning route](../learning/README.md) · [Project overview](../README.md)
