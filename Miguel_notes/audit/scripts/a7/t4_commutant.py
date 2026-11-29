import numpy as np
from qw import *
np.set_printoptions(precision=4, suppress=True)


def commutant_basis(M, tol=1e-9):
    """orthonormal (HS) basis of {X : XM = MX} via vec: (I kron M - M^T kron I) vec X = 0 (row-major)."""
    n = M.shape[0]
    L = np.kron(M, np.eye(n)) - np.kron(np.eye(n), M.T)  # row-major vec: vec(MX)=kron(M,I)vec X ; vec(XM)=kron(I,M^T) vec X
    u, s, vh = np.linalg.svd(L)
    null = vh[s.size - np.sum(s < tol):].conj() if False else vh[np.sum(s > tol):]
    return [v.reshape(n, n) for v in null.conj()]


for (Nx, Ny) in [(4, 3)]:
    S = shift(Nx, Ny)
    Bs = commutant_basis(S)
    print(f"{Nx}x{Ny}: dim B_S =", len(Bs))
    # check
    print(' check commute', max(np.abs(X @ S - S @ X).max() for X in Bs[:20]))
    for name, C in [('C_G(pi/3)', CG(np.pi / 3)), ('G', G), ('C_G(0.7)', CG(0.7)), ('BII', BII)]:
        CC = np.kron(np.eye(Nx * Ny), C)
        comms = [CC @ E - E @ CC for E in Bs]
        Mv = np.array([c.reshape(-1) for c in comms])  # rows
        H = (Mv.conj() @ Mv.T) / 4
        ev = np.linalg.eigvalsh((H + H.conj().T) / 2)
        print(f"  {name:10s} dim Z_(S,C) = {np.sum(ev < 1e-9)}   eig range [{ev.min():.2e},{ev.max():.4f}]")
