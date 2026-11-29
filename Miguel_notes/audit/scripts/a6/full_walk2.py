import numpy as np
from collections import Counter
from walk import *


cm = lambda A, B: nrm(A @ B - B @ A)

print("===== Permutation coin cycles")
for Nx, Ny in [(7, 5), (8, 6), (6, 6), (4, 9), (5, 3), (10, 4)]:
    S = shift(Nx, Ny); UP = walk(P, Nx, Ny, S)
    Dm = UP.shape[0]
    perm = np.argmax(UP, axis=0)  # image of basis j
    seen = np.zeros(Dm, bool); lens = []
    for j in range(Dm):
        if not seen[j]:
            L = 0; k = j
            while not seen[k]:
                seen[k] = True; k = perm[k]; L += 1
            lens.append(L)
    cnt = Counter(lens)
    ana = []
    for L in lens:
        ana += list(np.angle(np.exp(2j * np.pi * np.arange(L) / L)))
    print(f"{Nx}x{Ny}: cycle lengths {dict(sorted(cnt.items()))}  spectrum err {match_spectra(np.array(ana), eigph(UP)):.1e}")

print("===== Time-reversal A = C^dag P0 K (symmetric coins) and Bell I")
for Nx, Ny in [(7, 5), (6, 6), (8, 5)]:
    S = shift(Nx, Ny)
    Px, Py, Rr, Jc = geom_ops(Nx, Ny)
    P0 = Rr @ Jc
    for nm, C in [("P", P), ("G", G), ("Fc", Fc), ("Fp", Fp), ("BI", BI), ("CG(1)", CG(1.0)), ("BII", BII), ("BII(1)", BIIt(1.0))]:
        U = walk(C, Nx, Ny, S)
        X = np.kron(np.eye(Nx * Ny), C.conj().T) @ P0
        rev = nrm(X @ U.conj() @ np.linalg.inv(X) - U.conj().T)
        sq = nrm(X @ X.conj() - np.eye(len(X)))
        print(f"  {Nx}x{Ny} {nm}: reversal err {rev:.1e}  A^2-1 {sq:.1e}")

print("===== Bell I specifics")
for Nx, Ny in [(7, 5), (6, 6), (20, 17)]:
    S = shift(Nx, Ny); U = walk(BI, Nx, Ny, S)
    Px, Py, Rr, Jc = geom_ops(Nx, Ny)
    q3h = np.kron(np.eye(Nx * Ny), np.diag(q3).astype(float))
    Pp = (np.eye(len(U)) + q3h) / 2; Pm = np.eye(len(U)) - Pp
    Lq3 = (np.linalg.norm(U @ Pp - Pp @ U) ** 2 + np.linalg.norm(U @ Pm - Pm @ U) ** 2) / (2 * len(U))
    ev = np.exp(1j * eigph(U))
    # worst-case
    eta = max(np.linalg.norm((np.eye(len(U)) - Pa) @ U @ Pa, 2) ** 2 for Pa in (Pp, Pm))
    print(f"  {Nx}x{Ny}: [U,R]={cm(U,Rr):.1e} [U,Px]={cm(U,Px):.2f} real={np.allclose(U.imag,0)} Lq3={Lq3:.6f} formula={(Nx+Ny)/(2*Nx*Ny):.6f} eta={eta:.3f} n(+1)={np.sum(abs(ev-1)<1e-8)} n(-1)={np.sum(abs(ev+1)<1e-8)}")

print("===== Bell II vs its transpose (QWMisc 'b')")
for Nx, Ny in [(7, 5), (8, 6), (6, 6), (16, 13)]:
    S = shift(Nx, Ny); U = walk(BII, Nx, Ny, S); UT = walk(BII.T, Nx, Ny, S)
    e1, e2 = eigph(U), eigph(UT)
    Px, Py, Rr, Jc = geom_ops(Nx, Ny)
    print(f"  {Nx}x{Ny}: spec(S BII) vs spec(S BII^T) err {match_spectra(e1, e2):.1e}; [U,Px]={cm(U,Px):.2f} [U,Py]={cm(U,Py):.2f} [U,R]={cm(U,Rr):.2f}")
    # explicit: (S C^T)^T = Y U_C Y^-1 with Y = S P0
    P0 = Rr @ Jc; Y = S @ P0
    print("     (S C^T)^T == (S P0) U_C (S P0)^-1 :", nrm(UT.T - Y @ U @ np.linalg.inv(Y)))

print("===== Modified Grover symmetries")
for Nx, Ny in [(7, 5), (6, 6), (8, 5), (6, 4), (7, 4)]:
    S = shift(Nx, Ny)
    Px, Py, Rr, Jc = geom_ops(Nx, Ny)
    Gh = np.kron(np.eye(Nx * Ny), Gam)
    for t in [0.4, np.pi / 3]:
        U = walk(CG(t), Nx, Ny, S)
        Cc = np.kron(np.eye(Nx * Ny), CG(t))
        X = Cc.conj().T @ Jc
        rev = nrm(X @ U.conj() @ np.linalg.inv(X) - U.conj().T); sq = nrm(X @ X.conj() - np.eye(len(X)))
        AR = nrm(X @ Rr.conj() - Rr @ X)  # A R = R A  <=> X Rbar = R X
        pxk = nrm(Px @ U.conj() @ Px - U); pyk = nrm(Py @ U.conj() @ Py - U)
        gam = nrm(walk(CG(np.pi - t), Nx, Ny, S) + Gh @ U @ Gh)
        print(f"  {Nx}x{Ny} t={t:.3f}: [U,R]={cm(U,Rr):.1e} A=C^dag J K: rev {rev:.1e} A^2-1 {sq:.1e} [A,R] {AR:.1e}; PxK {pxk:.1e} PyK {pyk:.1e}; Gamma id {gam:.1e}; [U,Px]={cm(U,Px):.2f} [U,Py]={cm(U,Py):.2f}")
    # special point
    U = walk(CG(np.pi / 2), Nx, Ny, S)
    W0 = diagop(Nx, Ny, lambda x, y, d: (-1) ** (x + y) * [-1j, 1j, -1j, 1j][d])
    V0 = W0 @ Px
    s1 = nrm(V0 @ U @ V0.conj().T - 1j * U)
    sgn = (-1) ** (Nx + Ny + 1)
    s2_ = nrm(V0 @ Rr - sgn * Rr @ V0); s3 = nrm(V0 @ Rr + sgn * Rr @ V0)
    print(f"     pi/2: Gam U Gam + U = {nrm(Gh@U@Gh+U):.1e}; V0 U V0^dag - iU = {s1:.1e}; V0 R - (-1)^(Nx+Ny+1) R V0 = {s2_:.1e} (opposite sign: {s3:.1e})")
