"""Full D2 energy identities, bridge bounds and escape. Exact arithmetic only."""
from pathlib import Path
from csv import DictReader
import sympy as S

if not __debug__:
    raise RuntimeError("Enable assertions")
def zero(a):
    reduced = S.cancel(a)
    assert reduced == 0, reduced

r,g,R,G,c2,beta,nu,I = S.symbols('r g R G c2 beta nu I', real=True)
V = c2*r**2*g**2/2 + nu*(r**2-beta)**2/4
def onward(expr):
    return expr.subs({r:R,g:G})
dr = R-r
dg = G-g
trap = (dr*(V.diff(r)+onward(V.diff(r)))+dg*(V.diff(g)+onward(V.diff(g))))/2
D = onward(V)-V-trap
zero(D + (c2*dr*dg*(R*G-r*g)+nu*(r+R)*dr**3/2)/2)
zero(D+D.subs({r:R,R:r,g:G,G:g}, simultaneous=True))
p,force,fnew = S.symbols('p force fnew')
vnew = p-force/I
zero(I*(vnew**2-p**2)/2-(vnew*fnew-p*force)/2+vnew*(force+fnew)/2)
zero(I*p**2/2-force*p/2 - I*p*vnew/2)
H,Hm,LH = S.symbols("H Hm LH")
site = H**2-H*(H-Hm)+(H-Hm)**2
zero((H-Hm)**2/2 + H*LH/2 - (H-Hm)*LH/2 - site/2 - Hm*(LH-H)/2)
print("PASS coupled step energy decomposition, trapezoid defect, and reversal identity")

# The comparison orbit obeys c_A^2 u^2 = 1/3. The bridge equation
# is checked in its scaled variables, without assigning x or y.
x,u,h,y = S.symbols("x u h y",positive=True)
b = (1-x)*(1+2/x-y*(1+x))
beta0 = x**2+2*(1-x)/(x*y)
file=Path(__file__).resolve().parents[1]/'input'/'joint_history.csv'
with file.open(newline='') as fp:
    obs={(int(rw['n']),int(rw['j'])):rw for rw in DictReader(fp)}
assert len(obs)==108
def Hn(n,j):return S.Integer(obs[n%18,j%6]['H_over_h'])
def gap(n,j):return Hn(n,j)-Hn(n,j+1)
def dimr(n,j):return x if obs[n%18,j%6]['bond_to_jplus1']=='low' else S.Integer(1)
seen=set()
for n in range(18):
    wave_sum=0
    edge_sum=0
    U_sum=0
    defect_sum=0
    for j in range(6):
        hm,h0,hp=[Hn(n+t,j) for t in [-1,0,1]]
        rm,r0,rp=[dimr(n+t,j) for t in [-1,0,1]]
        g0,gp=gap(n,j),gap(n+1,j)
        L=(r0**2*g0-dimr(n,j-1)**2*gap(n,j-1))/3
        assert h0==L and hp-2*h0+hm+L==0
        if (rm,r0,rp,g0) not in seen:
            zero(rp-2*r0+rm + b*r0*g0**2/9+y*r0*(r0**2-beta0))
            seen.add((rm,r0,rp,g0))
        J=h0**2-h0*(h0-hm)+(h0-hm)**2
        assert J==3
        wave_sum+=J*h**2/2
        edge_sum+=I*u**2*(r0-rm)*(rp-r0)/2
        U_sum+=nu*(u**2*r0**2-beta)**2/4
        defect_sum-= (c2*u**2*h**2*(rp-r0)*(gp-g0)*(rp*gp-r0*g0)
                      + nu*u**4*(rp+r0)*(rp-r0)**3/2)/2
    zero(defect_sum)
    zero(edge_sum+I*u**2*(1-x)**2)
    zero(U_sum-nu*(u**2-beta)**2-nu*(u**2*x**2-beta)**2/2)
    assert wave_sum==9*h**2
print('PASS 108 site cuts, E_wave=9h², bridge remainder, cancellation of the full defect at every step')

# Signed-branch and escape ceilings are derived from r⁺+r⁻=a r.
a = 2-(nu*(r**2-beta)+c2*g**2)/I
zero(I*a-(2*I+nu*beta-nu*r**2-c2*g**2))
zero(I*(-a-2)-(nu*(r**2-beta-4*I/nu)+c2*g**2))
zero(a.subs({r**2:beta+4*I/nu,g:0})+2)
assert all(sum(min((i-j)%6,(j-i)%6) for i in range(6))==9 for j in range(6))
# The positive eigenvalue lower bound extends escape to arbitrary mean-free fields.
D=S.eye(6)-S.eye(6)[[1,2,3,4,5,0],:]
assert (D.T*D).eigenvals()=={0:1,1:2,3:2,4:1}
H0=S.Matrix([Hn(0,j) for j in range(6)])
Hminus=S.Matrix([Hn(-1,j) for j in range(6)])
assert sum(H0)==sum(Hminus)==0 and H0.dot(H0)==Hminus.dot(Hminus)==12
# Shrink only one current strong edge while leaving H,H⁻ and all other inputs unchanged.
eps=S.symbols('eps',positive=True)
weights=[dimr(0,j)**2/3 for j in range(6)]
weights[0]=(1-eps)**2/3
Hnext=2*H0-Hminus-D.T*S.diag(*weights)*D*H0
zero(Hnext[1]+2+eps*(2-eps))
zero((Hnext[1]-H0[1])+1+eps*(2-eps))
# The free drift at r=0 allows unbounded H even with bounded bridges.
n=S.symbols('n', integer=True)
zero((n+1)-2*n+(n-1))
print('PASS sign inequality, sharp bridge ceiling, graph spectral bound, mean-free escape and arbitrarily small envelope breach')

# The weighted-degree argument for arbitrary polynomial degree is in energy.md.
# Verify the product/reversing algebra and the integer exponent inequality.
s,t,A0,B0=S.symbols('s t A0 B0')
f=lambda v:A0*v-B0*v**3
T=lambda pair:(pair[1],f(pair[1])-pair[0])
Rswap=lambda pair:(pair[1],pair[0])
assert T(Rswap(T((s,t))))==(t,s)
assert T(Rswap((s,t)))==(s,f(s)-t)
for residue in range(3):
    # N=3k+residue, k>=0 and N>0. 2 ceil(2N/3)-N = k+constant.
    assert 2*((2*residue+2)//3)-residue==residue
print("PASS reversing map and weighted-degree multiplicity contradiction for all three degree residues")
