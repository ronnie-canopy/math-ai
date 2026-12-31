# From odd zeta values on an interval to limiting trace profiles

Prepared for Lotfi Hermi · 25 December 2026 · Candidate extension for review

The starting point is Ashbaugh, Gesztesy, Hermi, Kirsten, Littlejohn and Tossounian, [Trace formulas applied to the Riemann zeta-function](https://arxiv.org/pdf/1812.00459), Theorems 2.8 and 2.9. The proposed extension uses [the counting bound and zeta limit, page 3](../papers/heat-trace-bound.pdf#page=3). The elementary integral identities below provide the link. The substantive candidate conclusion is convergence of the normalized integrands for all sequences attaining the optimal exponential rate.

## Recovering the interval formulas

Write $L$ for the Dirichlet Laplacian on a finite-volume open set in dimension $d$ and $Z(s)=\sum_j\lambda_j^{-s}$. For an integer $n\ge0$ with $2n+1>d$, put $s=n+1/2$. For $1\le m\le n+1$ integral, define
$$
 K_m(x)=\operatorname{Tr}\big[L^{-(n+1-m)}(L+x^2)^{-m}\big],
 \qquad c_m=\frac{2\Gamma(m)}{\sqrt\pi\,\Gamma(m-1/2)}.
$$
Then
$$Z(s)=c_m\int_0^\infty K_m(x)\,dx.$$
Indeed $x=\sqrt{\lambda_j}t$ gives the beta integral term by term. Tonelli applies and the heat bound gives finiteness. Every integrand is positive. Each is maximized at fixed volume by a ball since each scalar factor is a Laplace transform of a positive measure, and so is their product. Apply Luttinger's heat trace inequality. This argument makes no assertion of uniqueness.

On the unit interval, $\lambda_j=\pi^2j^2$ and $Z(s)=\pi^{-2s}\zeta(2s)$. At $m=n+1$ one obtains the differentiated resolvent in Theorem 2.8 after $t=x^2$. At $m=1$ expand the partial fractions of $\coth x$ by finite geometric division. With $\coth_n$ the Laurent polynomial through degree $2n-1$,
$$
 \coth x-\coth_n x=2(-1)^n x^{2n+1}K_1(x).
$$
This is Theorem 2.9 at odd integers. In particular for $n=1$,
$$
 \zeta(3)=\pi^2\int_0^\infty
 \frac{x^{-1}+x/3-\coth x}{x^3}\,dx .
$$
The value of this recovery is that the cancellation in the numerator is exactly a positive spectral trace. Do not subtract divergent traces individually when passing to higher dimensions.

## A proposed limit theorem

Let $d\to\infty$, $|\Omega_d|=1$, $q_d=(n_d+1/2)/d\to q>1/2$. Define
$$
 h(a)=(1+a)\log(1+a)-a\log a,\quad E(a)=2\pi e(a+1/2)^2,
 \quad u\coth u=2q,\quad a_q=(e^{2u}-1)^{-1},\quad E_q=E(a_q).
$$
Assume
$$
 \left(\sum_j(d/\lambda_j)^{q_dd}\right)^{1/d}\to M_q=e^{h(a_q)}E_q^{-q}.
$$
This holds for the unit-volume balls. No rate of convergence is required. Choose any allowed integers $m=m_d$. Rescale the integrand to a probability density on $x\ge0$ by
$$
 f_d(x)=\frac{c_m\sqrt{d/m}}{Z(n_d+1/2)}K_m(\sqrt{d/m}\,x).
$$
Then $f_d$ converges in $L^1$ and pointwise in each of these regimes.

* If $m$ stays fixed the limit is
$$\frac{c_m}{\sqrt{mE_q}}\left(1+\frac{x^2}{mE_q}\right)^{-m}.$$
In particular the subtracted resolvent gives the half-Cauchy density with scale $\sqrt{E_q}$.
* If $m_d\to\infty$ the limit is
$$\frac{2}{\sqrt{\pi E_q}}\exp(-x^2/E_q).$$
This includes the differentiated resolvent $m_d=n_d+1$.

Thus two formulas for the same trace have different limiting shapes. The distinction persists for all domains reaching the optimal exponential rate, even if their geometry is unknown.

## Proof

Put $X_j=\lambda_j/d$, $S_d(v)=\sum_j X_j^{-dv}$. The counting proof on page 3 gives $\limsup S_d(v_d)^{1/d}\le M_v$ whenever $v_d\to v>1/2$. Indeed the remaining integral after factoring out $M_{v_d}^{d-1}$ is uniformly bounded on compact subintervals of $(1/2,\infty)$ since $A(x)=O(\sqrt{x})$ and $x\ge E(0)>0$. The ball lower bound uses the fixed level $dE_v$, so it too survives $v_d\to v$.

Choose $j$ with probabilities $X_j^{-dq_d}/S_d(q_d)$. Under this law $X_j$ concentrates exponentially at $E_q$. To see this, write $F(v)=\log M_v$. Differentiating at the unique interior maximum gives $F'(q)=-\log E_q$. For $R>E_q$ and $0<t<q-1/2$,
$$
 \limsup d^{-1}\log\Pr(X_j\ge R)
 \le F(q-t)-F(q)-t\log R<0
$$
for small enough $t$, by bounding the probability by $R^{-dt}S_d(q_d-t)/S_d(q_d)$. For $0<R<E_q$ use $F(q+t)-F(q)+t\log R$ instead.

Now $f_d(x)$ is exactly the expectation of
$$\frac{c_m}{\sqrt{mX_j}}\left(1+\frac{x^2}{mX_j}\right)^{-m}.$$
For each fixed $x$ the integrand is bounded uniformly since $X_j\ge E(0)$ and $c_m/\sqrt m\to2/\sqrt\pi$ by Stirling. It converges uniformly on compact positive energy intervals to the indicated function of energy when $m\to\infty$. Concentration proves the pointwise limits. All densities and both limits have mass one, so Scheffé's lemma gives $L^1$ convergence.

## Scope

This is an extension in spectral geometry, conditional on the counting argument in the heat draft. It supplies no new evaluation, irrationality proof or arithmetic relation for any fixed odd Riemann zeta value. The beta integral and concentration by exponential tilting are standard tools. Priority for the combined statement remains unverified.
