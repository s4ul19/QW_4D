"""Continuum checks of envelopes: S_cp in [h2(1/(1+|c|)), 3/2], S_x ceiling, monotonicity in |delta| at fixed phi,
coverage of the (w_c, w_d) triangle, IPR<->S_cp relation."""
import numpy as np
from walk import h2

rng = np.random.default_rng(3)
M = 2_000_000
cx = rng.uniform(-1, 1, M); cy = rng.uniform(-1, 1, M)
c = -0.5 * (cx + cy); s2 = 1 - c ** 2
wab = (1 - cx * cy) / (2 * s2); wc = (1 - cx ** 2) / (4 * s2); wd = (1 - cy ** 2) / (4 * s2)
def H3(a, b, d):
    out = np.zeros_like(a)
    for w in (a, b, d):
        m = w > 1e-300
        out[m] -= w[m] * np.log2(w[m])
    return out
S = H3(wab, wc, wd)
Smin = h2(1 / (1 + np.abs(c)))
print("min(S - Smin) =", (S - Smin).min(), "  max S =", S.max(), "  min wab =", wab.min(), " max(wc+wd)=", (wc + wd).max())
# S_x ceiling
Sx = h2(wc)
ceil = np.where(np.abs(c) <= 0.5, h2(np.minimum(1 / (4 * s2), 0.5)), Smin)
print("max(S_x - ceiling) =", (Sx - ceil).max(), " max S_x =", Sx.max())
# monotonicity at fixed phi: S_cp decreasing and N*IPR(generic) increasing in |delta|
for cval in [0.0, 0.3, -0.6, 0.9]:
    dmax = 1 - abs(cval)
    ds = np.linspace(0, dmax, 2001)
    cxx = -cval + ds; cyy = -cval - ds
    s2v = 1 - cval ** 2
    a = (1 - cxx * cyy) / (2 * s2v); b = (1 - cxx ** 2) / (4 * s2v); d = (1 - cyy ** 2) / (4 * s2v)
    Sv = H3(a, b, d)
    nipr = 9 / 4 - 3 * a * (1 - a) - 4 * b * d
    nipr2 = 5 / 4 + (ds ** 2 * (1 + cval ** 2) + ds ** 4) / (2 * s2v ** 2)
    print(f"cos(phi)={cval}: S_cp monotone dec: {np.all(np.diff(Sv) <= 1e-12)}, NIPR monotone inc: {np.all(np.diff(nipr) >= -1e-12)}, "
          f"NIPR formula match {np.abs(nipr-nipr2).max():.1e}, S at dmax={Sv[-1]:.4f} vs h2={h2(1/(1+abs(cval))):.4f}")
# coverage of triangle wc+wd<=1/2
H, _, _ = np.histogram2d(wc, wd, bins=50, range=[[0, 0.5], [0, 0.5]])
inside = np.add.outer(np.arange(50), np.arange(50)) < 49
print("fraction of triangle cells (wc+wd<1/2) hit:", np.mean(H[inside] > 0))
# wc+wd -> 1/2 only near band edges?
near = (wc + wd) > 0.49
print("states with wc+wd>0.49: |cos phi| range", np.abs(c[near]).min(), np.abs(c[near]).max(), "  wc range", wc[near].min(), wc[near].max())
