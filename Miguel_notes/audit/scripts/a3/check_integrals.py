"""Lesson box: [Ix,U]=[Iy,U]=[Ix,Iy]=0, polynomial identity, and nondegeneracy of joint spectrum of (Ix,Iy,U)."""
import numpy as np
from walk import *
for Nx, Ny in [(9, 7), (6, 6), (8, 5)]:
    U = walk(Nx, Ny); N = Nx * Ny
    def tri(L):
        t = np.diag(np.ones(L - 1), -1); e = np.zeros((L, L)); e[0, 0] = e[-1, -1] = 1
        return 0.5 * (t + t.T), 0.5 * e
    Tx, Ex = tri(Nx); Ty, Ey = tri(Ny)
    sigx = np.eye(4)[[1, 0, 2, 3]]; sigy = np.eye(4)[[0, 1, 3, 2]]
    Ix = np.kron(np.kron(Tx, np.eye(Ny)), np.eye(4)) + np.kron(np.kron(Ex, np.eye(Ny)), sigx)
    Iy = np.kron(np.kron(np.eye(Nx), Ty), np.eye(4)) + np.kron(np.kron(np.eye(Nx), Ey), sigy)
    I = np.eye(4 * N)
    poly = (U @ U - I) @ (U @ U + (Ix + Iy) @ U + I)
    # joint nondegeneracy: generic combination
    A = Ix + np.pi * Iy + np.e * (U + U.T) / 2 + np.sqrt(2) * (U - U.T) / 2j
    ev = np.linalg.eigvals(A)
    gaps = np.sort(np.abs(ev[:, None] - ev[None, :]) + np.eye(4 * N) * 9, axis=None)[0]
    print(f"{Nx}x{Ny}: [Ix,U]={np.abs(Ix@U-U@Ix).max():.1e} [Iy,U]={np.abs(Iy@U-U@Iy).max():.1e} [Ix,Iy]={np.abs(Ix@Iy-Iy@Ix).max():.1e} poly={np.abs(poly).max():.1e} min joint gap={gaps:.2e}")
