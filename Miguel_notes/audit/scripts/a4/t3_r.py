import sys, time
import numpy as np
from walk import *

def sector_spectra(Nx, Ny, th):
    U, Sm, Cf, Px, Py, R = walk(Nx, Ny, CG(th))
    _, _, _, Rp = perms(Nx, Ny)
    out = {}
    for sg in (1, -1):
        B = sector_basis(Rp, sg)
        Us = B.T @ U @ B
        out[sg] = np.linalg.eigvals(Us)
    return out, U

def count_near(ev, lam, tol=1e-8):
    return int(np.sum(np.abs(ev - lam) < tol))

sizes = [tuple(map(int, s.split('x'))) for s in sys.argv[1].split(',')]
thetas = [eval(t) for t in sys.argv[2].split(',')]
for (Nx, Ny) in sizes:
    for th in thetas:
        t0 = time.time()
        sp, U = sector_spectra(Nx, Ny, th)
        res = []
        tot_r = []
        for sg in (1, -1):
            ev = sp[sg]
            ph = window(ev)
            m, e, n = rstats(ph)
            res.append((sg, m, e, n, count_near(ev, 1), count_near(ev, -1),
                        count_near(ev, np.exp(-1j * th)), count_near(ev, np.exp(1j * th))))
            phs = np.sort(ph); s = np.diff(phs); a, b = s[:-1], s[1:]
            tot_r.append(np.minimum(a, b) / np.maximum(a, b))
        allr = np.concatenate(tot_r)
        # unresolved (no R) for comparison
        evall = np.concatenate([sp[1], sp[-1]])
        mu, eu, nu = rstats(window(evall))
        print(f"{Nx}x{Ny} th/pi={th/np.pi:.4f}: pooled <r>={allr.mean():.3f}+-{allr.std()/np.sqrt(len(allr)):.3f} (n={len(allr)}); "
              + "; ".join(f"R={sg:+d}: {m:.3f}+-{e:.3f} n={n} mult(+1,-1,e^-ith,e^ith)=({a},{b},{c},{d})" for sg, m, e, n, a, b, c, d in res)
              + f" | R-unresolved <r>={mu:.3f}  [{time.time()-t0:.0f}s]", flush=True)
