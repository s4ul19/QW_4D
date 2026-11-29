import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from walk import *


def multiset_err(a, b):
    """greedy matching max error between two eigenvalue multisets on the unit circle"""
    b = list(b); err = 0
    for e in a:
        k = int(np.argmin([abs(e - x) for x in b])); err = max(err, abs(e - b[k])); b.pop(k)
    return err


print("=== Grover blocks vs full (robust matching) ===")
for Nx, Ny in [(7, 5), (8, 6), (4, 4), (5, 3), (6, 9)]:
    ev_full = np.linalg.eigvals(walk(G, Nx, Ny))
    ev_blk = []
    Gb = np.zeros((4, 4)); Gb[0, 1] = Gb[1, 0] = 1; Gb[2, 2] = Gb[3, 3] = -1
    for m in range(Nx):
        for n in range(Ny):
            cx, sx = np.cos(np.pi * m / Nx), np.sin(np.pi * m / Nx)
            cy, sy = np.cos(np.pi * n / Ny), np.sin(np.pi * n / Ny)
            Smn = np.array([[cx, 0, -sx, 0], [0, cy, 0, -sy], [sx, 0, cx, 0], [0, sy, 0, cy]])
            keep = [0, 1] + ([2] if m > 0 else []) + ([3] if n > 0 else [])
            ev_blk += list(np.linalg.eigvals((Smn @ Gb)[np.ix_(keep, keep)]))
    ev_blk += [1.0] * (Nx + Ny)   # -e^{i pi} = +1
    print(f"{Nx}x{Ny}: multiset max err {multiset_err(ev_full, ev_blk):.2e}")

print("\n=== coin J: U^2 = I ? ===")
for Nx, Ny in [(7, 5), (8, 6)]:
    Uw = walk(Jl.astype(float), Nx, Ny)
    print(Nx, Ny, "U^2=I:", np.allclose(Uw @ Uw, np.eye(Uw.shape[0])),
          "mult(+1),mult(-1):", int(np.sum(np.isclose(np.linalg.eigvals(Uw), 1))), int(np.sum(np.isclose(np.linalg.eigvals(Uw), -1))))

print("\n=== running wave density uniform in x (12x9, m=3,n=2, C=I) ===")
Nx, Ny, m, n = 12, 9, 3, 2
a = prod(f(m, Nx), f(n, Ny), Q[:, 0]); c = prod(g(m, Nx), f(n, Ny), Q[:, 2])
psi = (a - 1j * c) / s2
Uw = walk(np.eye(4), Nx, Ny)
lam = np.exp(1j * np.pi * m / Nx)
print("residual |U psi - e^{ik} psi|:", np.linalg.norm(Uw @ psi - lam * psi))
dens = (abs(psi.reshape(Nx, Ny, 4)) ** 2).sum(-1)
print("density std along x (per y), max:", dens.std(axis=0).max())

print("\n=== mode rotation for terminal singleton g_{Nx} h-: S -> -1 ===")
for Nx, Ny in [(5, 3), (6, 4)]:
    S = shift(Nx, Ny)
    v = prod(g(Nx, Nx), f(1, Ny), Q[:, 2])
    print(Nx, Ny, np.allclose(S @ v, -v))

print("\n=== L* of P over finer gauge grid & general diag D (not only the a,-a,b,-b form) ===")
P = np.eye(4)[[2, 3, 0, 1]].astype(complex)
best = 9
rng = np.random.default_rng(3)
for _ in range(20000):
    ph = rng.uniform(0, 2 * np.pi, 4)
    Dg = np.diag(np.exp(1j * ph))
    best = min(best, Lsw(Dg @ P @ Dg))
print("min over arbitrary diagonal D of Lsw(D P D):", best)
# Is the walk of P monomial-solvable? check spectrum = roots-of-unity from cycles
Nx, Ny = 5, 3
Up = walk(P.real, Nx, Ny)
img = np.argmax(Up, axis=0); seen = set(); lens = []
for s0 in range(Up.shape[0]):
    if s0 in seen: continue
    k = s0; l = 0
    while k not in seen:
        seen.add(k); k = img[k]; l += 1
    lens.append(l)
print("P-walk cycle lengths on 5x3:", sorted(lens))

print("\n=== shift-only claims: 'smallest S-invariant space containing a,b' ===")
Nx, Ny = 6, 4; S = shift(Nx, Ny)
for (m, n) in [(2, 1), (0, 2), (3, 0), (1, 3)]:
    a = prod(f(m, Nx), f(n, Ny), Q[:, 0]); b = prod(f(m, Nx), f(n, Ny), Q[:, 1])
    K = [a, b]
    for _ in range(10):
        K += [S @ v for v in K]
        u, sv, _ = np.linalg.svd(np.array(K).T, full_matrices=False)
        K = list(u[:, sv > 1e-10].T)
    print((m, n), "dim of Krylov span:", len(K), " expected r_mn:", 2 + (m > 0) + (n > 0))

print("\n=== transverse factor of h+ is not fixed by the shift: f_m(x) G(y) h+ with arbitrary G ===")
Gy = np.random.default_rng(0).normal(size=Ny); Gy /= np.linalg.norm(Gy)
a = prod(f(2, Nx), Gy, Q[:, 0]); c = prod(g(2, Nx), Gy, Q[:, 2])
B = np.array([a, c]).T
print("span{f_2 G h+, g_2 G h-} S-invariant:", np.allclose(S @ B, B @ (B.T @ S @ B)))
