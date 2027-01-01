"""Exact conditional transport identities. No update, geometry or rate is chosen."""
from sympy import Matrix, Rational, diag, eye, sqrt, symbols, zeros


def reduce_word(word):
    out = []
    for e in word:
        if out and out[-1] == -e:
            out.pop()
        else:
            out.append(e)
    return tuple(out)


def inverse(word):
    return tuple(-e for e in reversed(word))


def lift(order):
    """Unique shortest paths in the unweighted C6 test. Reject all ties."""
    path = [order[0]]
    for u, v in zip(order, order[1:]):
        d = (v-u) % 6
        assert d != 3
        if d > 3:
            d -= 6
        step = 1 if d >= 0 else -1
        path.extend((u+step*i) % 6 for i in range(1, abs(d)+1))
    return tuple(path)


def edges(path):
    """Generator i+1 is edge i -> i+1 in cyclic notation."""
    out = []
    for a, b in zip(path, path[1:]):
        assert (b-a) % 6 in (1, 5)
        out.append((a+1) if (b-a) % 6 == 1 else -(b+1))
    return tuple(out)


def check():
    first = lift((1, 0, 5, 4))
    second = lift((1, 5, 0, 4))
    assert first == (1, 0, 5, 4) and second == (1, 0, 5, 0, 5, 4)
    assert reduce_word(edges(first)) == reduce_word(edges(second)) == (-1, -6, -5)
    assert reduce_word(edges(first[:2])) == reduce_word(edges(second[:3]+(0,)))
    print("Shortest C6 lifts", first, second, "reduce identically, including aligned midpoint")

    # Symbols are free invertible letters in displayed matrix order, rightmost first.
    h0, h5, c, r0, r5, a, s = range(1, 8)
    g = (c,)
    assert (h5,) + (g+(-h0,)) == ((h5,)+g) + (-h0,)
    mismatch = (-r5,c,r0)
    for u in ((), (h0,)):
        for w in ((), (h5,)):
            after = inverse(w+(r5,)) + w+g+inverse(u) + u+(r0,)
            assert reduce_word(after) == mismatch
    x, y = (c,s,-c), (a,)
    assert reduce_word((a,c,s,-c)) == y+x
    assert reduce_word((c,s,-c,a,c,-c)) == x+y
    print("Gauge mismatch invariant for arbitrary initial connection and both intermediate cuts")
    X = Matrix(3, 3, symbols("x:9"))
    Y = Matrix(3, 3, symbols("y:9"))
    I = eye(3)
    assert diag(X,I)*diag(I,Y) == diag(I,Y)*diag(X,I)
    assert (Y*X-X*Y-(Y-I)*(X-I)+(X-I)*(Y-I)).expand() == zeros(3)
    print("Independent actions commute. Shared actions give the exact product bound identity")

    # The right-handed turns and incident vector of r19 Figure 32.122.
    X = Matrix([[1,0,0],[0,0,-1],[0,1,0]])
    Y = Matrix([[0,0,1],[0,1,0],[-1,0,0]])
    assert X.T*X == Y.T*Y == I and X.det() == Y.det() == 1
    u = I[:,2]
    v, w = Y*X*u, X*Y*u
    assert v == -I[:,1] and w == I[:,0]
    for sign in (-1, 1):
        b = Matrix([-Rational(1,2), Rational(1,2), sign/sqrt(2)])
        assert b.dot(b) == 1 and b.dot(v) == b.dot(w) == -Rational(1,2)
    z1,z2,z3,t,a = symbols("z1 z2 z3 t a", real=True)
    z = Matrix([z1,z2,z3])
    B = a*I + t*Matrix([[0,-z3,z2],[z3,0,-z1],[-z2,z1,0]])
    def load(d):
        return (B.T*B).trace() - (B*d).dot(B*d)
    assert (load(v)-load(w)-t**2*(z2**2-z1**2)).expand() == 0
    print("r19 Fig. 32.122 passes both firing cosine tests. Load difference t^2 (z2^2 - z1^2)")


if __name__ == "__main__":
    check()
