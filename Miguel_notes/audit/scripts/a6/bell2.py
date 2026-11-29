import numpy as np, sys
from walk import *

def quartet_fraction(ev, tol=1e-9):
    z = np.exp(1j * ev)
    ok = np.zeros(len(z), bool)
    for k, zk in enumerate(z):
        ok[k] = all(np.min(np.abs(z - f * zk)) < tol for f in (1j, -1, -1j))
    return ok

def conj_fraction(ev, tol=1e-9):
    z = np.exp(1j * ev)
    return np.array([np.min(np.abs(z - zk.conjugate())) < tol for zk in z])

def ipr_sites(vec, Nx, Ny):
    p = (np.abs(vec) ** 2).reshape(Nx * Ny, 4).sum(1)
    p /= p.sum()
    return (p ** 2).sum(), p

if __name__ == "__main__":
    sizes = [tuple(map(int, a.split('x'))) for a in sys.argv[1:]] or [(16, 13), (17, 14), (20, 17), (18, 12), (16, 16)]
    for Nx, Ny in sizes:
        S = shift(Nx, Ny); U = walk(BII, Nx, Ny, S)
        w, V = np.linalg.eig(U)
        ev = np.angle(w)
        z = w
        n1 = np.sum(abs(z - 1) < 1e-8); nm1 = np.sum(abs(z + 1) < 1e-8)
        q = quartet_fraction(ev); c = conj_fraction(ev)
        print(f"{Nx}x{Ny}: D={len(z)} n(+1)={n1} n(-1)={nm1} conj-paired {c.mean():.4f} quartet {q.sum()} ({q.mean():.4f})")
        for target in (np.pi / 6, -np.pi / 6, 5 * np.pi / 6, -5 * np.pi / 6):
            ks = np.where(np.abs(np.exp(1j * ev) - np.exp(1j * target)) < 1e-6)[0]
            info = []
            for k in ks:
                ipr, p = ipr_sites(V[:, k], Nx, Ny)
                site = np.argmax(p); x, y = site // Ny + 1, site % Ny + 1
                info.append((round(float(ev[k] - target), 13), round(float(ipr), 4), (x, y)))
            print(f"   phase {target/np.pi:+.4f}pi: {len(ks)} states {info}")
