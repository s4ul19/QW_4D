import numpy as np
from math import gcd
from walk import *

print("== surviving exact eigenvalues +-1 at theta>0 (full space) ==")
for (Nx, Ny) in [(5, 3), (6, 4), (6, 3), (9, 6), (8, 4), (10, 5), (12, 8), (7, 5), (20, 15), (11, 7), (6, 6), (4, 2)]:
    row = []
    for th in [0.0, 0.3, np.pi / 3, 1.2]:
        U = walk(Nx, Ny, CG(th))[0]
        ev = np.linalg.eigvals(U)
        row.append((int(np.sum(abs(ev - 1) < 1e-7)), int(np.sum(abs(ev + 1) < 1e-7))))
    N = Nx * Ny
    print(f"{Nx}x{Ny} gcd={gcd(Nx,Ny)} N={N} 2N+2={2*N+2}: (n(+1),n(-1)) at th=0,0.3,pi/3,1.2 -> {row}")

print("\n== first-order splitting of the theta=0 flat bands: eigenvalues of P V P ==")
for (Nx, Ny) in [(7, 5), (19, 13)]:
    U0 = walk(Nx, Ny, CG(0.0))[0]
    N = Nx * Ny
    Vf = np.kron(np.eye(N), Vop)
    w, vecs = np.linalg.eig(U0)
    for lam in (1, -1):
        sel = np.abs(w - lam) < 1e-8
        Bq, _ = np.linalg.qr(vecs[:, sel])
        M = Bq.conj().T @ Vf @ Bq
        e = np.linalg.eigvalsh((M + M.conj().T) / 2)
        print(f"{Nx}x{Ny} lam={lam:+d}: dim={sel.sum()} rank(PVP)={np.sum(abs(e)>1e-8)} "
              f"#zero={np.sum(abs(e)<1e-8)} range=[{e.min():.3f},{e.max():.3f}]")
    # count of theta=0 flat states that end up in (0,pi) per R sector at small theta
    _, _, _, Rp = perms(Nx, Ny)
    th = 1e-3
    U = walk(Nx, Ny, CG(th))[0]
    for sg in (1, -1):
        B = sector_basis(Rp, sg)
        ev = np.linalg.eigvals(B.T @ U @ B)
        ph = -np.angle(ev)
        nf = np.sum((np.abs(ph) < 0.05) | (np.abs(np.abs(ph) - np.pi) < 0.05))
        nf_pos = np.sum(((ph > 1e-7) & (ph < 0.05)) | ((ph < np.pi - 1e-7) & (ph > np.pi - 0.05)))
        print(f"   theta=1e-3 R={sg:+d}: states within 0.05 of 0 or pi: {nf}, of which in (0,pi): {nf_pos}")
