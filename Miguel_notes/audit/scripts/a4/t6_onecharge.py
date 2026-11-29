"""Test of 'breaking only I_x never produces chaos' with C1 = G exp(-i th V'), V' = |h+><h-| + h.c."""
import numpy as np
from walk import *
from t2_symm import Iop

def r_of(ph):
    ph = np.sort(ph); s = np.diff(ph); a, b = s[:-1], s[1:]
    mx = np.maximum(a, b); ok = mx > 1e-12
    return (np.minimum(a, b)[ok] / mx[ok])

Vp = np.outer(hp, hm) + np.outer(hm, hp)
def C1(th):
    return G @ expm_herm(Vp, th)

for th in [0.4, 1.0]:
    C = C1(th)
    print(f"th={th}: unitary {np.abs(C.conj().T@C-np.eye(4)).max():.1e}, [C,sx]={np.abs(C@sig_x-sig_x@C).max():.2f}, "
          f"[C,sy]={np.abs(C@sig_y-sig_y@C).max():.1e}, [C,J]={np.abs(C@J4-J4@C).max():.2f}, sym={np.abs(C-C.T).max():.2f}")
    for (Nx, Ny) in [(19, 13), (23, 17)]:
        U, Sm, Cf, Px, Py, R = walk(Nx, Ny, C)
        Iy = Iop(Nx, Ny, 'y'); Ix = Iop(Nx, Ny, 'x')
        print(f"  {Nx}x{Ny}: [U,Iy]={np.abs(U@Iy-Iy@U).max():.1e} [U,Ix]={np.abs(U@Ix-Ix@U).max():.2f} "
              f"[U,Py]={np.abs(U@Py-Py@U).max():.1e} [U,Px]={np.abs(U@Px-Px@U).max():.2f} [U,R]={np.abs(U@R-R@U).max():.2f}")
        ev = np.linalg.eigvals(U)
        ph = -np.angle(ev)
        # spectral symmetry phi -> -phi ?
        sym = np.max(np.min(np.abs(np.exp(1j*ph)[:, None] - np.exp(-1j*ph)[None, :]), axis=1))
        print(f"     spectrum symmetric under phi->-phi: max dist {sym:.1e}")
        D = U.shape[0]
        # Py sectors, full circle (no pairing assumed)
        rr = []
        for py in (1, -1):
            P = 0.5 * (np.eye(D) + py * Py); w, v = np.linalg.eigh(P); B = v[:, w > 0.5]
            e = np.linalg.eigvals(B.conj().T @ U @ B); p = -np.angle(e)
            p = p[(np.abs(p) > 1e-7) & (np.abs(np.abs(p) - np.pi) > 1e-7)]
            if sym < 1e-8:
                p = p[p > 0]
            rr.append(r_of(p))
        rr = np.concatenate(rr)
        print(f"     Py-resolved (Iy unresolved) <r> = {rr.mean():.3f} +- {rr.std()/np.sqrt(len(rr)):.3f} (n={len(rr)})")
        # Iy sectors: diagonalize Iy (Hermitian), group eigenvalues
        wI, vI = np.linalg.eigh(Iy)
        vals = np.unique(np.round(wI, 8))
        rs = []; dims = []
        for val in vals:
            B = vI[:, np.abs(wI - val) < 1e-6]
            e = np.linalg.eigvals(B.conj().T @ U @ B)
            dims.append(B.shape[1])
            p = -np.angle(e)
            p = p[(np.abs(p) > 1e-7) & (np.abs(np.abs(p) - np.pi) > 1e-7)]
            if sym < 1e-8: p = p[p > 0]
            if len(p) > 3: rs.append(r_of(p))
        rs_all = np.concatenate(rs)
        print(f"     #Iy sectors={len(vals)} dims={sorted(set(dims))}; within-sector <r> = {rs_all.mean():.3f} "
              f"(regular ladder => large); min level spacing ratio frac(r<0.1) = {np.mean(rs_all<0.1):.3f}")
