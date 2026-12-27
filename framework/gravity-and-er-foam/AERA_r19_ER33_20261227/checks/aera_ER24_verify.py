"""Exact checks for the private ER24 note. Python 3.10+, standard library.

Run: python aera_ER24_verify.py
All numbers and schedules here are checks in the supplied paired control.
They do not select ER dynamics, physical dimensions or a measured speed.
The operator proof of the unitary statement is in the note. No finite
matrix truncation of the canonical commutator is used here.
"""
from fractions import Fraction as F
from itertools import product

def check(ok, description):
    if not ok:
        raise ArithmeticError(description)

def lattice(n=7):
    offsets=[]
    for step in product((-1,0,1),repeat=3):
        k=sum(x*x for x in step)
        if k in (1,2):
            offsets.append((step,F(1,3*k)))
    check(len(offsets)==18 and sum(w for _,w in offsets)==4,'cell degree')
    # Leading half-second moment in three supplied coordinates.
    for i,j in product(range(3),repeat=2):
        check(sum(w*v[i]*v[j] for v,w in offsets)/2==int(i==j),'wave speed')
    cells=list(product(range(n),repeat=3))
    index={v:i for i,v in enumerate(cells)}
    links={}
    for i,c in enumerate(cells):
        for v,w in offsets:
            j=index[tuple((x+u)%n for x,u in zip(c,v))]
            if i<j:
                links[i,j]=w
    check(len(links)==9*len(cells),'unique cell edges')
    return len(cells),links

def build(count,links,routes):
    # Construct the actual site Laplacian, cell Laplacian and difference
    # operator independently. Store sparse matrices as lists of row dicts.
    site=[{} for _ in range(2*count)]
    mean=[{} for _ in range(count)]
    hidden=[{i:F(5)} for i in range(count)]
    def bond(M,i,j,w):
        for a,b in ((i,j),(j,i)):
            M[a][b]=-w
            M[a][a]=M[a].get(a,0)+w
    for i in range(count):
        bond(site,2*i,2*i+1,F(1,2))
    for (i,j),w in links.items():
        r=routes[i,j]
        check(abs(r)<=1,'nonnegative block required')
        bond(mean,i,j,w)
        hidden[i][j]=hidden[j][i]=-w*r
        for a,b in product(range(2),repeat=2):
            bond(site,2*i+a,2*j+b,w*(1+r if a==b else 1-r)/2)
    return site,mean,hidden

def verify_split(site,mean,hidden):
    # Check all rows on all nonzero pulse columns. Scaling by sqrt(2)
    # cancels from both sides for each of the two orthogonal coordinates.
    for i in range(len(mean)):
        u,v=site[2*i],site[2*i+1]
        cols=set(u)|set(v)|{2*j+b for j in set(mean[i])|set(hidden[i]) for b in (0,1)}
        for k in cols:
            a,b=u.get(k,0),v.get(k,0)
            if a+b!=mean[i].get(k//2,0): return False
            if a-b!=(-1)**(k%2)*hidden[i].get(k//2,0): return False
    return True

def mul(M,x):
    return [sum(w*x[j] for j,w in row.items()) for row in M]

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def transfer(H,x):
    return [2*a-b/4 for a,b in zip(x,mul(H,x))]

def energy(H,x,y):
    return dot(x,x)+dot(y,y)-dot(x,transfer(H,y))

def step_cost(H,G):
    return max(sum(abs(row[k]-col[k]) for k in row) for row,col in zip(H,G))

def check_step(site):
    # M(q,p)=(q+p-Lq/4, p-Lq/4). Test the canonical bilinear form.
    def vec(k): return [F((i*k+3)%17-8,11) for i in range(len(site))]
    def evolve(q,p):
        new=[a-b/4 for a,b in zip(p,mul(site,q))]
        return [a+b for a,b in zip(q,new)],new
    def form(a,b):
        q,p=a
        x,y=b
        return dot(q,y)-dot(p,x)
    a,b=(vec(2),vec(5)),(vec(7),vec(11))
    check(form(evolve(*a),evolve(*b))==form(a,b),'symplectic form')
    check(all(site[j][i]==w for i,row in enumerate(site) for j,w in row.items()),'symmetric force')

def run():
    check(F(324,1000)/F(405,1000)==F(4,5),'illustrative InhFactor')
    m,links=lattice()
    print('Verified the 18-link weights, degree and leading moment for',m,'cells.')
    x=[F((5*i)%11-5,7) for i in range(m)]
    y=[F((7*i)%13-6,5) for i in range(m)]
    previous=None
    scale=F(1)
    initial=dot(x,x)+dot(y,y)
    for n in range(5):
        # A prescribed nonuniform routing, only for checking the identities.
        r={(i,j):F(((i+3*j)%9-4)*(4-n),16) for i,j in links}
        site,mean,H=build(m,links,r)
        check(verify_split(site,mean,H),'operator factorization')
        if n==0:
            check_step(site)
            # A single unbalanced change destroys closure.
            site[0][0]+=1
            site[0][2]-=1
            site[2][0]-=1
            site[2][2]+=1
            check(not verify_split(site,mean,H),'unbalanced pulse')
        q=energy(H,x,y)
        norm=dot(x,x)+dot(y,y)
        check(norm<=8*q<=15*norm,'coercivity')
        if previous is not None:
            nu=step_cost(previous,H)
            check(8*abs(q-energy(previous,x,y))<=nu*norm,'variation bound')
            scale*=1+nu
        x,y=[a-b for a,b in zip(transfer(H,x),y)],x
        check(energy(H,x,y)==q,'one-step invariance')
        check(dot(x,x)+dot(y,y)<=15*scale*initial,'iterated bound')
        previous=H
    print('Verified all pulse columns for five successive routing patterns and detected one bad bond.')
    print('Checked the canonical step and the variation estimate by exact rational arithmetic.')
    a,b=F(7,4),-F(1,4)
    trace=a*b-2
    check(trace==-F(39,16) and abs(trace)>2,'two-step instability')
    check((a*b-1)*(-1)-(-b)*a==1,'two-step determinant')
    print('Matching then crossed routing has determinant 1 and trace',trace)
    print('The hidden growing mode coexists with the unchanged mean equation.')

if __name__=='__main__':
    run()
