"""31x23: flat-band multiplicities, D2-sector counts, accidental degeneracies, DOS vs continuum."""
import numpy as np
from walk import *

Nx, Ny = 31, 23
N = Nx * Ny
Dm = 4 * N
U = walk(Nx, Ny)
# mirror operators P_x, P_y (sigma_x swaps R,L ; sigma_y swaps U,D)
sx_map = [1, 0, 2, 3]
sy_map = [0, 1, 3, 2]
Px = np.zeros((Dm, Dm)); Py = np.zeros((Dm, Dm))
for x in range(1, Nx + 1):
    for y in range(1, Ny + 1):
        for c in range(4):
            Px[idx(Nx + 1 - x, y, sx_map[c], Nx, Ny), idx(x, y, c, Nx, Ny)] = 1
            Py[idx(x, Ny + 1 - y, sy_map[c], Nx, Ny), idx(x, y, c, Nx, Ny)] = 1
print("[U,Px]=", np.abs(U @ Px - Px @ U).max(), " [U,Py]=", np.abs(U @ Py - Py @ U).max())

ev = np.linalg.eigvals(U)
ph = np.angle(ev)
tol = 1e-8
np1 = int(np.sum(np.abs(ev - 1) < tol)); nm1 = int(np.sum(np.abs(ev + 1) < tol))
print(f"D={Dm} n(+1)={np1} (N+Nx+Ny={N+Nx+Ny}) n(-1)={nm1} (N-Nx-Ny+2={N-Nx-Ny+2}) disp={Dm-np1-nm1} (2N-2={2*N-2})")
pos = np.sort(ph[(ph > 1e-6) & (ph < np.pi - 1e-6)])
print("levels in (0,pi):", len(pos))
an = np.sort([np.arccos(-0.5 * (np.cos(np.pi * m / Nx) + np.cos(np.pi * n / Ny)))
              for m in range(Nx) for n in range(Ny) if (m, n) != (0, 0)])
print("max |numerical - analytic| phases:", np.abs(pos - an).max(), " min analytic spacing (all sectors):", np.diff(an).min())

total = 0
for px in (+1, -1):
    for py in (+1, -1):
        Pi = 0.25 * (np.eye(Dm) + px * Px) @ (np.eye(Dm) + py * Py)
        w, V = np.linalg.eigh(Pi)
        B = V[:, w > 0.5]
        e = np.linalg.eigvals(B.T @ U @ B)
        p = np.angle(e)
        npos = int(np.sum((p > 1e-6) & (p < np.pi - 1e-6)))
        nf1 = int(np.sum(np.abs(e - 1) < tol)); nfm = int(np.sum(np.abs(e + 1) < tol))
        sp = np.sort(p[(p > 1e-6) & (p < np.pi - 1e-6)])
        # analytic prediction: sector (-1)^m = px, (-1)^n = py
        pred = sum(1 for m in range(Nx) for n in range(Ny) if (m, n) != (0, 0) and (-1) ** m == px and (-1) ** n == py)
        print(f"sector ({px:+d},{py:+d}): dim={B.shape[1]} levels in (0,pi)={npos} (pred {pred}) n(+1)={nf1} n(-1)={nfm} min spacing={np.diff(sp).min():.2e}")
        total += npos
print("total", total)

# DOS: continuum density of phi/pi for the square-lattice dispersion cos(phi) = -(cos k + cos q)/2
def Kell(k):
    a, b = 1.0, np.sqrt(1 - k * k)
    for _ in range(60):
        a, b = (a + b) / 2, np.sqrt(a * b)
    return np.pi / (2 * a)
def rho_cont(x):  # normalized on (0,1)
    s = np.sin(np.pi * x)
    return (2 / np.pi) * s * Kell(min(s, 1 - 1e-16))
# check normalization numerically
xs = np.linspace(1e-6, 1 - 1e-6, 200001)
vals = np.array([rho_cont(x) for x in xs])
print("continuum normalization:", np.trapezoid(vals, xs))
# Monte Carlo check of formula
rng = np.random.default_rng(0)
k = rng.uniform(0, np.pi, 2_000_000); q = rng.uniform(0, np.pi, 2_000_000)
phis = np.arccos(-0.5 * (np.cos(k) + np.cos(q))) / np.pi
h, edges = np.histogram(phis, bins=40, range=(0, 1), density=True)
cent = 0.5 * (edges[1:] + edges[:-1])
print("MC vs formula (bin centers, excluding central bins):", np.max(np.abs(h - np.array([rho_cont(c) for c in cent]))[np.abs(cent - 0.5) > 0.05]))
# figure data
dat = np.loadtxt(r"C:\Users\Miguel\Documents\GitHub\QW_4D\Miguel_notes\Figures\m2_31x23_dos.dat", skiprows=1)
hist = dat[::2, 1]; lo = dat[::2, 0]; hi = dat[1::2, 0]
mine, _ = np.histogram(pos / np.pi, bins=np.linspace(0, 1, 33), density=True)
print("figure DOS reproduces:", np.allclose(hist, mine, atol=1e-4), " peak", hist.max(), "at bin", lo[hist.argmax()], hi[hist.argmax()])
binavg = [np.mean([rho_cont(t) for t in np.linspace(a + 1e-9, b - 1e-9, 400)]) for a, b in zip(lo, hi)]
for a, b, hh, ba in zip(lo, hi, hist, binavg):
    if abs(a - 0.5) < 0.1 or a < 0.07 or b > 0.93:
        print(f"  bin [{a:.4f},{b:.4f}] finite={hh:.3f} continuum-bin-avg={ba:.3f}")
stair = np.loadtxt(r"C:\Users\Miguel\Documents\GitHub\QW_4D\Miguel_notes\Figures\m2_31x23_stair.dat", skiprows=1)
print("staircase final values:", stair[-1])
