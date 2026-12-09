---
title: "On Wave Packet Representations of Operators"
subtitle: "Discrete models and their $L^p$ bounds, with applications to Littlewood–Paley theory."
date: 2026-12-09
description: "Wave packet models for multipliers, paraproducts, BHT, and Carleson, with proofs of the linear bounds and the smooth and sharp Littlewood–Paley estimates."
slug: wave-packets-and-operator-bounds
---

# On Wave Packet Representations of Operators

*Reading notes on C. Muscalu and W. Schlag, Classical and Multilinear Harmonic Analysis, Vol. II, Chapters 2, 6, and 7.*

In my earlier note, [Singular Integrals and Elliptic Estimates](singular-integrals-elliptic-estimates.html), a multiplier estimate was the step that turned ellipticity into an estimate for derivatives. Reading Muscalu and Schlag brought me back to the same multiplier with a different question. Suppose we can take it apart, measure the input against a family of wave packets, and synthesize the output from a second family. **Which properties of the two families actually prove the estimate?**

For a one-dimensional multiplier, the length of a spatial interval already tells us which frequencies to look at. For the bilinear Hilbert transform (BHT), fixing the same length leaves a whole column of possible frequency positions. For Carleson's operator, even knowing the packet does not tell us whether it contributes at $x$. That depends on the value of a function $N(x)$. The formula for a packet coefficient changes very little over these three chapters. What changes is which coefficients can be large together.

For $1<p<\infty$, the distinction I have in mind is visible in the inequality

$$
T=\operatorname{Ave}_{\alpha}D_\alpha
\quad\Longrightarrow\quad
\|Tf\|_p\le\operatorname{Ave}_{\alpha}\|D_\alpha f\|_p
\le \big(\sup_\alpha\|D_\alpha\|_{p\to p}\big)\|f\|_p .
$$

Finding the $D_\alpha$ is a representation problem. Proving the uniform estimate is a separate problem, and it can be asked for packets that never came from our original operator.

I want to work through one linear proof in enough detail to see where each part of this geometry enters. At the end we can turn the argument around and recover Stein's sharp dyadic square function from smooth packets. Section 2 collects the discrete models and states their uniform boundedness theorems. Sections 3 and 4 prove the linear result, beginning with $L^2$ and then treating $L^{1,\infty}$. The paraproduct, BHT, and Carleson model theorems below are Muscalu and Schlag's. The linear size–energy proof and the discrete factorization of the sharp square function are my way of working through the connections between the two books.

## 1. Taking apart a multiplier

Work on $\mathbb R$, with $\widehat f(\xi)=\int f(x)e^{-2\pi ix\xi}\,dx$ and $\langle f,g\rangle=\int f\overline g$. Consider $T_mf=(m\widehat f)^\vee$, where

$$
|m^{(r)}(\xi)|\le C_r|\xi|^{-r},\qquad \xi\ne0,\quad r\ge0.
$$

I use a smooth symbol here so we can ask for rapid decay of the packets without counting derivatives. Split $m$ into annuli. Take $\rho$ smooth, supported where $c\le|\xi|\le C$, with $\sum_k\rho(2^{-k}\xi)=1$ off the origin. Put $m_k=m\rho(2^{-k}\cdot)$. A real annular cutoff $\chi$ equal to one on $\operatorname{supp}\rho$ gives the factorization

$$
\widehat a_k(\xi)=\chi(2^{-k}\xi),\qquad
\widehat b_k(\xi)=m_k(\xi),\qquad
m_k=\overline{\widehat a_k}\,\widehat b_k.
$$

Why insert a factor equal to one? With $\widetilde a_k(x)=\overline{a_k(-x)}$, the first convolution now produces a coefficient and the second tells us how that coefficient contributes at $x$.

$$
\begin{aligned}
T_{m_k}f(x)
 &=((f*\widetilde a_k)*b_k)(x)\\
 &=\int_{\mathbb R}\langle f,a_k(\cdot-y)\rangle\, b_k(x-y)\,dy.
\end{aligned}
$$

The spatial scale is $L=2^{-k}$. Write $y=L(n+\beta)$ with $n\in\mathbb Z$, $0\le\beta<1$. For every integrable $F$,

$$
\int_{\mathbb R}F(y)\,dy
=\sum_n\int_{Ln}^{L(n+1)}F(y)\,dy
=\int_0^1\sum_n L F(L(n+\beta))\,d\beta.
$$

For $I=L[n,n+1)$ let $y_{I,\beta}=L(n+\beta)$. Distribute the factor $L$ equally by defining the packets

$$
\phi_{I,\beta}=L^{1/2}a_k(\cdot-y_{I,\beta}),\qquad
\psi_{I,\beta}=L^{1/2}b_k(\cdot-y_{I,\beta}).
$$

Summing in $k$ now gives the representation we will use throughout, where $\mathcal D$ denotes the dyadic intervals.

$$
\boxed{
T_m f=\int_0^1 T_\beta^{\mathrm{disc}}f\,d\beta,\qquad
T_\beta^{\mathrm{disc}}f=\sum_{I\in\mathcal D}
 \langle f,\phi_{I,\beta}\rangle\psi_{I,\beta}.}
$$

A single $\beta$ samples one point per interval. Integrating over $\beta$ gives back *every* point of integration, with its exact measure. We may use the same $\beta$ at every scale because we are adding the integrals. These identities can first be read in pairings of Schwartz functions at finitely many scales. The Bessel estimate in §3 justifies removing packet truncations in $L^2$.

Now follow the symbol assumption through this calculation. Rescale the $k$th annulus to unit size. On $\operatorname{supp}\rho$ we have

$$
b^{(k)}(\zeta)=m(2^k\zeta)\rho(\zeta),\qquad
2^{kr}|m^{(r)}(2^k\zeta)|\lesssim_r 1,\qquad
b_k(x)=2^k (b^{(k)})^\vee(2^kx).
$$

Integration by parts on a fixed compact set gives uniform Schwartz bounds for $(b^{(k)})^\vee$. Thus, for either packet and uniformly in $I,\beta$,

$$
\begin{aligned}
|\partial_x^r\phi_{I,\beta}(x)|
 &\lesssim_{r,M}|I|^{-1/2-r}
 \left(1+\frac{\operatorname{dist}(x,I)}{|I|}\right)^{-M},\\
\operatorname{supp}\widehat\phi_{I,\beta}
 &\subset\{\xi:c'|I|^{-1}\le |\xi|\le C'|I|^{-1}\}.
\end{aligned}
$$

The first line gives uniform spatial *adaptation*. The second gives *lacunarity* across scales. It allows overlap between neighboring annuli, with bounded multiplicity. A low-pass family has only the upper bound $|\xi|\le C'|I|^{-1}$. This small difference determines whether a square sum of coefficients is available.

### The linear discrete model

Take any two uniformly adapted lacunary families as above, a finite $\mathcal I\subset\mathcal D$, and scalars $|c_I|\le1$. The resulting operator is

$$
T_{\mathcal I} f=\sum_{I\in\mathcal I}c_I\langle f,\phi_I\rangle\psi_I .
$$

The multiplier construction gives one example with $c_I=1$. In §7 we will choose $c_I$ to be signs and use uniform bounds in those signs to estimate a square function.

## 2. What has to be recorded in the index?

A wave packet at scale $L$, position $y$, and frequency $\nu$ has the form

$$
\begin{aligned}
\phi_{L,y,\nu}(x)&=L^{-1/2}\phi((x-y)/L)e^{2\pi i\nu x},\\
\widehat\phi_{L,y,\nu}(\xi)
 &=L^{1/2}e^{-2\pi iy(\xi-\nu)}\widehat\phi(L(\xi-\nu)).
\end{aligned}
$$

If $\operatorname{supp}\widehat\phi\subset[-1/2,1/2]$, the frequency interval has length $L^{-1}$ and center $\nu$. This gives a Heisenberg box $P=I\times\omega$ of area one. Spatial decay is measured on $I$, and derivative bounds are measured after removing the modulation $e^{2\pi ic_\omega x}$. The box describes one packet. Lacunarity describes the positions of a *family* of such boxes. For example, $\nu=3/(2L)$ puts the frequency interval at $[L^{-1},2L^{-1}]$ at every scale.

### Paraproducts: low–high, high–low, and high–high

Let $\Delta_k$ be the multiplier with symbol $\rho(2^{-k}\xi)$ from §1. Thus $f=\sum_k\Delta_k f$ on Schwartz inputs, with the sums in the product understood by frequency truncation. Choose a fixed large integer $C$ and set $S_{k-C}=\sum_{l<k-C}\Delta_l$. In each label the first letter refers to $f$ and the second to $g$. Splitting the two scale indices gives

$$
\begin{aligned}
\Pi_{LH}(f,g)&=\sum_k (S_{k-C}f)(\Delta_k g),\\
\Pi_{HL}(f,g)&=\sum_k (\Delta_k f)(S_{k-C}g),\\
\Pi_{HH}(f,g)&=\sum_{|k-l|\le C}(\Delta_k f)(\Delta_l g),\\
fg&=\Pi_{LH}(f,g)+\Pi_{HL}(f,g)+\Pi_{HH}(f,g).
\end{aligned}
$$

For $LH$ the output lies at $|\xi_1+\xi_2|\simeq 2^k$. With $\varphi_k$ and $\psi_k$ the kernels of $S_{k-C}$ and $\Delta_k$, insert an annular output cutoff with kernel $\widetilde\psi_k$ that acts as the identity there. For $HL$ insert the same cutoff after exchanging inputs. In $HH$, fix an offset $j=l-k$ first. The output lies in $|\xi_1+\xi_2|\lesssim 2^k$, with zero possible, so insert a low-pass cutoff with kernel $\widetilde\varphi_k$ equal to one on that entire frequency range. The three formulas then read

$$
\begin{aligned}
\Pi_{LH}(f,g)&=\sum_k[(f*\varphi_k)(g*\psi_k)]*\widetilde\psi_k,\\
\Pi_{HL}(f,g)&=\sum_k[(f*\psi_k)(g*\varphi_k)]*\widetilde\psi_k,\\
\Pi_{HH}(f,g)&=\sum_{|j|\le C}\sum_k
 [(f*\psi_k)(g*\psi_{k+j})]*\widetilde\varphi_k .
\end{aligned}
$$

At each $k$, all three kernels are used at the same spatial point $y$ in the pairing with $h$. Sample $y$ at $y_{I,\beta}$ as in §1. Each convolution evaluation now contributes $|I|^{-1/2}$ times a packet coefficient, and the sampling measure contributes $|I|$. The three discrete operators are

$$
\begin{aligned}
\Pi_{LH,\beta}^{\mathrm{disc}}(f,g)
 &=\sum_{I\in\mathcal D}\frac{
   \langle f,\phi_{I,\beta}^{L}\rangle
   \langle g,\phi_{I,\beta}^{H}\rangle}{|I|^{1/2}}\psi_{I,\beta}^{H},\\
\Pi_{HL,\beta}^{\mathrm{disc}}(f,g)
 &=\sum_{I\in\mathcal D}\frac{
   \langle f,\phi_{I,\beta}^{H}\rangle
   \langle g,\phi_{I,\beta}^{L}\rangle}{|I|^{1/2}}\psi_{I,\beta}^{H},\\
\Pi_{HH,\beta}^{\mathrm{disc}}(f,g)
 &=\sum_{|j|\le C}\sum_{I\in\mathcal D}\frac{
   \langle f,\phi_{I,\beta}^{H}\rangle
   \langle g,\phi_{I,\beta}^{H,j}\rangle}{|I|^{1/2}}\psi_{I,\beta}^{L}.
\end{aligned}
$$

Here $\phi^L,\phi^H$ are the translated and rescaled analysis packets for $S_{k-C},\Delta_k$, and $\phi^{H,j}$ uses $\Delta_{k+j}$ at $|I|=2^{-k}$. The synthesis packets $\psi^H,\psi^L$ come from $\widetilde\psi_k,\widetilde\varphi_k$. In particular, the offset $j$ ranges over a fixed finite set. Integrating the samples recovers the three continuous operators:

$$
\begin{aligned}
\Pi_{LH}(f,g)&=\int_0^1\Pi_{LH,\beta}^{\mathrm{disc}}(f,g)\,d\beta,\\
\Pi_{HL}(f,g)&=\int_0^1\Pi_{HL,\beta}^{\mathrm{disc}}(f,g)\,d\beta,\\
\Pi_{HH}(f,g)&=\int_0^1\Pi_{HH,\beta}^{\mathrm{disc}}(f,g)\,d\beta .
\end{aligned}
$$

The identities hold first with finitely many frequency scales. The exact discretizations above use unit scalar weights. In all three rows two families are annular. In $HH$ they are the two inputs, even when their frequencies nearly cancel. This accounts for the two square-function slots in the paraproduct theorem.

### BHT needs a frequency position as well

With our Fourier convention,

$$
\begin{aligned}
\operatorname{BHT}(f,g)(x)
&=\operatorname{p.v.}\int_{\mathbb R} f(x-t)g(x+t)\,\frac{dt}{t},\\
\operatorname{p.v.}\int_{\mathbb R}e^{2\pi it(\xi_2-\xi_1)}\frac{dt}{t}
&=i\pi\,\operatorname{sgn}(\xi_2-\xi_1)
 =i\pi\big(2\mathbf1_{\{\xi_1<\xi_2\}}-1\big).
\end{aligned}
$$

Write $B(f,g)$ for the bilinear multiplier with symbol $\mathbf1_{\{\xi_1<\xi_2\}}$. Its boundary is the line $\Gamma=\{\xi_1=\xi_2\}$. A Whitney square $Q=Q_1\times Q_2$ in the half-plane has

$$
\operatorname{dist}(Q,\Gamma)\simeq C_0\operatorname{diam}(Q).
$$

Translate both inputs by the same frequency. The distance to $\Gamma$ stays fixed while $Q$ moves along the line. This is the degree of freedom that the paraproduct index $I$ cannot see. A local Fourier series separates the input variables on $Q$. Including a third cutoff that equals one on the output frequencies gives terms of the form

$$
\mathbf1_{\{\xi_1<\xi_2\}}
=\sum_{\boldsymbol n\in\mathbb Z^2}C_{\boldsymbol n}\sum_Q
 a_{Q_1,\boldsymbol n}(\xi_1)b_{Q_2,\boldsymbol n}(\xi_2)
 c_{Q_3,\boldsymbol n}(\xi_1+\xi_2).
$$

Keep one Fourier index $\boldsymbol n$ fixed and sample at scale $|Q_1|^{-1}$. After the finite grid splittings this gives

$$
\begin{aligned}
P&=(P_1,P_2,P_3),\qquad P_j=I_P\times\omega_{P_j},
\quad |I_P||\omega_{P_j}|=1,\\
B_{\mathcal P}(f,g)
 &=\sum_{P\in\mathcal P}\frac{
 \langle f,\phi^1_{P_1}\rangle\langle g,\phi^2_{P_2}\rangle}
 {|I_P|^{1/2}}\,\phi^3_{P_3}.
\end{aligned}
$$

More explicitly, the decomposition in Vol. II, (6.7)–(6.14), splits the Whitney collection into finitely many sparse rank-one collections $\mathcal P_\sigma$. For each $\boldsymbol n$ and $\beta$, use the packets of that Fourier term sampled at $y_{I_P,\beta}$ in the displayed model, denoted $B_{\mathcal P_\sigma,\boldsymbol n,\beta}$. With the Fourier coefficients chosen to decay rapidly, the representation is

$$
\begin{aligned}
B(f,g)&=\sum_{\boldsymbol n\in\mathbb Z^2}C_{\boldsymbol n}
        \sum_\sigma\int_0^1 B_{\mathcal P_\sigma,\boldsymbol n,\beta}(f,g)\,d\beta,\\
\operatorname{BHT}(f,g)&=i\pi\big(2B(f,g)-fg\big).
\end{aligned}
$$

The identity can be read in Schwartz pairings with Whitney and packet truncations followed by limits. The model has the same three factors as a paraproduct, with $I$ replaced by a tri-tile $P$. The substantial change is that many $P$ may have the same $I_P$. After splitting into sparse rank-one collections, the Whitney geometry links the three frequency coordinates. Group the tri-tiles whose $j$th tiles lie below a common top into a $j$-tree ($P_j\le P_{T,j}$). Going down the tree shrinks the spatial interval and enlarges the frequency interval. The $j$th bands stay near the top reference frequency. In the other two coordinates the bands separate at their respective scales, measured from their top frequencies. **A tree is where the two lacunary families of the paraproduct reappear.**

### Carleson needs a selection rule

For the maximal Fourier truncation, first fix a measurable cutoff $N(x)$:

$$
\mathcal C f(x)=\sup_{N\in\mathbb R}
\left|\int_{\xi<N}\widehat f(\xi)e^{2\pi ix\xi}\,d\xi\right|,
\qquad
C_N f(x)=\int_{\xi<N(x)}\widehat f(\xi)e^{2\pi ix\xi}\,d\xi.
$$

For Schwartz $f$ we can maximize over successively larger finite sets of rational cutoffs, choosing a maximizer measurably. Uniform bounds for $C_N$ then give the maximal bound. The question is how to choose the same collection of packets for every $N$.

Use the frequency grids $\mathcal D_{s,\eta}=2^s\mathcal D+\eta$. For $\omega$ in such a grid write $\omega_l,\omega_r$ for its halves. Take $q_{\omega_l}$ to be a fixed nonnegative smooth bump rescaled to the central part of $\omega_l$. With a constant normalization, for $\xi\ne N$,

$$
\mathbf1_{\{\xi<N\}}
=\operatorname{Ave}_{s,\eta}
  \sum_{\omega\in\mathcal D_{s,\eta}}
      q_{\omega_l}(\xi)\mathbf1_{\omega_r}(N).
$$

A summand requires $\xi$ on the left and $N$ on the right. The gap from the bump to the right half forces $|\omega|\simeq N-\xi$. At each such scale the integrand is periodic in the translation $\eta$, so its mean over expanding intervals exists. Translation averaging removes the absolute position of the pair. Averaging $0\le s\le1$ then removes the residual dependence on its dyadic scale. The result has a single positive value on $\xi<N$.

Factor the left-hand bump and sample in space. The compatible spatial scale is $|I_P|=|\omega_l|^{-1}$. This gives a bi-tile $P=I_P\times\omega_P=P_1\cup P_2$ of area two, with $P_1$ on the left and $P_2$ on the right in frequency. Its contribution is

$$
C_{\mathcal P,N}f(x)
=\sum_{P\in\mathcal P}\langle f,\phi_{P_1}\rangle\,
 \psi_{P_1}(x)\mathbf1_{\omega_{P_2}}(N(x)).
$$

Both packets belong to $P_1$. The other half asks whether the frequency chosen at $x$ belongs to $\omega_{P_2}$. Inserting the spatial average for each frequency cutoff gives

$$
\begin{aligned}
C_Nf(x)&=\operatorname{Ave}_{s,\eta}\int_0^1
 C_{\mathcal P_{s,\eta},N,\beta}f(x)\,d\beta,\\
\mathcal C f(x)&=\sup_{N\in\mathbb R}|C_N f(x)| .
\end{aligned}
$$

Here $\mathcal P_{s,\eta}$ uses every $\omega$ of $\mathcal D_{s,\eta}$ with spatial intervals $I$ of length $|\omega_l|^{-1}$ in the scaled grid $2^{-s}\mathcal D$. The parameter $\beta$ chooses the spatial sampling point in $I$. The first identity uses truncated sums and the translation mean as in (7.13)–(7.21). In the second line $N$ is a constant cutoff, so the supremum is taken after the average. For a fixed cutoff, the active left bands are lacunary relative to that fixed frequency. For variable $N(x)$, the testing coefficient becomes $\langle\psi_{P_1}\mathbf1_{\omega_{P_2}}(N(\cdot)),h\rangle$. This is where density enters the proof.

### The four discrete models

| Model | Index | Packet factors in the operator | Geometry used in the estimate |
|---|---|---|---|
| [Linear multiplier](#the-linear-discrete-model) | Spatial interval $I$ | $\langle f,\phi_I\rangle\,\psi_I$ with weight $c_I$ | Two globally lacunary families |
| [Paraproduct](#a-paraproduct-still-needs-only-a-spatial-interval) | Spatial interval $I$ | $\langle f,\phi_I^1\rangle\langle g,\phi_I^2\rangle\,\phi_I^3/\sqrt{\lvert I\rvert}$ with weight $c_I$ | $LH$: slots 2, 3 are lacunary. $HL$: 1, 3. $HH$: 1, 2. |
| [Bilinear Hilbert transform](#bht-needs-a-frequency-position-as-well) | Tri-tile $P=(P_1,P_2,P_3)$ | $\langle f,\phi_{P_1}^1\rangle\langle g,\phi_{P_2}^2\rangle\,\phi_{P_3}^3/\sqrt{\lvert I_P\rvert}$ | Sparse rank-one geometry gives two lacunary slots on a tree |
| [Carleson](#carleson-needs-a-selection-rule) | Bi-tile $P=P_1\cup P_2$ | $\langle f,\phi_{P_1}\rangle\,\psi_{P_1}(x)\mathbf1_{\omega_{P_2}}(N(x))$ | A fixed frequency grid and a measurable frequency selector |

### Uniform boundedness theorems

All collections below are finite. Fix the constants in the packet adaptation assumptions. For a tile packet these are the spatial decay and derivative bounds of §1 applied after demodulation by the center of its frequency interval, with Fourier support in that interval. The estimates are uniform in the collection and in the admissible packets. Use $\|F\|_{r,\infty}=\sup_{\lambda>0}\lambda|\{|F|>\lambda\}|^{1/r}$.

**Linear model.** Let $\mathcal I\subset\mathcal D$, let both families $\phi_I,\psi_I$ be uniformly adapted and lacunary as in §1, and let $\sup_I|c_I|\le1$. Then

$$
\begin{aligned}
\|T_{\mathcal I}f\|_p&\lesssim_p\|f\|_p &&(1<p<\infty),\\
\|T_{\mathcal I}f\|_{1,\infty}&\lesssim\|f\|_1 .
\end{aligned}
$$

Sections 3 and 4 prove this statement.

**Paraproduct** (Vol. II, Theorem 2.3 and §2.11). Let $\mathcal I\subset\mathcal D$, let $\phi_I^1,\phi_I^2,\phi_I^3$ be uniformly adapted, with at least two families lacunary and the third supported in frequencies $|\xi|\lesssim |I|^{-1}$. For $\sup_I|c_I|\le1$ define

$$
\Pi_{\mathcal I}(f,g)
=\sum_{I\in\mathcal I}\frac{c_I}{|I|^{1/2}}
 \langle f,\phi_I^1\rangle\langle g,\phi_I^2\rangle\phi_I^3 .
$$

For $1<p,q\le\infty$, $1/r=1/p+1/q$, and $1/2<r<\infty$, and also at the stated weak endpoint, we have

$$
\begin{aligned}
\|\Pi_{\mathcal I}(f,g)\|_r&\lesssim_{p,q}\|f\|_p\|g\|_q,\\
\|\Pi_{\mathcal I}(f,g)\|_{1/2,\infty}&\lesssim \|f\|_1\|g\|_1.
\end{aligned}
$$

Vol. II, Theorem 2.4 also allows a nonlacunary output $\phi_I^{3,\alpha}$ with decay $|\phi_I^{3,\alpha}(x)|\lesssim |I|^{-1/2}(1+\operatorname{dist}(x,I)/|I|)^{-1-\alpha}$, for $\alpha>0$, in place of the rapidly decaying output in the model. With two lacunary inputs, the strong estimate then holds for $r>1/(1+\alpha)$ in the same input range.

**Bilinear Hilbert transform model** (Vol. II, Theorems 6.5–6.6). Let $\mathcal P$ be a sparse rank-one tri-tile collection in the sense of Definitions 6.2–6.3, with uniformly adapted $L^2$-normalized packets in each slot. Sparsity separates distinct scales and same-scale frequency cubes. Rank one makes each tile determine its tri-tile within the collection. It also controls the other two coordinates when the tiles in one coordinate are comparable, putting the other two bands away from their top reference frequencies when the scales are far apart. Then

$$
\|B_{\mathcal P}(f,g)\|_r\lesssim_{p,q}\|f\|_p\|g\|_q,
\qquad 1<p,q\le\infty,\quad
\frac1r=\frac1p+\frac1q,\quad \frac23<r<\infty.
$$

The restricted weak estimate used for interpolation has $p>1$ close to $1$, $q<2$ close to $2$, and $2/3<r<1$. For sets $E_1,E_2,E$ of finite positive measure there is $E'\subseteq E$ with $|E'|\ge |E|/2$ such that

$$
|\langle B_{\mathcal P}(f,g),h\rangle|
\lesssim_{p,q}|E_1|^{1/p}|E_2|^{1/q}|E|^{1-1/r}
\quad (|f|\le\mathbf1_{E_1},\ |g|\le\mathbf1_{E_2},\ |h|\le\mathbf1_{E'}).
$$

**Carleson model** (Vol. II, Theorem 7.2). Let $\mathcal P$ be a collection of bi-tiles of area two made with one fixed frequency grid and its compatible spatial grid. Take two uniformly adapted $L^2$-normalized packets on the left tile $P_1$ of each $P$. Then

$$
\sup_{N:\,\mathbb R\to\mathbb R\ \mathrm{measurable}}
 \|C_{\mathcal P,N}f\|_p\lesssim_p\|f\|_p,\qquad 1<p<\infty .
$$

Taking measurable selections from finite sets of cutoffs and passing to the supremum recovers the maximal estimate for $\mathcal C$.

Minkowski transfers strong bounds through an average in the Banach range. The weak and quasi-Banach arguments use a different calculation. Suppose $E'\subseteq E$, $|E'|\ge |E|/2$, can be chosen uniformly in the averaging parameter $\beta$ and that, for all $|h|\le\mathbf1_{E'}$,

$$
\sup_\beta |\langle D_\beta(f,g),h\rangle|\le A|E|^{1-1/r}.
$$

The same estimate holds for $\langle\operatorname{Ave}_\beta D_\beta(f,g),h\rangle$ by integrating the pairings. Testing on level sets yields a weak $L^r$ bound for the average. In the bilinear applications the book uses this argument on restricted-type estimates, then interpolates. The linear proof below chooses $E'$ using only $f$ and $E$, so its weak bound also survives averaging.

## 3. The linear model: $L^2$ estimate

### Almost orthogonality of the packets

For either lacunary family in the linear model we want the synthesis and Bessel estimates

$$
\boxed{\left\|\sum_{I\in\mathcal I} a_I\phi_I\right\|_2^2
 \lesssim \sum_{I\in\mathcal I}|a_I|^2,\qquad
 \sum_{I\in\mathcal I}|\langle f,\phi_I\rangle|^2\lesssim\|f\|_2^2.}
$$

The inequalities are dual. In the synthesis estimate $a_I$ are arbitrary scalars. Put $F_k=\sum_{|I|=2^{-k}}a_I\phi_I$. At each frequency, only a bounded number of $\widehat F_k$ can be nonzero. By Plancherel and pointwise Cauchy–Schwarz,

$$
\left\|\sum_kF_k\right\|_2^2
 =\int\left|\sum_k\widehat F_k(\xi)\right|^2\,d\xi
 \lesssim \sum_k\int|\widehat F_k(\xi)|^2\,d\xi
 =\sum_k\|F_k\|_2^2.
$$

The packets inside $F_k$ can have the *same* Fourier support. For $I_n=L[n,n+1)$, $L=2^{-k}$, substitute $x=Ly$ into the two spatial decay bounds:

$$
|\langle\phi_{I_n},\phi_{I_m}\rangle|
 \lesssim_M\int_\mathbb R(1+|y-n|)^{-M}(1+|y-m|)^{-M}\,dy
 \lesssim_M (1+|n-m|)^{-M},\qquad M>1.
$$

At least one distance in the integral is at least $|n-m|/2$, so that factor can be bounded by $O((1+|n-m|)^{-M})$ while the other is integrated. Applying Cauchy–Schwarz to the shifted coefficient sum gives

$$
\|F_k\|_2^2
\lesssim\sum_{j\in\mathbb Z}(1+|j|)^{-M}
 \sum_n|a_{I_n}a_{I_{n+j}}|
\lesssim\sum_n|a_{I_n}|^2,\qquad M>1.
$$

The Fourier supports separate *scales*. Within each scale the Gram matrix separates *positions*, which can all share the same frequency band. Adding the two estimates gives the synthesis inequality and hence Bessel for both families. With $a_I=\langle f,\phi_I\rangle$ and $b_I=\langle h,\psi_I\rangle$ we obtain

$$
\begin{aligned}
|\Lambda(f,h)|
 &=\left|\langle T_{\mathcal I}f,h\rangle\right|
 =\left|\sum_I c_Ia_I\overline{b_I}\right|\\
 &\le \left(\sum_I|a_I|^2\right)^{1/2}
       \left(\sum_I|b_I|^2\right)^{1/2}
 \lesssim\|f\|_2\|h\|_2 .
\end{aligned}
$$

## 4. The linear model: $L^1\to L^{1,\infty}$ estimate

We want the uniform endpoint estimate

$$
\boxed{\|T_{\mathcal I} f\|_{1,\infty}\lesssim\|f\|_1 .}
$$

Write $m=|E|$ for any testing set of finite positive measure. It suffices to choose a major subset $E'\subseteq E$, $|E'|\ge m/2$, for which

$$
\sup_{|h|\le\mathbf1_{E'}}
 \left|\sum_{I\in\mathcal I}c_Ia_I\overline{b_I}\right|
 \lesssim\|f\|_1 .
$$

Indeed, on $E\subseteq\{|T_{\mathcal I}f|>\lambda\}$ choose $h$ to match the phase of $T_{\mathcal I}f$ on $E'$. The pairing is at least $\lambda m/2$. We will choose $E'$ where $Mf$ is controlled. Packets centered in the discarded region still contribute through their tails. To quantify this, we first prove a localized weak square-function estimate, convert it into a bound for the coefficient form, and then sum by distance to the good set.

### Weak $(1,1)$ for the discrete square function

To see where the coefficient mass sits, distribute $|a_I|^2$ uniformly over $I$ and take a square root.

$$
Q_\phi f(x)=\left(\sum_{I\in\mathcal I}
 \frac{|\langle f,\phi_I\rangle|^2}{|I|}\mathbf1_I(x)\right)^{1/2},
\qquad \|Q_\phi f\|_2^2=\sum_I|a_I|^2.
$$

We also need its weak $(1,1)$ estimate. Here is the calculation that makes it independent of the continuous Littlewood–Paley theorem we will prove later. Make a dyadic Calderón–Zygmund decomposition $f=g+\sum_J b_J$ at height $\lambda$. The good part satisfies $\|g\|_2^2\lesssim\lambda\|f\|_1$, and the enlarged bad intervals have total length $\lesssim\|f\|_1/\lambda$. For each $b_J$, use $\ell^2\le\ell^1$ outside $5J$. At a fixed length $L$, the resulting bound is

$$
\sum_{\substack{|I|=L\\I\cap(5J)^c\ne\varnothing}}
 |I|^{1/2}|\langle b_J,\phi_I\rangle|
\lesssim \|b_J\|_1
\begin{cases}
 (L/|J|)^{M-1},&L\le|J|,\\
 |J|/L,&L>|J|.
\end{cases}
$$

Here $J$ has center $c_J$, $b_J$ has integral zero, and $\sum_J\|b_J\|_1\lesssim\|f\|_1$. For the first line, the intervals are far from $J$, and the sum of their tails starts at distance $\gtrsim |J|/L$ in units of $L$. For the second, subtract $\phi_I(c_J)$ inside the pairing. The zero integral of $b_J$ allows the subtraction, and the derivative of the packet supplies $L^{-1}$. Both scale sums are geometric. Thus $\int_{(5J)^c}Q_\phi b_J\lesssim\|b_J\|_1$, and Chebyshev's inequality gives $\|Q_\phi f\|_{1,\infty}\lesssim\|f\|_1$.

### Localized weak square-function estimate

The global estimate has the following weighted local version (Vol. II, Lemma 2.13). Write $Q_{I_0}f$ for the same square function restricted to $I\subseteq I_0$, and put $w_{I_0,M}(y)=(1+\operatorname{dist}(y,I_0)/|I_0|)^{-M}$. Then

$$
\|Q_{I_0}f\|_{1,\infty}\lesssim_M\int |f(y)|w_{I_0,M}(y)\,dy.
$$

Indeed, on $5I_0$ apply the global bound. For $y\notin5I_0$, put $D=\operatorname{dist}(y,I_0)/|I_0|$. The generation $|I|=2^{-k}|I_0|$ has at most $2^k$ intervals, so

$$
\sum_{I\subseteq I_0}|I|^{1/2}|\phi_I(y)|
\lesssim \sum_{k\ge0}2^k(1+2^kD)^{-M'}
\lesssim_M w_{I_0,M}(y),\qquad M'>\max(M,1).
$$

Integrate against $|f|$ to control the far part even in $L^1$. The exponent $M$ is worth keeping. Bounding the weighted average immediately by $\inf_{I_0}Mf$ would discard the distance information needed at the endpoint.

### Size and energy of a coefficient family

For a subcollection $\mathcal K\subseteq\mathcal I$ and $I_0\in\mathcal K$ define

$$
\begin{aligned}
Q_{\mathcal K,I_0}a&=
 \left(\sum_{I\in\mathcal K:\,I\subseteq I_0}
 \frac{|a_I|^2}{|I|}\mathbf1_I\right)^{1/2},\\
A_{\mathcal K}(I_0)&=|I_0|^{-1}\|Q_{\mathcal K,I_0}a\|_{1,\infty},
\qquad S(\mathcal K)=\sup_{I_0\in\mathcal K} A_{\mathcal K}(I_0).
\end{aligned}
$$

Our size is $S_a=S(\mathcal I)$. Our energy is
$E_a=\sup_{\lambda,\mathbb D}\lambda\sum_{I_0\in\mathbb D}|I_0|$, where $\mathbb D$ consists of disjoint tops in $\mathcal I$ with $A_{\mathcal I}(I_0)>\lambda$. To see the meaning of these definitions, draw the envelope $\mathcal A_a(x)=\sup_{I_0\ni x}A_{\mathcal I}(I_0)$, using zero off the intervals. Its superlevel set is a union of disjoint maximal dyadic intervals, so

$$
S_a=\|\mathcal A_a\|_\infty,\qquad
E_a=\|\mathcal A_a\|_{1,\infty}.
$$

The form, however, involves *squares* of coefficients. Why should a local weak $L^1$ norm see those? Let

$$
 B(\mathcal K)^2=\sup_{I_0\in\mathcal K}
 \frac{1}{|I_0|}\sum_{I\in\mathcal K:\,I\subseteq I_0}|a_I|^2 .
$$

Write $A=S(\mathcal K)$, $B=B(\mathcal K)$. Cauchy–Schwarz gives $A\le B$. For the converse, fix a top $I_0$ and descend through its intervals until the running sum first exceeds $4A^2$. The stopped intervals $J$ are the maximal ones with

$$
\sum_{I\in\mathcal K:\,J\subseteq I\subseteq I_0}\frac{|a_I|^2}{|I|}>4A^2.
$$

Assume $A>0$, since otherwise all coefficients vanish. The stopped intervals cover $\{Q_{\mathcal K,I_0}a>2A\}$ and have total length at most $|I_0|/2$. On each $J$ the contribution of its strict ancestors is at most $4A^2$. We may restart the estimate for the remaining terms with top $J$. Integrating gives

$$
\int_{I_0}(Q_{\mathcal K,I_0}a)^2
\le 4A^2|I_0|+\sum_J B^2|J|
\le (4A^2+B^2/2)|I_0|.
$$

Taking the supremum yields $B^2\le8A^2$. This is the discrete John–Nirenberg step. A weak bound on the original top alone could miss a spike. We have used the same normalized bound again at every interval where a spike begins.

A second stopping argument converts this local statement into a global sum. Set $\lambda_n=2^{-n}S_a$. At stage $n$ the remaining collection $\mathcal R_n$ has size at most $\lambda_n$. Choose its maximal tops $I_T$ with $A_{\mathcal R_n}(I_T)>\lambda_n/2$ and remove the whole tree of remaining descendants of each top. The new remainder has size at most $\lambda_n/2$. The tops at this stage are disjoint, so the definitions and the preceding calculation give

$$
\sum_T |I_T|\le \frac{2E_a}{\lambda_n},
\qquad
\sum_{I\in T}|a_I|^2\lesssim\lambda_n^2|I_T|.
$$

Now the powers of $\lambda_n$ tell us why this works. The local square sum costs two powers, and paying for all the tops uses one. The remaining power is summable.

$$
\sum_I |a_I|^2
\lesssim\sum_{n\ge0}\lambda_n^2\frac{E_a}{\lambda_n}
\lesssim S_aE_a,
\qquad
|\Lambda(f,h)|\lesssim (S_aE_aS_bE_b)^{1/2}.
$$

### From coefficient bounds to bounds in terms of the input

For $a_I=\langle f,\phi_I\rangle$, the localized estimate controls the size while the maximal function controls the energy. For $M>1$, averaging over successive spatial dilations gives

$$
A_{\mathcal I}(I_0)\lesssim_M
 \frac{1}{|I_0|}\int |f|w_{I_0,M}
 \lesssim_M\inf_{x\in I_0}Mf(x),\qquad
E_a\lesssim\|Mf\|_{1,\infty}\lesssim\|f\|_1 .
$$

### Why distance from the good set appears

Normalize $\|f\|_1=1$. Given $E$ with $m=|E|$, choose

$$
\Omega=\{Mf>C/m\},\qquad E'=E\setminus\Omega .
$$

The maximal theorem gives $|\Omega|\lesssim m/C$, so for a fixed large $C$ we have $|E'|\ge m/2$. Fix any $|h|\le\mathbf1_{E'}$.

The test function vanishes on $\Omega$, but packets supported mainly there can reach $E'$ through their spatial tails. Sort all intervals by their relative distance to $\Omega^c$:

$$
\mathcal I_d=\left\{I:\ 2^d\le 1+
\frac{\operatorname{dist}(I,\Omega^c)}{|I|}<2^{d+1}\right\},
\qquad d\ge0.
$$

**Input size.** For $I\in\mathcal I_d$ there is a point of $\Omega^c$ within $O(2^d|I|)$ of $I$. Enlarge each $2^jI$ to an interval containing that point. With $j$ indexing spatial dilations and $M>1$,

$$
\begin{aligned}
\int_{2^j I}|f| &\lesssim (2^j+2^d)|I|/m,\\
\frac{1}{|I|}\int|f|\,w_{I,M}
 &\lesssim_M \frac1m\sum_{j\ge0}2^{-jM}(2^j+2^d)
 \lesssim_M 2^d/m,\\
S_a(\mathcal I_d)&\lesssim 2^d/m.
\end{aligned}
$$

**Testing size.** Now use that $h$ is supported in $\Omega^c$. For $d\ge1$ every such point has distance at least $(2^d-1)|I|$ from $I$. Taking $M>N+1$ gives

$$
\frac{1}{|I|}\int|h|\,w_{I,M}
\lesssim \int_{2^d-1}^\infty(1+t)^{-M}\,dt
\lesssim 2^{-Nd},
\qquad S_b(\mathcal I_d)\lesssim_N 2^{-Nd}.
$$

At $d=0$ use $\|h\|_\infty\le1$. The energy estimates have no distance loss: $E_a(\mathcal I_d)\lesssim1$ and $E_b(\mathcal I_d)\lesssim m$. Thus for any $N>1$,

$$
\begin{aligned}
\sum_{I\in\mathcal I_d}|c_I a_I\overline{b_I}|
&\lesssim\left(\frac{2^d}{m}\cdot1\cdot2^{-Nd}\cdot m\right)^{1/2}
=2^{-(N-1)d/2},\\
|\Lambda(f,h)|&\lesssim_N\sum_{d\ge0}2^{-(N-1)d/2}
\lesssim_N 1.
\end{aligned}
$$

This is the part of the endpoint proof I find easiest to remember. A packet deep inside the bad set can see a large concentration of the input. To be tested, the same packet has to reach all the way back to $E'$. Its spatial tail pays for the concentration. The stopping levels $n$ measured coefficient intensity. The layers $d$ measure an actual distance in $\mathbb R$.

### Interpolation, duality, and the original multiplier

Major-subset testing now proves the weak $(1,1)$ estimate. Marcinkiewicz interpolation with §3 gives $1<p\le2$. The adjoint belongs to the same model,

$$
T_{\mathcal I}^{*}h=\sum_{I\in\mathcal I}\overline{c_I}
  \langle h,\psi_I\rangle\phi_I .
$$

Applying the estimate to $T_{\mathcal I}^*$ at $p'=p/(p-1)$ gives $2<p<\infty$. Averaging in $\beta$ now recovers the Mikhlin bound from §1 by Minkowski. At the weak endpoint the same $E'$ works for every $\beta$, so we may average the *pairings*. This distinction matters even more for bilinear operators with output exponent below one.

There is a shorter way to the strong bound once the full discrete square-function theorem is known. Insert $|I|^{-1}\int\mathbf1_I=1$ in the form and apply Cauchy–Schwarz at each $x$.

$$
|\Lambda(f,h)|\le\int Q_\phi f\,Q_\psi h
\lesssim_p\|f\|_p\|h\|_{p'}.
$$

The longer proof shows how a local estimate on each tree and a bound on the total length of its selected tops can take over when global square summability is lost.

## 5. What survives on a tree?

In a paraproduct form write $a_{P,j}=\langle f_j,\phi^j_{P_j}\rangle$, taking $f_3=h$ in the testing slot, and $u_{P,j}=a_{P,j}/|I_P|^{1/2}$. The absolute value of each summand is bounded by $|I_P|\prod_{j=1}^3|u_{P,j}|$ for $|c_P|\le1$. Suppose the first family is low-pass and the other two are lacunary. On a tree with top interval $I_T$, integrate the summand over $I_P$. Pointwise Hölder in the packet index gives

$$
\begin{aligned}
\sum_{P\in T}|I_P|\prod_j|u_{P,j}|
&\le\int_{I_T}
 \sup_{P\in T}(|u_{P,1}|\mathbf1_{I_P})
 \prod_{j=2}^3\left(\sum_{P\in T}|u_{P,j}|^2\mathbf1_{I_P}\right)^{1/2}\\
&\lesssim |I_T|S_1S_2S_3 .
\end{aligned}
$$

The last line uses the normalized supremum for the first size, and spatial Cauchy–Schwarz and the quadratic sizes for the other two. One supremum and two square sums have produced a single top length. This is the multiscale Hölder step. On a BHT $j$-tree the common frequency reference puts the $j$th input in the supremum slot. Rank one supplies the two other slots. Interactions *between* trees require a new almost-orthogonality argument.

For Carleson the corresponding tree bound is $|I_T|S_1S_2$, where $S_1$ measures analysis coefficients and $S_2$ measures selection density. In the bi-tile order $P\le P'$ means $I_P\subseteq I_{P'}$ and $\omega_{P'}\subseteq\omega_P$. The density examines quantities of the form

$$
D(P')=\frac{1}{|I_{P'}|}\int |h(x)|w_{I_{P'},M}(x)
           \mathbf1_{\omega_{P'}}(N(x))\,dx ,
\qquad S_2=\sup_{P\in\mathcal P}\ \sup_{P'\ge P}D(P')
$$

with the admissible upper bi-tiles in the model. This expression sees the graph $(x,N(x))$. If left halves are nested in frequency along a branch, the right halves are disjoint, so a point selects at most one of those scales. If the right halves nest, a point can select several scales, while the left packets separate in frequency. On that part one controls a maximal partial sum in the tree lemma (Vol. II, §7.4).

The table records the different prices of collecting tops at a size level $\lambda$. Each inequality concerns trees or bi-tiles produced by the appropriate selection procedure.

| Family being selected | Control of energy | Bound for the total top length |
|---|---|---|
| Linear or classical paraproduct | $E\lesssim\lVert f\rVert_1$ | $E/\lambda$, by disjoint maximal intervals |
| BHT, one coordinate | $E_j\lesssim\lVert f_j\rVert_2$ | $(E_j/\lambda)^2$, by almost orthogonality of strongly disjoint trees |
| Carleson, analysis packets | $E_1\lesssim\lVert f\rVert_2$ | $(E_1/\lambda)^2$, by selection of trees |
| Carleson, selection density | $E_2\lesssim\lVert h\rVert_1$ | $E_2/\lambda$, by disjoint bi-tiles and control of spatial tails |

For BHT the coordinate size is measured on trees.

$$
S_j=\sup_{T:\,T\text{ an }i\text{-tree},\ i\ne j}
 \left(\frac1{|I_T|}\sum_{P\in T}|a_{P,j}|^2\right)^{1/2}.
$$

The condition $i\ne j$ puts the $j$th coordinate in a lacunary slot of the tree. At threshold $\lambda$, a selected BHT tree has coefficient mass $\gtrsim\lambda^2|I_T|$. Summing this lower bound gives packing only if the *combined* coefficient mass is controlled. Strong disjointness arranges spatial separation when tiles of different trees have overlapping frequency intervals, precisely the situation in which Plancherel alone cannot separate them. On the density side of Carleson, the elementary observation is that a graph point can belong to at most one of a disjoint family of rectangles. The spatial weights require an additional sum over dilations.

One can see the effect of these two kinds of energy in the exponents. For paraproducts the generic form bound is $\prod_j S_j^{1-\theta_j}E_j^{\theta_j}$, with $0<\theta_j<1$ and $\sum_j\theta_j=1$. For BHT it is $\prod_j S_j^{\theta_j}E_j^{1-\theta_j}$, with $0\le\theta_j<1$ and $\sum_j\theta_j=1$. For Carleson it is $S_1^{\theta_1}S_2^{\theta_2}E_1^{1-\theta_1}E_2^{1-\theta_2}$, with $0\le\theta_1<1$, $0<\theta_2\le1/2$. Why does the asymmetric relation $\theta_1+2\theta_2=1$ appear? At jointly controlled levels $\lambda_1,\lambda_2$, the two packing powers give the bookkeeping

$$
\lambda_1\lambda_2
\min\!\left\{(E_1/\lambda_1)^2,E_2/\lambda_2\right\}
\le
\lambda_1^{\theta_1}\lambda_2^{\theta_2}
 E_1^{1-\theta_1}E_2^{1-\theta_2},
\qquad
\frac{1-\theta_1}{2}+(1-\theta_2)=1 .
$$

Producing collections on which both bounds are usable is the geometric part of the proof. Vol. II, Propositions 2.12, 6.12, and 7.7 carry this out for the three models.

For a concrete comparison with §4, take $\|f_1\|_1=\|f_2\|_1=1$ in the paraproduct and discard $\{Mf_1>C/m\}\cup\{Mf_2>C/m\}$ from the testing set. In layer $d$ the two input sizes cost $2^d/m$, the testing size gains $2^{-Nd}$, and the energies cost $1,1,m$. Taking all three $\theta_j=1/3$ gives

$$
|\Lambda_d|\lesssim (2^d/m)^{4/3}
  (2^{-Nd})^{2/3}m^{1/3}
=m^{-1}2^{-2(N-2)d/3}.
$$

The factor $m^{-1}$ is exactly the major-subset test for weak $L^{1/2}$, since on a level set of height $\lambda$, $\lambda m/2\lesssim m^{-1}$. For BHT the corresponding restricted input energies are bounded by $|E_j|^{1/2}$. With $|E_3|=1$, the factors for the first two sets become $|E_j|^{\theta_j+(1-\theta_j)/2}$. Their exponents sum to $(3-\theta_3)/2$, approaching $3/2$ as $\theta_3\downarrow0$. This is where the $2/3$ boundary becomes visible in this argument. Recovering the strong range also uses the adjoints and restricted-type interpolation.

The same local Hölder step leads to three different packing estimates. Those packing estimates explain why Theorems 6.6 and 7.2 need different geometric assumptions from the paraproduct theorem in §2.

## 6. Two things one can do with a paraproduct

### Put a fractional derivative on a product

Let $D^s$ have symbol $|\xi|^s$, $s>0$. Apply it to the three explicit terms from §2:

$$
D^s(fg)=D^s\Pi_{LH}(f,g)+D^s\Pi_{HL}(f,g)+D^s\Pi_{HH}(f,g).
$$

In low–high, $|\xi_1+\xi_2|\simeq|\xi_2|\simeq 2^k$. To move the derivative to $g$, write

$$
|\xi_1+\xi_2|^s
 =\big(2^{-ks}|\xi_1+\xi_2|^s\big)
  \big(2^{ks}|\xi_2|^{-s}\big)|\xi_2|^s .
$$

The first parenthesis modifies the output cutoff and the second modifies a high-input cutoff. Both are smooth on their rescaled supports. Moving the derivative onto a high-frequency input gives

$$
D^s\Pi_{LH}(f,g)=\widetilde\Pi_{LH}(f,D^sg),\qquad
D^s\Pi_{HL}(f,g)=\widetilde\Pi_{HL}(D^sf,g).
$$

In high–high, the output frequency $\zeta=\xi_1+\xi_2$ can vanish. The rescaled output symbol is now $|\zeta|^s\widetilde\varphi(\zeta)$ at unit scale. Split its neighborhood of zero into annuli $|\zeta|\simeq2^j$, $j\le0$. For $M>1+s$, their kernels satisfy

$$
\sum_{j\le0}2^{j(1+s)}(1+2^j|x|)^{-M}
 \lesssim_s (1+|x|)^{-1-s}.
$$

For $|x|>1$, split at $2^j|x|=1$. Below it we sum $2^{j(1+s)}$, and above it we sum $|x|^{-M}2^{j(1+s-M)}$. Both sums have size $O(|x|^{-1-s})$. For each offset $j$ of $HH$ we can move $D^s$ onto $f$, using

$$
|\xi_1+\xi_2|^s
=\big(2^{-ks}|\xi_1+\xi_2|^s\big)
 \big(2^{ks}|\xi_1|^{-s}\big)|\xi_1|^s .
$$

The factor in $\xi_1$ is smooth on the high-frequency input support. The modified output kernel is the kernel just estimated. Consequently $D^s\Pi_{HH}(f,g)=\widetilde\Pi_{HH}(D^sf,g)$ with two lacunary input families and an output packet with $1+s$ powers of decay. The slowly decaying model theorem (Vol. II, Theorem 2.4) gives the additional sufficient condition $r>1/(1+s)$. In its shell proof the allowable loss is $2^{\beta k}$ with $\beta>\max(0,1/r-1)$ arbitrarily close to that threshold. The output decay pays for the loss when $\beta<s$. Combining the three interactions yields

$$
\|D^s(fg)\|_r\lesssim
 \|D^sf\|_{p_1}\|g\|_{q_1}
 +\|f\|_{p_2}\|D^sg\|_{q_2},
\quad
\frac1{p_i}+\frac1{q_i}=\frac1r,\quad
1<p_i,q_i\le\infty,\quad \frac1{1+s}<r<\infty .
$$

The denominator $1+s$ has a spatial origin. It comes from allowing two high frequencies to cancel at the output. For even positive integers $s$ the output symbol is smooth at zero as well, and this particular loss disappears.

### Separate the variables in a Coifman–Meyer symbol

Now keep the derivative off the product and allow a general bilinear symbol $m$, smooth off the origin, with $|\partial^\alpha m(\xi_1,\xi_2)|\lesssim_\alpha |(\xi_1,\xi_2)|^{-|\alpha|}$ for sufficiently many orders. Split into the same three regions. In a low–high box at scale $2^k$, the new issue is the coupling of $\xi_1$ and $\xi_2$ in $m$. Rescale, localize a little beyond the supports of the cutoffs, and expand the resulting $M_k$ in a fixed periodic box of side $A$:

$$
M_k(u,v)=\sum_{\boldsymbol n\in\mathbb Z^2}
 C_{k,\boldsymbol n}e^{2\pi in_1u/A}e^{2\pi in_2v/A},
\qquad
|C_{k,\boldsymbol n}|\lesssim_M(1+|n_1|+|n_2|)^{-M}.
$$

This is the payoff of localizing first. Integration by parts costs the same at every $k$. After $u=2^{-k}\xi_1$, $v=2^{-k}\xi_2$, each exponential translates its input kernel by a multiple of $2^{-k}n_j/A$. Its frequency support stays put. For fixed $\boldsymbol n$ we can therefore use the same paraproduct theorem, paying polynomially in the translation indices for spatial adaptation. Sufficiently many integrations by parts make those losses summable. We obtain

$$
\|T_m(f,g)\|_r\lesssim\|f\|_p\|g\|_q,\qquad
1<p,q\le\infty,\quad \frac1r=\frac1p+\frac1q,\quad r<\infty .
$$

Thus the product gives three types of paraproduct. A smooth coupled symbol gives three *summable families* of them. For $r<1$, the discrete Fourier-index sum uses $r$-subadditivity. In the spatial averaging step one uses form estimates on a common major subset, as in the endpoint argument in §4.

A small PDE example makes the symbol condition easy to recognize. For $P_t=e^{t\Delta}$ and Schwartz functions on $\mathbb R^n$, consider $B_{ij}(f,g)=\int_0^\infty(\partial_iP_tf)(\partial_jP_tg)\,dt$. With our Fourier convention its symbol is

$$
(2\pi i\xi_i)(2\pi i\eta_j)
\int_0^\infty e^{-4\pi^2t(|\xi|^2+|\eta|^2)}\,dt
=-\frac{\xi_i\eta_j}{|\xi|^2+|\eta|^2}.
$$

Away from $(\xi,\eta)=(0,0)$ this is smooth and homogeneous of degree zero. Every derivative of order $|\alpha|$ is homogeneous of degree $-|\alpha|$, so the higher-dimensional Coifman–Meyer estimate applies directly.

## 7. Smooth and sharp Littlewood–Paley decompositions

We now use the linear model in reverse. In §1 a Fourier multiplier produced a family of discrete operators. Here uniform bounds for those operators give bounds for an entire square function. The proof for smooth cutoffs uses random signs. To handle sharp cutoffs we will first change the representation.

### 7.1 Smooth Littlewood–Paley decomposition

Choose a smooth annular cutoff $\rho$ with $\sum_k|\rho(2^{-k}\xi)|^2=1$ for $\xi\ne0$. In this section set

$$
\Delta_k f=(\rho(2^{-k}\cdot)\widehat f)^\vee,\qquad
\boxed{\left\|\left(\sum_k|\Delta_k f|^2\right)^{1/2}\right\|_p
 \simeq_p\|f\|_p,\quad 1<p<\infty.}
$$

**Upper bound by randomizing the scale.** At just one scale, the sampling identity of §1 gives

$$
\begin{aligned}
\Delta_k f&=\int_0^1 D_{k,\beta}f\,d\beta,\\
D_{k,\beta}f&=\sum_{|I|=2^{-k}}
 \langle f,\phi_{I,\beta}\rangle\psi_{I,\beta}.
\end{aligned}
$$

Both packet families are uniformly adapted and lacunary because the two rescaled cutoffs in the factorization are smooth and annular. For a finite set of scales and signs $\varepsilon_k\in\{-1,1\}$, the whole sum is one instance of the model from §2:

$$
\sum_k\varepsilon_k D_{k,\beta} f
 =\sum_I c_I\langle f,\phi_{I,\beta}\rangle\psi_{I,\beta},
\qquad c_I=\varepsilon_k\quad\text{if }|I|=2^{-k}.
$$

Thus its $L^p$ bound is uniform in the signs, the number of scales, and $\beta$. Taking independent Rademacher signs, applying Khintchine pointwise, and then averaging the vector in $\beta$ gives

$$
\begin{aligned}
\|(D_{k,\beta}f)_k\|_{L^p(\ell^2)}^p
&\simeq_p
 \mathbb E_\varepsilon\left\|\sum_k\varepsilon_k D_{k,\beta}f\right\|_p^p
 \lesssim_p\|f\|_p^p,\\
\|(\Delta_k f)_k\|_{L^p(\ell^2)}
&\le\int_0^1\|(D_{k,\beta}f)_k\|_{L^p(\ell^2)}\,d\beta
 \lesssim_p\|f\|_p .
\end{aligned}
$$

The estimates can first be proved with finite packet sums and then passed to the full sums using Bessel convergence on $L^2$ and the uniform $L^p$ bounds. The finite scale estimates pass to the full square function by monotone convergence.

**Lower bound by reproducing the pairing.** The squared partition gives $\sum_k\Delta_k^*\Delta_k=\mathrm{Id}$ on $L^2$. Apply Cauchy–Schwarz in the scale index and the upper bound at the dual exponent:

$$
\begin{aligned}
|\langle f,h\rangle|
 &=\left|\sum_k\langle\Delta_k f,\Delta_k h\rangle\right|\\
 &\le\|(\Delta_k f)_k\|_{L^p(\ell^2)}
       \|(\Delta_k h)_k\|_{L^{p'}(\ell^2)}
 \lesssim_p\|(\Delta_k f)_k\|_{L^p(\ell^2)}\,\|h\|_{p'}.
\end{aligned}
$$

Duality and density give the claimed equivalence. The square function $Q_\phi f$ in §4 measured the analysis coefficients $\langle f,\phi_I\rangle$. Here $\Delta_k f$ is an operator output at scale $k$. To bound this second square function we used the synthesis packets and bounded the entire sum of scale operators with arbitrary signs.

### 7.2 Sharp Littlewood–Paley decomposition

Let $J$ run over the half-open dyadic bands $J_k^+=[2^k,2^{k+1})$ and $J_k^-=[-2^{k+1},-2^k)$. Put $P_J f=(\mathbf1_J\widehat f)^\vee$ and $\mathcal Lf=(P_J f)_J$. The goal is

$$
\boxed{\|\mathcal L f\|_{L^p(\ell^2)}
=\left\|\left(\sum_J|P_J f|^2\right)^{1/2}\right\|_p
\simeq_p\|f\|_p,\quad 1<p<\infty.}
$$

**Where direct discretization fails.** For $J=[a,b)$ let $c_J=(a+b)/2$ and $L=|J|^{-1}$. As in §1, we can factor $\mathbf1_J=\overline{\widehat a_k}\,\mathbf1_J$ with a smooth annular $\widehat a_k$ equal to one on $J$. Spatial sampling still gives an exact average. But the synthesis kernel and its normalized packet are now

$$
\begin{aligned}
\check{\mathbf1_J}(x)
 &=\frac{e^{2\pi ibx}-e^{2\pi iax}}{2\pi ix}
 =e^{2\pi ic_Jx}\frac{\sin(\pi|J|x)}{\pi x},\\
L^{1/2}\check{\mathbf1_J}(x-y_{I,\beta})
 &=L^{-1/2}e^{2\pi ic_J(x-y_{I,\beta})}
 \frac{\sin(\pi(x-y_{I,\beta})/L)}{\pi(x-y_{I,\beta})/L}.
\end{aligned}
$$

At $x-y_{I,\beta}=(n+\tfrac12)L$, the absolute value of the packet is $L^{-1/2}/(\pi|n+\tfrac12|)$. Even after demodulation its spatial envelope has only one power of decay. Compare this with the localized square-function proof in §4. For $y$ away from a top $I_0$, set $D=\operatorname{dist}(y,I_0)/|I_0|$. At generation $|I|=2^{-k}|I_0|$, the ordinary tail estimate sums as

$$
\sum_{k\ge0}2^k(1+2^kD)^{-M'}
 \lesssim D^{-M'}\sum_{k\ge0}2^{-k(M'-1)},\qquad M'>1.
$$

There are $2^k$ intervals to pay for at that generation. With the sinc decay $M'=1$, the scale sum on the right diverges. The direct representation therefore gives packets outside the hypotheses of the linear theorem. We can still keep the exact cutoff by factoring the operator first.

**Factor out smooth localization.** Choose $\rho_J$ real, smooth, annular, and equal to one on $J$, by rescaling fixed cutoffs on the positive and negative sides. For $\widetilde P_J f=(\rho_J^2\widehat f)^\vee$, the identity $\mathbf1_J\rho_J^2=\mathbf1_J$ gives

$$
\begin{aligned}
\mathcal L &= \mathcal P\mathcal S,\\
\mathcal S f&=(\widetilde P_Jf)_J,\qquad
\mathcal P((g_J)_J)=(P_Jg_J)_J .
\end{aligned}
$$

Thus $\mathcal S$ puts the same input into smooth bands, and $\mathcal P$ applies the sharp projection to a different function in each coordinate. The smooth factor has the representation

$$
\begin{aligned}
\mathcal S f&=\int_0^1\mathcal S_\beta f\,d\beta,
 &\mathcal S_\beta f&=(D_{J,\beta}f)_J,\\
D_{J,\beta}f&=\sum_{|I|=|J|^{-1}}
  \langle f,\phi_{J,I,\beta}\rangle\phi_{J,I,\beta}.
\end{aligned}
$$

The square $\rho_J^2$ lets us use the same packet for analysis and synthesis. For each sign separately there is one band per scale, so the randomized sum is again a linear model with $c_I=\varepsilon_J$ at $|I|=|J|^{-1}$. The upper-bound calculation of §7.1 therefore gives $\sup_\beta\|\mathcal S_\beta f\|_{L^p(\ell^2)}\lesssim_p\|f\|_p$. It only needs uniform annular support and adaptation for this step.

**Move each jump to zero.** Let $R_c$ have symbol $\mathbf1_{(-\infty,c)}$ and let $M_cf(x)=e^{2\pi icx}f(x)$. Since $\widehat{M_cf}(\xi)=\widehat f(\xi-c)$, we have, up to endpoints,

$$
P_J=R_b-R_a=M_bR_0M_{-b}-M_aR_0M_{-a}.
$$

The symbol of $R_0$ is smooth away from zero. Take $\eta$ to be the negative-frequency part of the smooth $\rho$ from §7.1. The support stays away from zero, and

$$
\mathbf1_{(-\infty,0)}(\xi)=\sum_k|\eta(2^{-k}\xi)|^2
\quad\text{a.e.}
$$

Apply the sampling identity to each summand with $u=\check\eta$. Both packet families may again be taken equal:

$$
\begin{aligned}
R_0&=\int_0^1U_\gamma\,d\gamma,\qquad
U_\gamma f=\sum_I\langle f,u_{I,\gamma}\rangle u_{I,\gamma},\\
u_{I,\gamma}(x)&=|I|^{-1/2}u((x-y_{I,\gamma})/|I|).
\end{aligned}
$$

All the $u_{I,\gamma}$ are Schwartz packets. The jump comes from the infinitely many smooth annuli accumulating at zero. Moving the packets back to a general endpoint just modulates them:

$$
M_cU_\gamma M_{-c} f=\sum_I
 \langle f,M_cu_{I,\gamma}\rangle M_cu_{I,\gamma}.
$$

**Bound the diagonal family.** For $G=(g_J)_J$ write $\mathbf U_\gamma G=(U_\gamma g_J)_J$ and $\mathbf M_{\boldsymbol c}G=(M_{c_J}g_J)_J$. Coordinatewise modulation preserves $|G(x)|_{\ell^2}$. By the linear theorem $\sup_\gamma\|U_\gamma\|_{p\to p}\lesssim_p1$, so

$$
\begin{aligned}
\|\mathbf U_\gamma G\|_{L^p(\ell^2)}^p
&\simeq_p\mathbb E_\varepsilon
  \left\|U_\gamma\left(\sum_J\varepsilon_Jg_J\right)\right\|_p^p\\
&\lesssim_p\mathbb E_\varepsilon\left\|\sum_J\varepsilon_Jg_J\right\|_p^p
 \simeq_p\|G\|_{L^p(\ell^2)}^p .
\end{aligned}
$$

This time the random sum combines different inputs, and the same linear operator acts on all of them. That is the Marcinkiewicz–Zygmund argument. The earlier random sum combined different operators acting on one input and required uniform bounds for their signed sums. A uniform scalar estimate for each $P_J$ alone would not justify the diagonal estimate.

With $a_J,b_J$ the left and right endpoints and $\boldsymbol a,\boldsymbol b$ their arrays, the two factors combine as

$$
\begin{aligned}
\mathcal P_\gamma^{\mathrm{disc}}
 &=\mathbf M_{\boldsymbol b}\mathbf U_\gamma\mathbf M_{-\boldsymbol b}
   -\mathbf M_{\boldsymbol a}\mathbf U_\gamma\mathbf M_{-\boldsymbol a},\\
\mathcal P&=\int_0^1\mathcal P_\gamma^{\mathrm{disc}}\,d\gamma,\qquad
\mathcal Lf=\int_0^1\!\int_0^1
  \mathcal P_\gamma^{\mathrm{disc}}\mathcal S_\beta f\,d\beta\,d\gamma .
\end{aligned}
$$

**Recover the two-sided estimate.** The representations can first be read for finitely many $J$ on $L^2$, where Bessel gives strong convergence of the packet sums. The estimate for $\mathbf U_\gamma$ and modulation isometry give $\|\mathcal P_\gamma^{\mathrm{disc}}G\|_{L^p(\ell^2)}\lesssim_p\|G\|_{L^p(\ell^2)}$. Consequently,

$$
\|\mathcal L f\|_{L^p(\ell^2)}
 \le \int_0^1\!\int_0^1
 \|\mathcal P_\gamma^{\mathrm{disc}}\mathcal S_\beta f\|_{L^p(\ell^2)}\,d\beta\,d\gamma
 \lesssim_p\|f\|_p.
$$

The estimates are uniform in the finite set of bands. For the reverse bound, the sharp bands partition the frequency axis up to a null set and $P_J$ are orthogonal projections on $L^2$. Hence

$$
|\langle f,h\rangle|
 =\left|\sum_J\langle P_J f,P_J h\rangle\right|
 \le\|\mathcal L f\|_{L^p(\ell^2)}\|\mathcal L h\|_{L^{p'}(\ell^2)}
 \lesssim_p\|\mathcal L f\|_{L^p(\ell^2)}\|h\|_{p'}.
$$

This gives the lower bound by duality. The diagonal estimate for $\mathcal P$ allows arbitrary interval endpoints. The proof uses the dyadic arrangement to bound the smooth localization $\mathcal S$ on a common input. This is also the division of labor in Stein, Chapter IV, Theorems 4′ and 5. Stein obtains the diagonal estimate through the Hilbert transform acting on Hilbert-space-valued functions and obtains smooth localization from randomized multipliers. Here both factors come from the discrete linear theorem.

## 8. Summary

The same Mikhlin multiplier gives a way to compare the two proofs. Start with the same annular pieces $m_k$ from §1. Calderón–Zygmund theory adds their kernels in the spatial variable. The packet proof keeps a separate family of coefficients at each scale:

$$
\begin{aligned}
K_N(x)&=\sum_{|k|\le N}\check m_k(x),\\
T_m f&=\int_0^1 T_\beta^{\mathrm{disc}}f\,d\beta,\qquad
T_\beta^{\mathrm{disc}}f
 =\sum_{I\in\mathcal D}\langle f,\phi_{I,\beta}\rangle\psi_{I,\beta}.
\end{aligned}
$$

**The Calderón–Zygmund route.** For the truncated multiplier, decay of the rescaled kernels gives $|K_N(x)|\lesssim |x|^{-1}$ and $|K_N'(x)|\lesssim |x|^{-2}$ away from zero, uniformly in $N$. Plancherel supplies the $L^2$ bound. In the weak $(1,1)$ proof, the bad piece $b_J$ has mean zero on $J$, so far from $J$,

$$
\begin{aligned}
(K_N*b_J)(x)
 &=\int_J\big[K_N(x-y)-K_N(x-c_J)\big]b_J(y)\,dy,\\
|(K_N*b_J)(x)|
 &\lesssim\frac{|J|}{|x-c_J|^2}\,\|b_J\|_1
 \qquad (x\notin 2J).
\end{aligned}
$$

Here $c_J$ is the center of $J$. Integrating the last bound outside $2J$ costs $\lesssim\|b_J\|_1$. The kernel estimates have already absorbed the sum over frequencies. Spatial smoothness and cancellation are the information the endpoint proof needs.

**The time-frequency route.** Keep track of the individual packets and estimate their coefficient form. For the linear model, frequency overlap across scales and spatial separation within a scale give $L^2$. At the weak endpoint, the local square function controls the size of a cluster of coefficients. A stopping time controls the total length of the selected tops. The same two questions recur for the more complicated models: how large can the form be on one tree, and how many such trees can occur? For instance, the paraproduct estimate in §5 has the form

$$
\sum_{P\in T}|I_P|\prod_{j=1}^3|u_{P,j}|
 \lesssim |I_T| S_1 S_2 S_3.
$$

One supremum and two square sums give the bound on a tree. Energy controls the packing of trees when we add these bounds.

The bilinear Hilbert transform makes the reason for keeping frequency positions visible. Its symbol jumps along $\xi_1=\xi_2$. A common modulation $M_c$ shifts both inputs along this line and preserves their distance from it. Thus at one scale there can be many frequency positions, all with the same distance to the singularity. The tri-tile records which three bands interact, and rank one lets us recover two lacunary slots on each tree. For Carleson's operator the additional question is which tiles are active at each $x$. The factor $\mathbf1_{\omega_{P_2}}(N(x))$ records that choice, and the tree estimate uses a density bound for it.

I think of these as two ways to organize a proof of boundedness. Both use cancellation, decay, and orthogonality. Kernel theory uses these properties to control a spatial kernel after the frequency pieces have been summed. Time-frequency analysis keeps frequency interactions explicit until it has enough information to sum the coefficient form. The linear multiplier lies in the overlap, which is why it is a useful first example of the packet proof.

Sharp Littlewood–Paley gives one more reason to care about the representation. Direct sampling gives sinc packets with insufficient decay for our linear model. After inserting a smooth localization and moving each endpoint to zero, we can build the same sharp projection from smooth packets. The choice of representation determines which boundedness theorem we can use.

---

**Reading references.** C. Muscalu and W. Schlag, *Classical and Multilinear Harmonic Analysis*, Vol. I, §§7.1–7.2 and §§8.1–8.2 (kernel estimates, Mikhlin, smooth Littlewood–Paley), and Vol. II, §1.4 (wave packets), §§2.1–2.13 (paraproducts, size and energy, fractional derivatives, Coifman–Meyer), §§6.1–6.9 (BHT), and §§7.2–7.9 (Carleson). For the comparison at the end, E. M. Stein, *Singular Integrals and Differentiability Properties of Functions*, Chapter IV, §§3–5, especially Theorem 4′ and the proof of Theorem 5 in §5.3.2.
