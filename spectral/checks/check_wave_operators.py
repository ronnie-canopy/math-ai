"""The scattering operator for coefficients of compact support is T(H_0), T = conj(D) / D (Part II, Proposition 2.2(vi)).

Setting: H = i d^3 + (i/2)(q_1 d + d q_1) - p, with the compactly supported q_1, p of check_scattering.py, and
H_0 = i d^3, which is multiplication by k^3 in the Fourier variable. The wave operators are
W_-(H, H_0) = s-lim_{t -> -infinity} e^{itH} e^{-itH_0} and W_+ = s-lim_{t -> +infinity}, and S = W_+^* W_-. So for large t
    S g ~ e^{itH_0} e^{-2itH} e^{itH_0} g,
and the statement is that this tends to the function with Fourier transform T(k^3) g_hat(k).

Test, independent of the proof: H is discretized by the Fourier (pseudospectral) method on a circle of length 300 with
6144 points, as a Hermitian matrix, and exponentiated through its eigenvectors. The wave packets g_hat are Gaussians in
k, cut off at six widths, centered at k = 3, -3 (width 0.3, t = 2, 2.5) and k = 2.2 (width 0.25, t = 3, 3.5); all waves
travel to the right with speed 3k^2, and t is chosen so that the packets are far from the support at times -t and t but
do not wrap around the circle. The right side uses D(k^3) from the differential equation (check_scattering.jost).
Result: 3e-8, 3e-7 and 2e-6 (limited by the slow tail of the packet), against 0.45, 0.08 and 0.66 with T = 1. About
2 minutes.
"""

import numpy as np
from check_scattering import POT, jost
from scipy.linalg import eigh

LENGTH: float = 300.0
POINTS: int = 6144


def hamiltonian(x: np.ndarray, k: np.ndarray) -> np.ndarray:
    """The matrix of H in the grid basis (Fourier differentiation, Hermitian by construction)."""
    q1, _, p, _ = POT
    n = len(x)
    f = np.fft.fft(np.eye(n), axis=0)
    finv = np.fft.ifft(np.eye(n), axis=0)
    deriv = finv @ np.diag(1j * k) @ f
    h0 = finv @ np.diag(k**3) @ f
    qm = np.diag([q1(t) for t in x])
    pm = np.diag([p(t) for t in x])
    h = h0 + 0.5j * (qm @ deriv + deriv @ qm) - pm
    return 0.5 * (h + h.conj().T)


def packet(k: np.ndarray, center: float, width: float) -> np.ndarray:
    """A Gaussian in the Fourier variable, cut off at six widths, away from k = 0 (so the packet decays like a Gaussian in x)."""
    out = np.exp(-0.5 * ((k - center) / width) ** 2).astype(complex)
    out[np.abs(k - center) > 6 * width] = 0
    return out


def main() -> None:
    x = -LENGTH / 2 + LENGTH * np.arange(POINTS) / POINTS
    k = 2 * np.pi * np.fft.fftfreq(POINTS, d=LENGTH / POINTS)
    h = hamiltonian(x, k)
    w, v = eigh(h, driver="evr")
    print(f"matrix of H: size {POINTS}, Hermitian defect {np.abs(h - h.conj().T).max():.1e}")
    worst = 0.0
    for center, width, times in ((3.0, 0.3, (2.0, 2.5)), (-3.0, 0.3, (2.0, 2.5)), (2.2, 0.25, (3.0, 3.5))):
        g_hat = packet(k, center, width)
        trans = np.ones_like(g_hat)
        for j in np.nonzero(g_hat)[0]:
            d = jost(lam=float(k[j]) ** 3)[0]
            trans[j] = np.conj(d) / d
        for t in times:
            shift = np.exp(-0.5j * k * LENGTH)  # the grid starts at x = -LENGTH/2: g = sum g_hat(k) e^{ikx}
            g1 = np.fft.ifft(shift * np.exp(1j * t * k**3) * g_hat)
            g2 = v @ (np.exp(-2j * t * w) * (v.conj().T @ g1))
            sg = np.exp(1j * t * k**3) * np.fft.fft(g2) / shift
            err = np.linalg.norm(sg - trans * g_hat) / np.linalg.norm(g_hat)
            off = np.linalg.norm(sg - g_hat) / np.linalg.norm(g_hat)
            worst = max(worst, err)
            print(f"k near {center} (width {width}), t = {t}: |S g - T g| / |g| = {err:.1e}   (against T = 1: {off:.2f})")
            assert err < 1e-5 and off > 0.05
    print(f"ALL PASS (largest relative difference {worst:.1e})")


if __name__ == "__main__":
    main()
