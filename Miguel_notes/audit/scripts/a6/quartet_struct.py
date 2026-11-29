import numpy as np
from walk import *
from bell2 import quartet_fraction
for Nx, Ny in [(7, 5), (9, 7), (8, 5), (11, 4), (6, 6), (10, 7)]:
    U = walk(BII, Nx, Ny)
    w, V = np.linalg.eig(U)
    ev = np.angle(w); q = quartet_fraction(ev, 1e-8)
    print(f"{Nx}x{Ny}: quartet levels {q.sum()}  4(Nx-1)(Ny-1)={4*(Nx-1)*(Ny-1)}  non-quartet {(~q).sum()}  4(Nx+Ny)-4={4*(Nx+Ny)-4}")
    if (Nx, Ny) == (7, 5):
        # orthonormal basis of quartet subspace
        Bq, _ = np.linalg.qr(V[:, q]); Pq = Bq @ Bq.conj().T
        print("   invariance ||(1-Pq) U Pq|| =", np.linalg.norm((np.eye(len(U)) - Pq) @ U @ Pq))
        d = np.real(np.diag(Pq)).reshape(Nx, Ny, 4)
        np.set_printoptions(precision=3, suppress=True, linewidth=160)
        for dd, nm in enumerate("RLUD"):
            print("   diag Pq, direction", nm, "(rows x=1..Nx, cols y=1..Ny):\n", d[:, :, dd])
