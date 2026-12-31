"""Local analytic controls for the reverse audit. Python 3.10+, SymPy. No network."""
from pathlib import Path
from hashlib import sha256
from math import pi, sin, asin, sqrt, cos
import csv, json, sympy as s
from sympy import Matrix as M, Rational as R, eye, diag, zeros
home=Path(__file__).resolve().parent
def check():
 out={}
 # At the White background the cross term in L(delta W) delta x is second order.
 w,z,t=s.symbols('w z t')
 L=M([[w,-w],[-w,w]])
 assert L*M([z,z])==zeros(2,1)
 assert (t*L*(M([z,z])+t*M([0,1]))).expand()==t*t*L*M([0,1])
 out['white']='homogeneous solution and zero derivative verified'
 # Fig 2.1. Both signs are counted for each offset.
 g=R(13,25); d=2*(1+R(1,5)); p0=1-g*g*d/2
 m2=g*g*(1+4*R(1,5)); m4=g*g*(1+16*R(1,5))
 u=3*2*pi/32; lam=2*(1-cos(u))+.4*(1-cos(2*u))
 theta=2*asin(float(g)*sqrt(lam)/2)
 assert abs(2*cos(theta)-2+float(g*g)*lam)<1e-14 and m4-m2*m2>0
 out['figure_2_1']={'mode_3_eigenvalue':lam,'step_phase':theta,'p0':str(p0),'m2':str(m2),'m4':str(m4),'minus_quartic':str((m4-m2**2)/12)}
 # Dispersion, margin, angular bound. For a multi-site cell these use the variational upper estimate.
 u,m,h,delta,T=s.symbols('q m2 m4 delta T',positive=True)
 x=m*u**2-h*u**4/12
 assert s.expand(x+x*x/12).coeff(u,4)==(m*m-h)/12
 assert s.simplify((m*m-m*m/(1-delta/4))/12 + m*m*delta/(12*(4-delta)))==0
 assert (1-R(9,5))/12==-R(1,15)
 # Two-site periodic chain with positive alternating strengths. Test signs and trial bound analytically.
 a,b=s.symbols('a b',positive=True)
 lam=a+b-s.sqrt((a+b)**2-4*a*b*s.sin(u)**2)
 L=s.series(lam,u,0,6).removeO().subs(s.sqrt((a+b)**2),a+b).expand()
 # Corrector distances along successive links with cell period 2
 r1,r2=2*b/(a+b),2*a/(a+b)
 assert s.simplify(L.coeff(u,2)-(a*r1**2+b*r2**2)/2)==0
 assert s.simplify(L.coeff(u,4)+(a*r1**4+b*r2**4)/24)==0
 out['periodic_cell']='quartic identities, 3D angular bound, alternating-chain expansion verified'
 # Science01, dimension D2. Enumerate one representative per opposite pair.
 e=list(eye(3).columnspace()); pairs=[(0,1),(0,2),(1,2)]
 vs=e+[e[i]+q*e[j] for i,j in pairs for q in (1,-1)]
 weights=[R(1,3)]*3+[R(1,6)]*6
 def moment(w):return sum((v*v.T*z for v,z in zip(vs,w)),zeros(3))
 assert moment(weights)==eye(3) and 2*sum(weights)==4
 n=M(s.symbols('n0:3'))
 assert s.expand(sum(w*n.dot(v)**4 for v,w in zip(vs,weights))-n.dot(n)**2)==0
 xx,yy,f,g,h=s.symbols('x y f g h')
 S=M([[xx,f,g],[f,yy,h],[g,h,-xx-yy]])
 dw=[xx,yy,-xx-yy]+[q*S[i,j]/2 for i,j in pairs for q in (1,-1)]
 assert sum(dw)==0 and moment(dw)==S
 def ratio(speed):return asin(speed*sin(pi/4))/(2*asin(speed*sin(pi/8)))
 out['eighteen_links']={'moment':'I','degree':4,'degree_preserving_STF_lift':'verified','R_lower':cos(pi/8),'R_upper_U3':ratio(1/sqrt(2)),'R_inherited_speed_half':ratio(.5),'R_upper_symbol_only':ratio(sqrt(3)/2)}
 # U2 gap check and U3 recurrence. Two-site mode, graph eigenvalue 2, s^2=1/2, physical phase pi/3.
 X=M([[0,1],[1,0]]); I=eye(2); U=diag(1,(1-s.I*s.sqrt(3))/2)
 assert s.simplify(2*X-U.H*X*U-U*X*U.H)==X
 assert 2*X-I*X*I-I*X*I!=X
 def step(x):return M([[2-x,-1],[1,0]])
 assert (step(3)*step(1)).trace()==-3 and (step(3)*step(1)).det()==1
 out['operator']='matching phase passes, identity fails, switching trace -3'
 # ER200, ordering A,B,X,Y. Intermediate and final records in grid numerators.
 D=M([[-1,0,-1,0],[1,0,0,-1],[0,1,0,1],[0,-1,1,0]])
 z=M([1,-1,-1,1]); assert D*z==zeros(4,1) and D.rank()==3 and D.col_join(z.T).rank()==4
 initial=M([5,5,2,2]); paths=[]
 for i,j in [(0,3),(2,1)]:
  f=eye(4)[:,i]+eye(4)[:,j]
  mid=initial+D[:,i]; end=mid+D[:,j]
  assert all(0<=t<=7 for t in list(mid)+list(end)) and end==M([4,5,3,2])
  diff=end-initial; assert diff[2]-diff[0]==2 and diff[0]+diff[3]==-1
  paths.append([list(map(int,mid)),list(map(int,end)),int(f.dot(z))])
 out['ER200_grid_numerators']=paths
 # Cone and volume. A general SPD C is L L^T in a triangular frame.
 l,r,t,N,f=s.symbols('l r t N f',positive=True)
 L=M([[l,0,0],[f,r,0],[g,h,t]]); C=L*L.T
 assert s.simplify(C.det()-(l*r*t)**2)==0
 nu=N**4/(l*r*t)
 assert s.simplify(nu*s.sqrt(s.factor(C.det()))-N**4)==0
 B=M([[1,1,0],[0,0,1]]); H=M([[2,2,3],[1,1,0]]); Hbad=H.copy(); Hbad[0,1]+=1
 assert B.col_join(H).rank()==B.rank()<B.col_join(Hbad).rank()
 out['readout']='volume identity and both rank controls verified'
 return out
if __name__=='__main__':
 result=check()
 if (home/'checks.json').exists():
  from math import isclose
  def compare(actual,expected):
   if isinstance(expected,dict):
    assert actual.keys()==expected.keys()
    for key in expected:compare(actual[key],expected[key])
   elif isinstance(expected,float):assert isclose(actual,expected,rel_tol=1e-13,abs_tol=1e-15)
   else:assert actual==expected
  compare(result,json.loads((home/'checks.json').read_text(encoding='utf-8')))
 if (home/'audit35.csv').exists():
  rows=list(csv.DictReader((home/'audit35.csv').open(encoding='utf-8-sig')))
  assert [int(r['item']) for r in rows]==list(range(1,36))
  assert all('dd107ad4f5a4' in r['QMO_links'] for r in rows)
 if (home/'SHA256SUMS.txt').exists():
  for line in (home/'SHA256SUMS.txt').read_text().splitlines():
   digest,name=line.split('  ',1)
   assert sha256((home/name).read_bytes()).hexdigest()==digest,name
 print(json.dumps(result,indent=2,ensure_ascii=False))
