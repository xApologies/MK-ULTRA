"""ER110. Conditional formal checks using r19 (32.380), (17.9), (N.7).

No site, frame action, transition, stress, threshold, or transfer is
assigned to the contact. Group letters below are free symbols.
"""
from itertools import product


def atom(name):
    return ((name, False),)


def inv(word):
    return tuple((name, not inverse) for name, inverse in reversed(word))


def mul(*words):
    """Free-group multiplication. Equality implies the same identity in any group."""
    out = []
    for word in words:
        for name, inverse in word:
            if out and out[-1] == (name, not inverse):
                out.pop()
            else:
                out.append((name, inverse))
    return tuple(out)


def frames():
    # q/u/v/r denote the vertices of the conditional diagram, not actual sites.
    letters = {(a, b): atom(a+b) for a,b in ('qu','qv','ur','vr')}
    def along(edges, path):
        return mul(*(edges[k] for k in reversed(list(zip(path, path[1:])))))
    paths = ('qu','qv','ur','vr','qur','qvr')
    original = {p:along(letters,p) for p in paths}
    start = atom('rho_q')
    tu,tv = original['qur'],original['qvr']
    assert tu != tv  # no equal-transport assumption
    for support in ('q','u','v','r','quvr'):
        h = {a: (atom('h_'+a) if a in support else ()) for a in 'quvr'}
        moved = {(a,b):mul(h[b],g,inv(h[a])) for (a,b),g in letters.items()}
        new = {p:along(moved,p) for p in paths}
        for p in paths:
            assert new[p] == mul(h[p[-1]], original[p], inv(h[p[0]]))
        # Relative transports at r and q, respectively.
        nu,nv = new['qur'],new['qvr']
        assert mul(nu,inv(nv)) == mul(h['r'],tu,inv(tv),inv(h['r']))
        assert mul(inv(nu),nv) == mul(h['q'],inv(tu),tv,inv(h['q']))
        assert (nu==nv) == (tu==tv)
        if support=='q':
            for p in ('qu','qv','qur','qvr'):
                assert mul(new[p],h['q'],start) == mul(original[p],start)
            assert mul(nu,inv(nv)) == mul(tu,inv(tv))
        if support in ('u','v'):
            assert (nu,nv)==(tu,tv)
    print('PASS frame covariance for six paths and five supports, including independent symbolic frames at all sites.')
    print('PASS q-only frame change cancels from transported starts and target-relative transport. No incidence or site selection is supplied.')


def histories():
    # Occurrence-level reflection squares to identity. EventAppend on
    # full exact finite words does not, even if projected labels return.
    refl = {'A0':'B0','B0':'A0'}
    prior = ('incoming',)
    for x in refl:
        y = refl[x]
        assert x!=y and refl[y]==x
        token = (x,y)
        after = prior + (token,)
        twice = after + ((y,x),)
        assert len(after)>len(prior) and len(twice)>len(after)
        assert after!=prior and twice!=prior
    # A direct vertex map respecting source and target sends q->q to
    # a loop. Each positive append goes to a different exact record.
    seen = set()
    for n in range(1,5):
        for tail in product(('a','b'),repeat=n):
            out = prior + tail
            assert len(out)>len(prior) and out not in seen
            seen.add(out)
    assert prior+('qu','ur') != prior+('qv','vr')
    print('PASS reflection returns the carrier after two applications. Positive appends cannot loop on exact History; distinct two-step records stay distinct.')


def stresses():
    # Exhaust weak orders of S_A, S_B, and the common threshold. Ranks
    # encode only equality and strict comparisons, never physical values.
    orders = {p for p in product(range(3), repeat=3) if set(p)==set(range(max(p)+1))}
    odd=symmetric=0
    for sa,sb,c in orders:
        fa,fb=sa>c,sb>c
        assert (fa!=fb)==(min(sa,sb)<=c<max(sa,sb))
        odd+=fa!=fb
        if sa==sb:
            symmetric+=1
            assert fa==fb
    assert (len(orders),odd,symmetric)==(13,4,3)
    print('PASS all 13 stress/threshold order types, 4 with odd flip parity. Equal stresses give equal flips for all three threshold positions.')
    print('Scope: simultaneous symmetric isolated pair, fixed mismatch, common threshold. Affinity is distinct from flux and from ER metric strength.')


def verify():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    frames()
    histories()
    stresses()


if __name__=='__main__':
    verify()
