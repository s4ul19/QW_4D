import numpy as np
from qw import *
np.set_printoptions(precision=4, suppress=True)


def posop(Nx, Ny, fpos, Mdir):
    """operator |x,y,d> -> |fpos(x,y), Mdir d> (Mdir a 4x4 permutation/signed matrix)."""
    D = 4 * Nx * Ny
    O = np.zeros((D, D), complex)
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            xx, yy = fpos(x, y)
            for d in range(4):
                for e in range(4):
                    if Mdir[e, d] != 0:
                        O[idx(xx, yy, e, Nx, Ny), idx(x, y, d, Nx, Ny)] = Mdir[e, d]
    return O


print("== uniform / checkerboard ==")
for (Nx, Ny) in [(5, 3), (4, 6)]:
    N = Nx * Ny
    u = np.ones(N) / np.sqrt(N)
    chi = np.array([(-1) ** (x + y) for x in range(1, Nx + 1) for y in range(1, Ny + 1)]) / np.sqrt(N)
    S = shift(Nx, Ny)
    hp, vp = Q[:, 0], Q[:, 1]
    for v, lab, ev in [(np.kron(u, hp), 'u h+', 1), (np.kron(u, vp), 'u v+', 1), (np.kron(chi, hm), 'chi h-', -1), (np.kron(chi, vm), 'chi v-', -1)]:
        print(Nx, Ny, lab, 'S v - ev v:', np.abs(S @ v - ev * v).max())
    th = 0.8
    U = walk(CG(th), Nx, Ny)
    B = np.array([np.kron(u, hp), np.kron(u, vp), np.kron(chi, hm), np.kron(chi, vm)]).T
    Ur = B.T @ U @ B
    print('  restricted U on 4 special states:', np.round(np.linalg.eigvals(Ur), 4), ' invariance err', np.abs(U @ B - B @ Ur).max(),
          ' expected', np.round([1, -1, np.exp(1j * th), np.exp(-1j * th)], 4))
    # checkerboard projector in SW labels: weights on sectors
    projs = sw_projectors(Nx, Ny)
    wts = [(lab, np.linalg.norm(V.conj().T @ np.kron(chi, hm)) ** 2) for lab, V in projs]
    print('  chi h- support:', [(l, round(w, 3)) for l, w in wts if w > 1e-10])

print("\n== reversing operators ==")
Nx, Ny = 5, 4
S = shift(Nx, Ny)
Px = posop(Nx, Ny, lambda x, y: (Nx + 1 - x, y), sigx)
Py = posop(Nx, Ny, lambda x, y: (x, Ny + 1 - y), sigy)
Rr = Px @ Py
Jc = np.kron(np.eye(Nx * Ny), J)
pairs = [('J', Jc, J), ('PxJ', Px @ Jc, sigy), ('PyJ', Py @ Jc, sigx), ('RJ', Rr @ Jc, np.eye(4))]
for name, Pop, sig in pairs:
    dirpart = Pop[:4, :4]  # not reliable; check structure separately
    print(name, 'PSP=S^-1:', np.abs(Pop @ S @ Pop - S.T).max())
# test A = CC^+ P K with real-generator variant (sigma_y relation) and with C_rot (J relation)
c, s = np.cos(np.pi / 3), np.sin(np.pi / 3)
Ct = np.zeros((4, 4)); Ct[:2, :2] = [[0, 1], [1, 0]]; Ct[2:, 2:] = [[-c, s], [-s, -c]]
Creal = Q @ Ct @ Q.T
eta = np.pi / 4
Re = np.array([[np.cos(eta), -np.sin(eta)], [np.sin(eta), np.cos(eta)]])
Crot = np.kron(np.eye(2), Re) @ expmH(P, 0.7)
for cname, C in [('real-variant', Creal), ('C_rot(0.7)', Crot), ('C_G(0.7)', CG(0.7))]:
    U = walk(C, Nx, Ny)
    CC = np.kron(np.eye(Nx * Ny), C)
    for name, Pop, sig in pairs:
        cond = np.allclose(sig @ C @ sig, C.T)
        # A = CC^+ P K: A U A^-1 = CC^+ P conj(U) P CC
        AUA = CC.conj().T @ Pop @ U.conj() @ Pop @ CC
        A2 = CC.conj().T @ Pop @ CC.conj().T.conj() @ Pop  # (CC^+ P K)^2 = CC^+ P conj(CC^+) P
        A2 = CC.conj().T @ Pop @ CC.T @ Pop
        print(f"  {cname:12s} {name:4s} sigma C sigma = C^T: {cond!s:5s}  ||AUA^-1 - U^-1||={np.abs(AUA - U.conj().T).max():.1e}  ||A^2-I||={np.abs(A2-np.eye(len(U))).max():.1e}")
# spec equivalences
C = BII
e1 = np.sort_complex(np.round(np.linalg.eigvals(walk(C, Nx, Ny)), 8))
e2 = np.sort_complex(np.round(np.linalg.eigvals(walk(J @ C.T @ J, Nx, Ny)), 8))
print('spec U_C = spec U_{JC^TJ} (B_II):', np.abs(e1 - e2).max())
print('U_{conj C} = conj U_C:', np.abs(walk(BII.conj() * 1j, Nx, Ny) - (walk(BII * (-1j), Nx, Ny)).conj()).max())

print("\n== Grover: scalar T, flip-flop correspondence ==")
for (Nx, Ny) in [(7, 5), (6, 4), (5, 5)]:
    N = Nx * Ny
    sv = np.ones(4) / 2
    A = np.kron(np.eye(N), sv[:, None])
    Sff = shift(Nx, Ny, 'ff')
    Smov = shift(Nx, Ny)
    Jc = np.kron(np.eye(N), J)
    print(Nx, Ny, 'S_mov = J S_ff:', np.abs(Smov - Jc @ Sff).max(), ' S_ff^2=I:', np.abs(Sff @ Sff - np.eye(4 * N)).max(),
          ' Tr S_ff =', np.trace(Sff), '(2Nx+2Ny =', 2 * Nx + 2 * Ny, ')  S_mov^2=I?', np.allclose(Smov @ Smov, np.eye(4 * N)))
    T = A.T @ Sff @ A
    # adjacency + missing counts
    Adj = np.zeros((N, N)); miss = np.zeros(N)
    sites = [(x, y) for x in range(1, Nx + 1) for y in range(1, Ny + 1)]
    for i, (x, y) in enumerate(sites):
        for d in range(4):
            dx, dy = DELTA[d]
            if (x + dx, y + dy) in sites:
                Adj[sites.index((x + dx, y + dy)), i] = 1
            else:
                miss[i] += 1
    print('   T = (Adj+diag(miss))/4:', np.abs(T - (Adj + np.diag(miss)) / 4).max())
    mu = np.sort(np.linalg.eigvalsh(T))
    mu_th = np.sort([.5 * (np.cos(np.pi * m / Nx) + np.cos(np.pi * n / Ny)) for m in range(Nx) for n in range(Ny)])
    print('   mu spectrum err', np.abs(mu - mu_th).max())
    Qc = np.kron(np.eye(N), J @ Gam)
    Umov = walk(G, Nx, Ny)
    Uff = walk(G, Nx, Ny, 'ff')
    print('   U_mov = -Q U_ff Q^+ :', np.abs(Umov + Qc @ Uff @ Qc.T).max())
    ev_m = np.linalg.eigvals(Umov); ev_f = np.linalg.eigvals(Uff)
    cnt = lambda ev, z: int(np.sum(abs(ev - z) < 1e-8))
    print(f'   mov n(+1)={cnt(ev_m,1)} (N+Nx+Ny={N+Nx+Ny}) n(-1)={cnt(ev_m,-1)} (N-Nx-Ny+2={N-Nx-Ny+2}); ff n(+1)={cnt(ev_f,1)} n(-1)={cnt(ev_f,-1)}')
    # eigenvector construction
    w, F = np.linalg.eigh(T)
    worst = 0
    for k in range(N):
        if abs(w[k]) < 1 - 1e-9:
            lam = w[k] + 1j * np.sqrt(1 - w[k] ** 2)
            f = F[:, k]
            phi = Qc @ (A @ f - lam * Sff @ A @ f)
            res = np.linalg.norm(Umov @ phi + lam * phi) / np.linalg.norm(phi)
            worst = max(worst, res)
    print('   max residual of U_G phi = -lambda phi :', worst)

print("\n== square D4 labels: scalar vs Floquet ==")
Nx = Ny = 5
N = 25
sv = np.ones(4) / 2
A = np.kron(np.eye(N), sv[:, None])
Sff = shift(Nx, Ny, 'ff')
T = A.T @ Sff @ A
Qc = np.kron(np.eye(N), J @ Gam)
Umov = walk(G, Nx, Ny)
# scalar ops
def scal(f):
    O = np.zeros((N, N))
    for x in range(1, 6):
        for y in range(1, 6):
            xx, yy = f(x, y)
            O[(xx - 1) * 5 + yy - 1, (x - 1) * 5 + y - 1] = 1
    return O
c4 = lambda x, y: (6 - y, x)  # rotation by 90: (x,y)->(-y,x) about centre
sd = lambda x, y: (y, x)
sv_ = lambda x, y: (6 - x, y)
rot_dir = np.zeros((4, 4))
# rotation by 90 deg maps R->U, U->L, L->D, D->R
for a, b in [(0, 2), (2, 1), (1, 3), (3, 0)]:
    rot_dir[b, a] = 1
full_c4 = posop(5, 5, c4, rot_dir)
full_sd = posop(5, 5, sd, tau)
full_sv = posop(5, 5, sv_, sigx)
Smov = shift(5, 5)
print('full ops commute with S and U_G:', [np.abs(O @ Umov - Umov @ O).max() for O in (full_c4, full_sd, full_sv)])
w, F = np.linalg.eigh(T)
labels = []
for k in range(N):
    f = F[:, k]
    if abs(w[k]) < 1 - 1e-9:
        lam = w[k] + 1j * np.sqrt(1 - w[k] ** 2)
        phi = Qc @ (A @ f - lam * Sff @ A @ f)
        # only for nondegenerate mu
        if np.sum(abs(w - w[k]) < 1e-9) == 1:
            sc = [f @ scal(g) @ f for g in (c4, sd, sv_)]
            fl = [np.vdot(phi, O @ phi).real / np.vdot(phi, phi).real for O in (full_c4, full_sd, full_sv)]
            labels.append((round(w[k], 3), np.round(sc, 3), np.round(fl, 3)))
for l in labels:
    print('mu', l[0], 'scalar chars (c4,s_d,s_v)', l[1], ' Floquet', l[2])

print("\n== E-row count for 60x60 Grover ==")
L = 60
cnt = sum(1 for m in range(L) for n in range(L) if (m + n) % 2 == 1) // 2
print('number of E copies (unordered {m,n} with m+n odd) =', cnt, '-> positive-branch levels', cnt, ', full-circle', 2 * cnt)

print("\n== modified Grover square sectors (Tr of group elements) ==")
for L in [5, 6, 23]:
    D = 4 * L * L
    # traces analytic: R, Sigma, R Sigma have no fixed position-direction states
    # numeric for L=5,6
    if L < 10:
        Sg = posop(L, L, lambda x, y: (y, x), tau)
        Rr = posop(L, L, lambda x, y: (L + 1 - x, L + 1 - y), J)
        print(L, 'Tr R', np.trace(Rr).real, 'Tr Sigma', np.trace(Sg).real, 'Tr R Sigma', np.trace(Rr @ Sg).real, '-> sector dim', D // 4,
              ' [U,Sigma]', np.abs(walk(CG(np.pi / 3), L, L) @ Sg - Sg @ walk(CG(np.pi / 3), L, L)).max())
print('23x23: sector dim = 4*529/4 =', 529)
