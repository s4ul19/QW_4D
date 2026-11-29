import numpy as np
from walk import *
rng = np.random.default_rng(3)
# check closed forms of retained weight F = 4(1-Lsw(DCD))
for _ in range(5):
    a, b = rng.uniform(0, np.pi, 2)
    X1 = Dg(a, b) @ BI @ Dg(a, b); X2 = Dg(a, b) @ BII @ Dg(a, b); X3 = Dg(a, b) @ P @ Dg(a, b)
    print("BI : F num", 4*(1-Lsw(X1)), " formula cos^2 2a + cos^2 2b + cos^2(a-b) =", np.cos(2*a)**2+np.cos(2*b)**2+np.cos(a-b)**2)
    print("BII: L num", Lsw(X2), " formula (6-cos^2 a - sin^2 b)/8 =", (6-np.cos(a)**2-np.sin(b)**2)/8)
    print("P  : L num", Lsw(X3), " formula (1+sin^2(a+b))/2 =", (1+np.sin(a+b)**2)/2)
v, ab = Lstar_grid(Fp, n=361)
print("L*(Fp) =", repr(v), " at", np.array(ab)/np.pi, "  (2-sqrt2)/8 =", (2-np.sqrt(2))/8)
print("Lsw(D Fp D) at (5pi/8, pi/8):", Lsw(Dg(5*np.pi/8, np.pi/8) @ Fp @ Dg(5*np.pi/8, np.pi/8)))
