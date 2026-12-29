"""ER99 | Internal periods on the closed graph O. Python 3.10+, SymPy.
Run python -B winding_check.py. Unit conductances replay ER93 p. 3 only.
All columns below are basis tests. No physical History or phase is assigned.
"""
import sympy as s


def check(name, ok):
    if not ok:
        raise AssertionError(name)
    print("PASS  ", name)


bead = [(i, (i+1) % 9) for i in range(9)]
bead += [(0, 9), (2, 10), (4, 11), (9, 10), (10, 11), (11, 9)]
edges = bead + [(i+12, j+12) for i, j in bead] + [(12, 0), (14, 2), (16, 4)]
I = s.eye(24)
D = s.Matrix.vstack(*(I[j, :] - I[i, :] for i, j in edges))  # head minus tail
A = s.eye(33)[:, -2:]                                      # counts 1 and 2


def cycle(sites):
    z = s.zeros(33, 1)
    for i, j in zip(sites, sites[1:] + sites[:1]):
        if (i, j) in edges:
            z[edges.index((i, j))] += 1
        else:
            z[edges.index((j, i))] -= 1
    return z


loops = [(9, 10, 11), (0, 1, 2, 10, 9), (2, 3, 4, 11, 10),
         (4, 5, 6, 7, 8, 0, 9, 11)]
C = s.Matrix.hstack(*(cycle(tuple(i+b for i in loop))
                      for b in (0, 12) for loop in loops))
F = C.row_join(cycle((14, 2, 1, 0, 12, 13))).row_join(
               cycle((16, 4, 3, 2, 1, 0, 12, 13, 14, 15)))
check("ten closed cycles span the circulation space",
      D.rank() == 23 and F.rank() == 10 and D.T*F == s.zeros(24, 10))
# A unit minor gives integral coordinates for every integral circulation.
check("the cycle basis is primitive over the integers",
      abs(F[[12, 0, 2, 4, 27, 15, 17, 19, 31, 32], :].det()) == 1)
check("eight internal generators exhaust the zero-count cycles",
      A.T*F == s.zeros(2, 8).row_join(s.eye(2)))

# Lift identity in turns: edge increments = D*theta + n. Changing vertex
# representatives by k sends n to n-D*k. Compare all coefficient columns.
inc = D.row_join(s.eye(33))
relift = s.eye(24).col_join(-D)
check("all vertex relifts preserve edge increments and all ten periods",
      inc*relift == s.zeros(33, 24) and F.T*relift[24:, :] == s.zeros(10, 24))
X = D[:, 1:].row_join(A)
check("a label with zero internal periods is a gradient plus contact counts",
      X.rank() == 25 and C.T*X == s.zeros(8, 25))

# Solve the full 24-site unit replay for all 33 edge labels at once. Ground
# only site 0. Minimize over both count columns after the site solve.
G = D[:, 1:]
H = s.eye(33) - G*(G.T*G).inv()*G.T
K = A.T*H*A
check("full O site solve and ER93 two-return response block",
      D.T*H == s.zeros(24, 33) and H.T*H == H
      and 33*K.inv() == s.Matrix([[130, 73], [73, 146]]))
S = H - H*A*K.inv()*A.T*H
U, V = C[:15, :4], C[15:30, 4:]
R = s.diag((U.T*U).inv(), (V.T*V).inv())
check("Schur pivot equals the two internal period costs for every edge label",
      S == C*R*C.T and R.is_positive_definite is True)
check("rank eight after eliminating both counts, independent of bridge labels",
      S.rank() == 8 and S[:, -3:] == s.zeros(33, 3) and S*X == s.zeros(33, 25))
