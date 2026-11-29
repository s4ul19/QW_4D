"""Independent construction of the Grover walk on an Nx x Ny reflecting rectangle.
Conventions (main2): sites 1..Nx x 1..Ny, coin order (R,L,U,D), U = S (I x C),
stay-and-reverse reflection. Index = ((x-1)*Ny + (y-1))*4 + c  -> tensor H_x (x) H_y (x) C^4.
"""
import numpy as np

R_, L_, U_, D_ = 0, 1, 2, 3
DELTA = {R_: (1, 0), L_: (-1, 0), U_: (0, 1), D_: (0, -1)}
OPP = {R_: L_, L_: R_, U_: D_, D_: U_}
G = 0.5 * np.ones((4, 4)) - np.eye(4)

def idx(x, y, c, Nx, Ny):
    return ((x - 1) * Ny + (y - 1)) * 4 + c

def shift(Nx, Ny):
    D = 4 * Nx * Ny
    S = np.zeros((D, D))
    for x in range(1, Nx + 1):
        for y in range(1, Ny + 1):
            for c in range(4):
                dx, dy = DELTA[c]
                xn, yn = x + dx, y + dy
                if 1 <= xn <= Nx and 1 <= yn <= Ny:
                    S[idx(xn, yn, c, Nx, Ny), idx(x, y, c, Nx, Ny)] = 1
                else:
                    S[idx(x, y, OPP[c], Nx, Ny), idx(x, y, c, Nx, Ny)] = 1
    return S

def walk(Nx, Ny, C=G):
    S = shift(Nx, Ny)
    return S @ np.kron(np.eye(Nx * Ny), C)

def entropies(v, Nx, Ny):
    """returns S_cp, S_x, S_y (bits) and spectrum of rho_coin"""
    v = v / np.linalg.norm(v)
    psi = v.reshape(Nx, Ny, 4)
    A = psi.reshape(Nx * Ny, 4)
    rc = A.conj().T @ A
    B = psi.reshape(Nx, Ny * 4)
    rx = B @ B.conj().T
    Cm = np.transpose(psi, (1, 0, 2)).reshape(Ny, Nx * 4)
    ry = Cm @ Cm.conj().T
    def H(r):
        e = np.linalg.eigvalsh(r)
        e = e[e > 1e-14]
        return float(-np.sum(e * np.log2(e)))
    return H(rc), H(rx), H(ry), np.sort(np.linalg.eigvalsh(rc))[::-1]

def h2(p):
    p = np.asarray(p, float)
    out = np.zeros_like(p)
    m = (p > 1e-15) & (p < 1 - 1e-15)
    out[m] = -p[m] * np.log2(p[m]) - (1 - p[m]) * np.log2(1 - p[m])
    return out

def Hshannon(ws):
    ws = np.array([w for w in ws if w > 1e-15])
    return float(-np.sum(ws * np.log2(ws)))

def f_env(m, L):
    j = np.arange(1, L + 1)
    return np.sqrt((2 - (m == 0)) / L) * np.cos(np.pi * m / L * (j - 0.5))

def g_env(m, L):
    j = np.arange(1, L + 1)
    return np.sqrt((2 - (m == L)) / L) * np.sin(np.pi * m / L * (j - 0.5))

s2 = 1 / np.sqrt(2)
hp = np.array([1, 1, 0, 0]) * s2
hm = np.array([1, -1, 0, 0]) * s2
vp = np.array([0, 0, 1, 1]) * s2
vm = np.array([0, 0, 1, -1]) * s2
s_vec = 0.5 * np.ones(4)
d_vec = 0.5 * np.array([1, 1, -1, -1])

def ket(fx, fy, c):
    return np.kron(np.kron(fx, fy), c)

def weights(m, n, Nx, Ny):
    cx, cy = np.cos(np.pi * m / Nx), np.cos(np.pi * n / Ny)
    cphi = -0.5 * (cx + cy)
    s2p = 1 - cphi ** 2
    return (1 - cx * cy) / (2 * s2p), (1 - cx ** 2) / (4 * s2p), (1 - cy ** 2) / (4 * s2p), np.arccos(cphi)
