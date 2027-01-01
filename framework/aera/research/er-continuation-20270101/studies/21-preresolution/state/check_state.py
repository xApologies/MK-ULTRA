"""Exact checks and one-step calculator. Inputs use the units in state.md."""
from sympy import Abs, Matrix, Min, Rational, S, cancel, expand, simplify, sqrt, symbols, sympify


def exact_zero(expr):
    assert cancel(expand(expr)) == 0, expr


def predict(wmm, wm, w, km, k, old_product=None):
    """Three normalized strengths through now. km and k are the two D2 factors.
    Return (incoming product, next weight, outgoing product) for each possibility.
    At km=0 old_product is the optional R[n-1]*R[n-2]. Use exact real numbers.
    """
    wmm, wm, w, km, k = map(sympify, (wmm, wm, w, km, k))
    if min(wmm, wm, w) < 0:
        raise ValueError('Negative weight')
    if km != 0:
        z = simplify((w + km**2 * wm - wmm)/(2*km))
        candidates = [z]
    elif simplify(w - wmm) != 0:
        raise ValueError('Inconsistent zero-factor return')
    elif old_product is not None:
        candidates = [-sympify(old_product)]
    else:
        z = sqrt(w*wm)
        candidates = [z, -z] if z != 0 else [S.Zero]
    answers = []
    for z in candidates:
        if simplify(z*z - w*wm) != 0:
            raise ValueError('Invalid incoming product')
        if old_product is not None and simplify(z + old_product - km*wm) != 0:
            raise ValueError('Inconsistent incoming memory')
        answers.append((z, simplify(k**2*w + wm - 2*k*z), simplify(k*w - z)))
    return answers


def coefficients(x, w, gap):
    """k0 and D evaluated at the given center."""
    return 2/x-(2/x-x-1)*gap**2/9, x**2-w+(1-x**2)*gap**2/9


def identify(x, wmm, wm, w, gm, g):
    """Past-only sign test and ratio from an informative middle reading.
    Use exact real inputs, known positive-reference ratio x and field units.
    No result here certifies the field recurrence, admission or capacity checks.
    """
    x, wmm, wm, w, gm, g = map(sympify, (x, wmm, wm, w, gm, g))
    if not (0 < x < 1 and min(wmm, wm, w) > 0):
        raise ValueError('Outside positive triple or ratio domain')
    Y = (x+2)/(x*(1+x))
    km0, Dm = coefficients(x, wm, gm)
    k0, D = coefficients(x, w, g)
    if not Min(km0, km0+Y*Dm)*sqrt(wm) > Abs(sqrt(w)-sqrt(wmm)):
        raise ValueError('Sufficient sign criterion unavailable')
    km = simplify((sqrt(w)+sqrt(wmm))/sqrt(wm))
    if simplify(Dm) == 0:
        if simplify(km-km0) != 0:
            raise ValueError('Inconsistent with reference law')
        raise ValueError('No independent row')
    y = simplify((km-km0)/Dm)
    if not (0 < y < Y):
        raise ValueError('Ratio outside positive reference domain')
    return y, predict(wmm, wm, w, km, k0+y*D)[0]


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    r, rm, km, k, wm, w, w1, w2 = symbols('r rm km k wm w w1 w2', real=True)
    rmm, rp = km*rm-r, k*r-rm
    z = (r**2 + km**2*rm**2 - rmm**2)/(2*km)
    exact_zero(z-r*rm)
    exact_zero(rp**2 - (k**2*r**2 + rm**2 - 2*k*z))
    exact_zero(rp*r - (k*r**2-z))
    def output(wmm):
        return k**2*w + wm - k*(w+km**2*wm-wmm)/km
    exact_zero(output(w1)-output(w2) - k*(w1-w2)/km)
    exact_zero((k*r+rm)**2 - (k*r-rm)**2 - 4*k*r*rm)
    print('PASS past-only product, three-weight prediction, overlap and matched differences')

    # Two full six-site D2 initial states, differing only by one sign.
    b, C, y, d = symbols('b C y d', positive=True)
    A = y*b**2
    D = Matrix(6, 6, lambda i,j: int(i == j)-int(j == (i+1)%6))
    fm = Matrix.zeros(6, 1)
    fmm = Matrix([d,0,0,0,0,0])
    rmm = Matrix([b]*6)
    tests = []
    for sign in (1, -1):
        rm = Matrix([sign*b]+[b]*5)
        f = 2*fm-fmm-D.T*Matrix.diag(*[t**2 for t in rm])*D*fm/3
        r = Matrix([(A-y*a**2-C*e**2)*a for a,e in zip(rm,D*fm)])-rmm
        assert f == -fmm and r == -rmm
        rp = Matrix([(A-y*a**2-C*e**2)*a for a,e in zip(r,D*f)])-rm
        tests.append(rp[0]**2)
    exact_zero(tests[1]-tests[0]-4*b**2*C*d**2)
    candidates = predict(b**2,b**2,b**2,0,-C*d**2)
    assert len(candidates) == 2
    for candidate, expected in zip(candidates, reversed(tests)):
        exact_zero(candidate[1]-expected)
    assert len(predict(b**2,b**2,b**2,0,-C*d**2,b**2)) == 1
    assert predict(b**2,S.Zero,b**2,0,S.Zero) == [(0,0,0)]
    print('PASS singular six-site collision, propagation through a zero factor and zero returns')

    x, t, g = symbols('x t g', positive=True)
    Y = (x+2)/(x*(1+x))
    A = 2/x+y*x**2
    C = (A-y-1-x)/9
    k0, coeff = coefficients(x, w, g)
    exact_zero(k0+y*coeff-(A-y*w-C*g**2))
    exact_zero(9*C-(1-x**2)*(Y-y))
    for sides, center, gap, margin in [
            ((x, 1), 1, 3, 2*x), ((1, x), 1, 3, 2*x), ((1, 1), x, 0, 2)]:
        k0, coeff = coefficients(x, center**2, gap)
        exact_zero(coeff)
        # For 0<x<1, 1-x is the difference of the unequal outer magnitudes.
        diff = 0 if sides[0] == sides[1] else 1-x
        exact_zero(k0*center-diff-margin)
        exact_zero(k0*center-sum(sides))
    print('PASS reference coefficient interval and strictly positive sign margins at all three stages')

    s = x**3*y
    q = 2*t-1+s*t*(1-t**2)
    k0, coeff = coefficients(x, (x*t)**2, S.Zero)
    exact_zero(coeff - x**2*(1-t**2))
    exact_zero(k0*x*t-2*t)
    exact_zero(((1+q)/(x*t)-k0)/coeff-y)
    # 0<x<1 gives s<x^3 Y<3/2 by positive factors.
    exact_zero(Rational(3,2)-x**3*Y-(1-x)*(2*x**2+6*x+3)/(2*(1+x)))
    # For 1/2<t<1, 0<q<2 follows from q>2t-1 and q<2t-1+3t(1-t^2)/2.
    exact_zero(2-(2*t-1+Rational(3,2)*t*(1-t**2))
               -t-Rational(3,2)*(1-t)**2*(t+2))
    # Margin against both possible differences of magnitudes.
    exact_zero(2*t-(1-q)-(4*t-2+s*t*(1-t**2)))
    exact_zero(2*t-(q-1)-(2-s*t*(1-t**2)))
    print('PASS paired reduction sign identification and unique past-only ratio')


if __name__ == '__main__':
    main()
