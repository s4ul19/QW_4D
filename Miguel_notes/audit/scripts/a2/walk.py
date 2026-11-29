"""Independent implementation of the Grover walk on the reflecting rectangle.
Conventions (BRIEF): sites (x,y), x=1..Nx, y=1..Ny; coin order (R,L,U,D);
index = ((x-1)*Ny + (y-1))*4 + d ; U = S (1 x G); stay-and-reverse reflection."""
import numpy as np

DELTA = [(1, 0), (-1, 0), (0, 1), (0, -1)]
OPP = [1, 0, 3, 2]
G = 0.5 * np.array([[-1, 1, 1, 1], [1, -1, 1, 1], [1, 1, -1, 1], [1, 1, 1, -1]], dtype=float)

hp = np.array([1, 1, 0, 0]) / np.sqrt(2)
vp = np.array([0, 0, 1, 1]) / np.sqrt(2)
hm = np.array([1, -1, 0, 0]) / np.sqrt(2)
vm = np.array([0, 0, 1, -1]) / np.sqrt(2)


def idx(x, y, d, Ny):
    return ((x - 1) * Ny + (y - 1)) * 4 + d


def shift(Nx, Ny):
    D = 4 * Nx * Ny
    S = np.zeros((D, D))
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            for d in range(4):
                nx, ny = x + DELTA[d][0], y + DELTA[d][1]
                i = idx(x, y, d, Ny)
                if 1 <= nx <= Nx and 1 <= ny <= Ny:
                    S[idx(nx, ny, d, Ny), i] = 1
                else:
                    S[idx(x, y, OPP[d], Ny), i] = 1
    return S


def walk(Nx, Ny, C=G):
    S = shift(Nx, Ny)
    return S @ np.kron(np.eye(Nx * Ny), C)


def parity_ops(Nx, Ny):
    D = 4 * Nx * Ny
    Px = np.zeros((D, D)); Py = np.zeros((D, D))
    sx = [1, 0, 2, 3]; sy = [0, 1, 3, 2]
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            for d in range(4):
                Px[idx(Nx + 1 - x, y, sx[d], Ny), idx(x, y, d, Ny)] = 1
                Py[idx(x, Ny + 1 - y, sy[d], Ny), idx(x, y, d, Ny)] = 1
    return Px, Py


def f_env(m, L):
    j = np.arange(1, L + 1)
    if m == 0:
        return np.ones(L) / np.sqrt(L)
    return np.sqrt(2.0 / L) * np.cos(np.pi * m * (j - 0.5) / L)


def g_env(m, L):
    j = np.arange(1, L + 1)
    if m == 0:
        return np.zeros(L)
    nrm = np.sqrt((2.0 - (m == L)) / L)
    return nrm * np.sin(np.pi * m * (j - 0.5) / L)


def kets(m, n, Nx, Ny):
    fx, gx, fy, gy = f_env(m, Nx), g_env(m, Nx), f_env(n, Ny), g_env(n, Ny)
    a = np.einsum('i,j,k->ijk', fx, fy, hp).ravel()
    b = np.einsum('i,j,k->ijk', fx, fy, vp).ravel()
    c = np.einsum('i,j,k->ijk', gx, fy, hm).ravel()
    d = np.einsum('i,j,k->ijk', fx, gy, vm).ravel()
    return a, b, c, d


def disp_state(m, n, Nx, Ny, sign=+1):
    a, b, c, d = kets(m, n, Nx, Ny)
    cx, sx = np.cos(np.pi * m / Nx), np.sin(np.pi * m / Nx)
    cy, sy = np.cos(np.pi * n / Ny), np.sin(np.pi * n / Ny)
    phi = np.arccos(-0.5 * (cx + cy))
    e = np.exp(1j * sign * phi)
    v = ((e + cy) * a - (e + cx) * b - sx * c + sy * d) / (2 * np.sin(phi))
    return v, sign * phi


def flat_state(m, n, Nx, Ny, lam=+1):
    a, b, c, d = kets(m, n, Nx, Ny)
    k, q = np.pi * m / Nx, np.pi * n / Ny
    phi = np.arccos(-0.5 * (np.cos(k) + np.cos(q)))
    if lam == 1:
        v = (np.cos(k/2)*np.cos(q/2)*(a+b) + np.sin(k/2)*np.cos(q/2)*c + np.cos(k/2)*np.sin(q/2)*d) / (np.sqrt(2)*np.sin(phi/2))
    else:
        v = (np.sin(k/2)*np.sin(q/2)*(a+b) - np.cos(k/2)*np.sin(q/2)*c - np.sin(k/2)*np.cos(q/2)*d) / (np.sqrt(2)*np.cos(phi/2))
    return v


def siteprob(v, Nx, Ny):
    return np.sum(np.abs(v.reshape(Nx, Ny, 4)) ** 2, axis=2)


def nipr(v, Nx, Ny):
    P = siteprob(v, Nx, Ny)
    return Nx * Ny * np.sum(P ** 2) / np.sum(P) ** 2


def nipr_closed(m, n, Nx, Ny):
    cx, cy = np.cos(np.pi * m / Nx), np.cos(np.pi * n / Ny)
    c = 0.5 * (cx + cy)  # = -cos phi
    s2 = 1 - c * c
    dl = 0.5 * (cx - cy)
    return 1.25 + (dl**2 * (1 + c * c) + dl**4) / (2 * s2 * s2)
