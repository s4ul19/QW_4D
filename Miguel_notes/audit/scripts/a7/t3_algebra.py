import numpy as np
from qw import *
np.set_printoptions(precision=4, suppress=True)


def Wmatrix(U, projs):
    m = len(projs)
    W = np.zeros((m, m))
    for a, (_, Va) in enumerate(projs):
        UVa = U @ Va
        for b, (_, Vb) in enumerate(projs):
            W[b, a] = np.linalg.norm(Vb.conj().T @ UVa) ** 2
    return W


def components(W, tol=1e-10):
    m = W.shape[0]
    A = (W + W.T) > tol
    lab = -np.ones(m, int)
    c = 0
    for s in range(m):
        if lab[s] >= 0:
            continue
        stack = [s]
        lab[s] = c
        while stack:
            i = stack.pop()
            for j in np.nonzero(A[i])[0]:
                if lab[j] < 0:
                    lab[j] = c
                    stack.append(j)
        c += 1
    return lab, c


for (Nx, Ny) in [(9, 7), (6, 4), (5, 5)]:
    projs = sw_projectors(Nx, Ny)
    Vall = np.hstack([v for _, v in projs])
    print(f"\n== {Nx}x{Ny}: {len(projs)} SW sectors, completeness err", np.abs(Vall.conj().T @ Vall - np.eye(4 * Nx * Ny)).max())
    S = shift(Nx, Ny)
    print('  [S,P_a]=0 max err', max(np.abs(S @ v @ v.conj().T - v @ v.conj().T @ S).max() for _, v in projs))
    r = np.array([v.shape[1] for _, v in projs])
    for name, C in [('G', G), ('C_G(pi/3)', CG(np.pi / 3)), ('C_G(0.05)', CG(0.05)), ('B_I', BI), ('BII', BII)]:
        U = walk(C, Nx, Ny)
        W = Wmatrix(U, projs)
        D = 4 * Nx * Ny
        Lfull = 1 - np.trace(W) / D
        lab, nc = components(W)
        K = W / np.sqrt(np.outer(r, r))
        m = len(projs)
        Malg = (m - np.linalg.norm(K) ** 2) / (m - 1)
        info = ''
        if nc <= 5:
            sizes = [int(r[lab == c].sum()) for c in range(nc)]
            info = f' component dims {sizes}'
            if name == 'C_G(pi/3)':
                for c in range(nc):
                    labs = [projs[i][0] for i in np.nonzero(lab == c)[0]]
                    # rotation parity (-1)^(m+n) of members
                    par = set()
                    for l in labs:
                        if l[0] == 'K': par.add((-1) ** (l[1] + l[2]))
                        elif l[0] == 'EH': par.add((-1) ** (Nx + l[1]))
                        else: par.add((-1) ** (l[1] + Ny))
                    info += f'\n      comp {c}: {len(labs)} sectors, R-parities {par}, first {labs[:2]}'
        print(f"  {name:10s} L_full={Lfull:.6f} L_closed={Lsw(C):.6f} Malg={Malg:.4f} components={nc}{info}")

print("\n== escape formula identities on random partition ==")
rng = np.random.default_rng(3)
Nx, Ny = 4, 3
projs = sw_projectors(Nx, Ny)
r = np.array([v.shape[1] for _, v in projs])
U = walk(CG(0.9), Nx, Ny)
W = Wmatrix(U, projs)
m = len(projs)
K = W / np.sqrt(np.outer(r, r))
M1 = (m - np.linalg.norm(K) ** 2) / (m - 1)
# second form
tot = 0
Ps = [v @ v.conj().T for _, v in projs]
for a in range(m):
    X = U @ (Ps[a] / np.sqrt(r[a])) @ U.conj().T
    EX = sum(np.trace(Ps[b] @ X) / r[b] * Ps[b] for b in range(m))
    tot += np.linalg.norm(X - EX) ** 2
print('M form1', M1, 'form2', tot / (m - 1))
print('K sqrt(r) = sqrt(r):', np.abs(K @ np.sqrt(r) - np.sqrt(r)).max(), ' ||K||_F^2 >=1:', np.linalg.norm(K) ** 2)
q = rng.normal(size=m)
Qq = sum(q[a] * Ps[a] for a in range(m))
lhs = np.linalg.norm(U @ Qq - Qq @ U) ** 2
rhs1 = sum((q[a] - q[b]) ** 2 * W[b, a] for a in range(m) for b in range(m))
rhs2 = 2 * q @ (np.diag(r) - (W + W.T) / 2) @ q
print('commutator quadratic form:', lhs, rhs1, rhs2)
# basis algebra
Ub = walk(CG(0.9), 3, 2)
Dd = Ub.shape[0]
Mb = (Dd - (abs(Ub) ** 4).sum()) / (Dd - 1)
print('basis algebra Malg (non-monomial)', Mb, '; monomial P:', (Dd - (abs(walk(P, 3, 2)) ** 4).sum()) / (Dd - 1))
# binary groups at coin level & full walk
for C in [CG(0.7), BI]:
    for qv in ([1, 1, -1, -1], [1, -1, -1, 1]):
        q = np.diag(qv)
        Pp = (np.eye(4) + q) / 2
        p = .5 * np.linalg.norm(Pp @ C @ Pp) ** 2
        Mq_ = Mq(C, qv)
        # full walk, 4x3
        Uf = walk(C, 4, 3)
        Qf = np.kron(np.eye(12), Pp)
        pf = np.linalg.norm(Qf @ Uf @ Qf) ** 2 / (Uf.shape[0] / 2)
        print(f"q={qv}: coin 4p(1-p)={4*p*(1-p):.4f} Mq(2-Mq)={Mq_*(2-Mq_):.4f} | full-walk 4p(1-p)={4*pf*(1-pf):.4f}")
