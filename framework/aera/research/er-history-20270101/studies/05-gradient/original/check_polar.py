"""Exact checks for polar.md. Requires Python 3 and SymPy. No data or network."""
import sympy as s


def check():
    t, z, speed = s.symbols("t z speed", real=True)
    u = s.Function("u")(t, z)
    v, g = u.diff(t), u.diff(z)
    wave_energy = (v**2 + speed**2 * g**2) / 2
    wave_flux = -speed**2 * v * g
    assert s.expand(wave_energy.diff(t) + wave_flux.diff(z)
                    - v * (v.diff(t) - speed**2 * g.diff(z))) == 0
    print("PASS isolated bridge wave balance")

    B = s.Matrix([[1, 0, -1], [-1, 1, 0], [0, -1, 1]])
    mu, J = (s.Matrix(s.symbols(label + "0:3")) for label in ("m", "j"))
    assert s.expand(mu.dot(B*J) - (B.T*mu).dot(J)) == 0
    assert (B.T*mu).dot(s.ones(3, 1)) == 0
    print("PASS closed cycle and signed-gradient pairing")

    angle = s.Symbol("angle", real=True)
    first = s.Matrix([0, 0, 1])
    second = s.Matrix([s.sin(angle), 0, s.cos(angle)])

    def Q(n):
        return n*n.T - s.eye(3)/3

    delta = Q(second) - Q(first)
    assert Q(-first) == Q(first)
    assert s.trigsimp(s.trace(delta.T * delta) - 2*s.sin(angle)**2) == 0
    print("PASS antipodal cancellation and moment norm")

    k, h, x = s.symbols("k h x", real=True)
    p_plus, p_minus = (1+h)/2, (1-h)/2
    r_plus, r_minus = 1-2*k*p_plus, 1-2*k*p_minus
    Y = s.Matrix([x, 0, -x, 0])
    B = s.Matrix([[1, 0], [-1, 0], [0, 1], [0, -1]])
    T = s.eye(4) - k*B*s.diag(p_plus, p_minus)*B.T
    P = s.eye(4)[[2, 3, 0, 1], :]
    assert P*Y == -Y
    assert P*T.subs(h, 0) == T.subs(h, 0)*P
    d, a = {}, {}
    for m in range(1, 5):
        Y = (T*Y).expand()
        left, right = B.T*Y
        assert s.expand(left - x*r_plus**m) == 0
        assert s.expand(right + x*r_minus**m) == 0
        d[m] = (r_minus**m-r_plus**m)/2
        a[m] = 1-(r_minus**m+r_plus**m)/2
        assert s.expand(Y[1]+Y[3]-x*d[m]) == 0
        assert s.expand(Y[1]-Y[3]-x*a[m]) == 0
        assert s.expand(sum(Y)) == 0
    assert s.expand(d[1]-a[1]*h) == 0
    assert s.expand(d[2]-2*(1-a[1])*d[1]) == 0
    print("PASS two-pair update, reversal and both coupling-free predictions")

    R, theta, F = s.symbols("R theta F", positive=True)
    potential = F/(2*s.pi)*s.log(s.tan(theta/2))
    j = F/(2*s.pi*R*s.sin(theta))
    assert s.simplify((potential.diff(theta)/R-j).rewrite(s.tan)) == 0
    assert s.diff(j*s.sin(theta), theta) == 0
    assert s.simplify(2*s.pi*R*s.sin(theta)*j-F) == 0
    assert s.simplify(j**2*2*s.pi*R**2*s.sin(theta)
                      - F**2/(2*s.pi*s.sin(theta))) == 0
    print("PASS polar potential, fixed throughput and squared-current measure")

    c = s.Symbol("c", positive=True)
    L = s.atanh(c)
    # Verify the symmetric definite integrals by primitives rather than
    # allowing a complex logarithm branch from indefinite integration.
    I0, I2 = 2*L, 2*(L-c)
    assert all(f.subs(c, 0) == 0 for f in (I0, I2))
    assert s.simplify(I0.diff(c) - 2/(1-c**2)) == 0
    assert s.simplify(I2.diff(c) - 2*c**2/(1-c**2)) == 0
    assert s.simplify(I2/I0-s.Rational(1, 3) - (s.Rational(2, 3)-c/L)) == 0
    assert s.simplify((I0-I2)/I0-s.Rational(1, 3) - (c/L-s.Rational(1, 3))) == 0
    print("PASS normal and tangent quadrupole ratios")

    p = s.Symbol("p", nonnegative=True)
    variance = p*(F-p*F)**2 + (1-p)*(p*F)**2
    assert s.expand(variance-p*(1-p)*F**2) == 0
    print("PASS single-gate mean-square correction")


if __name__ == "__main__":
    check()
