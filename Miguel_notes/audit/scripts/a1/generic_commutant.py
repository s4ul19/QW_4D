"""Do Ix, Iy commute with U_C for a generic mirror-commuting coin C = Q(C+ (+) e^ia (+) e^ib)Q^T? Joint spectrum?"""
import numpy as np, sys
sys.path.insert(0, '.')
from walk import *
rng = np.random.default_rng(7)
def haar(n):
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2)
    q, r = np.linalg.qr(z); return q * (np.diag(r) / abs(np.diag(r)))
Cc = Q @ np.block([[haar(2), np.zeros((2, 2))], [np.zeros((2, 2)), np.diag(np.exp(1j * rng.uniform(0, 6, 2)))]]) @ Q.T
for Nx, Ny in [(3, 4), (5, 7), (6, 6)]:
    U, S = walk(Nx, Ny, Cc); Ix, Iy = Ix_explicit(Nx, Ny), Iy_explicit(Nx, Ny)
    A = rng.normal() * Ix + rng.normal() * Iy
    w, V = np.linalg.eigh(A)
    # restrict U to each joint eigenspace and collect sector dims and min eigen gap
    vals = np.round(w, 8); maxdim = 0; mingap = 9
    for v0 in np.unique(vals):
        B = V[:, vals == v0]; Ub = B.conj().T @ U @ B; maxdim = max(maxdim, B.shape[1])
        e = np.linalg.eigvals(Ub)
        if len(e) > 1:
            mingap = min(mingap, min(abs(e[i] - e[j]) for i in range(len(e)) for j in range(i)))
    ev = np.linalg.eigvals(U)
    print(f"{Nx}x{Ny}: |[Ix,U_C]|={np.linalg.norm(Ix@U-U@Ix):.1e} |[Iy,U_C]|={np.linalg.norm(Iy@U-U@Iy):.1e} "
          f"max sector dim={maxdim} min intra-sector gap={mingap:.3f}  #eig near +-1: {sum(abs(ev-1)<1e-8)},{sum(abs(ev+1)<1e-8)}")
