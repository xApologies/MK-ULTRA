"""Independent constructive u-local frame recovery examples. Only archived I,R,S."""
from frame181 import mul,transpose as inv,source_matrix
from itertools import product
from pathlib import Path
import ast

def check(fixture):
    source=ast.parse(Path(fixture).read_text(encoding='utf-8'))
    I,r,s=[source_matrix(source,k) for k in 'IRS']
    def change(row,h):
        x,l,r=row
        u,a,b=h
        return mul(a,mul(x,inv(b))),mul(u,mul(l,inv(a))),mul(u,mul(r,inv(b)))
    def recover(row,nextrow,u):
        _,l,r=row
        _,l2,r2=nextrow
        return mul(inv(l2),mul(u,l)),mul(inv(r2),mul(u,r))
    count=0
    for x,l,d,u,a,b in product((I,r,s),repeat=6):
        row=(x,l,d)
        nextrow=change(row,(u,a,b))
        assert recover(row,nextrow,u)==(a,b)
        count+=1
    for l,d,g in product((I,r,s),(I,r,s),(r,s)):
        row=(mul(inv(l),d),l,d)
        y=change(row,(g,I,I))
        a,b=recover(row,y,I)
        assert a!=I and b!=I
        assert y==change(row,(I,a,b))
    print('PASS',count,'u-local net frame reconstructions with known u action and 18 flat alternatives when hidden. Diagnostic only.')
if __name__=='__main__':
    import sys
    check(sys.argv[1])
