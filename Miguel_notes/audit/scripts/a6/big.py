import numpy as np, time
from walk import *
from bell2 import quartet_fraction, conj_fraction
def rstats(ph):
    ph = np.sort(ph); g = np.diff(ph); g[g < 1e-9] = 0
    num = np.minimum(g[:-1], g[1:]); den = np.maximum(g[:-1], g[1:]); ok = den > 0
    return (num[ok]/den[ok]).mean(), int((g == 0).sum())
t0 = time.time()
for nm, C, Nx, Ny in [("BII(0)", BII, 31, 23), ("BII(pi)", BII @ J, 31, 23), ("BII(0.5pi)", BIIt(np.pi/2), 31, 23), ("BII", BII, 40, 35)]:
    U = walk(C, Nx, Ny)
    ev = np.angle(np.linalg.eigvals(U))
    z = np.exp(1j*ev)
    q = quartet_fraction(ev); c = conj_fraction(ev)
    half = ev[(ev > 1e-7) & (ev < np.pi - 1e-7)]
    r, zg = rstats(half)
    print(f"{nm} {Nx}x{Ny}: n(+1)={np.sum(abs(z-1)<1e-8)} n(-1)={np.sum(abs(z+1)<1e-8)} in(0,pi)={len(half)} quartets {q.sum()} ({q.mean():.4f}) conj {c.mean():.3f} half-circle <r>={r:.4f} zero gaps {zg}  [{time.time()-t0:.0f}s]", flush=True)
