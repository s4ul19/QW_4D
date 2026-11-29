import numpy as np
from walk import *

def f(m, L):
    j = np.arange(1, L + 1)
    v = np.cos(np.pi * m * (j - 0.5) / L)
    return v / np.linalg.norm(v)
def g(m, L):
    j = np.arange(1, L + 1)
    v = np.sin(np.pi * m * (j - 0.5) / L)
    return v / np.linalg.norm(v)

Nx, Ny = 9, 7
th = 0.37
C = CG(th); N = Nx * Ny
Cf = np.kron(np.eye(N), C)
print("== splash overlap  <f_p g_q ; v-| C |g_m f_n ; h-> vs i s <f_p,g_m><g_q,f_n> ==")
err = 0; nz_bad = 0
for m in range(1, Nx):
    for n in range(0, Ny):
        src = np.kron(np.kron(g(m, Nx), f(n, Ny)), hm)
        for p in range(0, Nx):
            for q in range(1, Ny + 1):
                tgt = np.kron(np.kron(f(p, Nx), g(q, Ny)), vm)
                lhs = tgt.conj() @ Cf @ src
                rhs = 1j * np.sin(th) * (f(p, Nx) @ g(m, Nx)) * (g(q, Ny) @ f(n, Ny))
                err = max(err, abs(lhs - rhs))
                if abs(lhs) > 1e-12 and ((p + m) % 2 == 0 or (q + n) % 2 == 0):
                    nz_bad += 1
print("max error:", err, " nonzero overlaps violating (p+m odd, q+n odd):", nz_bad)
L = 31; m = 10
print("range of mode coupling |<f_p,g_m>| for L=31,m=10, p=0..30:",
      np.round([abs(f(p, L) @ g(m, L)) for p in range(L)], 3))

print("\n== N*IPR statistics (all eigenstates) 19x13 ==")
Nx, Ny = 19, 13; N = Nx * Ny
for th in [0, np.pi / 32, np.pi / 8, np.pi / 4, np.pi / 3]:
    U = walk(Nx, Ny, CG(th))[0]
    w, v = np.linalg.eig(U)
    # orthonormalise within degenerate groups is unnecessary for non-degenerate states; skip flat ones at theta=0
    ph = -np.angle(w)
    keep = (np.abs(np.abs(ph)) > 1e-6) & (np.abs(np.abs(ph) - np.pi) > 1e-6)
    v = v[:, keep]; v = v / np.linalg.norm(v, axis=0)
    P = np.sum(np.abs(v.reshape(N, 4, -1)) ** 2, axis=1)
    nipr = N * np.sum(P ** 2, axis=0)
    print(f"th/pi={th/np.pi:.4f}: n={len(nipr)} mean={nipr.mean():.3f} median={np.median(nipr):.3f} "
          f"min={nipr.min():.3f} 5%={np.percentile(nipr,5):.3f} 95%={np.percentile(nipr,95):.3f} max={nipr.max():.3f}")
