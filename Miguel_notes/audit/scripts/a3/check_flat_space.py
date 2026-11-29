"""Coin content of the full lambda=+-1 eigenspaces (basis independent): rank of (I x |c><c|) restricted to E_{+-1}."""
import numpy as np
from walk import *
for Nx, Ny in [(9, 7), (8, 6), (6, 6)]:
    U = walk(Nx, Ny); N = Nx * Ny
    for lam in (+1, -1):
        M = U - lam * np.eye(4 * N)
        u, s, vh = np.linalg.svd(M)
        E = vh[np.sum(s > 1e-9):].conj().T   # orthonormal basis of eigenspace
        out = []
        for name, c in [('s', s_vec), ('d', d_vec), ('h-', hm), ('v-', vm)]:
            Pc = np.kron(np.eye(N), np.outer(c, c))
            out.append(f"rank(P_{name} on E)={np.linalg.matrix_rank(Pc @ E, tol=1e-8)}")
        print(f"{Nx}x{Ny} lambda={lam:+d} dim E={E.shape[1]}: " + ", ".join(out))
