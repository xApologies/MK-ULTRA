"""Compare all seven archived arrays, construct a maximal subspace, check phase loss."""
from pathlib import Path
from fractions import Fraction
from collections import Counter
import numpy as np
root=Path(__file__).resolve().parents[1]/'sources'
def array(n):return np.load(root/f'gravity-and-er-foam_{n}.npy',allow_pickle=False)
def norm(x):return x/np.linalg.norm(x)
def ratio(x,y):return np.divide(x,y,out=np.zeros_like(x),where=y>0)
E=array(4596).astype(float)
assert E.shape==(7,2,2,2,2,2) and (E>0).sum()==192
chi=np.ones((7,1,1,1,2,1))
chi[[0,2],0,0,0,:,0]=[1.05,.95]
W=chi*np.array([1.,1.02])+np.zeros_like(E)
W[4]=0
assert np.array_equal(W.astype('float32'),array(4596))
assert np.array_equal(array(4596),array(4599))
assert np.array_equal(ratio(E,W).astype('float32'),array(4600))
assert not np.any(array(4601))
base=norm((W>0).astype(float))
assert np.max(np.abs(base-array(4595)))<1e-15
assert np.array_equal(E/E.sum(),array(4597))
out=norm(np.sqrt(E))
assert np.max(np.abs(out-array(4598)))<1e-15
print("224 entries, 192 occupied. All seven arrays pass at recorded precision.")
print("Max tensor, amplitude and inverse differences",np.max(abs(E-W)),np.max(abs(norm(np.sqrt(W))-out)),np.max(abs(norm(ratio(out,np.sqrt(W)))-base)))
sign=(-1.)**np.indices(E.shape)[1]
assert abs((out*sign*out).sum())<1e-15
assert np.array_equal((out*sign)**2,out**2)
assert np.max(abs((out**2).sum(axis=(0,4,5))-1/8))<1e-15
print("Address sign test: orthogonal pure states, identical diagonal, uniform spatial marginal.")
# Work in one 24-state address block. Integers are 1000 times the exact ideal weights.
weights=np.array([v for o in range(6) for v in ([1050,1071,950,969] if o in (0,2) else [1000,1020,1000,1020])])
assert np.array_equal(np.rint(W[W>0]*1000).astype(int),np.repeat(np.sort(weights),8)[np.argsort(np.argsort(W[W>0]))])
assert weights.sum()==24*1010
print("Ideal multiplicities",sorted((v,n*8) for v,n in Counter(weights).items()))
assert max(sum(weights==j)+min(sum(weights<j),sum(weights>j)) for j in weights)==12
i=np.where(weights>1010)[0]; j=np.where(weights<1010)[0]
p=np.sqrt(weights[i]-1010.);q=np.sqrt(1010.-weights[j])
assert len(i)==len(j)==12 and abs(p@p-q@q)<1e-10
v=p-q
O=np.eye(12)-2*np.outer(v,v)/(v@v) if v@v else np.eye(12)
K=np.zeros((24,12));K[i]=np.diag(1/p);K[j]=np.diag(1/q)@O
Z=np.linalg.qr(K)[0]
assert np.linalg.norm((np.eye(24)-Z@Z.T)@np.ones(24))<1e-13
F=np.diag(np.sqrt(weights/1071))
R=np.diag(np.sqrt(1-weights/1071))
for A in (F,R):
 alpha=1010/1071 if A is F else 61/1071
 assert np.linalg.norm(Z.T@A.T@A@Z-alpha*np.eye(12))<1.e-13
print("Maximal input dimension 8 x 12. Uniform input contained. Flag probabilities",Fraction(1010,1071),Fraction(61,1071))
