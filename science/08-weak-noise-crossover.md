# The crossover from weak to resolved squeezing noise

[Scientific overview](README.md) · [Channel model](01-model.md) · [Fixed-width converse](03-converse.md)

A weak random squeeze can remain unresolved even when the input energy is large. The product of the mean photon budget and the noise width locates the transition. Below the transition, the capacity is within a constant of the identity-channel rate. Above it, more photons increase the effective code dimension only logarithmically.

## Joint energy and noise law

Use the same known, fixed squeezing axis and fresh independent, centered Gaussian amplitudes of standard deviation $`\sigma`$ for each channel use. The realized amplitude is unavailable. The capacity $`Q_\sigma(E)`$ charges unconditional mean input photons across the entire code block and allows arbitrary block encoders and decoders. Put $`w=\sigma^{-1}`$, and define

```math
r(E,\sigma)=
\min\{E,w\}\bigl[1+\ln_+(E/w)\bigr],
\qquad
\ln_+(x)=\max\{0,\ln x\}.
```

**Theorem.** For all $`E\ge2`$ and $`0\lt\sigma\le1`$, absolute constants bound the error in

```math
Q_\sigma(E)=\log_2 r(E,\sigma)+O(1).
```

The joint limit can approach zero noise at any rate. If $`E\sigma\le1`$, then $`Q_\sigma(E)=\log_2 E+O(1)`$. If $`E\sigma\ge1`$, then

```math
Q_\sigma(E)
=\log_2(1/\sigma)+\log_2\!\bigl[1+\ln(E\sigma)\bigr]+O(1).
```

The coding limit is taken for each channel and energy budget. The error bound then applies uniformly to these capacities. For fixed $`0\lt\sigma\le1`$, this recovers the double-logarithmic law. The [original fixed-width theorem](01-model.md#principal-result) applies also to every larger fixed noise width.

When $`E\sigma\to\infty`$, the [noise entropy theorem](09-noise-entropy.md) identifies the Gaussian remainder in this joint formula as $`1-\tfrac12\log_2(2\pi e)+o(1)`$. It also compares different draw distributions at equal variance.

## Lower bound from an offset log-position interval

The [log-position modes](02-achievability.md) work on an interval of arbitrary center. Choose a generator bandwidth $`K\gt0`$, a length $`L\gt0`$, and center $`y_0=\tfrac12\ln(K+\tfrac12)`$. Put the first $`d=\lfloor KL/\pi\rfloor`$ Dirichlet sine modes on that interval, and use both coherent sign sectors. For every log-position wavefunction $`g`$ in the mode span, $`\Vert g'\Vert_2\le K\Vert g\Vert_2`$, and

```math
\begin{aligned}
\langle Q^2\rangle_g
&\le e^{2y_0+L}\Vert g\Vert_2^2,\\
\langle P^2\rangle_g
&\le e^{-2y_0+L}(K+\tfrac12)^2\Vert g\Vert_2^2.
\end{aligned}
```

The chosen center makes both right-hand coefficients equal to $`(K+\tfrac12)e^L`$. The physical harmonic energy $`H=(Q^2+P^2)/2`$ therefore obeys the same bound on every normalized vector of the sign-doubled subspace. The shift matters when $`K`$ grows. A box centered at zero gives an energy estimate quadratic in $`K`$, whereas balancing the quadratures makes it linear.

Write $`K=\min\{E/4,w\}`$ and $`L=\ln[(E+\tfrac12)/(K+\tfrac12)]`$. These choices ensure $`L\gt0`$ and the energy bound $`E+\tfrac12`$. The maximally mixed input on the subspace has receiver entropy at least $`\log_2(2d)`$, by entropy concavity under the random unitary. Its complement is a coherent-state ensemble with mean environment photon number at most $`\sigma^2K^2\le1`$. Its entropy is at most $`g_2(1)=2`$ bits. Thus the mean-energy coding theorem gives $`Q_\sigma(E)\ge\log_2(2d)-2`$ whenever $`d\ge1`$. The [protected sign/parity qubit](04-protected-qubit.md) also gives $`Q_\sigma(E)\ge1`$ throughout this range.

For an explicit constant, $`K\ge\tfrac14\min\{E,w\}`$ and $`L\ge\max\{\ln2,\ln(2E/(3w))\}`$. The latter is at least $`\ln2\,[1+\ln_+(E/w)]/(1+\ln3)`$, using the first term for $`E/w\le3`$ and the second above 3. Hence $`KL/\pi\ge c\,r(E,\sigma)`$, with $`c=\ln 2/[4\pi(1+\ln3)]`$. If $`c\,r(E,\sigma)\ge2`$, use $`\lfloor KL/\pi\rfloor\ge KL/(2\pi)`$. Below that threshold the protected qubit suffices. Together these give

```math
Q_\sigma(E)\ge\log_2 r(E,\sigma)-C_{\rm low},
\qquad C_{\rm low}=2-\log_2 c.
```

## Converse from bins at the environmental resolution

For a dilation-generator spectral value $`U`$, the [environmental homodyne](03-converse.md#the-environment-resolves-a-unit-width-spectral-bin) gives $`Y=U+Z`$, with independent Gaussian $`Z`$ of standard deviation $`w/2`$. Use bins $`[jw,(j+1)w)`$ and define $`J=\lfloor U/w\rfloor`$. For $`D=J-\lfloor Y/w\rfloor`$, one has $`|D|\le |Z|/w+1`$ and $`\mathbb E D^2\le5/2`$. The discrete-entropy estimate, by adding an independent uniform variable on $`[-1/2,1/2]`$, gives

```math
H(J\mid Y)\le H(D)\le C_{\rm hom}
=\frac12\log_2\!\left[2\pi e\left(\frac52+\frac1{12}\right)\right].
```

On an $`n`$-mode input, product homodynes and entropy subadditivity give $`H(J^n\mid Y^n)\le n C_{\rm hom}`$ even when the input spectral values are correlated. The Holevo bound then lower-bounds the complementary entropy by $`H(J^n)-n C_{\rm hom}`$. The corresponding receiver bin distribution equals the input distribution, since each squeeze commutes with the generator.

The [spectral-bin Gibbs inequality](03-converse.md#how-much-entropy-fits-inside-one-spectral-bin) uses only the projective bin measurement and works on bins of width $`w`$. Let $`\nu_\beta(du)=\mathrm{Tr}[e^{-\beta H}\,E_G(du)]`$ be the harmonic Gibbs spectral measure before normalization, and set

```math
B_{\beta,w}=\sup_{j\in\mathbb Z}\nu_\beta([jw,(j+1)w)).
```

For any center $`a`$, the indicator of $`[a-w/2,a+w/2)`$ is bounded by $`c_0\,\mathrm{sinc}^2((u-a)/w)`$, with $`\mathrm{sinc}(z)=\sin(z)/z`$ and $`c_0=[(1/2)/\sin(1/2)]^2`$. The Fourier transform of the unshifted squared sinc is $`\pi w(1-w|t|/2)_+`$ using $`\widehat f(t)=\int e^{-itu}f(u)\,du`$. This follows by convolving the two rectangular transforms of the sinc. Its compact support permits integration against the finite measure $`\nu_\beta`$. Taking the absolute value of the phase from the center $`a`$ gives

```math
B_{\beta,w}
\le c_0 w\int_0^{2/w}(1-wt/2)F_\beta(t)\,dt
\le c_0 w\,\mathrm{arsinh}\frac{2}{\beta w},
```

where the [Mehler trace](03-converse.md#the-harmonic-heat-trace-in-the-dilation-spectrum) obeys

```math
F_\beta(t)
=\frac{1}{\sqrt{2(\cosh\beta\cosh t-1)}}
\le\frac{1}{\sqrt{\beta^2+t^2}}.
```

The estimate is uniform in the bin center. Retaining the bandwidth $`2/w`$ under the integral is what yields the dependence on $`E/w`$.

The output harmonic energy per use is at most $`h_\sigma(E)=e^{2\sigma^2}(E+\tfrac12)`$. Choose $`\beta=1/h_\sigma(E)`$. Applying the Gibbs inequality to the receiver and subtracting the environment entropy gives the following upper bound for each block, and hence for the capacity:

```math
Q_\sigma(E)\le
\min\!\left\{
g_2(E),\
\frac{1}{\ln2}+C_{\rm hom}
+\log_2\!\left[c_0 w\,\mathrm{arsinh}\frac{2h_\sigma(E)}{w}\right]
\right\}.
```

The first term follows from coherent information being at most input entropy. Use it for $`E/w\le1`$. For $`x=E/w\ge1`$, we have $`2h_\sigma(E)/w\le(5e^2/2)x`$ and $`\mathrm{arsinh}[(5e^2/2)x]\le\ln(5e^2+1)+\ln x`$. The second term therefore bounds capacity by $`\log_2 r(E,\sigma)+C_{\rm up}`$ with an absolute constant. The proof uses the same finite-output-entropy and finite-first-generator-moment estimates as the fixed-width argument. It imposes no photon cutoff, generator second-moment bound on arbitrary codes, or condition on how the block budget is distributed.

## Gaussian physical inputs and charged resources

Let $`\mathcal G_\sigma(E)`$ be the regularized coherent-information benchmark over physical Gaussian block inputs satisfying the same mean photon constraint, with unrestricted decoding. Write $`M=\min\{E,w\}`$. Then

```math
\begin{aligned}
\mathcal G_\sigma(E)&=\log_2 M+O(1),\\
Q_\sigma(E)-\mathcal G_\sigma(E)
&=\log_2\!\bigl[1+\ln_+(E\sigma)\bigr]+O(1).
\end{aligned}
```

The upper bound uses the minimum of $`g_2(E)`$ and the [all-correlated Gaussian bound](05-gaussian-inputs.md#a-bound-independent-of-input-energy). For the lower bound, take a product of physical thermal states with mean photon number $`M`$. Number-rotation symmetry and the [quadratic generator identity](03-converse.md#energy-and-entropy-are-finite-without-a-hard-cutoff) give

```math
\langle G^2\rangle_{\rm th}
=\frac12\bigl\langle \hat n^2+\hat n+1\bigr\rangle_{\rm th}
=M^2+M+\tfrac12.
```

As $`\sigma\le1`$ and $`\sigma M\le1`$, the environment's mean photon number is at most $`5/2`$. The receiver entropy is at least $`g_2(M)`$, the thermal input entropy. This attains $`\log_2 M-O(1)`$ in coherent information per use. The comparison is between input-state benchmarks. It does not impose Gaussian operations on an encoder or decoder.

The drive's mean injection multiplies harmonic energy by $`e^{2\sigma^2}`$. If the budget instead charges input photons plus this injection, the corresponding input budget is $`e^{-2\sigma^2}(E+\tfrac12)-\tfrac12`$. For example, for total budget $`E\ge20`$ and the same noise range, this lies between an absolute positive multiple of $`E`$ and $`E`$. The joint formula then changes by at most an absolute additive constant. Neither accounting includes encoder preparation or receiver work. The axis is exact and known throughout. Angle drift, photon loss, and additional noncommuting noise require different models.

The [related-work account](06-related-work.md) identifies the inherited log-coordinate reduction, coding theorem, and fixed-width proof. The [verification guide](../verification/README.md) gives finite tests of the offset energy matrices and the width-dependent heat trace.
