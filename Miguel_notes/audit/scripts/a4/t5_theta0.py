"""theta=0 <r> under different processing choices, to locate 0.334 / 0.386 / 0.411."""
import numpy as np
from walk import *

def r_of(ph):
    ph = np.sort(ph); s = np.diff(ph); a, b = s[:-1], s[1:]
    mx = np.maximum(a, b); ok = mx > 1e-12
    return (np.minimum(a, b)[ok] / mx[ok])

for (Nx, Ny) in [(19, 13), (31, 23)]:
    U, Sm, Cf, Px, Py, R = walk(Nx, Ny, CG(0.0))
    # parity sectors of Px, Py (commuting involutions)
    D = U.shape[0]
    res = {}
    # joint eigenbasis of Px,Py via projector ranges
    for px in (1, -1):
        for py in (1, -1):
            P = 0.25 * (np.eye(D) + px * Px) @ (np.eye(D) + py * Py)
            w, v = np.linalg.eigh(P)
            B = v[:, w > 0.5]
            ev = np.linalg.eigvals(B.T @ U @ B)
            res[(px, py)] = ev
    rr = np.concatenate([r_of(window(ev)) for ev in res.values()])
    print(f"{Nx}x{Ny} theta=0, (Px,Py)-resolved, (0,pi): <r>={rr.mean():.3f} n={len(rr)}")
    # analytic phi_mn spectrum (dispersive), per R sector: m+n parity
    ph_all = []
    for par in (0, 1):
        phs = []
        for m in range(0, Nx):
            for n in range(0, Ny):
                if m == 0 and n == 0: continue
                if (m + n) % 2 != par: continue
                c = -0.5 * (np.cos(np.pi * m / Nx) + np.cos(np.pi * n / Ny))
                phs.append(np.arccos(c))
        phs = np.array(phs); ph_all.append(phs)
        print(f"   analytic phi_mn, R-parity {par}: <r>={r_of(phs).mean():.3f} n={len(phs)-2}")
    rr = np.concatenate([r_of(p) for p in ph_all])
    print(f"   analytic pooled over R: {rr.mean():.3f};  all (m,n) unresolved: {r_of(np.concatenate(ph_all)).mean():.3f}")
    # full-circle analysis (both phi and -phi) in R sectors, which double-counts
    _, _, _, Rp = perms(Nx, Ny)
    rr = []
    for sg in (1, -1):
        B = sector_basis(Rp, sg)
        ev = np.linalg.eigvals(B.T @ U @ B)
        ph = -np.angle(ev)
        ph = ph[(np.abs(ph) > 1e-7) & (np.abs(np.abs(ph) - np.pi) > 1e-7)]
        rr.append(r_of(ph))
    rr = np.concatenate(rr)
    print(f"   R-resolved full circle (pairs +-phi, flat removed): {rr.mean():.3f}")
