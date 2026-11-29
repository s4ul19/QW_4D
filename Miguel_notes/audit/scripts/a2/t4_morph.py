import numpy as np
from walk import *
from t2_degeneracy import groups

# accounting of the 12 zero gaps on 20x15 by mechanism
from math import gcd
def account(Nx, Ny):
    g = gcd(Nx, Ny); px, py = Nx//g, Ny//g
    text_pairs = set()
    for k in range(1, g):
        for l in range(k+1, g):
            text_pairs.add(frozenset([(k*px, l*py), (l*px, k*py)]))
    tot = 0; text = 0
    for gp in groups(Nx, Ny):
        by = {}
        for _, m, n in gp:
            by.setdefault(((-1)**m, (-1)**n), []).append((m, n))
        for par, lst in by.items():
            tot += len(lst)-1
            if len(lst) == 2 and frozenset(lst) in text_pairs:
                text += 1
            elif len(lst) > 2:
                # count text pairs contained
                for p in text_pairs:
                    if p <= set(lst):
                        text += 1
    return tot, text
for r in [(20, 15), (40, 35)]:
    print(r, "zero gaps (0,pi) total, explained by text's interior swap pairs:", account(*r))

Nx, Ny = 19, 13; N = Nx*Ny
U = walk(Nx, Ny)

def scp(v):
    psi = v.reshape(N, 4)
    rho = psi.T @ psi.conj()
    w = np.linalg.eigvalsh(rho); w = w[w > 1e-14]
    return float(-np.sum(w*np.log2(w)))

def report(name, v, lam=None):
    v = v/np.linalg.norm(v)
    P = siteprob(v, Nx, Ny)
    ev = np.vdot(v, U@v)
    res = np.linalg.norm(U@v - ev*v)
    print(f"{name:34s} phi/pi={np.angle(ev)/np.pi:+.4f} res={res:.1e} support={np.sum(P>1e-14):3d} "
          f"N*IPR={N*np.sum(P**2):8.4f} N*Pmax={N*P.max():7.3f} Pmin/Pmax={P.min()/P.max():.4f} S_cp={scp(v):.4f}")
    return v

def cage(x0, y0, sgn=(1, 1, 1, 1)):
    v = np.zeros(4*N)
    for (xx, yy, d1, d2), s in zip([(x0, y0, 1, 3), (x0+1, y0, 0, 3), (x0, y0+1, 1, 2), (x0+1, y0+1, 0, 2)], sgn):
        v[idx(xx, yy, d1, Ny)] = s; v[idx(xx, yy, d2, Ny)] = s
    return v
va = np.zeros(4*N); va[idx(1, 1, 0, Ny)] = 1; va[idx(1, 1, 2, Ny)] = 1
va = report("(a) corner (1,1)", va)
vb = report("(b) plaquette {9,10}x{6,7} +", cage(9, 6))
vc = report("(c) flat psi_22^(+1)", flat_state(2, 2, Nx, Ny, +1))
print("   overlaps |<a|c>|, |<b|c>|, |<a|b>| =", abs(np.vdot(va, vc)), abs(np.vdot(vb, vc)), abs(np.vdot(va, vb)))
for (m, n, lbl) in [(13, 0, "(d) axial"), (6, 4, "(e) isotropic"), (18, 1, "(f) saddle")]:
    v, phi = disp_state(m, n, Nx, Ny)
    report(f"{lbl} psi_{m},{n}^+", v)
    cx, cy = np.cos(np.pi*m/Nx), np.cos(np.pi*n/Ny); s2 = np.sin(phi)**2
    print(f"   delta={(cx-cy)/2:+.4f} w_ab={(1-cx*cy)/(2*s2):.4f} w_c={(1-cx**2)/(4*s2):.4f} w_d={(1-cy**2)/(4*s2):.4f}")
    if m == 18:
        P = siteprob(v, Nx, Ny)
        i = np.unravel_index(np.argmax(P), P.shape); print("   argmax site (1-based):", i[0]+1, i[1]+1, " row y=7 max P*N:", N*P[:, 6].max(), " edge x=1 max P*N:", N*P[0, :].max())

print("-- atlas")
vt = np.zeros(4*N); vt[idx(19, 13, 1, Ny)] = 1; vt[idx(19, 13, 3, Ny)] = 1
report("01 corner (19,13)", vt)
vw = np.zeros(4*N); vw[idx(9, 1, 1, Ny)] = 1; vw[idx(9, 1, 2, Ny)] = 1; vw[idx(10, 1, 0, Ny)] = 1; vw[idx(10, 1, 2, Ny)] = 1
report("02 wall {9,10}x{1}", vw)
report("03 plaquette {5,6}x{8,9} -", cage(5, 8, (1, -1, -1, 1)))
report("04 flat psi_43^(-1)", flat_state(4, 3, Nx, Ny, -1))
for m, n in [(6, 0), (16, 0), (0, 9), (9, 1), (1, 1), (3, 2), (9, 6), (15, 10), (1, 12), (18, 2), (2, 12), (17, 3)]:
    v, phi = disp_state(m, n, Nx, Ny)
    cx, cy = np.cos(np.pi*m/Nx), np.cos(np.pi*n/Ny)
    report(f"   ({m},{n}) delta={(cx-cy)/2:+.3f}", v)
