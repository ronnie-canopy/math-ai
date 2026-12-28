"""Paper VIII #338. Free continuous spectrum, Fourier restriction to a box."""
import numpy as np
from numpy.polynomial.legendre import leggauss

u, weights = leggauss(48)
for length in (1, 2, 4):
    for h in (0.5, 0.1, 0.01, 0.001):
        delta = 2*h**3
        x, k = length*(u+1)/2, h*u
        mat = np.exp(1j*np.outer(x, k))*np.sqrt(
            np.outer(weights, weights)*length*h/(4*np.pi))
        pos = (1-k**2)*np.sqrt(weights)
        pos /= np.linalg.norm(pos)
        main = mat@pos
        residual = np.linalg.norm(mat-np.outer(main, pos))**2
        assert np.linalg.norm(main) <= 1
        assert abs(residual+np.linalg.norm(main)**2-length*h/np.pi) < 1e-13
        assert residual <= length*np.exp(2*length)*(np.sqrt(delta)+np.sqrt(length)*delta/2)**2
        if h == 0.001:
            assert abs(residual/(length**3*h**3/(9*np.pi))-1) < 1e-5
print("12 free spectral windows passed")
