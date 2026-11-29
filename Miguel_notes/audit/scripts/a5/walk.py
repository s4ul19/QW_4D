"""Independent reimplementation of the main/main2 model (NOT the QWMisc code).
Sites 1..Nx x 1..Ny, coin order (R,L,U,D), index = 4*((x-1)*Ny+(y-1)) + d.
Shift: move if inside, else stay and reverse (amplitude +1). U = S (I x C).
"""
import numpy as np
from math import gcd

R, L, U, D_ = 0, 1, 2, 3
DEL = {R: (1, 0), L: (-1, 0), U: (0, 1), D_: (0, -1)}
BAR = {R: L, L: R, U: D_, D_: U}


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


def walk(C, Nx, Ny):
    return shift(Nx, Ny) @ np.kron(np.eye(Nx * Ny), C)


s2 = np.sqrt(2)
Q = np.array([[1, 0, 1, 0], [1, 0, -1, 0], [0, 1, 0, 1], [0, 1, 0, -1]]) / s2  # cols h+,v+,h-,v-
G = 0.5 * np.ones((4, 4)) - np.eye(4)
Jl = np.array([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
FORB = np.ones((4, 4), bool)
FORB[:2, :2] = False
FORB[2, 2] = False
FORB[3, 3] = False


def Lsw(C):
    Ct = Q.conj().T @ C @ Q
    return 0.25 * np.sum(np.abs(Ct[FORB]) ** 2)


def gaugeD(a, b):
    return np.diag([np.exp(1j * a), np.exp(-1j * a), np.exp(1j * b), np.exp(-1j * b)])


def Lstar(C, n=181):
    best = 9
    for a in np.linspace(0, np.pi, n):
        for b in np.linspace(0, np.pi, n):
            Dg = gaugeD(a, b)
            best = min(best, Lsw(Dg @ C @ Dg))
    return best


def f(m, Lz):
    j = np.arange(1, Lz + 1)
    return np.sqrt((2 - (m == 0)) / Lz) * np.cos(np.pi * m / Lz * (j - 0.5))


def g(m, Lz):
    j = np.arange(1, Lz + 1)
    return np.sqrt((2 - (m == Lz)) / Lz) * np.sin(np.pi * m / Lz * (j - 0.5))


def prod(Fx, Fy, chi):
    return np.kron(np.kron(Fx, Fy), chi)


def haar(n, rng):
    Z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / s2
    q, r = np.linalg.qr(Z)
    return q * (np.diag(r) / abs(np.diag(r)))


def sectors(Nx, Ny, chans=None):
    """Return list of (label, matrix of orthonormal columns) for P_SW."""
    hp, vp, hm, vm = [Q[:, k] for k in range(4)]
    out = []
    for m in range(Nx):
        for n in range(Ny):
            cols = [prod(f(m, Nx), f(n, Ny), hp), prod(f(m, Nx), f(n, Ny), vp)]
            if m > 0:
                cols.append(prod(g(m, Nx), f(n, Ny), hm))
            if n > 0:
                cols.append(prod(f(m, Nx), g(n, Ny), vm))
            out.append(((m, n), np.array(cols).T))
    for n in range(Ny):
        out.append((('H', n), prod(g(Nx, Nx), f(n, Ny), hm)[:, None]))
    for m in range(Nx):
        out.append((('V', m), prod(f(m, Nx), g(Ny, Ny), vm)[:, None]))
    return out


def sectors_ss(Nx, Ny):
    """'sine-sine' family: h-,v- share g_m g_n; partners f_m g_n h+, g_m f_n v+."""
    hp, vp, hm, vm = [Q[:, k] for k in range(4)]
    out = []
    for m in range(1, Nx + 1):
        for n in range(1, Ny + 1):
            cols = [prod(g(m, Nx), g(n, Ny), hm), prod(g(m, Nx), g(n, Ny), vm)]
            if m < Nx:
                cols.append(prod(f(m, Nx), g(n, Ny), hp))
            if n < Ny:
                cols.append(prod(g(m, Nx), f(n, Ny), vp))
            out.append(((m, n), np.array(cols).T))
    # terminal: f_0 along own axis
    for n in range(1, Ny + 1):
        out.append((('H', n), prod(f(0, Nx), g(n, Ny), hp)[:, None]))
    for m in range(1, Nx + 1):
        out.append((('V', m), prod(g(m, Nx), f(0, Ny), vp)[:, None]))
    return out
