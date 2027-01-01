"""Run exact algebra checks for shell_inverse.md. No fitted constants or sample data."""
import sympy as s

def check_shell_inverse():
    count = 0
    def check(expr, name):
        nonlocal count
        assert s.simplify(expr) == 0, (name, expr)
        count += 1

    alpha = s.symbols("alpha", real=True, nonzero=True)
    p = -alpha/(1-alpha)
    b = 1-1/alpha
    K, mu, m, x, y, t = s.symbols("K mu m x y t", positive=True)
    J = s.symbols("J", real=True)
    A = K*mu**(-alpha)
    E = mu*A
    check(s.diff(E,mu)-(1-alpha)*A, "energy response")
    check(s.diff(A,mu)/s.diff(E,mu)-p/mu, "area response")
    check(p*b-1, "finite powers")
    check(s.diff(E,mu,2)+alpha*(1-alpha)*K*mu**(-alpha-1), "density-map convexity")
    check(-p*J/mu+p*J/m-p*J*(mu-m)/(mu*m), "pair area rate")
    z = s.symbols("z", real=True)
    r = s.symbols("r", positive=True)
    check(s.diff(x*(r**z-1),z,2)-x*r**z*s.log(r)**2, "inverse test")
    T = s.Matrix([[1-t,t],[t,1-t]])
    pair = s.Matrix([x,y])
    u,v = T*pair
    check(u+v-x-y,"energy sum")
    check(u-v-(1-2*t)*(x-y),"midpoint contraction")
    slope,offset = s.symbols("slope offset")
    check(slope*u+offset-(T*(slope*pair+offset*s.ones(2,1)))[0],"affine step")
    e = s.symbols("e", real=True)
    radius = lambda w: (1+e*w)**(p/2)-1
    contrast = radius(u) - (1-t)*radius(x)-t*radius(y)
    check(contrast.subs(e,0), "radius reference")
    check(s.diff(contrast,e).subs(e,0), "linear contrast propagation")
    # For an equal and opposite perturbation the two-site eigenvalue is 1-2t.
    area = lambda w: ((1+e*w)**p+(1-e*w)**p)/2-1
    excess = area((1-2*t)*x)-(1-2*t)**2*area(x)
    for d in range(3):
        check(s.diff(excess,e,d).subs(e,0), "quadratic area attenuation")
    h,w = s.symbols("h w",real=True)
    energy = (1+e*h+e**2*w)**(2*b)
    second = s.diff(energy,e,2).subs(e,0)/2
    mean_term = s.solve(second,w)[0]
    check(mean_term-(1/alpha-s.Rational(1,2))*h**2, "second order mean coefficient")
    check(2*mean_term+h**2-2*h**2/alpha, "second order area coefficient")
    # Sphere moments via the exact integral of even monomials on S^2.
    X,Y,Z = s.symbols("X Y Z")
    n = s.Matrix([X,Y,Z])
    a,c,d,f,g = s.symbols("a c d f g",real=True)
    Q = s.Matrix([[a,c,d],[c,f,g],[d,g,-a-f]])
    q = (n.T*Q*n)[0]
    def avg(poly):
        terms = s.Poly(poly,X,Y,Z).terms()
        return sum(coeff*s.prod(s.factorial2(i-1) for i in ijk)/s.factorial2(sum(ijk)+1)
                   for ijk,coeff in terms if all(i%2==0 for i in ijk))
    check(avg(q), "quadrupole mean")
    check(avg(q**2)-2*s.trace(Q*Q)/15, "spherical variance")
    check(2*avg(q**2).subs({d:0,g:0,f:-a})/alpha-8*(a*a+c*c)/(15*alpha), "plus and cross")
    strain = s.Matrix([[a,c],[c,-a]])
    check(s.diff(s.sqrt((s.eye(2)+e*strain).det()),e).subs(e,0),"screen area at first order")
    for gamma in (s.S.Zero, s.S.One, s.Rational(3,2)):
        measure = K*mu**(-alpha*gamma)
        stored = mu*measure
        check(s.diff(stored,mu)-(1-gamma*alpha)*measure, "energy measure derivative")
        check((s.diff(stored,mu)/stored)/(s.diff(A,mu)/A)-gamma+1/alpha, "area elasticity")
    # Four-site wave using Ucos=U cos(theta), Usin=U sin(theta).
    Ucos, Usin, co, si = s.symbols("Ucos Usin co si",real=True)
    strength = 1-co
    mid = (Ucos+co*Ucos+si*Usin)/2
    diff = (co-1)*Ucos+si*Usin
    def term(u,v):
        mn=mid.xreplace({Ucos:u,Usin:v})
        dn=diff.xreplace({Ucos:u,Usin:v})
        return strength*((mid-mn)**2/4+(diff+dn)**2/16)
    local=(1-strength)*diff**2/2+term(-Usin,Ucos)+term(Usin,-Ucos)
    predicted=strength*((1+co)*(Ucos**2+Usin**2)-co*(co*(Ucos**2-Usin**2)+2*si*Ucos*Usin))/2
    check(s.rem(s.expand(local-predicted),si**2+co**2-1,si), "ring positive allocation")
    w, depth = s.symbols("omega depth",real=True)
    site = s.symbols("site",integer=True)
    for sign in (-1,1):
        twophase = 2*(sign*s.pi*site/2-w*depth)-w
        check(s.expand_trig(s.cos(s.expand(twophase)))-(-1)**site*s.cos((2*depth+1)*w),"both senses of travel")
    print(f"PASS   {count} exact algebra checks for the moving-area shell comparison")

if __name__ == "__main__":
    check_shell_inverse()
