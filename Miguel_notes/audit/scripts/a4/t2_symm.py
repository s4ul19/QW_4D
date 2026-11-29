import numpy as np
from walk import *

def nrm(M):
    return np.abs(M).max()

def Iop(Nx, Ny, axis):
    """I_x or I_y of main2 eq (Ixdef)/(Iydef)"""
    def tau(L):
        t = np.zeros((L, L));
        for j in range(L - 1): t[j + 1, j] = 1
        return t
    def ends(L):
        e = np.zeros((L, L)); e[0, 0] = e[-1, -1] = 1; return e
    if axis == 'x':
        return (np.kron(np.kron(0.5 * (tau(Nx) + tau(Nx).T), np.eye(Ny)), np.eye(4))
                + np.kron(np.kron(0.5 * ends(Nx), np.eye(Ny)), sig_x))
    return (np.kron(np.kron(np.eye(Nx), 0.5 * (tau(Ny) + tau(Ny).T)), np.eye(4))
            + np.kron(np.kron(np.eye(Nx), 0.5 * ends(Ny)), sig_y))

for (Nx, Ny) in [(5, 4), (6, 4), (7, 5), (5, 5)]:
    N = Nx * Ny; Dm = 4 * N
    print(f"===== {Nx}x{Ny} =====")
    # spatial inversion P0 (d unchanged), Jfull
    _, _, _, Rr = perms(Nx, Ny)
    Jf = np.kron(np.eye(N), J4)
    Ix = Iop(Nx, Ny, 'x'); Iy = Iop(Nx, Ny, 'y')
    Gam = np.kron(np.eye(N), np.diag([1., 1, -1, -1]))
    for th in [0.0, 0.37, np.pi / 3, np.pi / 2]:
        U, Sm, Cf, Px, Py, R = walk(Nx, Ny, CG(th))
        P0 = R @ Jf
        Ui = U.conj().T
        # A = Cdag P0 K : A U A^-1 = Cdag P0 conj(U) P0 C  ; A^2 = Cdag P0 conj(Cdag) P0
        A1 = Cf.conj().T @ P0
        A2 = Cf.conj().T @ Jf
        def rev(M):  # M K U K M^-1 vs U^-1  (M K)^-1 = K M^-1
            return nrm(M @ U.conj() @ np.linalg.inv(M) - Ui), nrm(M @ M.conj() - np.eye(Dm))
        out = dict(
            S_unit=nrm(Sm.T @ Sm - np.eye(Dm)),
            UR=nrm(U @ R - R @ U), UPx=nrm(U @ Px - Px @ U), UPy=nrm(U @ Py - Py @ U),
            UIx=nrm(U @ Ix - Ix @ U), UIy=nrm(U @ Iy - Iy @ U), IxIy=nrm(Ix @ Iy - Iy @ Ix),
            A_P0=rev(A1), A_J=rev(A2),
            PxK=nrm(Px @ U.conj() @ Px - U), PyK=nrm(Py @ U.conj() @ Py - U), K=nrm(U.conj() - U),
            A_R=nrm(A1 @ R.conj() - R @ A1),
            Gam=nrm(walk(Nx, Ny, CG(np.pi - th))[0] + Gam @ U @ Gam),
        )
        if Nx == Ny:
            # diagonal reflection tau: (x,y,d)->(y,x,tau d), R<->U, L<->D
            T = np.zeros((Dm, Dm)); tmap = [2, 3, 0, 1]
            for x in range(1, Nx + 1):
                for y in range(1, Ny + 1):
                    for d in range(4):
                        T[idx(Nx, Ny, y, x, tmap[d]), idx(Nx, Ny, x, y, d)] = 1
            out['Utau'] = nrm(U @ T - T @ U)
        print(f" th={th:.3f}", {k: (np.round(v, 3) if not isinstance(v, tuple) else tuple(np.round(v, 3))) for k, v in out.items()})
        # special eigenstates
        if th > 0:
            u = np.ones(N) / np.sqrt(N)
            chi = np.array([(-1) ** (x + y) for x in range(1, Nx + 1) for y in range(1, Ny + 1)]) / np.sqrt(N)
            st = {'+1 (u x s)': (np.kron(u, (hp + vp) / s2), 1),
                  '-1 (u x d)': (np.kron(u, (hp - vp) / s2), -1),
                  'e^{-i th}? chi x (h-+v-)': (np.kron(chi, (hm + vm) / s2), np.exp(-1j * th)),
                  'e^{+i th}? chi x (h--v-)': (np.kron(chi, (hm - vm) / s2), np.exp(1j * th))}
            for k, (v, lam) in st.items():
                print(f"     {k}: |Uv - lam v| = {np.abs(U @ v - lam * v).max():.1e}")
        if abs(th - np.pi / 2) < 1e-12:
            W0 = np.diag(np.array([(-1) ** (x + y) * np.array([-1j, 1j, -1j, 1j])[d]
                                   for x in range(1, Nx + 1) for y in range(1, Ny + 1) for d in range(4)]))
            V0 = W0 @ Px
            sgn = (-1) ** (Nx + Ny + 1)
            print(f"     V0 U V0^+ - iU: {nrm(V0@U@V0.conj().T - 1j*U):.1e};  V0 R - (-1)^(Nx+Ny+1) R V0: {nrm(V0@R - sgn*R@V0):.1e}"
                  f"  V0^2 = +-Gam? {min(nrm(V0@V0-Gam), nrm(V0@V0+Gam)):.1e}")
