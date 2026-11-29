"""Where does the small-theta jump of <r> come from? Sub-window analysis, 31x23 and 19x13."""
import numpy as np
from walk import *

def rlist(ph):
    ph = np.sort(ph); s = np.diff(ph); a, b = s[:-1], s[1:]
    mx = np.maximum(a, b); ok = mx > 1e-12
    return np.minimum(a, b)[ok] / mx[ok], ph[1:-1][ok]

for (Nx, Ny) in [(31, 23), (20, 15)]:
    _, _, _, Rp = perms(Nx, Ny)
    for th in [np.pi / 32, np.pi / 16, np.pi / 4]:
        U = walk(Nx, Ny, CG(th))[0]
        rs, cs = [], []
        tiny = 0
        for sg in (1, -1):
            B = sector_basis(Rp, sg)
            ev = np.linalg.eigvals(B.T @ U @ B)
            ph = window(ev)
            s = np.diff(np.sort(ph)); tiny += np.sum(s < 1e-9)
            r, c = rlist(ph); rs.append(r); cs.append(c)
        r = np.concatenate(rs); c = np.concatenate(cs)
        bins = [(0, 0.15), (0.15, 0.5), (0.5, np.pi - 0.5), (np.pi - 0.5, np.pi - 0.15), (np.pi - 0.15, np.pi)]
        txt = "; ".join(f"[{a:.2f},{b:.2f}]: {r[(c>=a)&(c<b)].mean():.3f} (n={np.sum((c>=a)&(c<b))})" for a, b in bins)
        print(f"{Nx}x{Ny} th/pi={th/np.pi:.4f} all={r.mean():.3f}  exact-zero spacings={tiny} | {txt}")
