"""Common walk builder for audit a7. Conventions of BRIEF: sites 1..Nx x 1..Ny,
coin order (R,L,U,D), U = S (I x C), stay-and-reverse moving shift."""
import numpy as np
s2 = np.sqrt(2)
R_, L_, U_, D_ = 0, 1, 2, 3
DELTA = {0: (1, 0), 1: (-1, 0), 2: (0, 1), 3: (0, -1)}
BAR = {0: 1, 1: 0, 2: 3, 3: 2}
Q = np.array([[1, 0, 1, 0], [1, 0, -1, 0], [0, 1, 0, 1], [0, 1, 0, -1]]) / s2
J = np.array([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], float)
Gam = np.diag([1., 1, -1, -1])
G = np.full((4, 4), .5) - np.eye(4)
P = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]], float)
hm = np.array([1, -1, 0, 0]) / s2
vm = np.array([0, 0, 1, -1]) / s2
V = np.outer(hm, vm) + np.outer(vm, hm)
sigx = np.array([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], float)  # R<->L
sigy = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], float)  # U<->D
tau = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]], float)  # R<->U, L<->D


def expmH(H, t=1.0):
    """exp(-i t H) for Hermitian H"""
    w, v = np.linalg.eigh(H)
    return (v * np.exp(-1j * t * w)) @ v.conj().T


def CG(t):
    return G @ expmH(V, t)


BI = np.array([[-1, 0, 0, 1], [0, -1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]]) / s2
BII = np.array([[1, 0, 0, 1], [-1, 0, 0, 1], [0, 1, 1, 0], [0, -1, 1, 0]]) / s2
Fc = np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1j, -1j], [1, -1, -1j, 1j]]) / 2
Fp = np.array([[1, 1, 1, 1], [1, 1j, -1, -1j], [1, -1, 1, -1], [1, -1j, -1, 1j]]) / 2


def BIIt(t):
    return BII @ expmH(V, t)


def idx(x, y, d, Nx, Ny):
    return (((x - 1) * Ny) + (y - 1)) * 4 + d


def shift(Nx, Ny, kind='mov'):
    Dm = 4 * Nx * Ny
    S = np.zeros((Dm, Dm))
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            for d in range(4):
                dx, dy = DELTA[d]
                xx, yy = x + dx, y + dy
                inside = 1 <= xx <= Nx and 1 <= yy <= Ny
                if kind == 'mov':
                    tgt = idx(xx, yy, d, Nx, Ny) if inside else idx(x, y, BAR[d], Nx, Ny)
                else:  # flip-flop/self-loop
                    tgt = idx(xx, yy, BAR[d], Nx, Ny) if inside else idx(x, y, d, Nx, Ny)
                S[tgt, idx(x, y, d, Nx, Ny)] = 1
    return S


def walk(C, Nx, Ny, kind='mov'):
    return shift(Nx, Ny, kind) @ np.kron(np.eye(Nx * Ny), C)


def fprof(L, m):
    j = np.arange(1, L + 1)
    return np.sqrt((2 - (m == 0)) / L) * np.cos(np.pi * m / L * (j - .5))


def gprof(L, m):
    j = np.arange(1, L + 1)
    return np.sqrt((2 - (m == L)) / L) * np.sin(np.pi * m / L * (j - .5))


def sw_projectors(Nx, Ny):
    """List of (label, D x r isometry) for the standing-wave decomposition P_SW."""
    hp, vp = Q[:, 0], Q[:, 1]
    out = []
    for m in range(Nx):
        for n in range(Ny):
            vecs = [np.kron(np.kron(fprof(Nx, m), fprof(Ny, n)), hp),
                    np.kron(np.kron(fprof(Nx, m), fprof(Ny, n)), vp)]
            if m > 0:
                vecs.append(np.kron(np.kron(gprof(Nx, m), fprof(Ny, n)), hm))
            if n > 0:
                vecs.append(np.kron(np.kron(fprof(Nx, m), gprof(Ny, n)), vm))
            out.append((('K', m, n), np.array(vecs).T))
    for n in range(Ny):
        out.append((('EH', n), np.kron(np.kron(gprof(Nx, Nx), fprof(Ny, n)), hm)[:, None]))
    for m in range(Nx):
        out.append((('EV', m), np.kron(np.kron(fprof(Nx, m), gprof(Ny, Ny)), vm)[:, None]))
    return out


allowed = np.zeros((4, 4), bool)
allowed[:2, :2] = True
allowed[2, 2] = allowed[3, 3] = True


def coh(C):
    return Q.T @ C @ Q


def Lsw(C):
    return float((abs(coh(C)) ** 2)[~allowed].sum() / 4)


def Dg(a, b):
    return np.diag([np.exp(1j * a), np.exp(-1j * a), np.exp(1j * b), np.exp(-1j * b)])


def Lstar_grid(C, n=361):
    a = np.linspace(0, np.pi, n)
    best = (9, None)
    for aa in a:
        vals = [Lsw(Dg(aa, bb) @ C @ Dg(aa, bb)) for bb in a]
        k = int(np.argmin(vals))
        if vals[k] < best[0]:
            best = (vals[k], (aa, a[k]))
    return best


def split(C):
    p = abs(C) ** 2
    p = p[p > 1e-15]
    return float(-(p * np.log(p)).sum() / (4 * np.log(4)))


def Mq(C, q):
    q = np.diag(q)
    return float(min(np.linalg.norm(C @ q - q @ C) ** 2, np.linalg.norm(C @ q + q @ C) ** 2) / 8)
