"""(1) numerical eig on 19x13: compare S_cp,S_x,S_y of numerical eigenvectors with closed forms.
(2) 20x15: degenerate dispersive eigenspaces; range of S_cp, S_x over each degenerate subspace
    (random sampling + simple gradient-free maximization); compare with the figure data max."""
import numpy as np
from walk import *
from check_disp import analytic_psi

rng = np.random.default_rng(1)

def disp_list(Nx, Ny):
    out = []
    for m in range(Nx):
        for n in range(Ny):
            if (m, n) != (0, 0):
                out.append((m, n, -0.5 * (np.cos(np.pi * m / Nx) + np.cos(np.pi * n / Ny))))
    return out

# (1) numerical on 19x13
Nx, Ny = 19, 13
U = walk(Nx, Ny)
ev, V = np.linalg.eig(U)
ph = np.angle(ev)
L = disp_list(Nx, Ny)
an = {}
for m, n, c in L:
    wab, wc, wd, phi = weights(m, n, Nx, Ny)
    an[round(phi, 8)] = (Hshannon([wab, wc, wd]), h2(wc), h2(wd))
    an[round(-phi, 8)] = an[round(phi, 8)]
errs = []
mx = [0, 0, 0]
cnt = 0
for k in range(len(ev)):
    if abs(abs(ph[k]) - np.pi) < 1e-7 or abs(ph[k]) < 1e-7:
        continue
    cnt += 1
    scp, sx_, sy_, _ = entropies(V[:, k], Nx, Ny)
    key = min(an.keys(), key=lambda q: abs(q - ph[k]))
    a = an[key]
    errs.append(max(abs(scp - a[0]), abs(sx_ - a[1]), abs(sy_ - a[2])))
    mx = [max(mx[0], scp), max(mx[1], sx_), max(mx[2], sy_)]
print(f"19x13 numerical: #disp={cnt} max|S_num - S_formula|={max(errs):.2e}  max S_cp={mx[0]:.4f} max S_x={mx[1]:.4f} max S_y={mx[2]:.4f}")
# minimal gap between distinct dispersive phases
phs = np.sort([np.arccos(c) for _, _, c in L])
print("19x13 min spacing of analytic phases in (0,pi):", np.min(np.diff(phs)))

# (2) 20x15
Nx, Ny = 20, 15
groups = {}
for m, n, c in disp_list(Nx, Ny):
    groups.setdefault(round(c, 10), []).append((m, n))
degs = [g for g in groups.values() if len(g) > 1]
print(f"20x15: {len(degs)} degenerate phase values; multiplicities:", sorted([len(g) for g in degs]))
def parity(mn):
    return (mn[0] % 2, mn[1] % 2)
overall_max = 0
overall_max_sx = 0
for g in degs:
    # basis of the degenerate eigenspace for +phi
    vs = np.array([analytic_psi(m, n, Nx, Ny, +1)[0] for (m, n) in g]).T
    best = 0
    bestsx = 0
    for t in range(4000):
        z = rng.normal(size=len(g)) + 1j * rng.normal(size=len(g))
        v = vs @ z
        scp, sx_, sy_, _ = entropies(v, Nx, Ny)
        best = max(best, scp)
        bestsx = max(bestsx, sx_, sy_)
    # same-sector subspaces only (what D2-resolved numerics can mix)
    secs = {}
    for mn in g:
        secs.setdefault(parity(mn), []).append(mn)
    sec_best = 0
    for sg in secs.values():
        if len(sg) < 2:
            continue
        vs2 = np.array([analytic_psi(m, n, Nx, Ny, +1)[0] for (m, n) in sg]).T
        for t in range(3000):
            z = rng.normal(size=len(sg)) + 1j * rng.normal(size=len(sg))
            sec_best = max(sec_best, entropies(vs2 @ z, Nx, Ny)[0])
    indiv = [Hshannon(weights(m, n, Nx, Ny)[:3]) for (m, n) in g]
    overall_max = max(overall_max, best)
    overall_max_sx = max(overall_max_sx, bestsx)
    print(f"  {g}: phi/pi={np.arccos(-0.5*(np.cos(np.pi*g[0][0]/Nx)+np.cos(np.pi*g[0][1]/Ny)))/np.pi:.4f} "
          f"S_cp(resolved)={np.round(indiv,3)}  sup S_cp over full degen. space~{best:.3f}; within one D2 sector~{sec_best:.3f}; sup max(Sx,Sy)~{bestsx:.3f}")
print("20x15 overall sampled sup S_cp:", overall_max, " sup S_x/S_y:", overall_max_sx)
dat = np.loadtxt(r"C:\Users\Miguel\Documents\GitHub\QW_4D\Miguel_notes\Figures\m2_ent_20x15_disp.dat", skiprows=1)
print("figure data 20x15: max scp =", dat[:, 1].max(), " #cat2 =", int(np.sum(dat[:, 5] == 2)), " max scp cat2:", dat[dat[:, 5] == 2, 1].max(), " max sx:", dat[:,2].max())
dat2 = np.loadtxt(r"C:\Users\Miguel\Documents\GitHub\QW_4D\Miguel_notes\Figures\m2_ent_19x13_disp.dat", skiprows=1)
print("figure data 19x13: max scp =", dat2[:, 1].max(), "min scp=", dat2[:,1].min(), " max sx =", dat2[:, 2].max(), " max sy =", dat2[:, 3].max(), "rows", len(dat2))
