"""Check plaquette / wall / corner cages: eigenvector property, rank, null relation, span."""
import numpy as np, sys
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from walk import *

def cages(Nx, Ny):
    P, M, W, C = [], [], [], []
    h = 1 / (2 * np.sqrt(2))
    for x in range(1, Nx):
        for y in range(1, Ny):
            for sgn, lst in ((1, P), (-1, M)):
                lst.append(h * ket(Nx, Ny, [
                    (x, y, L, 1), (x, y, Dd, 1),
                    (x, y + 1, L, sgn), (x, y + 1, Uu, sgn),
                    (x + 1, y, R, sgn), (x + 1, y, Dd, sgn),
                    (x + 1, y + 1, R, 1), (x + 1, y + 1, Uu, 1)]))
    for x in range(1, Nx):  # bottom and top walls
        W.append(0.5 * ket(Nx, Ny, [(x, 1, L, 1), (x, 1, Uu, 1), (x + 1, 1, R, 1), (x + 1, 1, Uu, 1)]))
        W.append(0.5 * ket(Nx, Ny, [(x, Ny, L, 1), (x, Ny, Dd, 1), (x + 1, Ny, R, 1), (x + 1, Ny, Dd, 1)]))
    for y in range(1, Ny):  # left and right walls
        W.append(0.5 * ket(Nx, Ny, [(1, y, Dd, 1), (1, y, R, 1), (1, y + 1, Uu, 1), (1, y + 1, R, 1)]))
        W.append(0.5 * ket(Nx, Ny, [(Nx, y, Dd, 1), (Nx, y, L, 1), (Nx, y + 1, Uu, 1), (Nx, y + 1, L, 1)]))
    r = 1 / np.sqrt(2)
    C = [r * ket(Nx, Ny, [(1, 1, R, 1), (1, 1, Uu, 1)]),
         r * ket(Nx, Ny, [(Nx, 1, L, 1), (Nx, 1, Uu, 1)]),
         r * ket(Nx, Ny, [(1, Ny, R, 1), (1, Ny, Dd, 1)]),
         r * ket(Nx, Ny, [(Nx, Ny, L, 1), (Nx, Ny, Dd, 1)])]
    return P, M, W, C

def rank(A, tol=1e-9):
    if A.shape[1] == 0: return 0
    return int(np.sum(np.linalg.svd(A, compute_uv=False) > tol))

for Nx, Ny in [(2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 6), (5, 7), (6, 6), (6, 9), (2, 7), (1, 4), (1, 1)]:
    U, S = walk(Nx, Ny)
    N = Nx * Ny
    P, M, W, C = cages(Nx, Ny)
    err = lambda vs, lam: max([np.linalg.norm(U @ v - lam * v) for v in vs], default=0)
    ev, vec = np.linalg.eig(U)
    # eigenspace projectors via Hermitian trick (U normal): use eigh of (U+U^T)/2 and (U-U^T)/2i jointly
    Ep = np.linalg.svd(U - np.eye(4 * N))[2][-(sum(abs(ev - 1) < 1e-8)):].T  # null space basis of U-1
    nplus = int(sum(abs(ev - 1) < 1e-8)); nminus = int(sum(abs(ev + 1) < 1e-8))
    plusfam = np.column_stack(P + W + C) if (P + W + C) else np.zeros((4 * N, 0))
    ud = np.kron(np.ones(N) / np.sqrt(N), d_)
    minusfam = np.column_stack(M + [ud])
    rp = rank(plusfam); rm = rank(minusfam)
    # span test: rank of family must equal eigen multiplicity and family must lie in eigenspace
    line = (f"{Nx}x{Ny}: n(+1)={nplus} (formula {N+Nx+Ny}), n(-1)={nminus} (formula {N-Nx-Ny+2}); "
            f"#cages+ = {len(P)}+{len(W)}+{len(C)} = {len(P)+len(W)+len(C)}, rank={rp}; "
            f"#cages- = {len(M)}+1, rank={rm}; maxres +:{max(err(P,1),err(W,1),err(C,1)):.1e} -:{err(M+[ud],-1):.1e}; "
            f"Phi+ as -1? {err(P,-1) if P else 0:.2f}")
    print(line)
    if plusfam.shape[1] > rp:
        _, sv, vh = np.linalg.svd(plusfam)
        nul = vh[-(plusfam.shape[1] - rp):]
        for nv in nul:
            nv = nv / nv[np.argmax(abs(nv))]
            nP = nv[:len(P)]; nW = nv[len(P):len(P) + len(W)]; nC = nv[len(P) + len(W):]
            print("   null relation coeffs: plaquettes", np.round(nP.reshape(Nx - 1, Ny - 1) if len(P) else nP, 3).tolist(),
                  "walls", np.round(nW, 3).tolist(), "corners", np.round(nC, 3).tolist())
