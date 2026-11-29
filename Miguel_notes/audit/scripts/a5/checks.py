import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from math import gcd
from walk import *

rng = np.random.default_rng(1)
sizes = [(1, 3), (2, 2), (3, 2), (4, 4), (5, 3), (6, 4), (7, 5), (8, 6), (6, 9), (5, 5)]


def lcm(a, b):
    return a * b // gcd(a, b)


def perm_cycles(S):
    Dm = S.shape[0]
    img = np.argmax(S, axis=0)
    seen = np.zeros(Dm, bool); lens = []
    for s in range(Dm):
        if seen[s]:
            continue
        k = s; l = 0
        while not seen[k]:
            seen[k] = True; k = img[k]; l += 1
        lens.append(l)
    return lens


print("=== C1 shift: permutation, cycles, order, reflections, reversers ===")
for Nx, Ny in sizes:
    S = shift(Nx, Ny); Dm = S.shape[0]
    assert np.allclose(S.sum(0), 1) and np.allclose(S.sum(1), 1)
    lens = perm_cycles(S)
    from collections import Counter
    cnt = Counter(lens)
    # order
    P = np.eye(Dm); order = None
    for k in range(1, 4 * lcm(Nx, Ny) + 2):
        P = S @ P
        if np.allclose(P, np.eye(Dm)):
            order = k; break
    # reflections
    def geo(fx, fd):
        M = np.zeros((Dm, Dm))
        for x in range(1, Nx + 1):
            for y in range(1, Ny + 1):
                for d in range(4):
                    x2, y2 = fx(x, y); M[idx(x2, y2, fd[d], Nx, Ny), idx(x, y, d, Nx, Ny)] = 1
        return M
    Px = geo(lambda x, y: (Nx + 1 - x, y), [L, R, U, D_])
    Py = geo(lambda x, y: (x, Ny + 1 - y), [R, L, D_, U])
    Rr = Px @ Py
    J = np.kron(np.eye(Nx * Ny), Jl)
    Si = S.T
    ok_comm = all(np.allclose(S @ A, A @ S) for A in (Px, Py, Rr))
    ok_rev = all(np.allclose(A @ S @ A, Si) and np.allclose(A @ A, np.eye(Dm)) for A in (J, Px @ J, Py @ J, Rr @ J))
    RJ = Rr @ J
    # RJ leaves direction unchanged?
    dir_ok = all(np.argmax(RJ[:, idx(1, 1, d, Nx, Ny)]) % 4 == d for d in range(4))
    trR = np.trace(Rr)
    print(f"{Nx}x{Ny}: cycles {dict(cnt)} (expect {{2Nx:{Ny},2Ny:{Nx}}} merged), order {order} vs 2lcm={2*lcm(Nx,Ny)}, "
          f"[S,Px,Py,R]=0:{ok_comm}, reversers ok:{ok_rev}, RJ keeps d:{dir_ok}, TrR={trR:.0f}, TrPx={np.trace(Px):.0f}")
    if Nx == Ny:
        T = geo(lambda x, y: (y, x), [U, D_, R, L])
        Rot = geo(lambda x, y: (Nx + 1 - y, x), [U, D_, L, R])  # 90deg: R->U, U->L, L->D, D->R
        print(f"   square: [S,tau]=0:{np.allclose(S@T,T@S)}, [S,rot90]=0:{np.allclose(S@Rot,Rot@S)}")

print("\n=== C2 bulk plane-wave symbol Lambda(k) (psi ~ e^{+i k.r}) ===")
Nx, Ny = 9, 9; S = shift(Nx, Ny)
kx, ky = 0.7, -1.3
for d in range(4):
    chi = np.zeros(4); chi[d] = 1
    psi = np.zeros(4 * Nx * Ny, complex)
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            psi[idx(x, y, d, Nx, Ny)] = np.exp(1j * (kx * x + ky * y))
    out = S @ psi
    ratio = out[idx(5, 5, d, Nx, Ny)] / psi[idx(5, 5, d, Nx, Ny)]
    expect = [np.exp(-1j * kx), np.exp(1j * kx), np.exp(-1j * ky), np.exp(1j * ky)][d]
    print("dir", "RLUD"[d], "ratio at interior site matches Lambda:", np.isclose(ratio, expect))

print("\n=== C3 f,g orthonormality and moderotation endpoints ===")
for Lz in [1, 2, 3, 6, 7]:
    Fm = np.array([f(m, Lz) for m in range(Lz)]); Gm = np.array([g(m, Lz) for m in range(1, Lz + 1)])
    print(Lz, "f ON:", np.allclose(Fm @ Fm.T, np.eye(Lz)), " g ON:", np.allclose(Gm @ Gm.T, np.eye(Lz)),
          " <f_m,g_m>=0 (0<m<L):", all(abs(f(m, Lz) @ g(m, Lz)) < 1e-12 for m in range(1, Lz)))

print("\n=== C4 sectors: orthogonality, completeness, [S,P]=0 ===")
for Nx, Ny in sizes:
    S = shift(Nx, Ny); Dm = S.shape[0]
    secs = sectors(Nx, Ny)
    B = np.hstack([b for _, b in secs])
    ok_on = np.allclose(B.conj().T @ B, np.eye(B.shape[1]))
    ok_inv = all(np.allclose(S @ b, b @ (b.conj().T @ S @ b)) for _, b in secs)
    rsum = sum(b.shape[1] for _, b in secs)
    secs2 = sectors_ss(Nx, Ny)
    B2 = np.hstack([b for _, b in secs2])
    ok2 = np.allclose(B2.conj().T @ B2, np.eye(B2.shape[1])) and all(np.allclose(S @ b, b @ (b.conj().T @ S @ b)) for _, b in secs2)
    print(f"{Nx}x{Ny}: sum r = {rsum} (D={Dm}), orthonormal {ok_on}, all S-invariant {ok_inv}; sine-sine family complete+invariant {ok2 and B2.shape[1]==Dm}")

print("\n=== C5 shift mixes h+ with h- in the bulk (contradicts 'such mixing must come from coin') ===")
Nx, Ny = 6, 1; S = shift(Nx, Ny)
psi = prod(np.eye(Nx)[2], np.ones(1), Q[:, 0])   # h+ at site x=3
out = S @ psi
hm_weight = sum(abs(np.kron(np.eye(Nx)[x], Q[:, 2]) @ out) ** 2 for x in range(Nx))
print("weight in h- after one shift of a localized h+ state:", hm_weight)

print("\n=== C6 exactly solvable family: block spectra vs full ===")
for Nx, Ny in [(7, 5), (8, 6), (4, 4), (5, 3), (1, 3)]:
    for trial in range(3):
        if trial == 0:
            C = G.copy(); Cp = np.array([[0, 1], [1, 0]]); al = be = np.pi
        else:
            Cp = haar(2, rng); al, be = rng.uniform(0, 2 * np.pi, 2)
            Ct = np.zeros((4, 4), complex); Ct[:2, :2] = Cp; Ct[2, 2] = np.exp(1j * al); Ct[3, 3] = np.exp(1j * be)
            C = Q @ Ct @ Q.conj().T
        Uw = walk(C, Nx, Ny)
        ev_full = np.linalg.eigvals(Uw)
        ev_blk = []
        for m in range(Nx):
            for n in range(Ny):
                cx, sx = np.cos(np.pi * m / Nx), np.sin(np.pi * m / Nx)
                cy, sy = np.cos(np.pi * n / Ny), np.sin(np.pi * n / Ny)
                Smn = np.array([[cx, 0, -sx, 0], [0, cy, 0, -sy], [sx, 0, cx, 0], [0, sy, 0, cy]])
                Cb = np.zeros((4, 4), complex); Cb[:2, :2] = Cp; Cb[2, 2] = np.exp(1j * al); Cb[3, 3] = np.exp(1j * be)
                keep = [0, 1] + ([2] if m > 0 else []) + ([3] if n > 0 else [])
                Umn = (Smn @ Cb)[np.ix_(keep, keep)]
                ev_blk += list(np.linalg.eigvals(Umn))
        ev_blk += [-np.exp(1j * al)] * Ny + [-np.exp(1j * be)] * Nx
        ev_blk = np.array(ev_blk)
        # match multisets
        a = np.sort_complex(np.round(ev_full, 9)); b = np.sort_complex(np.round(ev_blk, 9))
        err = max(min(abs(e - ev_blk)) for e in ev_full)
        err2 = max(min(abs(e - ev_full)) for e in ev_blk)
        # also check projected-block equality directly (multiset via angle sort)
        af = np.sort(np.angle(ev_full)); ab = np.sort(np.angle(ev_blk))
        print(f"{Nx}x{Ny} trial{trial}: len {len(ev_full)}/{len(ev_blk)}, sorted-angle maxdiff {np.max(abs(af-ab)):.2e}")

print("\n=== C7 necessity: one forbidden cell nonzero -> some sector not invariant; Lsw = mean leak ===")
for Nx, Ny in [(5, 3), (4, 4)]:
    S = shift(Nx, Ny); secs = sectors(Nx, Ny); Dm = S.shape[0]
    for trial in range(4):
        C = haar(4, rng) if trial < 2 else (Q @ np.diag([1, 1, 1, 1]) @ Q.T)
        if trial == 2:  # block-diag except tiny h- <-> v- rotation
            th = 0.05; Ct = np.eye(4, dtype=complex); Ct[2:, 2:] = [[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]
            C = Q @ Ct @ Q.T
        if trial == 3:
            C = G
        Uw = walk(C, Nx, Ny)
        leak = 0
        maxleak = 0
        for _, b in secs:
            P = b @ b.conj().T
            l = np.linalg.norm((np.eye(Dm) - P) @ Uw @ b) ** 2
            leak += l; maxleak = max(maxleak, np.linalg.norm((np.eye(Dm) - P) @ Uw @ P))
        print(f"{Nx}x{Ny} trial{trial}: Lsw={Lsw(C):.6f}, (1/D)sum_a||(1-Pa)U Pa||_F^2={leak/Dm:.6f}, max_a ||(1-Pa)UPa||={maxleak:.3e}")

print("\n=== C8 invariance of Lsw ===")
C = haar(4, rng)
W2 = haar(2, rng)
Wb = np.zeros((4, 4), complex); Wb[:2, :2] = W2; Wb[2, 2] = np.exp(0.3j); Wb[3, 3] = np.exp(-1.1j)
Wphys = Q @ Wb @ Q.conj().T
sx = np.diag([1, 1, 1, 1])[[1, 0, 2, 3]]; sy = np.eye(4)[[0, 1, 3, 2]]; tau = np.eye(4)[[2, 3, 0, 1]]
rot = np.zeros((4, 4))  # R->U, U->L, L->D, D->R
for a_, b_ in [(R, U), (U, L), (L, D_), (D_, R)]:
    rot[b_, a_] = 1
print("Lsw(C)               ", Lsw(C))
print("Lsw(W C W^+), W in U(2)xU(1)xU(1):", Lsw(Wphys @ C @ Wphys.conj().T))
W2b = haar(2, rng); Wc = np.zeros((4, 4), complex); Wc[:2, :2] = W2b; Wc[2, 2] = 1j; Wc[3, 3] = 1
print("Lsw(W1 C W2) block-diag W1,W2:", Lsw(Wphys @ C @ (Q @ Wc @ Q.conj().T)))
print("Lsw(sx C sx), (sy..), (J..), (tau..), (rot..):", [round(Lsw(M @ C @ M.T), 10) for M in (sx, sy, Jl, tau, rot)])
print("Lsw(C^T), Lsw(C*), Lsw(C^+):", Lsw(C.T), Lsw(C.conj()), Lsw(C.conj().T))
print("Lsw(D C D) gauge a=.4,b=1.1:", Lsw(gaugeD(.4, 1.1) @ C @ gaugeD(.4, 1.1)))
# arbitrary unitary basis change in J=+1 subspace preserves 'one envelope per vector'
hpv = (Q[:, 0] + Q[:, 1]) / s2
print("basis vector (h+ + v+)/sqrt2 in physical comps:", np.round(hpv, 3))
# basis-free form
PiP = np.diag([1, 1, 1, 1]) * 0 + (np.eye(4) + Jl) / 2
PiH = np.diag([1, 1, 0, 0]) @ (np.eye(4) - Jl) / 2
PiV = np.diag([0, 0, 1, 1]) @ (np.eye(4) - Jl) / 2
bf = 1 - 0.25 * sum(np.linalg.norm(P @ C @ P) ** 2 for P in (PiP, PiH, PiV))
print("basis-free 1-1/4 sum ||Pi C Pi||^2:", bf)
# Lsw=0 => [C,J]=0
Ct = np.zeros((4, 4), complex); Ct[:2, :2] = haar(2, rng); Ct[2, 2] = 1j; Ct[3, 3] = -1
C0 = Q @ Ct @ Q.conj().T
print("block coin: [C,J]=0:", np.allclose(C0 @ Jl, Jl @ C0), " [C,sigma_x]=0:", np.allclose(C0 @ sx, sx @ C0))

print("\n=== C9 Lsw, L* of P (permutation), F_c, sine-sine coin; solvability of sine-sine coin ===")
P = tau.astype(complex)
Fc = 0.5 * np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1j, -1j], [1, -1, -1j, 1j]])
Css = Q @ np.block([[np.eye(2), np.zeros((2, 2))], [np.zeros((2, 2)), np.array([[0, 1], [1, 0]])]]) @ Q.T
for name, C in [("P", P), ("F_c", Fc), ("Grover", G), ("C_ss=1+1+sx", Css), ("J", Jl.astype(complex))]:
    print(f"{name}: unitary {np.allclose(C@C.conj().T,np.eye(4))}, Lsw={Lsw(C):.4f}, L*={Lstar(C):.4f}")
Dg = np.diag([1j, -1j, 1, 1])
print("D F_c D coherent:\n", np.round(Q.T @ Dg @ Fc @ Dg @ Q, 6))
Dst = gaugeD(np.pi / 2, np.pi / 2)
print("Lsw(Dst C_ss Dst) with a=b=pi/2:", Lsw(Dst @ Css @ Dst))
for Nx, Ny in [(5, 3), (4, 4)]:
    Uw = walk(Css, Nx, Ny); Dm = Uw.shape[0]
    print(f"C_ss on {Nx}x{Ny}: cos-cos family max leak:",
          max(np.linalg.norm((np.eye(Dm) - b @ b.conj().T) @ Uw @ b) for _, b in sectors(Nx, Ny)),
          " sine-sine family max leak:", max(np.linalg.norm((np.eye(Dm) - b @ b.conj().T) @ Uw @ b) for _, b in sectors_ss(Nx, Ny)))

print("\n=== C10 identity coin spectrum, periods; degeneracy comparison ===")
for Nx, Ny in [(7, 5), (8, 6), (8, 5)]:
    Uw = walk(np.eye(4), Nx, Ny)
    ev = np.linalg.eigvals(Uw)
    pred = [np.exp(1j * np.pi * k / Nx) for k in range(2 * Nx) for _ in range(Ny)] + [np.exp(1j * np.pi * k / Ny) for k in range(2 * Ny) for _ in range(Nx)]
    af = np.sort(np.angle(ev)); ap = np.sort(np.angle(np.array(pred)))
    # wrap issue at pi: compare via min distance
    err = max(min(abs(e - np.array(pred))) for e in ev)
    def maxdeg(ev):
        ang = np.round(np.angle(ev) % (2 * np.pi), 6)
        from collections import Counter
        return max(Counter(ang).values())
    UJ = walk(Jl.astype(float), Nx, Ny)
    print(f"{Nx}x{Ny}: max|ev-pred| {err:.1e}, maxdeg(I) {maxdeg(ev)}, maxdeg(J coin) {maxdeg(np.linalg.eigvals(UJ))}, "
          f"maxdeg(P coin) {maxdeg(np.linalg.eigvals(walk(P.real, Nx, Ny)))}")

print("\n=== C11 fig13 numbers: identity and Grover phases in K_32 on 12x9 ===")
Nx, Ny, m, n = 12, 9, 3, 2
cx, sx_ = np.cos(np.pi * m / Nx), np.sin(np.pi * m / Nx)
cy, sy_ = np.cos(np.pi * n / Ny), np.sin(np.pi * n / Ny)
Smn = np.array([[cx, 0, -sx_, 0], [0, cy, 0, -sy_], [sx_, 0, cx, 0], [0, sy_, 0, cy]])
Gb = np.zeros((4, 4)); Gb[0, 1] = Gb[1, 0] = 1; Gb[2, 2] = Gb[3, 3] = -1
print("identity phases:", np.round(np.sort(np.angle(np.linalg.eigvals(Smn))), 4))
print("Grover phases:", np.round(np.sort(np.angle(np.linalg.eigvals(Smn @ Gb))), 4))
