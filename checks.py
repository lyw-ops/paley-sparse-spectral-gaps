# SPDX-License-Identifier: MIT
"""Check only rational inequalities in the manuscript, independently of TeX."""
from fractions import Fraction as F


def check(condition, name):
    if not condition:
        raise ValueError(name)


K = F(1415, 1000)
L = K**2
check(2 < L < F(9, 4), "sparsity and trace threshold")
check(13*(3-L) > 2*L + 2*L**2, "at most twelve products")
check(12*(3-L) > 2*L + (2-F(1, 12))*L**2, "at most eleven products")
upper = (2+4*L)**2 / 16 - 6*(3-L)
check(upper < F(28, 100), "odd products")
for l in (F(1, 3), K-1):
    check(24*l**3*(1-2*l) > F(29, 100), "mass lower bound")
D = F(935, 1000)
h = F(86603, 100000)
check(F(86602, 100000)**2 < F(3, 4) < h*h, "cell threshold")
check(D**2*(1-D**2/4) < F(827, 1000)**2, "thinning")
check(((2-h)*D + 3*(1-D)/2)*3*(1-D**2)/4 < F(816, 1000)*(1-h),
      "agreement cell")
check(F(827, 1000) < F(1000, 1209), "effective support")
# Limits stated in the last section.
K1 = F(1416, 1000)
L1 = K1**2
check((2+4*L1)**2 / 16 - 6*(3-L1) > 24*(K1-1)**3*(1-2*(K1-1)),
      "comparison fails at 1.416")
b, D1, h0 = F(8259, 10000), F(9341, 10000), F(86602, 100000)
check(b <= D1 and b*b <= D1**2*(1-D1**2/4), "thinning admits 0.8259")
check(b*(1-h0) <= ((2-h0)*D1 + 3*(1-D1)/2)*3*(1-D1**2)/4,
      "agreement admits 0.8259")
check(1/b < F(1211, 1000), "multiplier limit")
print("Rational comparisons passed.")
