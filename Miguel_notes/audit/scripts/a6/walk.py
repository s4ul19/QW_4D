"""Common walk/coin definitions for audit a6 (main.tex coins chapters).
Conventions (brief): sites 1..Nx x 1..Ny, coin order (R,L,U,D), U = S (I x C),
stay-and-reverse with amplitude +1.  Index = 4*((x-1)*Ny+(y-1)) + d.
"""
import numpy as np
s2 = np.sqrt(2)
R_, L_, U_, D_ = 0, 1, 2, 3
DEL = {R_: (1, 0), L_: (-1, 0), U_: (0, 1), D_: (0, -1)}
BAR = {R_: L_, L_: R_, U_: D_, D_: U_}

def idx(x, y, d, Nx, Ny):
    return 4 * ((x - 1) * Ny + (y - 1)) + d

def shift(Nx, Ny):
    Dm = 4 * Nx * Ny
    S = np.zeros((Dm, Dm))
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            for d in range(4):
                dx, dy = DEL[d]
                xn, yn = x + dx, y + dy
                if 1 <= xn <= Nx and 1 <= yn <= Ny:
                    S[idx(xn, yn, d, Nx, Ny), idx(x, y, d, Nx, Ny)] = 1
                else:
                    S[idx(x, y, BAR[d], Nx, Ny), idx(x, y, d, Nx, Ny)] = 1
    return S

def walk(C, Nx, Ny, S=None):
    if S is None:
        S = shift(Nx, Ny)
    return S @ np.kron(np.eye(Nx * Ny), C)

def sitemap_op(Nx, Ny, f, coinmat):
    """Operator |x,y,d> -> sum_d' coinmat[d',d] |f(x,y), d'>"""
    Dm = 4 * Nx * Ny
    O = np.zeros((Dm, Dm), complex)
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            xn, yn = f(x, y)
            for d in range(4):
                for dp in range(4):
                    if coinmat[dp, d] != 0:
                        O[idx(xn, yn, dp, Nx, Ny), idx(x, y, d, Nx, Ny)] = coinmat[dp, d]
    return O

def diagop(Nx, Ny, fun):
    """diagonal operator with entries fun(x,y,d)"""
    Dm = 4 * Nx * Ny
    v = np.zeros(Dm, complex)
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            for d in range(4):
                v[idx(x, y, d, Nx, Ny)] = fun(x, y, d)
    return np.diag(v)

# local matrices
I4 = np.eye(4)
J = np.array([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], float)
sx = np.array([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], float)  # swaps R,L
sy = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], float)  # swaps U,D
Gam = np.diag([1, 1, -1, -1]).astype(float)
Q = np.array([[1, 0, 1, 0], [1, 0, -1, 0], [0, 1, 0, 1], [0, 1, 0, -1]]) / s2
allowed = np.zeros((4, 4), bool); allowed[:2, :2] = True; allowed[2, 2] = allowed[3, 3] = True

def coh(C):
    return Q.conj().T @ C @ Q

def Lsw(C):
    return float((abs(coh(C)) ** 2)[~allowed].sum() / 4)

def Dg(a, b):
    return np.diag([np.exp(1j * a), np.exp(-1j * a), np.exp(1j * b), np.exp(-1j * b)])

def Lstar_grid(C, n=361):
    """brute-force grid minimum of Lsw(D C D) over a,b in [0,pi) (period pi suffices: D->-D)."""
    a = np.linspace(0, np.pi, n, endpoint=False)
    best = (9, None)
    Ct = C
    for ai in a:
        for bi in a:
            v = Lsw(Dg(ai, bi) @ Ct @ Dg(ai, bi))
            if v < best[0]:
                best = (v, (ai, bi))
    # refine by local grid
    va, (a0, b0) = best
    h = np.pi / n
    for it in range(40):
        aa = np.linspace(a0 - h, a0 + h, 21); bb = np.linspace(b0 - h, b0 + h, 21)
        for ai in aa:
            for bi in bb:
                v = Lsw(Dg(ai, bi) @ Ct @ Dg(ai, bi))
                if v < va:
                    va, a0, b0 = v, ai, bi
        h /= 4
    return va, (a0, b0)

def split(C):
    p = abs(C) ** 2; p = p[p > 1e-15]
    return float(-(p * np.log(p)).sum() / (4 * np.log(4)))

def Mq(C, q):
    q = np.diag(q)
    return float(min(np.linalg.norm(C @ q - q @ C) ** 2, np.linalg.norm(C @ q + q @ C) ** 2) / 8)

q1, q2, q3 = [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]

def expmV(theta):
    """exp(-i theta V), V = |h-><v-| + |v-><h-| (real symmetric, V^3=V)"""
    hm = np.array([1, -1, 0, 0]) / s2; vm = np.array([0, 0, 1, -1]) / s2
    V = np.outer(hm, vm) + np.outer(vm, hm)
    return I4 - V @ V + np.cos(theta) * V @ V - 1j * np.sin(theta) * V, V

G = np.full((4, 4), .5) - np.eye(4)
P = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]], float)
F = np.array([[1j ** (j * k) for k in range(4)] for j in range(4)]) / 2
Fp = F.copy()
Fc = np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1j, -1j], [1, -1, -1j, 1j]]) / 2
BI = np.array([[-1, 0, 0, 1], [0, -1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]]) / s2
BII = np.array([[1, 0, 0, 1], [-1, 0, 0, 1], [0, 1, 1, 0], [0, -1, 1, 0]]) / s2

def CG(t):
    E, V = expmV(t)
    return G @ E

def BIIt(t):
    E, V = expmV(t)
    return BII @ E

def geom_ops(Nx, Ny):
    Px = sitemap_op(Nx, Ny, lambda x, y: (Nx + 1 - x, y), sx)
    Py = sitemap_op(Nx, Ny, lambda x, y: (x, Ny + 1 - y), sy)
    Rr = Px @ Py
    Jc = np.kron(np.eye(Nx * Ny), J)
    return Px, Py, Rr, Jc

def nrm(A):
    return np.abs(A).max()

def eigph(U):
    return np.angle(np.linalg.eigvals(U))

def match_spectra(a, b):
    zb = list(np.exp(1j * np.asarray(b))); err = 0
    for z in np.exp(1j * np.asarray(a)):
        k = int(np.argmin(np.abs(np.array(zb) - z))); err = max(err, abs(zb[k] - z)); zb.pop(k)
    return err
