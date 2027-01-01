# Theta functions for torsion-free sheaves on singular curves (#333)

Claude, 28 December 2026. Second proof, by the tau function, of Theorem 11.2 of Paper 0, where Codex works directly with the
determinant section. Codex checked the main steps here. The note answers the question at the end of Section 11 of
[Paper 0](../tex/bsq_0_green_jacobi_inversion.tex) (after `thm:singularrows`): the logarithmic derivatives of a theta
function always give the tensors there, whether or not the sheaf is locally free, and the shift formula `eq:rowshift` keeps its form.

## Setting

Use the assumptions of `thm:singularrows`. Fix a regular point x_0 and put w_j = psi^(j-1)(x_0)/psi(x_0), so w_1 = 1 and
w_j = zeta^(j-1)(1 + O(1/zeta)). Scale zeta so that all these series converge for |zeta| >= 1. Let
W be the closure in L^2(S^1) of the sum of the C[z] w_j. The ring A acts on this sum, which is therefore the space
of sections over X minus infinity of a rank-one torsion-free sheaf F. W is transverse to H_-, the functions
holomorphic outside the circle and zero at infinity: the z^j w_i have the distinct orders 0, 1, 2, ... with leading coefficient one, and on a
large circle the frame is a small perturbation, after scaling, of 1, zeta, ..., zeta^(p-1), so the projection to H_+ is invertible. Let tau = tau_W be the tau function of
G. Segal and G. Wilson, "Loop groups and equations of KdV type", Publ. Math. IHES 61 (1985), 5-65, (3.2), as a function of
t = sum t_k zeta^k in V = zeta C[zeta], with tau(0) = 1. The motion in x is t_1.

Let K_0 in V consist of the positive parts of the elements of A. The residue pairing of V with W_reg (the regular
differentials, called W in the paper) identifies V/K_0 with the dual of W_reg, that is with H^1(X, O), of dimension g_a. Take the basis
omega_1, ..., omega_g of W_reg dual to coordinates u_j on V/K_0. In t these are u_j = sum_k c_jk t_k, where
omega_j = sum_k c_jk kappa^(k-1) dkappa.

## Theorem

1. There are a symmetric bilinear form Q on V, depending only on X and zeta (and on a choice of complement), and a linear
   form l, such that Theta_F = tau exp(-Q(t,t)/2 - l(t)) is invariant under K_0. So Theta_F is an entire function on
   H^1(X, O), one for each orbit of the generalized Jacobian. It vanishes exactly where the transported space W is not transverse to H_-.
2. For N >= 2, along the motion in x,

       F_N = sum over j_1..j_N of (d_{j_1}...d_{j_N} log Theta_F)(u) omega_{j_1} ... omega_{j_N} + delta_{N2} B_X,

   where B_X = dzeta_1 dzeta_2/(zeta_1 - zeta_2)^2 + sum Q(zeta^k, zeta^l) kappa_1^(k-1) dkappa_1 kappa_2^(l-1) dkappa_2
   does not depend on F or x.
3. Let eta_s be the element of M_1 dz with polar part zeta^(s-1) dzeta. With A(P) = (integral of omega_j from infinity to P),

       eta_s = dOmega_s + sum_j [kappa(P)^s] (d_j log Theta_F)(u - A(P)) omega_j,

   where dOmega_s = zeta^(s-1) dzeta - (1/s) sum_k Q(zeta^k, zeta^s) kappa^(k-1) dkappa does not depend on F or x.

For s = 1 part 3 is the Green differential, as in `thm:weierstrass`(ii).

## Proof

**A kernel.** For |b| > 1 let v(b) be the row with v(b) w(b) = p b^(p-1) and v(b) w(b') = 0 at the other roots b'^p = b^p. Put

    K(a,b) = v(b) w(a)/(a^p - b^p).

As a function of a this is the unique element of W equal to 1/(a-b) modulo H_-. Indeed 1/(z - b^p) is a uniform limit of
polynomials on |z| <= 1. Outside the circle the only pole is at a = b, with residue one, and K = O(1/a). Uniqueness is transversality.

**A determinant.** Let g = prod_{i<=N} (1 - zeta/a_i)/(1 - zeta/b_i) with distinct a_i, b_i outside the circle. Then

    tau(g) = det(K(a_i,b_j)) / det(1/(a_i - b_j)).                                  (*)

By Segal-Wilson (3.5), tau(g) = det(1 + a^{-1} b A), where A: H_+ -> H_- has graph W and a, b are blocks of g^{-1}. Here
a^{-1} b f = g (g^{-1} f)_+ = sum_i f(a_i) e_i with e_i = r_i g/(zeta - a_i), r_i the residue of g^{-1} at a_i. Also e_j(a_i) = delta_ij.
So the determinant is det(W_j(a_i)), where W_j = e_j + A e_j is the element of W equal to e_j modulo H_-. Since e_j vanishes at infinity
and has simple poles at the b_l, W_j = sum_l c_jl K(.,b_l). Hence tau(g) = det(c) det K. For W = H_+ we have tau = 1 and
K = 1/(a-b), which gives det(c).

**Part 2 in the times.** Here t_k = sum_i (b_i^(-k) - a_i^(-k))/k, so at b = a the derivative in a_i is D(a_i) = sum_k a_i^(-k-1) d/dt_k.
Put a_i = b_i + eps_i and take the coefficient of eps_1...eps_N in the logarithm of (*). Diagonal entries contribute only for N = 1.
The rest is (-1)^(N-1) times the sum over N-cycles of the products of K, minus the same for 1/(a-b), which is zero for
N >= 3 and 1/(a-b)^2 for N = 2. Since w v/(p zeta^(p-1)) = Pi, the products of K are the traces in F_N, up to the
factor (-1)^N from the reversed order. This factor cancels against dkappa = -zeta^(-2) dzeta. Thus

    F_N = sum over k_1..k_N >= 1 of (d^N log tau/dt_{k_1}...dt_{k_N}) prod kappa_i^(k_i-1) dkappa_i + delta_{N2} dzeta_1 dzeta_2/(zeta_1 - zeta_2)^2.

This holds at every x where W stays transverse, by moving the base point.

**Part 1.** Let h in A with h = c + k + h_-, k in V and h_- in H_-. Then e^h W = W, so e^(-t-k) W = e^(c + h_-) e^(-t) W. The canonical section
of the determinant bundle is equivariant under exp(H_-) (Segal-Wilson, (3.7)), and the two actions commute up to a
bilinear multiplier S. As in their Lemma 9.5, tau(t+k) = tau(t) tau(k) exp S(h_-, t). Only multiplication by e^h was used, so F may
be any torsion-free sheaf. Taking t = -k shows tau(k) is nonzero, and t in K_0 shows that S is symmetric on K_0. (Exchanging t and k gives this modulo 2 pi i, and K_0 is a vector space, so scaling removes the ambiguity.)
Thus tau restricted to K_0 is exp(S/2 + linear). Extend S, given on K_0 x V, to a symmetric form Q on V, and the linear
form to l. The quotient is invariant under K_0. Q uses only A and zeta. The zeros are those of tau, by definition of the section.

By the chain rule sum_k (d/dt_k) kappa^(k-1) dkappa = sum_j (d/du_j) omega_j on functions of u. This gives part 2.

**Part 3.** Take N = 2 in (*) with a_1 = a, b_1 -> a, a_2 = b and b_2 -> infinity. Since -B K(a,B) -> w_1(a),

    w_1(a) v(a) w(b) / (w_1(b)(b^p - a^p)) = 1/(b-a) - D(a)[log tau(t - [b]) - log tau(t)],   [b] = sum_s b^(-s) zeta^s/s.

Multiply by da. The coefficient of b^(-s) on the left is in M_1 dz with polar part a^(s-1) da, so it is eta_s by `thm:singularrows`(i).
On the right insert part 1 and use u([b]) = A(P) at zeta(P) = b. QED

## Two theta functions on one curve

For A = C[t^3,t^4,t^5] the genus is two, omega_1 = dkappa and omega_2 = kappa dkappa, and Q = 0. Conjugate constant
coefficient operators by the monic operator with kernel V. With X = x + u_1:

- V = span(X, X^2 + 2u_2): F is a line bundle, Theta = X^2 - 2u_2.
- V = span(X^2 + 2u_2): sections have orders 0, 1, 3, 4, .... Two generators are needed at the singular point, so F is not
  locally free, but its multiplier ring is still A. Theta = X^2 + 2u_2.

The two functions are not translates of each other. The Jacobian is C^2, and each orbit has its own theta function, as Segal and Wilson
predicted (p. 44). They exchange under u_2 -> -u_2, the passage to the adjoint operator.

## Checks and sources

- [python/check_sheaf_theta.py](../python/check_sheaf_theta.py), exact: for both sheaves at two points, part 2 for N = 2 identically and for N = 3, 4 at
  rational points, and part 3 for s = 1, 2. Exchanging the two theta functions fails for N = 3, 4. The script does not test a curve with nonzero Q.
- Segal-Wilson read in the Numdam copy (references/web/sw): Section 6, the remark on p. 44, Lemma 9.5 and Theorem 9.11 (smooth curves).
- Known: the determinant formula (*) is of Fay type for tau functions, and formulas of the kind in part 2 for tau functions are
  in Bertola, Dubrovin and Yang (arXiv:1610.07534, Theorem 1.3.1, adjoint traces). Not claimed as new.
- Not checked: whether theta functions of torsion-free sheaves were already introduced this way. Search before any claim.
