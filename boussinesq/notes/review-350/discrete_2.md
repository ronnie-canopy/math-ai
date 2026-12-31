# Discrete II · Eighty walks and a later separating moment

[Manuscript](../../discrete_2_return_moments.tex) · [Earlier stability review](../review-338/12.md) · [Exact checks](../../spectral/checks/check_discrete_review.py) · #350

## Theorem 2.1 and Proposition 3.1

An open set of nine return moments has **two germs with twenty positive monic lifts each**. After a common shift this gives **eighty positive rate arrays**, the maximum on the generic two-germ locus. Moment ten can separate the two groups. The paper's exceptional example with equal tenth moments still has separate value.

Use the [sextic construction](discrete_1.md) with $B=b_0$. Write $Z/k=p(z+\mu-1)$ and $V=dz+e-kB$, so $p,\mu,d,e$ do not depend on $B$. Center by subtracting $BI$. In the notation of Section 2 the true invariants are
\[
 x_0=2B-1,\quad \beta=B(B-1),\quad v=\beta-p,\quad
 \ell=-p(B+\mu-1),\quad q=p(\mu-B),\quad e_{\rm centered}=e+(d-k)B.
\]
Here $p=m_2$. Let $Q(x)=J_3-(q/p)J_2-pJ_1$, with the centered moments held fixed. At the true root
\[
 Q'(x_0)/2=(2d-k)(\mu-1)^2+kp-2e(2\mu-1)+k(2\mu-1)B .
\]
For verification, differentiate $t^5 J=T(MT-A)$ with $T_x=t-(q/p)t^2-pt^3$, $A_x=T_x+pt^3$. The derivative is $(2MT-A)T_x-TA_x$. Taking the combination of coefficients at degrees $8,7,6$ gives
$(2d-k)((x_0+q/p)^2-\beta)+kp-2e_{\rm centered}(x_0+2q/p)$ after division by two. Substitution gives the affine expression. Keeping the $-kB$ in $V$ is essential.

At the limiting list $(1/3,1/3,1/3,1/3,1/3,32/33)$ the divisions give
\[
 p=783k/32,\quad \mu=48/29,\quad d=k+729k^2/8,\quad e=3645k^2/32 .
\]
Take $k=11552/11400615$. At $B=0$ the derivative vanishes. The quadratic has nonzero leading coefficient. For a short arithmetic test use $[x^2]Q=[t^8](1-(q/p)t-pt^2)(MT_x^2-T_xA_x)$, giving
$-1667207830963456/117405053028982575$.

Now split the five equal roots by the real perturbation in Discrete I, preserving the product constraint. The affine equation still uniquely sets $B$ because $k(2\mu-1)\ne0$. This gives a genuine double quadratic root with six *simple* sextic roots and all strict positivity tests. Fix those roots and move $B$ slightly. The true root stays real and becomes simple, so the second root is distinct, real and arbitrarily close. All reconstructed invariants vary continuously at this pair of roots, since $p\ne0$. Each candidate therefore has twenty positive lifts. The germs are different since the germ recovers the Bloch polynomial and their centered $u$ differ.

Finally vary $m_9$ slightly keeping the lower moments fixed. The quadratic stays fixed and each $W$ has slope $1/3$. In the tenth-moment equation the left side has coefficient $2x$ on $m_9$ in addition to $m_{10}$, and the right side has slope $-x$. Thus the predicted tenth moments have distinct slopes $-3x$. Avoid their single coincidence. Strict inequalities give openness in the data, including arbitrary small shifts of $m_1$. Choose a further common shift above both Perron values at one. The two multipliers per positive lift and reversibility give the stated walk count. This argument supplies the generic witness for Theorem 2.1 independently of the exceptional example.

**Reproducible witness.** The checker also uses five roots $1/3+j/100$ for $-2\le j\le2$, the sixth from the product constraint, $k=1/1000$ and $B$ equal to the affine derivative's zero plus $10^{-18}$. For each recovered candidate it restores the original coordinate and brackets all six roots and the two endpoints by rational intervals of radius $\epsilon=10^{-4}$ about the starting values. Normalizing the two endpoints to zero and one moves each bracketed root from its listed value by at most $2\epsilon/(1-2\epsilon)<4\epsilon$, by comparing to the affine interpolation of the endpoints. The sign test uses lower bounds on the three odds and an upper bound on the sum. The two tenth moments differ by exact rational comparison. This illustrates the existence proof above.

## Proposition 4.1 · Raise the real and complex uniform lower bound to 14

Set $T=A=1$, $D=d$, $k=2d$, $W=1$ for $d=2,3$. Both sets of invariants are realized even by real monic operators. Indeed
$H=4d^2-dz^5+z^6/(2d)$
is positive at zero and at positive infinity but negative at $z=3$. Its derivative is $z^4(3z/d-5d)$, so it has exactly two distinct simple real roots and two conjugate pairs. Adjoin either real root to the same conjugate pair. At least one of these triples has nonzero sum of reciprocals since the real roots differ. Its monic cubic has nonconstant remainder modulo $z^2$. The complementary cubic does too since the product is constant and nonzero modulo $z^2$. The explicit split inverse only needs these two slopes for existence.

Take the constant Laurent coefficient of
\[
 \frac{1-2dt^2/w}{1-t^3w-dt^2/w-t^3/w^2}.
\]
A term with $a$ single and $b$ double backward factors, counting any numerator factor, needs $a+2b$ forward ones. Its degree is $5a+9b$. For $b=0,a>0$ the coefficient vanishes by $\binom{2a}a=2\binom{2a-1}a$. The $(0,1)$ term gives $3t^9$. The $(1,1)$ term gives $(20-2\cdot4)dt^{14}$. Thus
\[
 M=1+3t^9+12dt^{14}+O(t^{15}).
\]
The two series agree through thirteen and differ at fourteen. Consequently the uniform interval is **14 to 43 for real and complex monic operators**. These examples have $m_2-m_1^2=0$, impossible for the strictly positive walks in Section 1. Their interval remains 11 to 43.

## Other checks

The determinant $m_2-m_1^2$ in the two-site inverse is positive from the two opposite unit-step paths. The two-site and one-site lower bounds address different experiments. The resultant estimate in Section 4 gives $54-(N+2)-4-6=42-N$, so the upper cutoff survives the degenerate pencil. In Section 5 the equal-drift restriction is essential for the stronger uniform sum estimate in the earlier review.
