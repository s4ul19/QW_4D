import numpy as np, itertools
from walk import *
np.set_printoptions(precision=4, suppress=True, linewidth=150)

def report(name, C):
    U = C.conj().T @ C
    ev = np.linalg.eigvals(C)
    ph = np.sort(np.angle(ev) / np.pi)
    print(f"--- {name}")
    print("  unitary err", nrm(U - I4), " symmetric", np.allclose(C, C.T), " real", np.allclose(C.imag, 0))
    print("  eigphases/pi", ph)
    print("  [C,J]", nrm(C @ J - J @ C), " [C,sx]", nrm(C @ sx - sx @ C), " [C,sy]", nrm(C @ sy - sy @ C),
          " [C,JGam]", nrm(C @ J @ Gam - J @ Gam @ C))
    print("  Msplit", round(split(C), 6), " Mq", [round(Mq(C, q), 6) for q in (q1, q2, q3)])
    # route
    best = max(sum(abs(C[p[d], d]) ** 2 for d in range(4)) for p in itertools.permutations(range(4)))
    print("  Lroute", round(1 - best / 4, 6))
    print("  coherent square:\n", np.round(coh(C), 4))
    print("  Lsw", round(Lsw(C), 6))
    v, ab = Lstar_grid(C, n=181)
    print("  L*sw (grid+refine)", round(v, 6), "at a,b/pi", np.round(np.array(ab) / np.pi, 4))
    # order
    k = 1; M = C.copy()
    while k < 200 and nrm(M - I4) > 1e-9:
        M = M @ C; k += 1
    print("  order", k if k < 200 else ">200")

for nm, C in [("I", I4), ("P", P), ("G", G), ("Fc", Fc), ("Fp", Fp), ("BI", BI), ("BII", BII),
              ("BII^T", BII.T), ("CG(pi/3)", CG(np.pi / 3)), ("CG(pi/2)", CG(np.pi / 2)),
              ("BII(pi/4)", BIIt(np.pi / 4))]:
    report(nm, C)

# check Fc as permutation of DFT
F0 = F
print("Fp == DFT", nrm(Fp - F0))
cyc = [0, 2, 1, 3]
Fc2 = np.zeros((4, 4), complex)
for j in range(4):
    for k in range(4):
        Fc2[cyc[j], cyc[k]] = F0[j, k]
print("Fc == compass DFT", nrm(Fc2 - Fc))
print("F^4=I", nrm(np.linalg.matrix_power(F0, 4) - I4))

# DFcD
D = np.diag([1j, -1j, 1, 1])
print("coh(D Fc D)=\n", np.round(coh(D @ Fc @ D), 6))

# CG physical form vs text
t = 0.7; c, s = np.cos(t), np.sin(t)
CGtext = 0.5 * np.array([[-c, c, 1 + 1j * s, 1 - 1j * s], [c, -c, 1 - 1j * s, 1 + 1j * s],
                         [1 + 1j * s, 1 - 1j * s, -c, c], [1 - 1j * s, 1 + 1j * s, c, -c]])
CGt = np.zeros((4, 4), complex); CGt[0, 1] = CGt[1, 0] = 1; CGt[2:, 2:] = [[-c, 1j * s], [1j * s, -c]]
print("CG text phys == Q Ct Q^T", nrm(CGtext - Q @ CGt @ Q.T), " == G e^{-itV}", nrm(CGtext - CG(t)))
for t in np.linspace(0, np.pi, 7):
    C = CG(t)
    print(f"  theta={t:.3f} Mq={[round(Mq(C,q),6) for q in (q1,q2,q3)]} cos^2={np.cos(t)**2:.6f} Lsw={Lsw(C):.6f} sin^2/2={np.sin(t)**2/2:.6f}")
Cs = CG(np.pi / 3)
r3 = np.sqrt(3)
Cstar = 0.25 * np.array([[-1, 1, 2 + 1j * r3, 2 - 1j * r3], [1, -1, 2 - 1j * r3, 2 + 1j * r3],
                         [2 + 1j * r3, 2 - 1j * r3, -1, 1], [2 - 1j * r3, 2 + 1j * r3, 1, -1]])
print("C* text == CG(pi/3)", nrm(Cstar - Cs), " tr", np.trace(Cs), " det", np.linalg.det(Cs),
      " C^6-I", nrm(np.linalg.matrix_power(Cs, 6) - I4), " [C*,G]", nrm(Cs @ G - G @ Cs))
C2 = CG(np.pi / 2)
C2text = 0.5 * np.array([[0, 0, 1 + 1j, 1 - 1j], [0, 0, 1 - 1j, 1 + 1j], [1 + 1j, 1 - 1j, 0, 0], [1 - 1j, 1 + 1j, 0, 0]])
print("CG(pi/2) text", nrm(C2 - C2text))
# Gamma identity on coin level
for t in [0.3, 1.1, 2.0]:
    print("  CG(pi-t) + Gam CG(t) Gam", nrm(CG(np.pi - t) + Gam @ CG(t) @ Gam))

# modified Bell coherent square
t = 0.9; c, s = np.cos(t), np.sin(t)
Bt_text = np.array([[0, 1, 1j * s, -c], [0, 1, -1j * s, c], [1, 0, c, -1j * s], [1, 0, -c, 1j * s]]) / s2
print("BII(theta) coh text", nrm(coh(BIIt(t)) - Bt_text))
print("BII(-t)=conj BII(t)", nrm(BIIt(-t) - BIIt(t).conj()), " BII(pi) real", nrm(BIIt(np.pi).imag),
      " BII(pi) == BII J", nrm(BIIt(np.pi) - BII @ J))
for t in np.linspace(0, np.pi, 9):
    print(f"  theta/pi={t/np.pi:.3f} Lsw={Lsw(BIIt(t)):.6f} L*={Lstar_grid(BIIt(t), n=91)[0]:.6f}  Msplit={split(BIIt(t)):.4f}")
# BII columns
print("BII columns vs coherent: BII Q-like", np.round(Q.T @ BII, 4))
# QWMisc b in (U,D,R,L) -> physical
b_udrl = np.array([[1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, -1], [1, -1, 0, 0]]) / s2
perm = [2, 3, 0, 1]  # physical (R,L,U,D) index -> udrl index
b_phys = b_udrl[np.ix_(perm, perm)]
print("QWMisc 'b' in phys order:\n", b_phys * s2)
print("  == BII ?", np.allclose(b_phys, BII), "  == BII^T ?", np.allclose(b_phys, BII.T))

# signed permutation check
hits = 0
for p in itertools.permutations(range(4)):
    Pm = np.eye(4)[list(p)]
    for sg in itertools.product([1, -1], repeat=4):
        Pi = np.diag(sg) @ Pm
        for X in (BII, BII.T):
            if np.allclose(Pi @ X @ Pi.T, BI):
                hits += 1
print("signed-perm hits", hits)
