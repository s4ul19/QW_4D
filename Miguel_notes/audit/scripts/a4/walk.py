"""Independent builder for the reflecting-rectangle DTQW (main2 conventions).
Sites x=1..Nx, y=1..Ny; coin order (R,L,U,D); index = ((x-1)*Ny + (y-1))*4 + d.
S|r,d> = |r+delta_d,d> if inside else |r, dbar> (amplitude +1).  U = S (I (x) C).
"""
import numpy as np

R_, L_, U_, D_ = 0, 1, 2, 3
DELTA = [(1, 0), (-1, 0), (0, 1), (0, -1)]
OPP = [1, 0, 3, 2]
SX = [1, 0, 2, 3]   # sigma_x: R<->L
SY = [0, 1, 3, 2]   # sigma_y: U<->D

s2 = np.sqrt(2)
# columns h+, v+, h-, v-  (physical rows R,L,U,D)
Q = np.array([[1, 0, 1, 0], [1, 0, -1, 0], [0, 1, 0, 1], [0, 1, 0, -1]], dtype=float) / s2
G = 0.5 * np.ones((4, 4)) - np.eye(4)
J4 = np.zeros((4, 4)); J4[[0, 1, 2, 3], [1, 0, 3, 2]] = 1
sig_x = np.zeros((4, 4)); sig_x[[0, 1, 2, 3], SX] = 1
sig_y = np.zeros((4, 4)); sig_y[[0, 1, 2, 3], SY] = 1
hm = Q[:, 2]; vm = Q[:, 3]; hp = Q[:, 0]; vp = Q[:, 1]
Vop = np.outer(hm, vm) + np.outer(vm, hm)


def expm_herm(H, t):
    w, v = np.linalg.eigh(H)
    return (v * np.exp(-1j * t * w)) @ v.conj().T


def CG(theta):
    return G @ expm_herm(Vop, theta)


def CG_script(theta):
    c, s = np.cos(theta), np.sin(theta)
    return 0.5 * np.array([
        [-c, c, 1 + 1j * s, 1 - 1j * s],
        [c, -c, 1 - 1j * s, 1 + 1j * s],
        [1 + 1j * s, 1 - 1j * s, -c, c],
        [1 - 1j * s, 1 + 1j * s, c, -c]], dtype=complex)


def idx(Nx, Ny, x, y, d):
    return ((x - 1) * Ny + (y - 1)) * 4 + d


def perms(Nx, Ny):
    Dm = 4 * Nx * Ny
    S = np.zeros(Dm, int); Px = np.zeros(Dm, int); Py = np.zeros(Dm, int); Rr = np.zeros(Dm, int)
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            for d in range(4):
                i = idx(Nx, Ny, x, y, d)
                nx, ny = x + DELTA[d][0], y + DELTA[d][1]
                if 1 <= nx <= Nx and 1 <= ny <= Ny:
                    S[i] = idx(Nx, Ny, nx, ny, d)
                else:
                    S[i] = idx(Nx, Ny, x, y, OPP[d])
                Px[i] = idx(Nx, Ny, Nx + 1 - x, y, SX[d])
                Py[i] = idx(Nx, Ny, x, Ny + 1 - y, SY[d])
                Rr[i] = idx(Nx, Ny, Nx + 1 - x, Ny + 1 - y, OPP[d])
    return S, Px, Py, Rr


def pmat(p):
    """matrix M with M e_i = e_{p[i]}"""
    n = len(p); M = np.zeros((n, n)); M[p, np.arange(n)] = 1; return M


def walk(Nx, Ny, C):
    S, Px, Py, Rr = perms(Nx, Ny)
    N = Nx * Ny
    Cfull = np.kron(np.eye(N), C)
    Sm = pmat(S)
    return Sm @ Cfull, Sm, Cfull, pmat(Px), pmat(Py), pmat(Rr)


def sector_basis(Rperm, sign):
    """isometry onto R=sign eigenspace for permutation involution without fixed points"""
    n = len(Rperm); seen = np.zeros(n, bool); cols = []
    for i in range(n):
        if seen[i]:
            continue
        j = Rperm[i]; seen[i] = seen[j] = True
        if j == i:
            if sign == 1:
                v = np.zeros(n); v[i] = 1; cols.append(v)
            continue
        v = np.zeros(n); v[i] = 1; v[j] = sign; cols.append(v / s2)
    return np.array(cols).T


def rstats(phis):
    phis = np.sort(phis)
    s = np.diff(phis)
    a, b = s[:-1], s[1:]
    mx = np.maximum(a, b); mn = np.minimum(a, b)
    ok = mx > 1e-12
    r = mn[ok] / mx[ok]
    return r.mean(), r.std() / np.sqrt(len(r)), len(r)


def window(ev, eps=1e-7):
    phi = -np.angle(ev)
    return phi[(phi > eps) & (phi < np.pi - eps)]
