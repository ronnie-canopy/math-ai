import Mathlib

/-! Algebra after Laurent expansion and the addition formula in notes/two-pole-energy.md. -/
namespace Boussinesq.TwoPole

/-- The residue equals the proposed energy at either pole. -/
theorem energy (x d k p P Q w T : ℂ)
    (hp : p = k + d^2) (hP : P = k + x^2) (hT : w + Q = 2*(p-P)*T) :
    let l := (x^2-P)/2 - (x+d)*(x+T);
    let m := (x^3-3*x*P+Q)/6 - (x+d)*(x^2+2*x*T+2*p+P)/2;
    -3*m + 3*d*l + 3*w/2 - 3*d*p = 4*x^3 + 6*k*x - 2*Q := by
  dsimp only
  subst p P
  linear_combination (3/2 : ℂ) * hT

/-- Constant scalar integral in the fourth-order commutator. -/
theorem scalarIntegral (u v k p g t : ℂ) :
    let q := 3*(k-u-v);
    let q₂ := -3*(6*u^2+6*v^2-g);
    let q₄ := -3*(120*(u^3+v^3)-18*g*(u+v)-24*t);
    let uv := 2*p*(u-v)^2 - 2*u*v*(u+v) + g*(u+v)/2 + t;
    let sq := 9*(4*u^3+4*v^3-g*(u+v)-2*t+2*uv);
    -q₄/18 - q*q₂/3 - sq/6 - 4*q^3/27 + 6*(p-k)*(u-v)^2 + k*q₂/3 +
      2*k*q^2/3 = 2*k^3-2*g*k-4*t := by
  dsimp only
  ring

end Boussinesq.TwoPole
