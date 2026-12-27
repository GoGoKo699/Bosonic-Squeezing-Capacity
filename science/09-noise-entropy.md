# The capacity offset from the noise distribution

[Model](01-model.md) · [Gaussian crossover](08-weak-noise-crossover.md) · [Finite checks](../verification/README.md)

Two drives can have the same squeezing variance and different quantum capacities. Once the noise is well resolved, its **differential entropy** determines the capacity difference. To see this difference we need both the entropy of the complete environment and an input that uses nearly the full length of the accessible log-position interval.

## Law and operational meaning

Let $`Z`$ have a fixed Borel distribution on the real line. On each use the drive independently draws $`R=\sigma Z`$, with known law and known axis. Assume

```math
0\lt\sigma\le\sigma_0,\qquad
M=\mathbb E e^{2\sigma_0|Z|}\lt\infty.
```

Neither party is supplied the realization. Write $`Q_{\sigma Z}(E)`$ for unassisted capacity in qubits per use under the [block mean photon budget](01-model.md#operational-capacity). The unitary on a draw $`r`$ is $`e^{-irG}`$ with $`G=(QP+PQ)/2`$. The scale $`\sigma`$ equals the standard deviation of the squeeze when $`Z`$ has unit variance.

**Theorem.** Along every such sequence with $`d=\ln(E\sigma)\to\infty`$,

```math
\boxed{\displaystyle
Q_{\sigma Z}(E)-\log_2(d/\sigma)
\longrightarrow 1-h_2(Z).}
```

Here $`h_2`$ is differential entropy in bits. For a density $`f`$ it is $`-\int f\log_2 f`$. Take $`h_2=-\infty`$ if the law has any singular component or has infinite relative entropy to a standard Gaussian. Finite second moment makes these conventions consistent. The latter cases give a limit of $`+\infty`$ for the difference. The theorem does not specify its speed. The distribution of $`Z`$ stays fixed even if $`\sigma`$ shrinks. For bounded $`E\sigma`$ the [Gaussian crossover](08-weak-noise-crossover.md) remains a separate estimate.

For example, if $`Z`$ has a discrete distribution of finite Shannon entropy $`H_2(Z)`$, a thermal input of mean photon number $`E`$ gives a receiver entropy of at least $`g_2(E)`$. The environment has diagonal probabilities equal to the draw probabilities, so its entropy is at most $`H_2(Z)`$. Thus the rate lies within $`H_2(Z)`$ bits of the identity capacity. This illustrates why singular laws cannot all be treated by a finite offset.

For standard normal $`Z`$ the offset is $`1-\tfrac12\log_2(2\pi e)`$. At equal mean and positive variance, the limiting gain over a Gaussian draw is the relative entropy in bits to the matched Gaussian. This follows by integrating its quadratic log density. Thus Gaussian noise is asymptotically the most damaging in this comparison. For example, a uniform draw on $`[-\sqrt3,\sqrt3]`$ gains $`\tfrac12\log_2(2\pi e/12)`$ qubits per use over a standard normal at the same scale.

## Coding and the environment

Use **nats** throughout the proof. Write $`h`$ for differential entropy and $`S`$ for von Neumann entropy in these units. Quadrature rescaling gives output mean harmonic energy at most $`M`$ times input mean harmonic energy. The harmonic oscillator has a finite Gibbs partition function for every positive inverse temperature. Its Gibbs bound thus makes both input and output entropy finite at every finite blocklength. Purifying the input bounds complementary entropy by their sum.

These facts verify the [Wilde–Qi coding hypotheses](../references/README.md#wilde-qi-2018). At each fixed channel and budget, capacity in nats is the regularized coherent information. We give an upper bound on every block and a lower bound from one input state. Only after the coding limit do we let $`d`$ grow.

Let $`\mu`$ be the law of $`R`$. Use the isometry sending $`\psi`$ to the vector-valued function $`r\mapsto e^{-irG}\psi`$ with environment $`L^2(\mu)`$. By the spectral theorem its complement $`A`$ measures $`G`$ and prepares the unit vector $`r\mapsto e^{-iru}`$ on outcome $`u`$. Indeed the complementary kernel at $`(r,s)`$ is the input characteristic function of $`G`$ at $`s-r`$. All squeeze unitaries preserve this spectral measure. Hence applying $`A`$ to the receiver reproduces the environment. On an arbitrary correlated block with receiver and environment states $`B^m,C^m`$,

```math
C^m=A^{\otimes m}(B^m).
```

This identity allows a relative entropy comparison without binning the generator.

## A thermal reference for the converse

Only the finite-entropy case needs an upper bound. Let $`p`$ be the density of $`R`$, and embed the environment in $`L^2(dr)`$ by multiplying by $`\sqrt p`$. Every complementary marginal has position density $`p`$. Set $`\gamma_\beta=e^{-\beta H}/Z_\beta`$, where $`H=\hat n+\tfrac12`$ and $`Z_\beta`$ is its partition function. By the [Mehler trace](03-converse.md#the-harmonic-heat-trace-in-the-dilation-spectrum) the kernel of $`T=A(\gamma_\beta)`$ is

```math
\begin{aligned}
T(r,s)&=\frac{\sqrt{p(r)p(s)}}{Z_\beta}F_\beta(r-s),\\
F_\beta(t)&=\frac{1}{\sqrt{2(\cosh\beta\cosh t-1)}}
\le\frac{1}{\sqrt{\beta^2+t^2}}.
\end{aligned}
```

The width of the comparison must follow the squeeze scale. Choose

```math
\beta=\frac1{Ed},\qquad W=\sigma\sqrt d,
\qquad w(r)=1+(r/W)^2.
```

With $`M_f`$ denoting multiplication by $`f`$, we claim the quadratic form bound

```math
T\le\frac{c}{Z_\beta} M_{pw},
\qquad c=2\,\mathrm{arsinh}(W/\beta)+\pi.
```

To prove it, consider $`F_\beta(r-s)/\sqrt{w(r)w(s)}`$. Schur's test with positive weight $`w^{-1/2}`$ bounds its operator norm by

```math
\sup_r\int\frac{F_\beta(r-s)}{w(s)}\,ds\le c.
```

Indeed, within distance $`W`$ the integral is bounded by integrating $`(\beta^2+t^2)^{-1/2}`$ on $`[-W,W]`$. Outside, it is at most $`W^{-1}\int ds/w(s)=\pi`$. Symmetry gives the other Schur bound. Multiplying the test function by $`\sqrt{pw}`$ proves the claim, first on bounded truncations of position and density, then by convergence in the form norm. This requires no positive lower bound on $`p`$. The choice of weight gives

```math
\begin{aligned}
W/\beta&=e^d d^{3/2},\qquad c=2d+O(\ln d),\\
\mathbb E\ln w(R)&\le \mathbb E Z^2/d.
\end{aligned}
```

In particular, even a rapidly decreasing $`\sigma`$ introduces no extra large logarithm in $`c`$.

### Taking logs in a form comparison

We will use the following observation twice. Suppose a density operator $`T`$ satisfies $`T\le M_f`$ in form order and a state $`\omega`$ has position density $`q`$ with $`\int q|\ln f|\lt\infty`$. Then

```math
\mathrm{Tr}\,\omega\ln T\le \int q\ln f .
```

For $`0\lt\varepsilon\le1`$ add $`\varepsilon I`$ to both sides. Form order reverses resolvent order at every positive shift. Integrate that comparison using

```math
\ln x=\int_0^\infty
\left(\frac1{1+t}-\frac1{x+t}\right)dt .
```

On a finite interval the resolvents are bounded. As the interval grows the scalar integrals have absolute value at most $`|\ln x|`$ for each spectral value. At fixed $`\varepsilon`$ their expectations converge by the lower cutoff, boundedness of $`T`$, and integrability of $`\ln^+ f`$ against $`q`$. Finally take $`\varepsilon\downarrow0`$ by monotone convergence after subtracting the regularized logs from their values at $`\varepsilon=1`$. This also permits a left side of $`-\infty`$.

### All block inputs

Relative entropy data processing from the receiver to the environment gives

```math
D(B^m\Vert\gamma_\beta^{\otimes m})
\ge D(C^m\Vert T^{\otimes m}).
```

The left side is finite by the energy bound. Marginal data processing and finite entropy ensure that every $`\mathrm{Tr}\,C_j\ln T`$ is finite. Expanding the product references, with $`I_{\rm c}=S(B^m)-S(C^m)`$, gives

```math
\begin{aligned}
I_{\rm c}/m
&\le \beta M(E+\tfrac12)+\ln Z_\beta\\
&\quad+\frac1m\sum_{j=1}^m\mathrm{Tr}\, C_j\ln T\\
&\le \beta M(E+\tfrac12)+\ln c-h(R)
+\mathbb E\ln w(R).
\end{aligned}
```

For the last step apply the log comparison with $`q=p`$ and $`f=cpw/Z_\beta`$. Finite entropy and second moment give $`\int p|\ln p|\lt\infty`$ by comparison with a Gaussian. Using $`h(R)=\ln\sigma+h(Z)`$ yields the desired upper bound $`\ln(2d/\sigma)-h(Z)+o(1)`$, uniformly in the blocklength.

## A modulated packet for the lower bound

Unlike a fixed-bandwidth subspace, this input increases the frequency spread in logarithmic position. Both the receiver and environment gain entropy from this spread. Their difference retains the offset we want.

Take a real smooth normalized function $`\phi`$ compactly supported inside $`(-1/2,1/2)`$. For sufficiently large $`d`$ put

```math
\begin{aligned}
b&=d/\sigma,\quad L=d-4\ln d,\quad y_0=\tfrac12\ln b,\\
\phi_L(y)&=L^{-1/2}\phi((y-y_0)/L).
\end{aligned}
```

In the [log-position representation](01-model.md#logarithmic-position-and-the-environment), use the maximally mixed sign qubit and the radial state $`\rho_b`$ mixing $`e^{iKy}\phi_L(y)`$ with $`K\sim N(0,b^2)`$. This specifies a density operator for coherent-information coding. No modulation label is sent to the receiver.

The physical quadratic form, averaged over $`K`$, satisfies

```math
\begin{aligned}
\langle Q^2\rangle&\le b e^L,\\
\langle P^2\rangle&\le \frac{e^L}{b}
\left(b^2+\frac{\|\phi'\|_2^2}{L^2}+\frac14\right).
\end{aligned}
```

The mixed derivative term integrates to zero in the unweighted squared norm because the window vanishes at both ends. Thus the input harmonic energy is $`O_\phi(b e^L)=O_\phi(E/d^3)`$, within budget for large $`d`$. The increasing interval length changes the available rate through $`\ln L=\ln d+o(1)`$.

### Entropy gained at the receiver

Compare $`\rho_b`$ with the same packet modulated at standard deviation $`a`$. Classical-to-quantum data processing gives

```math
D(\rho_b\Vert\rho_a)
\le \ln(a/b)+\tfrac12(b^2/a^2-1).
```

This is preparation of a fixed pure state conditional on a real label, followed by forgetting the label. Equivalently approximate the preparation by step functions on finite partitions and use lower semicontinuity. Plancherel in angular frequency bounds the expectation of $`\rho_a`$ in any test vector by replacing the Gaussian density by its supremum. Therefore

```math
\rho_a\le \frac{\sqrt{2\pi}}a M_{|\phi_L|^2}.
```

The diagonal of $`\rho_b`$ is $`|\phi_L|^2`$, with finite differential entropy by boundedness and compact support. Apply the [log comparison](#taking-logs-in-a-form-comparison), expand the relative entropy, and let $`a\to\infty`$ at fixed $`b,L`$. Concavity of entropy for random unitaries gives the receiver bound

```math
\begin{aligned}
S(B)&\ge\ln 2+ S(\rho_b)\\
&\ge\ln 2+\ln L+h(|\phi|^2)+h(K)-\ln(2\pi).
\end{aligned}
```

The broad modulation used for comparison never enters the transmitted state.

### Entropy disclosed to the environment

Use the unitary angular Fourier transform. Let $`V`$ be independent of $`K`$ with density $`|\widehat\phi_L|^2`$. The input spectrum of $`G`$ has law $`K+V`$. Consider the normalized pure wavefunction on $`L^2(\mu)\otimes L^2(dk)\otimes L^2(dv)`$,

```math
\Psi(r,k,v)=e^{-ir(k+v)}\sqrt{p_K(k)}\,\widehat\phi_L(v).
```

Its first reduction is exactly $`C`$, even for a singular law. The other reduction is a mixture of product vectors indexed by $`r`$. Subadditivity bounds $`S(C)`$ by the sum of the two frequency-register entropies.

For the first register the conjugate marginals have laws $`K`$ and $`R+N(0,1/(4b^2))`$ using the inverse Fourier transform and independent Gaussian noise. Both densities are bounded and have finite second moments at each fixed budget. [Frank–Lieb, Theorem 2.1, remark 6](../references/README.md#frank-lieb-2012) thus bounds its entropy above by

```math
h(K)+h\bigl(R+N(0,1/(4b^2))\bigr)-\ln(2\pi).
```

The second register, after inverse transformation, recentering and rescaling, is a mixture of translates of $`\phi`$ by $`R/L`$. It tends to the pure packet in trace norm by strong continuity of translation and dominated convergence. Its auxiliary oscillator energy stays bounded since $`\mathbb E(R/L)^2\to0`$ and the derivative norm is fixed.

For clarity, project onto $`\phi`$ and its orthogonal complement and discard the coherence between them. Entropy cannot decrease under this pinching. The complementary weight $`\delta`$ tends to zero. Its unnormalized energy is bounded by a constant $`C_0`$, since applying $`H^{1/2}`$ to the difference of a vector and its projection costs at most twice the sum of the two form energies after squaring. The entropy is at most the binary entropy of $`\delta`$ plus $`\delta\,g_2(C_0/\delta)`$ bits, tending to zero. The auxiliary energy here justifies the entropy limit and carries no physical messages.

### Removing the smoothing

Subtracting the two entropy bounds cancels $`h(K)-\ln(2\pi)`$. With an independent standard normal $`N`$ the result in nats is

```math
I_{\rm c}\ge
\ln(2L/\sigma)+h(|\phi|^2)-h(Z+N/(2d))-o(1).
```

The smoothed variables converge to $`Z`$ in distribution with convergence of second moments. Relative entropy to a fixed standard Gaussian is lower semicontinuous, while the integral of the Gaussian log density converges. Hence $`\limsup h(Z+N/(2d))\le h(Z)`$, including $`-\infty`$. For finite entropy the reverse inequality follows by concavity under independent translations.

First take the limit at fixed window. Then choose normalized smooth windows approaching the constant function on the unit interval, with uniformly bounded amplitudes and shrinking endpoint tapers. Dominated convergence gives $`h(|\phi|^2)\to0`$. This proves the lower bound and, after conversion to bits, the theorem.

The [numerical checks](../verification/REPORT.md) compare the complementary kernel with an independent covariance calculation and test the scale in the weighted integral. They leave the infinite-dimensional and joint-limit arguments to the proof above.
