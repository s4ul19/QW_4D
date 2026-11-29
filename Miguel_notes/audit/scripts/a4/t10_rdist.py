import numpy as np
from walk import *

def surmise_cdf(x, beta=1):
    # P(rt) for rt in [0,1] = 2 * Z^-1 (r+r^2)^b/(1+r+r^2)^(1+3b/2)
    r = np.linspace(0, 1, 20001)
    Zb = 8 / 27 if beta == 1 else 4 * np.pi / (81 * np.sqrt(3))
    p = 2 * (r + r * r) ** beta / (1 + r + r * r) ** (1 + 1.5 * beta) / Zb
    c = np.cumsum(p) * (r[1] - r[0])
    return np.interp(x, r, c)

def poisson_cdf(x):
    return 2 * x / (1 + x)  # P(rt<x) for Poisson: 1 - 2/(1+x) +1 ... = 2x/(1+x)

for (Nx, Ny, th) in [(41, 29, np.pi / 3), (41, 29, 0.45 * np.pi), (31, 23, np.pi / 3)]:
    _, _, _, Rp = perms(Nx, Ny)
    U = walk(Nx, Ny, CG(th))[0]
    rs = []
    for sg in (1, -1):
        B = sector_basis(Rp, sg)
        ph = np.sort(window(np.linalg.eigvals(B.T @ U @ B)))
        s = np.diff(ph); a, b = s[:-1], s[1:]
        rs.append(np.minimum(a, b) / np.maximum(a, b))
    r = np.concatenate(rs)
    xs = [0.05, 0.1, 0.25, 0.5]
    print(f"{Nx}x{Ny} th/pi={th/np.pi:.3f} <r>={r.mean():.4f} n={len(r)}  lag-1 corr={np.corrcoef(r[:-1], r[1:])[0,1]:.3f}")
    print("   F(x) data   :", [round(np.mean(r < x), 4) for x in xs])
    print("   GOE surmise :", [round(float(surmise_cdf(x)), 4) for x in xs])
    print("   Poisson     :", [round(poisson_cdf(x), 4) for x in xs])
