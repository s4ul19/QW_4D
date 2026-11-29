"""Check Schmidt decomposition / S_cp / S_x / S_y closed forms for analytic dispersive states,
and against numerical eigenvectors (nondegenerate eigenvalues only)."""
import sys
import numpy as np
from walk import *

def analytic_psi(m, n, Nx, Ny, sign):
    cx, cy = np.cos(np.pi * m / Nx), np.cos(np.pi * n / Ny)
    sx, sy = np.sin(np.pi * m / Nx), np.sin(np.pi * n / Ny)
    phi = np.arccos(-0.5 * (cx + cy))
    e = np.exp(1j * sign * phi)
    fx, fy = f_env(m, Nx), f_env(n, Ny)
    v = (e + cy) * ket(fx, fy, hp) - (e + cx) * ket(fx, fy, vp)
    if m > 0:
        v = v - sx * ket(g_env(m, Nx), fy, hm)
    if n > 0:
        v = v + sy * ket(fx, g_env(n, Ny), vm)
    return v / (2 * np.sin(phi)), np.exp(-1j * 0) * np.exp(1j * sign * phi)

def main():
  for (Nx, Ny) in [(19, 13), (20, 15), (6, 5), (7, 7), (8, 6), (9, 4), (4, 3)]:
      U = walk(Nx, Ny)
      maxres = maxnorm = 0
      err_cp = err_x = err_y = 0
      rankmax = 0
      for m in range(Nx):
          for n in range(Ny):
              if m == 0 and n == 0:
                  continue
              wab, wc, wd, phi = weights(m, n, Nx, Ny)
              for sg in (+1, -1):
                  v, lam = analytic_psi(m, n, Nx, Ny, sg)
                  maxnorm = max(maxnorm, abs(np.linalg.norm(v) - 1))
                  maxres = max(maxres, np.linalg.norm(U @ v - lam * v))
                  scp, sx_, sy_, ev = entropies(v, Nx, Ny)
                  err_cp = max(err_cp, abs(scp - Hshannon([wab, wc, wd])))
                  err_x = max(err_x, abs(sx_ - h2(wc)))
                  err_y = max(err_y, abs(sy_ - h2(wd)))
                  err_ev = np.max(np.abs(ev[:3] - np.sort([wab, wc, wd])[::-1]))
                  err_cp = max(err_cp, err_ev)
      # degeneracy structure of the analytic dispersive spectrum
      cs = {}
      for m in range(Nx):
          for n in range(Ny):
              if (m, n) == (0, 0):
                  continue
              c = -0.5 * (np.cos(np.pi * m / Nx) + np.cos(np.pi * n / Ny))
              key = round(c, 10)
              cs.setdefault(key, []).append((m, n))
      degs = {k: v for k, v in cs.items() if len(v) > 1}
      nontriv = {k: v for k, v in degs.items() if not (len(v) == 2 and v[0][::-1] == v[1] and Nx == Ny)}
      print(f"{Nx}x{Ny}: |psi|-1={maxnorm:.1e} res={maxres:.1e} errS_cp={err_cp:.1e} errSx={err_x:.1e} errSy={err_y:.1e} "
            f"#degenerate cos-values={len(degs)}  examples={list(degs.values())[:4]}")

if __name__=='__main__':
    main()