"""Check the static and free acoustic overlap on the archived three-mark cell."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'01_New_results/A_Winding'))
from winding import B,P,edges,s
if not __debug__: raise RuntimeError('Run with assertions enabled')
d=s.eye(33)[:,[31,32,0]]
K=d.T*P*d
assert K.det()>0 and B.T*s.ones(24,1)==s.zeros(33,1)
A=np.array(B,dtype=complex)
e=np.ones(24)/np.sqrt(24)
l,U=np.linalg.eigh(np.array(K,float))
Q=(U*l**(-.5))@U.T
marks=np.array(d,float)
for axis in [[1,0,0],[0,1,0],[0,0,1],[1,-2,3]]:
    n=np.array(axis)/np.linalg.norm(axis)
    print('unit ray along',axis)
    print(' t      t^2 e*inv(L)e/24    ||D* inv(L) D||   ||D* v||^2/lambda   max projection error')
    errors=[]
    for t in (.08,.04,.02,.01):
        k=t*Q@n
        D=A.copy()
        for col,((i,j),a) in enumerate(zip(edges,marks@k)):
            D[j,col]=-np.exp(-1j*a)
        L=D@D.conj().T
        spec,V=np.linalg.eigh(L)
        lam=spec[0]
        v=V[:,0]
        assert lam>0 and spec[1]>100*lam
        direct=(t*t/24)*np.vdot(e,np.linalg.solve(L,e))
        errors.append(abs(direct-1))
        J=D.conj().T@np.linalg.solve(L,D)
        S=np.linalg.svd(J,compute_uv=False)
        eig=np.linalg.eigvalsh(J)
        assert np.max(abs(eig-np.r_[np.zeros(9),np.ones(24)]))<2e-8
        proj_error=np.max(np.abs(J@J-J))
        assert proj_error<1e-8
        ratio=np.linalg.norm(D.conj().T@v)**2/lam
        assert abs(ratio-1)<2e-8
        assert abs(direct.imag)<1e-9
        assert abs(np.linalg.norm(D.conj().T@np.linalg.inv(L),ord=2)*np.sqrt(lam)-1)<2e-8
        print(f'{t:5.2f}    {direct.real:.8f}          {S[0]:.8f}         {ratio:.8f}          {proj_error:.2e}')
    assert errors[-1]<2e-5 and errors[-1]<errors[0]/30
print('PASS 16 solves. Finite examples only. The analytic bound uses no speed or fitted coefficient.')
