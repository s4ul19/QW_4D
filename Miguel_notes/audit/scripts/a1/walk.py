"""Common builders for the rectangular reflecting walk (audit a1).
Conventions (main2): sites x=1..Nx, y=1..Ny; coin order (R,L,U,D)=0..3;
index = ((x-1)*Ny + (y-1))*4 + d  (H_x (x) H_y (x) C^4);
U = S (I (x) C); shift: move if inside else stay and reverse (amp +1).
"""
import numpy as np

R, L, Uu, Dd = 0, 1, 2, 3
DIRS = {R: (1, 0), L: (-1, 0), Uu: (0, 1), Dd: (0, -1)}
REV = {R: L, L: R, Uu: Dd, Dd: Uu}

def idx(x, y, d, Nx, Ny):
    return ((x - 1) * Ny + (y - 1)) * 4 + d

def shift(Nx, Ny):
    D = 4 * Nx * Ny
    S = np.zeros((D, D))
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            for d in range(4):
                dx, dy = DIRS[d]
                xn, yn = x + dx, y + dy
                if 1 <= xn <= Nx and 1 <= yn <= Ny:
                    S[idx(xn, yn, d, Nx, Ny), idx(x, y, d, Nx, Ny)] = 1
                else:
                    S[idx(x, y, REV[d], Nx, Ny), idx(x, y, d, Nx, Ny)] = 1
    return S

G = 0.5 * np.ones((4, 4)) - np.eye(4)
sig_x = np.array([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], float)
sig_y = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], float)
r2 = np.sqrt(2)
hp = np.array([1, 1, 0, 0]) / r2
hm = np.array([1, -1, 0, 0]) / r2
vp = np.array([0, 0, 1, 1]) / r2
vm = np.array([0, 0, 1, -1]) / r2
s_ = np.array([1, 1, 1, 1]) / 2
d_ = np.array([1, 1, -1, -1]) / 2
Q = np.column_stack([hp, vp, hm, vm])

def walk(Nx, Ny, C=G):
    S = shift(Nx, Ny)
    return S @ np.kron(np.eye(Nx * Ny), C), S

def f(m, Lsz):
    j = np.arange(1, Lsz + 1)
    return np.sqrt((2 - (m == 0)) / Lsz) * np.cos(np.pi * m / Lsz * (j - 0.5))

def g(m, Lsz):
    j = np.arange(1, Lsz + 1)
    return np.sqrt((2 - (m == Lsz)) / Lsz) * np.sin(np.pi * m / Lsz * (j - 0.5))

def tau(n):
    t = np.zeros((n, n))
    for i in range(n - 1):
        t[i + 1, i] = 1
    return t

def bnd(n):
    b = np.zeros((n, n)); b[0, 0] += 1; b[n - 1, n - 1] += 1
    return b

def Ix_explicit(Nx, Ny):
    t = tau(Nx)
    return 0.5 * np.kron(np.kron(t + t.T, np.eye(Ny)), np.eye(4)) + \
        0.5 * np.kron(np.kron(bnd(Nx), np.eye(Ny)), sig_x)

def Iy_explicit(Nx, Ny):
    t = tau(Ny)
    return 0.5 * np.kron(np.kron(np.eye(Nx), t + t.T), np.eye(4)) + \
        0.5 * np.kron(np.kron(np.eye(Nx), bnd(Ny)), sig_y)

def ket(Nx, Ny, terms):
    v = np.zeros(4 * Nx * Ny)
    for (x, y, d, c) in terms:
        v[idx(x, y, d, Nx, Ny)] += c
    return v
