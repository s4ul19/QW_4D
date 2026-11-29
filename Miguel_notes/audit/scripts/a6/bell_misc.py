import numpy as np, itertools
from walk import *
from bell2 import quartet_fraction, conj_fraction
cm = lambda A, B: nrm(A @ B - B @ A)

# ---- bulk quartet test for B_II
def Lam(kx, ky):
    return np.diag([np.exp(-1j * kx), np.exp(1j * kx), np.exp(-1j * ky), np.exp(1j * ky)])
rng = np.random.default_rng(1)
ks = rng.uniform(-np.pi, np.pi, (20, 2))
def specset(M):
    return np.sort_complex(np.round(np.linalg.eigvals(M), 9))
found = []
for sgx, sgy, swap in itertools.product([1, -1], [1, -1], [False, True]):
    for dx in np.arange(8) * np.pi / 4:
        for dy in np.arange(8) * np.pi / 4:
            ok = True
            for kx, ky in ks:
                a, b = (ky, kx) if swap else (kx, ky)
                kp = (sgx * a + dx, sgy * b + dy)
                s1 = np.sort_complex(np.round(1j * np.linalg.eigvals(Lam(kx, ky) @ BII), 8))
                s2 = np.sort_complex(np.round(np.linalg.eigvals(Lam(*kp) @ BII), 8))
                if not np.allclose(s1, s2, atol=1e-6):
                    ok = False; break
            if ok:
                found.append((sgx, sgy, swap, dx / np.pi, dy / np.pi))
print("bulk maps k->k' with spec U(k') = i spec U(k):", found)
# char poly of Lambda B_II
from numpy.polynomial import polynomial
for kx, ky in ks[:3]:
    print("charpoly coeffs", np.round(np.poly(Lam(kx, ky) @ BII), 6))

# ---- Bell I 25x19 sector counts
Nx, Ny = 25, 19
S = shift(Nx, Ny); U = walk(BI, Nx, Ny, S)
Px, Py, Rr, Jc = geom_ops(Nx, Ny)
for sgn in (1, -1):
    w, Vv = np.linalg.eigh((np.eye(len(U)) + sgn * Rr.real) / 2)
    B = Vv[:, w > 0.5]
    Us = B.T @ U @ B
    z = np.linalg.eigvals(Us)
    print(f"BI 25x19 sector R={sgn:+d}: dim {len(z)} n(+1)={np.sum(abs(z-1)<1e-8)} n(-1)={np.sum(abs(z+1)<1e-8)}")

# ---- modified Bell: conj pairing, quartets, theta <-> pi - theta relations on small sizes
for Nx, Ny in [(9, 7), (8, 6)]:
    S = shift(Nx, Ny)
    e0 = eigph(walk(BIIt(0), Nx, Ny, S)); epi = eigph(walk(BIIt(np.pi), Nx, Ny, S))
    print(f"{Nx}x{Ny}: spec U(0) vs U(pi): {match_spectra(e0, epi):.1e}; vs -U(pi): {match_spectra(e0, epi+np.pi):.1e}")
    for t in [0.3, 0.9, 1.4]:
        e1 = eigph(walk(BIIt(t), Nx, Ny, S)); e2 = eigph(walk(BIIt(np.pi - t), Nx, Ny, S))
        tests = {"U(pi-t)": e2, "-U(pi-t)": e2 + np.pi, "conj U(pi-t)": -e2, "-conj U(pi-t)": -e2 + np.pi,
                 "iU(pi-t)": e2 + np.pi / 2, "-iU(pi-t)": e2 - np.pi / 2}
        res = {k: f"{match_spectra(e1, v):.1e}" for k, v in tests.items()}
        print(f"   t={t}: conj-paired frac {conj_fraction(e1).mean():.3f}, quartet frac {quartet_fraction(e1).mean():.3f}; spec U(t) vs {res}")
