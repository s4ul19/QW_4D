import numpy as np
from walk import *

np.set_printoptions(precision=4, suppress=True, linewidth=150)
rng = np.random.default_rng(1)

def Lsw(C):
    Ct = Q.T @ C @ Q
    a = np.abs(Ct) ** 2
    return 1 - 0.25 * (a[:2, :2].sum() + a[2, 2] + a[3, 3])

def Mq(C):
    qs = [np.diag([1, 1, -1, -1]), np.diag([1, -1, 1, -1]), np.diag([1, -1, -1, 1])]
    out = []
    for q in qs:
        out.append(min(np.linalg.norm(C @ q - q @ C) ** 2, np.linalg.norm(C @ q + q @ C) ** 2) / 8)
    return out

print("== coin checks ==")
for th in [0, 0.3, np.pi / 8, np.pi / 3, np.pi / 2, 2.5]:
    C = CG(th); Cs = CG_script(th)
    Ct = Q.T @ C @ Q
    c, s = np.cos(th), np.sin(th)
    Ct_tex = np.array([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, -c, 1j * s], [0, 0, 1j * s, -c]])
    print(f"th={th:.4f} |G e^-ithV - script|={np.abs(C-Cs).max():.1e} unit={np.abs(C.conj().T@C-np.eye(4)).max():.1e} "
          f"sym={np.abs(C-C.T).max():.1e} |Ct-tex|={np.abs(Ct-Ct_tex).max():.1e} [C,J]={np.abs(C@J4-J4@C).max():.1e} "
          f"[C,G]={np.abs(C@G-G@C).max():.1e} [C,sx]={np.abs(C@sig_x-sig_x@C).max():.2f} [C,sy]={np.abs(C@sig_y-sig_y@C).max():.2f}")
    print("   eig C:", np.round(np.sort_complex(np.linalg.eigvals(C)), 4), " expect +1,-1,-e^{+-i th}:",
          np.round(np.sort_complex(np.array([1, -1, -np.exp(1j * th), -np.exp(-1j * th)])), 4))
    print(f"   Lsw={Lsw(C):.6f}  0.5 sin^2={0.5*s*s:.6f}   Mq={np.round(Mq(C),6)}  cos^2={c*c:.6f}")
    # Gamma relation C(pi-th) = -Gam C(th) Gam
    Gam = np.diag([1, 1, -1, -1])
    print(f"   C(pi-th)+Gam C Gam = {np.abs(CG(np.pi-th) + Gam@C@Gam).max():.1e}")

print("\n== polynomial identity for 4[1-L(DCD)] ==")
maxerr = 0
for _ in range(2000):
    th, a, b = rng.uniform(0, np.pi), rng.uniform(-np.pi, np.pi), rng.uniform(-np.pi, np.pi)
    D = np.diag(np.exp(1j * np.array([a, -a, b, -b])))
    lhs = 4 * (1 - Lsw(D @ CG(th) @ D))
    t, u, v = np.cos(th) ** 2, np.sin(a) ** 2, np.sin(b) ** 2
    rhs = 2 + 2 * t - 2 * (1 + t) * (u + v) + 2 * t * (u * u + v * v) + (4 - 2 * t) * u * v
    maxerr = max(maxerr, abs(lhs - rhs))
print("max |lhs-rhs| over 2000 random (theta,a,b):", maxerr)

print("\n== numerical gauge minimisation (grid + local refine) ==")
def Lstar(C, extra=False, n=121):
    best = (9, None)
    grid = np.linspace(-np.pi, np.pi, n)
    gam = np.linspace(-np.pi, np.pi, 25) if extra else [0.0]
    for g in gam:
        E = np.diag([1, 1, np.exp(1j * g), np.exp(1j * g)])
        Cg = E @ C @ E.conj().T
        for a in grid:
            for b in grid:
                D = np.diag(np.exp(1j * np.array([a, -a, b, -b])))
                L = Lsw(D @ Cg @ D)
                if L < best[0]:
                    best = (L, (a, b, g))
    return best
for th in [np.pi / 32, np.pi / 8, np.pi / 4, np.pi / 3, np.pi / 2]:
    L0 = Lsw(CG(th)); Ls = Lstar(CG(th), n=91); Le = Lstar(CG(th), extra=True, n=37)
    print(f"th/pi={th/np.pi:.4f} L={L0:.6f} L*(D C D grid)={Ls[0]:.6f} at {np.round(Ls[1],3)}  "
          f"L* incl. E-conjugation={Le[0]:.6f}")

print("\n== phase-twisted Grover C' = Dphi G Dphi ==")
Dphi = np.diag(np.exp(1j * np.array([np.pi / 4, -np.pi / 4, 0, 0])))
Cp = Dphi @ G @ Dphi
print("L(C') =", Lsw(Cp), " L(C_G(pi/3)) =", Lsw(CG(np.pi / 3)), " L*(C') =", Lstar(Cp, n=91)[0])
print("Dphi^-1 C' Dphi^-1 == G ?", np.abs(np.linalg.inv(Dphi) @ Cp @ np.linalg.inv(Dphi) - G).max())
