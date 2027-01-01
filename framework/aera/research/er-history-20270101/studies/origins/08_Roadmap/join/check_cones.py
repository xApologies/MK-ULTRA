"""Rational cone comparison. Run from this folder or the cumulative root."""
import sympy as s
import sys
from pathlib import Path
root=Path(__file__).resolve().parents[2]
if not (root/'01_New_results').exists(): root=root/'full'
sys.path.insert(0,str(root/'01_New_results/A_Winding'))
from winding import r,P,T,dyad,to_sym,flat,edges,B
def rows(X):
 return s.Matrix([[1,*flat(v),*flat(v.adjugate()),v.det()] for v in X])
t=s.symbols('t')
def one(k):
 H=r.row_join(P[:,k])
 C=H.T*H
 assert C.det()>0 and B*H==s.zeros(24,3)
 A=T*dyad(H)
 S=[to_sym(A[i,:]) for i in range(24)]
 assert sum(S,s.zeros(3))==C
 ci=C.inv()
 S0=[s.trace(ci*v)*C for v in S]
 D=[u/3-v for u,v in zip(S0,S)]
 MF=rows(D)
 assert (MF[:,:-1].rank(),MF.rank())==(12,13)
 # Certify that an opposite placement just swaps beads and flips both original marks.
 flip=s.diag(-1,-1,1)
 HB=r.row_join(P[:,k+15])
 SB=[to_sym(v) for v in (T*dyad(HB)).tolist()]
 assert all(SB[(i+12)%24]==flip*S[i]*flip for i in range(24))
 # Necessary equality at t=0 fails by inertia. Use Sylvester's criterion.
 pair=next((i,j) for i in range(24) for j in range(24) if all(
       (S[i]-S[j])[:d,:d].det()>0 for d in range(1,4)))
 if k==0:
  # Independent fixed-D determinant witness
  null=MF[:,:-1].T.nullspace()
  w=next(z for z in null if (z.T*MF[:,-1])[0])
  assert w.T*MF[:,:-1]==s.zeros(1,13) and (w.T*MF[:,-1])[0]!=0
  print('First fixed-density inconsistency directly verified with a left null vector.')
 M=rows([u*t-v for u,v in zip(S0,S)])
 K=rows(S)[:,:7]
 N=s.Matrix.hstack(*K.T.nullspace()).T
 assert N*K==s.zeros(N.rows,K.cols)
 E=(N*M[:,7:]).applyfunc(s.expand)
 E=E[[i for i in range(E.rows) if E[i,:]!=s.zeros(1,7)],:]
 J=E.subs(t,2).T.rref()[1]
 divisor=None; count=0
 if len(J)==7:
  def minor(I):return s.Poly(E[list(I),:].det(method='domain-ge'),t,domain=s.QQ)
  divisor=minor(J).monic()
  count=1
  for j in sorted(set(range(E.rows))-set(J),reverse=(k in [4,5,6,7,8,14])):
   for ii in range(7):
    kk=list(J);kk[ii]=j
    divisor=divisor.gcd(minor(kk)).monic()
    count+=1
    if len(divisor.terms())==1:break
   if len(divisor.terms())==1:break
  divisor=divisor.as_expr()
 assert divisor in (t,t**2,t**3)
 print(k,edges[k],"and",edges[k+15],"fixed D ranks 12/13, t=0 pair",pair,"gcd",divisor,"minors",count,flush=True)
if __name__=='__main__':
 for k in range(15):
  one(k)
 print("All 30 placements fail the common differential test for every isotropic trace response.")
