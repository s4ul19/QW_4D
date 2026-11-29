"""Flat-band cages and resolved standing-wave flat states: S_cp, rho_coin structure."""
import numpy as np
from walk import *

Nx, Ny = 9, 7
U = walk(Nx, Ny)
D = 4 * Nx * Ny

def local_eigvecs(sites, lam):
    cols = [idx(x, y, c, Nx, Ny) for (x, y) in sites for c in range(4)]
    P = np.zeros((D, len(cols)))
    for k, cidx in enumerate(cols):
        P[cidx, k] = 1
    M = (U - lam * np.eye(D)) @ P
    u, s, vh = np.linalg.svd(M)
    null = vh[s < 1e-10] if len(s) else None
    null = vh[np.sum(s > 1e-10):]
    return [P @ v for v in null]

def report(name, vecs):
    for v in vecs:
        scp, sx_, sy_, ev = entropies(v, Nx, Ny)
        rc = (v.reshape(-1, 4).conj().T @ v.reshape(-1, 4)) / np.vdot(v, v).real
        print(f"  {name}: S_cp={scp:.4f}  rho_coin eig={np.round(ev,4)}  <s|rho|s>={s_vec@rc@s_vec:.3f} <d|rho|d>={d_vec@rc@d_vec:.3f} <h-|rho|h->={hm@rc@hm:.3f} <v-|rho|v->={vm@rc@vm:.3f}")
        amp = {k: np.round(v[k], 3) for k in np.nonzero(np.abs(v) > 1e-9)[0]}
        print("     amplitudes (site,coin):", {(k // 4 // Ny + 1, k // 4 % Ny + 1, 'RLUD'[k % 4]): a for k, a in amp.items()})

for lam in (+1, -1):
    print(f"lambda={lam}")
    report("bulk plaquette {4,5}x{3,4}", local_eigvecs([(4, 3), (5, 3), (4, 4), (5, 4)], lam))
    report("bottom wall pair (4,1),(5,1)", local_eigvecs([(4, 1), (5, 1)], lam))
    report("corner (1,1)", local_eigvecs([(1, 1)], lam))

# resolved flat states psi^(+1)_mn, psi^(-1)_mn (eqs psiflatp/psiflatm), and their S_cp
def flat_state(m, n, Nx, Ny, which):
    k, q = np.pi * m / Nx, np.pi * n / Ny
    phi = np.arccos(-0.5 * (np.cos(k) + np.cos(q)))
    fx, fy = f_env(m, Nx), f_env(n, Ny)
    a, b = ket(fx, fy, hp), ket(fx, fy, vp)
    c = ket(g_env(m, Nx), fy, hm) if m > 0 else 0 * a
    d = ket(fx, g_env(n, Ny), vm) if n > 0 else 0 * a
    if which == +1:
        v = (np.cos(k/2)*np.cos(q/2)*(a+b) + np.sin(k/2)*np.cos(q/2)*c + np.cos(k/2)*np.sin(q/2)*d) / (np.sqrt(2)*np.sin(phi/2))
    else:
        v = (np.sin(k/2)*np.sin(q/2)*(a+b) - np.cos(k/2)*np.sin(q/2)*c - np.sin(k/2)*np.cos(q/2)*d) / (np.sqrt(2)*np.cos(phi/2))
    return v

for (Nx, Ny) in [(9, 7), (19, 13), (12, 12), (15, 9)]:
    U = walk(Nx, Ny)
    for which in (+1, -1):
        smax = 0; smin = 9; arg = None; res = 0; ddark = 0; sdark_violation = 0; nn = 0
        for m in range(Nx):
            for n in range(Ny):
                if (m, n) == (0, 0):
                    continue
                if which == -1 and (m == 0 or n == 0):
                    continue  # edge blocks have no -1 state
                v = flat_state(m, n, Nx, Ny, which)
                if abs(np.linalg.norm(v) - 1) > 1e-9:
                    print("norm issue", m, n, np.linalg.norm(v))
                res = max(res, np.linalg.norm(U @ v - which * v))
                scp, _, _, ev = entropies(v, Nx, Ny)
                A = v.reshape(-1, 4)
                rc = A.conj().T @ A
                ddark = max(ddark, abs(d_vec @ rc @ d_vec))
                sdark_violation = max(sdark_violation, abs(s_vec @ rc @ s_vec))
                nn += 1
                if scp > smax:
                    smax, arg = scp, (m, n)
                smin = min(smin, scp)
        print(f"{Nx}x{Ny} lambda={which:+d}: #states={nn} max residual={res:.1e}  S_cp in [{smin:.4f},{smax:.4f}] (max at {arg});"
              f" max<d|rho|d>={ddark:.2e}  max<s|rho|s>={sdark_violation:.3f}   log2(3)={np.log2(3):.4f}")
