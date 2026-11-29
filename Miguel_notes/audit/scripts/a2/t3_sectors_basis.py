import numpy as np
from math import gcd
from collections import defaultdict
from walk import *
from t2_degeneracy import modes, groups, zero_gaps, TOL

# (A) coprime rectangles with zero gaps inside D2 sectors
lst = []
for Nx in range(2, 41):
    for Ny in range(2, Nx+1):
        if gcd(Nx, Ny) == 1:
            z = zero_gaps(Nx, Ny, True)
            if z:
                lst.append((Nx, Ny, z))
print("coprime rectangles with D2-sector zero gaps in (0,pi):", len(lst), lst[:25])

# (B) numerical zero gaps on 20x15 and 19x13 by direct sector diagonalisation
def sector_phases(Nx, Ny):
    U = walk(Nx, Ny); Px, Py = parity_ops(Nx, Ny)
    D = U.shape[0]; I = np.eye(D)
    out = {}
    for sx in (1, -1):
        for sy in (1, -1):
            Pr = 0.25 * (I + sx*Px) @ (I + sy*Py)
            w, V = np.linalg.eigh(Pr); B = V[:, w > 0.5]
            Ub = B.T @ U @ B
            ev = np.linalg.eigvals(Ub)
            out[(sx, sy)] = (np.angle(ev), B, Ub)
    return U, out

for Nx, Ny in [(20, 15), (19, 13), (8, 6), (16, 9)]:
    U, out = sector_phases(Nx, Ny)
    zg = 0; zgfull = 0
    for k, (ph, B, Ub) in out.items():
        disp = ph[(np.abs(ph) > 1e-8) & (np.abs(np.abs(ph) - np.pi) > 1e-8)]
        pos = np.sort(disp[disp > 0])
        zg += int(np.sum(np.diff(pos) < 1e-8))
        zgfull += int(np.sum(np.diff(np.sort(disp)) < 1e-8))
    print(f"numerical {Nx}x{Ny}: zero gaps in D2 sectors, (0,pi)={zg}, full circle={zgfull}; analytic={zero_gaps(Nx,Ny,True)}")

# (C) Basis dependence of IPR in a degenerate same-parity eigenspace (20x15)
Nx, Ny = 20, 15
U = walk(Nx, Ny)
def ipr_range(pairs, sgn=+1, ns=4000, seed=1):
    vs = [disp_state(m, n, Nx, Ny, sgn)[0] for m, n in pairs]
    phis = [disp_state(m, n, Nx, Ny, sgn)[1] for m, n in pairs]
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(ns):
        z = rng.normal(size=len(vs)) + 1j*rng.normal(size=len(vs)); z /= np.linalg.norm(z)
        v = sum(zi*vi for zi, vi in zip(z, vs))
        vals.append(nipr(v, Nx, Ny))
    return [round(nipr(v, Nx, Ny), 4) for v in vs], round(min(vals), 4), round(max(vals), 4), np.ptp(phis)

for pairs in [[(10, 12), (12, 10)], [(4, 12), (12, 6)], [(8, 9), (16, 3)], [(8, 12), (16, 6), (10, 10)], [(4, 12), (8, 9), (12, 6), (16, 3)]]:
    print("20x15 degenerate set", pairs, "-> (I_x,I_y) basis N*IPR, min, max over random superpositions, phase spread:", ipr_range(pairs))

# (D) I_x, I_y commute with U_G and the closed-form states are joint eigenvectors
def Tpm(L, s):
    T = np.zeros((L, L))
    for j in range(L-1):
        T[j+1, j] = T[j, j+1] = 0.5
    T[0, 0] += 0.5*s; T[L-1, L-1] += 0.5*s
    return T
Phm = np.outer(hm, hm); Pvm = np.outer(vm, vm)
Ix = np.kron(np.kron(Tpm(Nx, 1), np.eye(Ny)), np.eye(4)-Phm) + np.kron(np.kron(Tpm(Nx, -1), np.eye(Ny)), Phm)
Iy = np.kron(np.kron(np.eye(Nx), Tpm(Ny, 1)), np.eye(4)-Pvm) + np.kron(np.kron(np.eye(Nx), Tpm(Ny, -1)), Pvm)
print("||[Ix,U]||, ||[Iy,U]||, ||[Ix,Iy]|| =", np.linalg.norm(Ix@U-U@Ix), np.linalg.norm(Iy@U-U@Iy), np.linalg.norm(Ix@Iy-Iy@Ix))
err = 0
for m in range(Nx):
    for n in range(Ny):
        if (m, n) == (0, 0):
            continue
        v, _ = disp_state(m, n, Nx, Ny)
        err = max(err, np.linalg.norm(Ix@v - np.cos(np.pi*m/Nx)*v), np.linalg.norm(Iy@v - np.cos(np.pi*n/Ny)*v))
print("max joint-eigen residual of closed-form dispersive states:", err)
# joint diagonalisation: random combination H = Ix + a Iy + b (U+U^T)/2 + c (U-U^T)/(2i)
a, b, c = np.sqrt(2)/7, np.pi/11, np.e/13
H = Ix + a*Iy + b*(U+U.T)/2 + c*(U-U.T)/2j
w, V = np.linalg.eigh(H)
print("min gap of H (nondegenerate joint basis?):", np.min(np.diff(w)))
lam = np.einsum('ij,ij->j', V.conj(), U@V)
phis = np.angle(lam)
nis = np.array([nipr(V[:, k], Nx, Ny) for k in range(V.shape[1])])
# compare each dispersive one against predicted family value
from t1_ipr_families import predicted
mx = np.einsum('ij,ij->j', V.conj(), Ix@V).real; my = np.einsum('ij,ij->j', V.conj(), Iy@V).real
bad = 0; cnt = 0
for k in range(len(w)):
    if abs(abs(phis[k])) < 1e-8 or abs(abs(phis[k])-np.pi) < 1e-8:
        continue
    m = int(round(np.arccos(np.clip(mx[k], -1, 1))*Nx/np.pi)); n = int(round(np.arccos(np.clip(my[k], -1, 1))*Ny/np.pi))
    p, kind = predicted(m, n, Nx, Ny)
    if p is None: p = 1.0
    cnt += 1
    if abs(nis[k]-p) > 1e-8: bad += 1
print(f"20x15 joint (Ix,Iy,U) basis: {cnt} dispersive states, {bad} off their analytic curve")
