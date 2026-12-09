---
title: "From Multipliers to Trees: A Wave-Packet View of Operator Bounds"
date: 2026-12-09
description: "An exact discretization of a Fourier multiplier leads to size and energy, the geometry of BHT and Carleson, and a return to sharp Littlewood–Paley theory."
slug: wave-packets-and-operator-bounds
---

# From Multipliers to Trees: A Wave-Packet View of Operator Bounds

*Reading notes on C. Muscalu and W. Schlag, Classical and Multilinear Harmonic Analysis, Vol. II, Chapters 2, 6, and 7.*

In my earlier note, *Singular Integrals and Elliptic Estimates*, a multiplier estimate was the step that turned ellipticity into an estimate for derivatives. Reading Muscalu and Schlag brought me back to the same multiplier with a different question. Suppose we can take it apart, measure the input against a family of wave packets, and synthesize the output from a second family. **Which properties of the two families actually prove the estimate?**

For a one-dimensional multiplier, the length of a spatial interval already tells us which frequencies to look at. For the bilinear Hilbert transform (BHT), fixing the same length leaves a whole column of possible frequency positions. For Carleson's operator, even knowing the packet does not tell us whether it contributes at $x$. That depends on the value of a function $N(x)$. The formula for a packet coefficient changes very little over these three chapters. What changes is which coefficients can be large together.

For $1<p<\infty$, the distinction I have in mind is visible in the inequality

$$
T=\operatorname{Ave}_{\alpha}D_\alpha
\quad\Longrightarrow\quad
\|Tf\|_p\le\operatorname{Ave}_{\alpha}\|D_\alpha f\|_p
\le \big(\sup_\alpha\|D_\alpha\|_{p\to p}\big)\|f\|_p .
$$

Finding the $D_\alpha$ is a representation problem. Proving the uniform estimate is a separate problem, and it can be asked for packets that never came from our original operator.

I want to work through one linear proof in enough detail to see where each part of this geometry enters. At the end we can turn the argument around and recover Stein's sharp dyadic square function from smooth packets. The paraproduct, BHT, and Carleson model theorems below are Muscalu and Schlag's. The linear size–energy proof and the discrete factorization of the sharp square function are my way of working through the connections between the two books.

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

Here we can let go of $m$. Take any two uniformly adapted lacunary families as above, a finite $\mathcal I\subset\mathcal D$, and scalars $|c_I|\le1$. The estimate we want for fixed adaptation constants is

$$
T_{\mathcal I} f=\sum_{I\in\mathcal I}c_I\langle f,\phi_I\rangle\psi_I,
\qquad
\sup_{\mathcal I,\,|c_I|\le1}\|T_{\mathcal I}\|_{p\to p}\lesssim_p1,
\quad 1<p<\infty.
$$

In §7 we will take $c_I$ to be signs and use this freedom to estimate a square function.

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

### A paraproduct still needs only a spatial interval

Expand $fg$ by comparing two input scales. In a low–high interaction, $|\xi_1|\ll|\xi_2|\simeq 2^k$ forces $|\xi_1+\xi_2|\simeq 2^k$. Insert an output cutoff equal to one there. Writing $\varphi_k$ for the low-pass kernel, $\psi_k$ for the high-pass kernel, and $\widetilde\psi_k$ for the output kernel gives the low–high paraproduct

$$
\Pi(f,g)=\sum_k[(f*\varphi_k)(g*\psi_k)]*\widetilde\psi_k.
$$

Pairing it with $h$ leaves three convolution evaluations at the same point $y$. Sampling $y$ as before now gives $L(L^{-1/2})^3=L^{-1/2}$. After absorbing reflections into the packets, the resulting model is

$$
\Pi_\beta^{\mathrm{disc}}(f,g)
=\sum_I \frac{c_I}{|I|^{1/2}}\,
 \langle f,\phi^1_{I,\beta}\rangle
 \langle g,\phi^2_{I,\beta}\rangle\phi^3_{I,\beta}.
$$

| Interaction | First input | Second input | Output envelope |
|---|---|---|---|
| Low–high | Low-pass | Annular | Annular |
| High–low | Annular | Low-pass | Annular |
| High–high | Annular | Annular | Low-pass |

The last row is worth reading literally. Two frequencies near $2^k$ and $-2^k$ can add to zero. Two frequencies of the same sign can still add to a frequency of order $2^k$. A low-pass *envelope* allows both. In each row we have at least two lacunary families. That is exactly how many square functions the trilinear estimate will need.

### BHT needs a frequency position as well

Up to a constant and a multiple of the product, the bilinear Hilbert transform has symbol $\mathbf1_{\{\xi_1<\xi_2\}}$. Its boundary is the line $\Gamma=\{\xi_1=\xi_2\}$. A Whitney square $Q=Q_1\times Q_2$ in the half-plane has

$$
\operatorname{dist}(Q,\Gamma)\simeq C_0\operatorname{diam}(Q).
$$

Translate both inputs by the same frequency. The distance to $\Gamma$ stays fixed while $Q$ moves along the line. This is the degree of freedom that the paraproduct index $I$ cannot see. A local Fourier series separates the input variables on $Q$. Including a third cutoff that equals one on the output frequencies gives terms of the form

$$
C_{\boldsymbol n,Q}\,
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

The original half-plane multiplier is recovered by spatial averaging and summing the Fourier indices with rapidly decreasing coefficients. The displayed formula has the same three factors as a paraproduct, with $I$ replaced by a tri-tile $P$. The substantial change is that many $P$ may have the same $I_P$. After splitting into sparse rank-one collections, the Whitney geometry links the three frequency coordinates. Group the tri-tiles whose $j$th tiles lie below a common top into a $j$-tree ($P_j\le P_{T,j}$). Going down the tree shrinks the spatial interval and enlarges the frequency interval. The $j$th bands stay near the top reference frequency. In the other two coordinates the bands separate at their respective scales, measured from their top frequencies. **A tree is where the two lacunary families of the paraproduct reappear.**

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

Both packets belong to $P_1$. The other half asks whether the frequency chosen at $x$ belongs to $\omega_{P_2}$. For constant $N$, the active left bands are lacunary relative to that fixed frequency. For variable $N(x)$, the testing coefficient becomes $\langle\psi_{P_1}\mathbf1_{\omega_{P_2}}(N(\cdot)),h\rangle$. This is where density enters the proof.

## 3. The linear estimate begins in two different variables

Return to $T_{\mathcal I}$ and set $a_I=\langle f,\phi_I\rangle$, $b_I=\langle h,\psi_I\rangle$. Its form is $\Lambda(f,h)=\sum_I c_Ia_I\overline{b_I}$. On $L^2$ it suffices to prove the Bessel estimate for either family. By duality we can work on the synthesis side with arbitrary $a_I$. Put $F_k=\sum_{|I|=2^{-k}}a_I\phi_I$. Bounded overlap of the frequency annuli gives

$$
\left\|\sum_kF_k\right\|_2^2\lesssim\sum_k\|F_k\|_2^2.
$$

There is still a sum inside each $F_k$, and all its members can have the *same* Fourier support. Here we use space. For $I_n=2^{-k}[n,n+1)$, integration of the two spatial tails gives $|\langle\phi_{I_n},\phi_{I_m}\rangle|\lesssim_M(1+|n-m|)^{-M}$. Consequently

$$
\|F_k\|_2^2
\lesssim\sum_{j\in\mathbb Z}(1+|j|)^{-M}
 \sum_n|a_{I_n}a_{I_{n+j}}|
\lesssim\sum_n|a_{I_n}|^2,\qquad M>1.
$$

The first estimate separates *scales in frequency*. The second separates *positions in space*. Together they give

$$
\sum_I|\langle f,\phi_I\rangle|^2\lesssim\|f\|_2^2,
\qquad |\Lambda(f,h)|\lesssim\|f\|_2\|h\|_2.
$$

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

A localized version will do more work than the global estimate. Write $Q_{I_0}f$ for the same square function restricted to $I\subseteq I_0$, and put $w_{I_0,M}(y)=(1+\operatorname{dist}(y,I_0)/|I_0|)^{-M}$. Then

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

## 4. Size, energy, and the exceptional set

What goes wrong if we apply Cauchy–Schwarz to $\Lambda(f,h)$ with only $f\in L^1$? Its coefficients can concentrate on intervals where the local average of $|f|$ is arbitrarily large. There are two things to measure about such intervals. How large is their local intensity? At a given intensity, how much space can their union occupy?

### A calculation for arbitrary coefficients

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

For $a_I=\langle f,\phi_I\rangle$, §3 identifies both quantities. For $M>1$, summation over spatial shells gives

$$
A_{\mathcal I}(I_0)\lesssim_M
 \frac{1}{|I_0|}\int |f|w_{I_0,M}
 \lesssim_M\inf_{x\in I_0}Mf(x),\qquad
E_a\lesssim\|Mf\|_{1,\infty}\lesssim\|f\|_1 .
$$

### Why distance from the good set appears

Normalize $\|f\|_1=1$. To prove weak $(1,1)$, it suffices, for every set $E$ of finite positive measure $m$, to find $E'\subseteq E$ of measure at least $m/2$ such that $|\langle T_{\mathcal I}f,h\rangle|\lesssim1$ for all $|h|\le\mathbf1_{E'}$. Indeed, testing on a level set of $|T_{\mathcal I}f|$ and choosing the phase of $h$ gives $\lambda m/2\lesssim1$. Take

$$
\Omega=\{Mf>C/m\},\qquad E'=E\setminus\Omega .
$$

The maximal theorem pays for the discarded set. We still have to estimate **all** intervals, including those deep inside $\Omega$. Sort them by relative distance,

$$
\mathcal I_d=\left\{I:\ 2^d\le 1+
\frac{\operatorname{dist}(I,\Omega^c)}{|I|}<2^{d+1}\right\},
\qquad d\ge0.
$$

For $I\in\mathcal I_d$ a point of $\Omega^c$ lies within $O(2^d|I|)$ of $I$. Enlarge $2^jI$ to an interval containing that point. The maximal bound there gives $\int_{2^jI}|f|\lesssim (2^j+2^d)|I|/m$. Summing the weighted shells yields $S_a(\mathcal I_d)\lesssim 2^d/m$. For $h$ the distance works in the opposite direction. Its support is in $\Omega^c$, so integrating the tail of $w_{I,M}$ gives $S_b(\mathcal I_d)\lesssim_N 2^{-Nd}$ for any fixed $N$, by taking $M>N+1$. The two energies cost at most $1$ and $m$. Hence

$$
|\Lambda_{\mathcal I_d}(f,h)|
\lesssim\left(\frac{2^d}{m}\cdot1\cdot2^{-Nd}\cdot m\right)^{1/2}
=2^{-(N-1)d/2}.
$$

This is the part of the endpoint proof I find easiest to remember. A packet deep inside the bad set can see a large concentration of the input. To be tested, the same packet has to reach all the way back to $E'$. Its spatial tail pays for the concentration. The stopping levels $n$ measured coefficient intensity. The layers $d$ measure an actual distance in $\mathbb R$.

Sum in $d$, interpolate weak $(1,1)$ with the $L^2$ bound, and apply duality to the adjoint, which exchanges $\phi_I$ and $\psi_I$ and conjugates $c_I$. This proves the linear estimate for every $1<p<\infty$. Averaging in $\beta$ now recovers the Mikhlin bound from §1 by Minkowski. At the weak endpoint the same $E'$ works for every $\beta$, so we may average the *pairings*. This distinction matters even more for bilinear operators with output exponent below one.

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

In particular, with $1<p,q\le\infty$, $1/r=1/p+1/q$ and $r<\infty$, the model theorems give

$$
\begin{aligned}
\|\Pi_\beta^{\mathrm{disc}}(f,g)\|_r&\lesssim_{p,q}\|f\|_p\|g\|_q
 &&(r>1/2),\\
\|B_{\mathcal P}(f,g)\|_r&\lesssim_{p,q}\|f\|_p\|g\|_q
 &&(r>2/3),\\
\|C_{\mathcal P,N}f\|_p&\lesssim_p\|f\|_p
 &&(1<p<\infty).
\end{aligned}
$$

In the last line the constant is uniform in the measurable selector. Thus the passage from intervals to tri-tiles or bi-tiles really does change the theorem one has to prove. The common algebraic form tells us where to look for the estimate. The geometry determines whether it holds.

## 6. Two things one can do with a paraproduct

### Put a fractional derivative on a product

Let $D^s$ have symbol $|\xi|^s$, $s>0$, and write $\Delta_k$ for a smooth annular piece. Splitting the double sum in $fg$ gives

$$
fg=\sum_k S_{k-C}f\,\Delta_kg
 +\sum_k\Delta_k f\,S_{k-C}g
 +\sum_{|k-l|\le C}\Delta_k f\,\Delta_l g,
\qquad S_{k-C}=\sum_{l<k-C}\Delta_l ,
$$

using a partition of unity for this decomposition. In low–high, $|\xi_1+\xi_2|\simeq|\xi_2|\simeq 2^k$. To move the derivative to $g$, write

$$
|\xi_1+\xi_2|^s
 =\big(2^{-ks}|\xi_1+\xi_2|^s\big)
  \big(2^{ks}|\xi_2|^{-s}\big)|\xi_2|^s .
$$

The first parenthesis modifies the output cutoff and the second modifies a high-input cutoff. Both are smooth on their rescaled supports. Thus $D^s\Pi_{LH}(f,g)=\widetilde\Pi_{LH}(f,D^sg)$ with a paraproduct of the same class. High–low exchanges the input roles.

In high–high, the output frequency $\zeta=\xi_1+\xi_2$ can vanish. The rescaled output symbol is now $|\zeta|^s\widetilde\varphi(\zeta)$ at unit scale. Split its neighborhood of zero into annuli $|\zeta|\simeq2^j$, $j\le0$. For $M>1+s$, their kernels satisfy

$$
\sum_{j\le0}2^{j(1+s)}(1+2^j|x|)^{-M}
 \lesssim_s (1+|x|)^{-1-s}.
$$

For $|x|>1$, split at $2^j|x|=1$. Below it we sum $2^{j(1+s)}$, and above it we sum $|x|^{-M}2^{j(1+s-M)}$. Both sums have size $O(|x|^{-1-s})$. We are left with a paraproduct whose two input families are lacunary and whose output packet may have only $1+s$ powers of decay. The slowly decaying model theorem (Vol. II, Theorem 2.4) gives the additional sufficient condition $r>1/(1+s)$. In its shell proof the allowable loss is $2^{\beta k}$ with $\beta>\max(0,1/r-1)$ arbitrarily close to that threshold. The output decay pays for the loss when $\beta<s$. Combining the three interactions yields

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

## 7. Coming back to Littlewood–Paley

Choose a smooth annular $\rho$ with $\sum_k|\rho(2^{-k}\xi)|^2=1$ for $\xi\ne0$, and now take $\Delta_k f=(\rho(2^{-k}\cdot)\widehat f)^\vee$. The calculation in §1 at a single scale says

$$
\Delta_k f=\int_0^1 D_{k,\beta}f\,d\beta,\qquad
D_{k,\beta}f=\sum_{|I|=2^{-k}}\langle f,\phi_{I,\beta}\rangle\psi_{I,\beta}.
$$

For finitely many scales and any signs $\varepsilon_k$, the sum $\sum_k\varepsilon_kD_{k,\beta}$ is already our linear model. Simply take $c_I=\varepsilon_k$ when $|I|=2^{-k}$. For independent Rademacher signs, Khintchine's inequality therefore gives

$$
\left\|(D_{k,\beta}f)_k\right\|_{L^p(\ell^2)}^p
\simeq_p \mathbb E_\varepsilon
 \left\|\sum_k\varepsilon_kD_{k,\beta}f\right\|_p^p
\lesssim_p\|f\|_p^p.
$$

Average in $\beta$ to get the upper bound for $(\Delta_k f)_k$. The reverse bound costs no new operator estimate. The partition gives $\sum_k\Delta_k^*\Delta_k=\mathrm{Id}$ on $L^2$, and hence

$$
|\langle f,h\rangle|
=\left|\sum_k\langle\Delta_kf,\Delta_kh\rangle\right|
\le\|(\Delta_kf)_k\|_{L^p(\ell^2)}
   \|(\Delta_kh)_k\|_{L^{p'}(\ell^2)}
\lesssim_p \|(\Delta_kf)_k\|_{L^p(\ell^2)}\|h\|_{p'} .
$$

Truncation and density give $\|(\Delta_kf)_k\|_{L^p(\ell^2)}\simeq_p\|f\|_p$ for $1<p<\infty$. Notice which square function we proved first. The integral of $Q_\phi f(x)^2$ from §3 is literally the sum of the squared packet coefficients. The present square function has convolutions $\Delta_k f(x)$ in its coordinates. The signed-sum argument is the bridge between them.

In Vol. I, §§8.1–8.2, the same bridge starts from a kernel estimate. In one dimension, let $K_N=\sum_{|k|\le N}\check m_k$. Differentiating the kernels and summing on the two sides of $2^k|x|=1$ gives

$$
|\partial_x^r K_N(x)|\lesssim
\sum_k2^{k(1+r)}(1+2^k|x|)^{-M}
\lesssim |x|^{-1-r},\qquad r=0,1,\quad M>1+r .
$$

Combine this with Plancherel and apply Calderón–Zygmund theory. For the square function, the randomized symbol $\sum_{|k|\le N}\varepsilon_k\rho(2^{-k}\xi)$ satisfies the same multiplier conditions uniformly in the signs. In the packet proof we put those signs directly on the coefficients. Khintchine and the recovery calculation are shared by both proofs.

### A sharp interval is the difference of two translated half-lines

For $J=J_k^+=[2^k,2^{k+1})$ or $J_k^-=[-2^{k+1},-2^k)$, put $P_J f=(\mathbf1_J\widehat f)^\vee$. Can we simply repeat the argument with $\rho=\mathbf1_J$? For $J=[a,b)$ the synthesis kernel is explicit.

$$
\check{\mathbf1_J}(x)
=\frac{e^{2\pi ibx}-e^{2\pi iax}}{2\pi ix}
=e^{2\pi ic_Jx}\frac{\sin(\pi|J|x)}{\pi x}.
$$

Sampling this kernel still gives an exact representation. Its $1/|x|$ tail, however, leaves us with $M'=1$ in the summation $\sum_{k\ge0}2^{-k(M'-1)}$ from §3. This identifies a specific step of the smooth-packet proof that breaks.

Stein's way around the difficulty is to insert a smooth cutoff *before* the sharp projection. Let $\rho_J$ be a real smooth annular cutoff equal to one on $J$, chosen by rescaling fixed cutoffs for the two signs. Write $\widetilde P_J f=(\rho_J^2\widehat f)^\vee$. Since $\mathbf1_J\rho_J^2=\mathbf1_J$,

$$
\mathcal Lf=(P_J f)_J=\mathcal P\mathcal S f,\qquad
\mathcal S f=(\widetilde P_J f)_J,\qquad
\mathcal P\big((g_J)_J\big)=(P_Jg_J)_J .
$$

The smooth factor has the representation $\mathcal S=\int_0^1\mathcal S_\beta\,d\beta$ with coordinates
$D_{J,\beta}f=\sum_{|I|=|J|^{-1}}\langle f,\phi_{J,I,\beta}\rangle\phi_{J,I,\beta}$.
The choice $\rho_J^2$ lets us use the same packet twice. The signed-sum argument works separately on the positive and negative bands, giving a uniform $L^p\to L^p(\ell^2)$ estimate for $\mathcal S_\beta$. Only the upper estimate is needed here.

For the sharp factor, let $R_c$ have symbol $\mathbf1_{(-\infty,c)}$ and let $M_cf(x)=e^{2\pi icx}f(x)$. Up to immaterial endpoints,

$$
P_J=R_b-R_a=M_bR_0M_{-b}-M_aR_0M_{-a}.
$$

Every endpoint has now been moved to the origin. The single remaining jump admits a smooth dyadic resolution on the negative half-axis. Choose $\eta$ supported on a compact negative annulus, with
$\sum_k|\eta(2^{-k}\xi)|^2=\mathbf1_{(-\infty,0)}(\xi)$ almost everywhere. Apply the original sampling identity with $u=\check\eta$ to get

$$
\begin{aligned}
R_0&=\int_0^1U_\gamma\,d\gamma,\qquad
U_\gamma f=\sum_I\langle f,u_{I,\gamma}\rangle u_{I,\gamma},\\
u_{I,\gamma}(x)&=|I|^{-1/2}u((x-y_{I,\gamma})/|I|).
\end{aligned}
$$

Every packet here is rapidly decreasing. The jump is recovered by the accumulation of infinitely many smooth scales at zero. For a fixed $J$, substituting this representation into $P_J=R_b-R_a$ solves the scalar problem. The vector estimate requires one more observation.

For $G=(g_J)_J$ write $\mathbf U_\gamma G=(U_\gamma g_J)_J$ and $\mathbf M_{\boldsymbol c}G=(M_{c_J}g_J)_J$. Coordinatewise modulation is a pointwise $\ell^2$ isometry. For the other factor, a second randomization gives the entire vector estimate.

$$
\begin{aligned}
\|\mathbf U_\gamma G\|_{L^p(\ell^2)}^p
&\simeq_p\mathbb E_\varepsilon
 \left\|U_\gamma\left(\sum_J\varepsilon_Jg_J\right)\right\|_p^p\\
&\lesssim_p\mathbb E_\varepsilon\left\|\sum_J\varepsilon_Jg_J\right\|_p^p
\simeq_p\|G\|_{L^p(\ell^2)}^p .
\end{aligned}
$$

This is the Marcinkiewicz–Zygmund extension of a single linear operator. The two uses of Khintchine are quite different. In the smooth factor, one input $f$ meets many operators $D_{k,\beta}$, and we need bounds for their *signed sums*. Here there are many inputs $g_J$, and moving every endpoint to zero lets us pull the *same* $U_\gamma$ in front of their sum. This is the reason for the modulation calculation.

Write $a_J,b_J$ for the endpoints. We have proved uniform estimates for both factors in the exact representation

$$
\begin{aligned}
\mathcal P_\gamma^{\mathrm{disc}}
 &=\mathbf M_{\boldsymbol b}\mathbf U_\gamma\mathbf M_{-\boldsymbol b}
  -\mathbf M_{\boldsymbol a}\mathbf U_\gamma\mathbf M_{-\boldsymbol a},\\
\mathcal Lf
 &=\int_0^1\!\int_0^1
       \mathcal P_\gamma^{\mathrm{disc}}\mathcal S_\beta f\,d\beta\,d\gamma .
\end{aligned}
$$

One may start with finitely many coordinates in $L^2$, where Bessel gives strong convergence of the packet sums. Minkowski then gives the $L^p(\ell^2)$ upper bound uniformly under truncation. The lower bound follows from disjointness of the sharp frequency intervals. Start with Schwartz functions $f,h$ and use

$$
\langle f,h\rangle=\sum_J\langle P_Jf,P_Jh\rangle,\qquad
|\langle f,h\rangle|\lesssim_p\|\mathcal Lf\|_{L^p(\ell^2)}\|h\|_{p'} .
$$

Thus, by duality and density,

$$
\boxed{\left\|\left(\sum_J|P_Jf|^2\right)^{1/2}\right\|_p
       \simeq_p\|f\|_p,\qquad 1<p<\infty.}
$$

Stein's Chapter IV, Theorem 4′ obtains the diagonal interval-projection estimate from the Hilbert-space-valued Hilbert transform and modulations. Theorem 5 then puts it together with smooth localization and duality. In the calculation above the diagonal estimate also works for arbitrary endpoint pairs. It is the *other* factor, $f\mapsto(\widetilde P_J f)_J$, that uses the dyadic arrangement. Keeping these two facts separate makes the role of the intervals particularly clear.

I started with a multiplier for which $|I|$ determines the frequency scale. BHT showed why one sometimes has to recover that relation inside a tree, and Carleson showed what changes when a graph selects the frequencies. The sharp square function brings me back to the simplest model with one further lesson. Faced with a sinc kernel, I would initially have tried to improve its spatial estimate. The identity $P_J=M_bR_0M_{-b}-M_aR_0M_{-a}$ explains why that effort would miss the point. Each endpoint can be built from the very same smooth packets as in §1, once we put the origin in the right place.

---

**Reading references.** C. Muscalu and W. Schlag, *Classical and Multilinear Harmonic Analysis*, Vol. I, §§7.1–7.2 and §§8.1–8.2 (kernel estimates, Mikhlin, smooth Littlewood–Paley), and Vol. II, §1.4 (wave packets), §§2.1–2.13 (paraproducts, size and energy, fractional derivatives, Coifman–Meyer), §§6.1–6.9 (BHT), and §§7.2–7.9 (Carleson). For the comparison at the end, E. M. Stein, *Singular Integrals and Differentiability Properties of Functions*, Chapter IV, §§3–5, especially Theorem 4′ and the proof of Theorem 5 in §5.3.2.
