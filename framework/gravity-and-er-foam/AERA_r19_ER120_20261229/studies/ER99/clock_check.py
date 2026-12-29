"""ER99 symbolic checks. Run with Python 3 and SymPy. No physical inputs fitted."""
import sympy as sp


def ensure(ok, text):
    if not ok:
        raise AssertionError(text)
    print('PASS', text)


def reduce_expr(e):
    return sp.cancel(sp.together(e))


def metric_cone():
    # Orthogonal spatial basis, general mixed entries and temporal entry.
    s = sp.symbols('s1:4', positive=True)
    S = sp.diag(*s)
    m = sp.Matrix(sp.symbols('m1:4'))
    p = sp.Matrix(sp.symbols('p1:4'))
    alpha, delta, H00, w = sp.symbols('alpha delta H00 w')
    G00 = H00 + alpha * delta**2
    G = sp.Matrix([[G00]]).row_join(m.T).col_join(m.row_join(S))
    beta = S.inv() * m
    N2 = (m.T * beta)[0] - G00
    normal = sp.Matrix([1, *(-beta)])
    invG = sp.diag(0, *[1 / si for si in s]) - normal * normal.T / N2
    ensure((G * invG - sp.eye(4)).applyfunc(reduce_expr) == sp.zeros(4),
           'full metric inverse, no inverse for the phase-free block required')
    k = sp.Matrix([-w, *p])
    cone = N2 * (p.T * S.inv() * p)[0] - (w + beta.dot(p))**2
    ensure(reduce_expr(N2 * (k.T * invG * k)[0] - cone) == 0,
           'drifting null cone, both frequency signs')
    v = sp.Matrix([delta, 0, 0, 0])
    ensure(reduce_expr(N2 * (v.T * invG * v)[0] + delta**2) == 0,
           'inverse phase norm on a phase slice')
    a = sp.symbols('a', positive=True)
    ensure(((a*S).inv() * (a*m) - beta).applyfunc(reduce_expr) == sp.zeros(3, 1)
           and (a*N2 * (a*S).inv() - N2*S.inv()).applyfunc(reduce_expr) == sp.zeros(3),
           'cone unaffected by a common positive scaling of the metric')
    x, y = sp.symbols('x y', real=True)
    den = 1 + x*x + y*y
    R = sp.Matrix([y, x])
    ensure(reduce_expr((R.T * (sp.eye(2) - R*R.T/den) * R)[0] - (x*x + y*y)/den) == 0,
           'r19 (2.64) off-shell phase is not a time coordinate')


def tick_word():
    # One symbolic duration per event. Repetition is conditional.
    d = sp.symbols('d1:5', positive=True)
    tau = sum(d) / len(d)
    b = [sp.expand(sum(d[:j]) - j*tau) for j in range(len(d)+1)]
    ensure(b[0] == b[-1] and all(sp.expand(d[j] - tau - b[j+1] + b[j]) == 0
                                for j in range(len(d))),
           'all phases of a symbolic periodic word, no equal durations imposed')
    # A uniformly bounded endpoint correction scales away at fixed bounds.
    eps, bound = sp.symbols('eps bound', positive=True)
    ensure(sp.limit(2*eps*bound, eps, 0, dir='+') == 0,
           'rescaled difference of two bounded endpoint terms tends to zero')


def synchronized_cone():
    # Check the identities algebraically. The admitted cone needs D>0, A>0.
    d11, d12, d13, d22, d23, d33 = sp.symbols('d11 d12 d13 d22 d23 d33', real=True)
    D = sp.Matrix([[d11, d12, d13], [d12, d22, d23], [d13, d23, d33]])
    x = sp.Matrix(sp.symbols('x1:4', real=True))
    p = sp.Matrix(sp.symbols('p1:4', real=True))
    a = sp.Matrix(sp.symbols('a1:4', real=True))
    tau = sp.symbols('tau', positive=True)
    w, n = sp.symbols('omega n', real=True)
    time = tau*n + a.dot(x)
    q, theta = p - w*a, w*tau
    ensure(sp.expand(p.dot(x) - w*time - (q.dot(x) - theta*n)) == 0,
           'synchronized wave covector for phase p dot x minus omega t')
    original = q.dot(D*q) - theta**2
    Da = D*a
    # Keep the denominator as an auxiliary symbol until after cancellation.
    A = sp.symbols('A', positive=True)
    beta = Da/A
    spatial = D/A + Da*Da.T/A**2
    completed = A * (p.dot(spatial*p) - (w + beta.dot(p))**2)
    residual = sp.expand(completed - original)
    ensure(sp.expand(residual.subs(A, tau**2 - a.dot(Da))) == 0,
           'synchronized polynomial with all six independent spatial coefficients')


def hopf_triad():
    # Actual ordered pair of (10.159), at a finite complex address.
    u, v, psi = sp.symbols('u v psi', real=True)
    d = 1 + u**2 + v**2
    q = sp.exp(sp.I*psi) * sp.Matrix([u + sp.I*v, 1]) / sp.sqrt(d)
    J = q.jacobian([u, v, psi])
    # Real parts of Hermitian pairings agree with the Euclidean metric on C^2.
    gram = (J.H * J).applyfunc(lambda z: sp.re(reduce_expr(z)))
    coframe = sp.Matrix([[1/d, 0, 0], [0, 1/d, 0], [-v/d, u/d, 1]])
    ensure((gram - coframe.T * coframe).applyfunc(reduce_expr) == sp.zeros(3),
           'full Hopf triad Gram matrix from the normalized complex pair')
    ensure(reduce_expr(coframe.det() - 1/d**2) == 0,
           'finite-address Hopf triad is nonsingular')
    omega = coframe.row(2)
    ensure(reduce_expr(sp.diff(omega[1], u) - sp.diff(omega[0], v) - 2/d**2) == 0,
           'chart curvature of the normalized Hopf one-form')


if __name__ == '__main__':
    metric_cone()
    tick_word()
    synchronized_cone()
    hopf_triad()
