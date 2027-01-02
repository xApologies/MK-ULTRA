"""Check the two-response TT identity exactly on all of exterior square STF(3).

Run with Python 3 and SymPy. No files, simulations or empirical inputs are needed.
All tensor contractions use the real Frobenius inner product.
"""
from itertools import combinations
from sympy import Matrix, Poly, Rational, diag, eye, factorial2, symbols

xyz = symbols("x y z", real=True)
n = Matrix(xyz)
basis = [diag(1, -1, 0), diag(1, 1, -2)]
for i, j in combinations(range(3), 2):
    M = 0 * eye(3)
    M[i, j] = M[j, i] = 1
    basis.append(M)
pairs = list(combinations(range(5), 2))


def inner(A, B):
    return (A.T * B).trace()


def sphere_mean(polynomial):
    """Uniform probability on the unit 2-sphere. Odd monomials integrate to zero."""
    total = 0
    for exponents, coefficient in Poly(polynomial, *xyz).terms():
        if any(q % 2 for q in exponents):
            continue
        numerator = coefficient
        for q in exponents:
            numerator *= factorial2(q - 1)
        total += numerator / factorial2(sum(exponents) + 1)
    return total


def tt_inner(A, B):
    # Expand <A,T_n B> for P=I-nn^T, T_n B=PBP-P tr(PBP)/2, n^T n=1.
    v, w = A*n, B*n
    return (inner(A,B) - 2*v.dot(w) + n.dot(v)*n.dot(w)/2).expand()


def compound_entry(G, a, b):
    i,j = a
    k,l = b
    return G[i,k]*G[j,l] - G[i,l]*G[j,k]


def verify():
    gram = Matrix(5,5,lambda i,j: inner(basis[i],basis[j]))
    projected = Matrix(5,5,lambda i,j: tt_inner(basis[i],basis[j]))
    assert gram.det() != 0
    assert projected.applyfunc(sphere_mean) == Rational(2,5)*gram
    comm = [basis[i]*basis[j]-basis[j]*basis[i] for i,j in pairs]
    count = 0
    for a, ij in enumerate(pairs):
        for b in range(a,len(pairs)):
            kl = pairs[b]
            got = sphere_mean(compound_entry(projected,ij,kl))
            expected = (compound_entry(gram,ij,kl)/35
                        + Rational(2,21)*inner(comm[a],comm[b]))
            assert got == expected, (ij,kl,got,expected)
            count += 1
    assert count == 55
    # The two independent STF inputs below coincide after projection along z.
    at_z = projected.subs(dict(zip(xyz, (0,0,1))))
    assert at_z[0,0] > 0 and at_z[1,1] == 0
    # A=basis[0], B=basis[0]+basis[1]. Both survive but not independently.
    assert compound_entry(at_z,(0,1),(0,1)) == 0
    print("Verified the one-response 2/5 identity and all 55 independent entries")
    print("of the two-response TT area identity, including a blind-direction test.")


if __name__ == "__main__":
    verify()
