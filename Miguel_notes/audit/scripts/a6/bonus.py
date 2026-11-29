import numpy as np
from walk import *
M = np.diag([1, -1, -1, 1.])
def Lam(kx, ky):
    return np.diag([np.exp(-1j * kx), np.exp(1j * kx), np.exp(-1j * ky), np.exp(1j * ky)])
rng = np.random.default_rng(0); err = 0
for kx, ky in rng.uniform(-np.pi, np.pi, (50, 2)):
    err = max(err, nrm(Lam(kx + 1.5*np.pi, ky + 1.5*np.pi) @ BII - 1j * M @ Lam(kx, ky) @ BII @ M))
print("bulk identity U(k+3pi/2(1,1)) = i M U(k) M, M=diag(1,-1,-1,1):", err)
print("M BII M == diag(1,-1,1,-1) BII:", nrm(M @ BII @ M - np.diag([1, -1, 1, -1]) @ BII))
# U(0) vs U(pi) for B_II family
for Nx, Ny in [(9, 7), (8, 6)]:
    S = shift(Nx, Ny)
    e0 = eigph(walk(BII, Nx, Ny, S)); ep = eigph(walk(BII @ J, Nx, Ny, S))
    out = {f"{k}/4": round(match_spectra(e0, ep + k * np.pi / 4), 3) for k in range(8)}
    outc = {f"conj {k}/4": round(match_spectra(e0, -ep + k * np.pi / 4), 3) for k in range(8)}
    print(Nx, Ny, out, outc)
# bulk eigenphase changes of modified Bell (text: up to 0.21,0.61,0.97,1.24 at theta=.3,.9,1.5,2.5)
for t in [0.3, 0.9, 1.5, 2.5]:
    mx = 0
    for kx, ky in rng.uniform(-np.pi, np.pi, (200, 2)):
        a = np.sort(np.angle(np.linalg.eigvals(Lam(kx, ky) @ BII)))
        b = np.angle(np.linalg.eigvals(Lam(kx, ky) @ BIIt(t)))
        # optimal matching distance on circle
        import itertools
        best = min(max(abs(np.angle(np.exp(1j*(a[i]-b[p[i]])))) for i in range(4)) for p in itertools.permutations(range(4)))
        mx = max(mx, best)
    print(f"theta={t}: max bulk eigenphase shift (optimal matching) {mx:.3f}")
