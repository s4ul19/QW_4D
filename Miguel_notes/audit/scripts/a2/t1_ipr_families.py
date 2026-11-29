import numpy as np, sys
sys.path.insert(0, __file__.rsplit('\\', 1)[0] if '\\' in __file__ else '.')
from walk import *

def sums(L):
    out = []
    for m in range(0, L):
        f, g = f_env(m, L), g_env(m, L)
        out.append((m, L*np.sum(f**4), L*np.sum(g**4), L*np.sum(f**2*g**2), np.ptp(f**2+g**2) if m > 0 else np.nan))
    return out

print("== L*sum f^4, L*sum g^4, L*sum f^2g^2 (expect 1.5,1.5,0.5 generic; 1,1,1 at m=L/2; 1,0,0 at m=0)")
for L in (7, 8):
    for r in sums(L):
        print(L, r[0], np.round(r[1:4], 12), 'ptp(f2+g2)=', r[4])

def classify(m, n, Nx, Ny):
    tx = 'z' if m == 0 else ('h' if 2*m == Nx else 'g')
    ty = 'z' if n == 0 else ('h' if 2*n == Ny else 'g')
    return tx + ty

def predicted(m, n, Nx, Ny):
    cx, cy = np.cos(np.pi*m/Nx), np.cos(np.pi*n/Ny)
    cphi = -0.5*(cx+cy); a = abs(cphi)
    k = classify(m, n, Nx, Ny)
    if k == 'gg':
        return nipr_closed(m, n, Nx, Ny), 'closed'
    if k in ('zg', 'gz'):
        return 1.5 - 2*a/(1+a)**2, 'axial'
    if k in ('hg', 'gh'):
        wd = (1-4*cphi**2)/(4*(1-cphi**2))
        return 1.5 - 2*wd*(1-wd), 'nyquist'
    return None, k

for Nx, Ny in [(9, 7), (19, 13), (20, 15), (8, 6), (10, 10), (6, 4), (12, 8)]:
    U = walk(Nx, Ny)
    worst = {}
    special = []
    for m in range(Nx):
        for n in range(Ny):
            if m == 0 and n == 0:
                continue
            for sgn in (+1, -1):
                v, phi = disp_state(m, n, Nx, Ny, sgn)
                res = np.linalg.norm(U @ v - np.exp(1j*phi) * v)
                nrm = abs(np.linalg.norm(v) - 1)
                val = nipr(v, Nx, Ny)
                pred, kind = predicted(m, n, Nx, Ny)
                if pred is None:
                    special.append((m, n, sgn, round(phi/np.pi, 4), round(val, 10), kind))
                    err = 0
                else:
                    err = abs(val - pred)
                key = kind
                worst[key] = max(worst.get(key, 0), err, res, nrm)
    print(f"{Nx}x{Ny}: max(|IPR-formula|, residual, norm err) per family:", {k: f"{v:.1e}" for k, v in worst.items()})
    for s in special:
        if s[2] == 1:
            print("   non-covered family (m,n,sign,phi/pi,N*IPR,type):", s)
