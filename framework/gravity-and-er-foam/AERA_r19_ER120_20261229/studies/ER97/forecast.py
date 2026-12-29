"""ER97 | Conditional two-return forecast from a four-edge part of O.
Python 3.10+, SymPy. Use --case FILE for rational input. See README.md.
Nothing in this file selects the channels, weight ratios or history.
"""
import argparse
import json
from pathlib import Path
from fractions import Fraction
import sympy as sp

x,y = sp.symbols('x y',real=True)

def rational(t):
    if type(t) not in (str,int):
        raise ValueError("supply integers or quoted integer fractions")
    return sp.Rational(Fraction(t))

def form(entries):
    if type(entries) is not list or len(entries)!=3:
        raise ValueError("expected [F11,F12,F22] for each bilinear block")
    a,b,c = map(rational,entries)
    return a*x**2+2*b*x*y+c*y**2

def unpack(p):
    v=sp.Poly(p,x,y,domain='QQ')
    return [v.nth(2,0),v.nth(1,1)/2,v.nth(0,2)]

def require(ok,msg):
    if not ok:
        raise ValueError(msg)

def factors(p):
    # Return the two real linear factors including their product scale.
    a,b,c=unpack(p)
    if a:
        disc=b**2-a*c
        require(disc>=0, 'central form has no real linear factorization')
        return a*x+(b+sp.sqrt(disc))*y, x+(b-sp.sqrt(disc))*y/a
    return y,2*b*x+c*y

def divides(f,p):
    # A homogeneous polynomial vanishes on the kernel of a linear factor.
    return sp.simplify(p.subs({x:-f.coeff(y),y:f.coeff(x)},simultaneous=True))==0

def quotient(p,q):
    require(q!=0,'zero central polynomial, use a different odd walk or more data')
    v,r=sp.div(p,q,x,y,domain='QQ')
    require(r==0,'product does not divide exactly')
    require(v==0 or (sp.Poly(v,x,y).is_homogeneous and
                      sp.Poly(v,x,y).total_degree()==2),'nonquadratic result')
    return v

def predict(data):
    pairs=['1-2','2-14','14-15','14-13']
    req=set(pairs+['rho_X','rho_Y'])
    require(type(data) is dict and set(data) in (req,req|{'closed_ER'}),
            'expected exactly four edge blocks and two ratios, optionally closed_ER')
    left,center,toX,toY = (form(data[t]) for t in pairs)
    rx,ry=rational(data['rho_X']),rational(data['rho_Y'])
    require(rx>0 and ry>0,'this routine requires positive active metric weights')
    require(center!=0,'zero central polynomial, use another odd walk or more data')
    u,v=factors(center)
    require(any(divides(i,left) and divides(j,toX) and divides(j,toY)
                for i,j in [(u,v),(v,u)]),
            'no common real linear readings on this four-edge tree')
    PX=sp.expand(rx*quotient(left*toX,center))
    PY=sp.expand(ry*quotient(left*toY,center))
    def onZ(p): return p.subs({x:2,y:1})
    out=dict(P_X=list(map(str,unpack(PX))),P_Y=list(map(str,unpack(PY))),
             L=str(onZ(PX)),h=str(unpack(PY-PX)[1]))
    if 'closed_ER' in data:
        out['A']=str(onZ(form(data['closed_ER'])))
    out['scope']=('Conditional. Checks only the local real factor pattern. '
                  'No test of the remaining graph, optional closed_ER consistency, '
                  'native selection, transport, signature or physical units.')
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--case',type=Path,required=True)
    args=p.parse_args()
    try:
        print(json.dumps(predict(json.loads(args.case.read_text(encoding='utf8'))),indent=2))
    except (ValueError,TypeError,OSError,ZeroDivisionError) as err:
        p.error(str(err))
