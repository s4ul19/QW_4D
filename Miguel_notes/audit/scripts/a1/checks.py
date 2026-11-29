"""Audit a1: multipole/mirror algebra, torus unfolding, local integrals, global identity,
wave equation, algebra dimensions, sector content of psi^pm."""
import numpy as np, sys, itertools
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from walk import *
rng = np.random.default_rng(1)
nrm = np.linalg.norm

# ---------- 1. local coin algebra
P = lambda v: np.outer(v, v.conj())
print("G multipole:", nrm(G - (P(s_) - P(d_) - P(hm) - P(vm))))
print("sigma_x proj form:", nrm(sig_x - (np.eye(4) - 2 * P(hm))), " sigma_y:", nrm(sig_y - (np.eye(4) - 2 * P(vm))))
print("Q^T G Q =\n", np.round(Q.T @ G @ Q, 6))
print("G commutes with all 24 perms:",
      all(nrm(G @ np.eye(4)[list(p)] - np.eye(4)[list(p)] @ G) < 1e-12 for p in itertools.permutations(range(4))))
def haar(n):
    z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2)
    q, r = np.linalg.qr(z); return q * (np.diag(r) / abs(np.diag(r)))
forb = [(i, j) for i in range(4) for j in range(4) if not ((i < 2 and j < 2) or i == j)]
def Lsw(C):
    Ct = Q.T @ C @ Q; return 0.25 * sum(abs(Ct[i, j]) ** 2 for i, j in forb)
print("#forbidden cells", len(forb))
# Schur equivalence test
for trial in range(3):
    C = haar(4)
    Cc = Q @ np.block([[haar(2), np.zeros((2, 2))], [np.zeros((2, 2)), np.diag(np.exp(1j * rng.uniform(0, 6, 2)))]]) @ Q.T
    print(f" random C: Lsw={Lsw(C):.3f} |[C,sx]|={nrm(C@sig_x-sig_x@C):.3f};  commutant C: Lsw={Lsw(Cc):.1e} |[C,sx]|+|[C,sy]|={nrm(Cc@sig_x-sig_x@Cc)+nrm(Cc@sig_y-sig_y@Cc):.1e}")

# ---------- 2. torus unfolding
def torus(Nx, Ny, C=G):
    X, Y = 2 * Nx, 2 * Ny
    Dt = 4 * X * Y
    it = lambda x, y, d: (((x - 1) % X) * Y + ((y - 1) % Y)) * 4 + d
    St = np.zeros((Dt, Dt)); Mx = np.zeros((Dt, Dt)); My = np.zeros((Dt, Dt))
    Tx = np.zeros((Dt, Dt)); Ty = np.zeros((Dt, Dt))
    sx = [1, 0, 2, 3]; sy = [0, 1, 3, 2]
    for x in range(1, X + 1):
        for y in range(1, Y + 1):
            for d in range(4):
                dx, dy = DIRS[d]
                St[it(x + dx, y + dy, d), it(x, y, d)] = 1
                Mx[it(2 * Nx + 1 - x, y, sx[d]), it(x, y, d)] = 1
                My[it(x, 2 * Ny + 1 - y, sy[d]), it(x, y, d)] = 1
                Tx[it(x + 1, y, d), it(x, y, d)] = 1
                Ty[it(x, y + 1, d), it(x, y, d)] = 1
    Ut = St @ np.kron(np.eye(X * Y), C)
    V = np.zeros((Dt, 4 * Nx * Ny))
    E = np.eye(Dt)
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            for d in range(4):
                v = E[:, it(x, y, d)]
                V[:, idx(x, y, d, Nx, Ny)] = 0.5 * (np.eye(Dt) + Mx) @ (np.eye(Dt) + My) @ v
    return St, Ut, Mx, My, Tx, Ty, V

sizes = [(1, 1), (1, 4), (2, 2), (2, 3), (3, 3), (3, 5), (4, 4), (4, 6), (5, 7), (6, 6), (6, 9)]
for Nx, Ny in sizes:
    U, S = walk(Nx, Ny); D = 4 * Nx * Ny
    St, Ut, Mx, My, Tx, Ty, V = torus(Nx, Ny)
    Dt = St.shape[0]; I = np.eye(Dt)
    Peven = 0.25 * (I + Mx) @ (I + My)
    cx = 0.5 * (Tx + Tx.T); cy = 0.5 * (Ty + Ty.T)
    Ix = V.T @ cx @ V; Iy = V.T @ cy @ V
    Ixe, Iye = Ix_explicit(Nx, Ny), Iy_explicit(Nx, Ny)
    C4 = haar(4); Cf = np.kron(np.eye(Nx * Ny), C4)
    comm = lambda A, B: nrm(A @ B - B @ A)
    bx = np.kron(np.kron(bnd(Nx), np.eye(Ny)), sig_x @ C4 - C4 @ sig_x) * 0.5
    tm = tau(Nx); Tp = 0.5 * (tm + tm.T) + 0.5 * bnd(Nx); Tm = 0.5 * (tm + tm.T) - 0.5 * bnd(Nx)
    Ixch = np.kron(np.kron(Tp, np.eye(Ny)), np.eye(4) - P(hm)) + np.kron(np.kron(Tm, np.eye(Ny)), P(hm))
    print(f"{Nx}x{Ny}: V'V-1={nrm(V.T@V-np.eye(D)):.0e} VV'-Peven={nrm(V@V.T-Peven):.0e} trPeven={np.trace(Peven):.0f}/D={D} "
          f"M^2-1={nrm(Mx@Mx-I)+nrm(My@My-I):.0e} [Mx,My]={comm(Mx,My):.0e} [St,M]={comm(St,Mx)+comm(St,My):.0e} "
          f"StV-VS={nrm(St@V-V@S):.0e} UtV-VU={nrm(Ut@V-V@U):.0e} MxTxMx-Tx'={nrm(Mx@Tx@Mx-Tx.T):.0e} "
          f"| Ix-expl={nrm(Ix-Ixe):.0e} Iy-expl={nrm(Iy-Iye):.0e} Ix-chan={nrm(Ixe-Ixch):.0e} [Ix,Iy]={comm(Ixe,Iye):.0e} "
          f"[Ix,S]={comm(Ixe,S):.0e} [Iy,S]={comm(Iye,S):.0e} [Ix,U]={comm(Ixe,U):.0e} [Iy,U]={comm(Iye,U):.0e} "
          f"[Ix,C]-formula={nrm((Ixe@Cf-Cf@Ixe)-bx):.0e} [Ix,U_C(randomC)]={comm(Ixe,S@Cf):.2f}")

# ---------- 3. joint spectrum, algebra dimensions, global identity, wave eq, psi content
def joint_tuples(ops, tol=1e-7):
    # simultaneous diagonalization via random linear combination of the commuting normal ops
    A = sum(rng.normal() * o for o in ops)
    w, Vv = np.linalg.eig(A)
    # cluster tuples
    tups = []
    for k in range(Vv.shape[1]):
        v = Vv[:, k] / nrm(Vv[:, k])
        tups.append(tuple(np.round([(v.conj() @ o @ v) for o in ops], 6)))
    return tups
for Nx, Ny in [(2, 2), (3, 3), (3, 5), (4, 6), (5, 7), (6, 6), (6, 9), (4, 4)]:
    U, S = walk(Nx, Ny); D = 4 * Nx * Ny; N = Nx * Ny
    Ix, Iy = Ix_explicit(Nx, Ny), Iy_explicit(Nx, Ny)
    Hc = 0.5 * (U + U.T); Hs = (U - U.T) / 2j
    tI = set(joint_tuples([Ix, Iy]))
    tAll = joint_tuples([Ix, Iy, Hc, Hs])
    nd = len(set(tAll))
    ev = np.linalg.eigvals(U)
    ndeg_U = len(set(np.round(ev, 6)))
    Id = np.eye(D)
    glob = nrm((U @ U - Id) @ (U @ U + (Ix + Iy) @ U + Id))
    # projector onto dispersive subspace: kernel complement of (U^2-1)
    w, Vv = np.linalg.eig(U)
    disp = Vv[:, abs(w ** 2 - 1) > 1e-8]
    Qd, _ = np.linalg.qr(disp)
    wave = nrm(((U + U.T) + (Ix + Iy)) @ Qd)
    flat = Vv[:, abs(w ** 2 - 1) < 1e-8]; Qf, _ = np.linalg.qr(flat)
    wave_flat = nrm(((U + U.T) + (Ix + Iy)) @ Qf)
    print(f"{Nx}x{Ny}: #distinct (Ix,Iy) = {len(tI)} (NxNy+Nx+Ny={N+Nx+Ny}); #distinct (Ix,Iy,U) tuples = {nd} (D={D}); "
          f"#distinct eig(U)={ndeg_U}; global identity |.|={glob:.1e}; dim disp={Qd.shape[1]} (2N-2={2*N-2}); "
          f"|(U+U^dag+Ix+Iy)P_disp|={wave:.1e}; on flat={wave_flat:.2f}")

# psi^pm monopole/quadrupole content (main.tex 3369-3372)
for (cxv, cyv) in [(0.3, -0.5), (0.4, 0.4)]:
    phi = np.arccos(-(cxv + cyv) / 2); e = np.exp(1j * phi)
    al, be = e + cyv, -(e + cxv)
    print(f"cx={cxv},cy={cyv}: <s-part> a+b coeff ~ {al+be:.3f} ; <d-part> a-b coeff ~ {al-be:.3f} (2i sin phi={2j*np.sin(phi):.3f})")
