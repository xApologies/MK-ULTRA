"""Finite checks for r19 §17.22. Synthetic examples only.
Letters index complete partial operations. A failed execution is a distinct
outcome from an executed path whose answer is undefined. No P1 operation
or identity quotient is chosen by these checks.
"""
from collections import Counter, deque
from itertools import combinations, product

def canonical(labels):
    numbers = {}
    return tuple(numbers.setdefault(s, len(numbers)) for s in labels)

def satisfies(fine, coarse):
    """Equal 'fine' outputs imply equal 'coarse' outputs."""
    return all(fine[i] != fine[j] or coarse[i] == coarse[j]
               for i,j in combinations(range(len(fine)), 2))

def refine(labels, steps):
    colors = canonical(labels)
    while True:
        new = canonical((colors[x], tuple(None if a[x] is None else colors[a[x]]
                                           for a in steps)) for x in range(len(colors)))
        if new == colors:
            return colors
        colors = new

def separating_word(i,j,labels,steps):
    """One shortest suffix distinguishing the two states, else None."""
    seen = {(i,j)}
    queue = deque([(i,j,())])
    while queue:
        i,j,w = queue.popleft()
        if i is None or j is None or labels[i]!=labels[j]:
            return w
        for k,a in enumerate(steps):
            pair = (a[i],a[j])
            if pair[0]!=pair[1] and pair not in seen:
                seen.add(pair)
                queue.append((*pair,w+(k,)))
    return None

# Histories X,Y and Y,X have identical current observation, then a
# shared completed event. Only one of the two arrivals enables the next.
steps = ((2,3,None,None,None), (None,None,4,None,None))
J = ('now','now','arrival','arrival',None)
assert separating_word(0,1,J,steps) == (0,1)
assert refine(J,steps)==(0,1,2,3,4)
# The last execution has an undefined answer. That still distinguishes
# it from the impossible execution at the other arrival.
assert steps[1][3] is None and J[steps[1][2]] is None

# Ability to predict the requested answers need not determine the
# successor observation, if the observer receives extra information.
J = ('now','now','arrival','arrival')
O = ('now','now','arrival X','arrival Y')
steps = ((2,3,None,None),)
assert satisfies(O,refine(J,steps))
assert not satisfies(O,refine(O,steps))
print('PASS A two-event obstruction. Future answer sufficiency need not update the readout itself.')

# Every ordered pair of partial event tables on three named states.
# Every partition of current answers J and of actual reads O is tested.
parts = set(canonical(v) for v in product(range(3),repeat=3))
assert len(parts)==5
event = list(product((None,0,1,2),repeat=3))
pairs = tuple(combinations(range(3),2))
stats = Counter()
for steps in product(event,repeat=2):
    stable = {J:refine(J,steps) for J in parts}
    for J in parts:
        for i,j in pairs:
            w = separating_word(i,j,J,steps)
            assert (w is None) == (stable[J][i]==stable[J][j])
            assert w is None or len(w)<=2
        for O in parts:
            now = satisfies(O,J)
            future = satisfies(O,stable[J])
            own = all((a[i] is None and a[j] is None) or
                      (a[i] is not None and a[j] is not None and O[a[i]]==O[a[j]])
                      for i,j in pairs if O[i]==O[j] for a in steps)
            assert own == (stable[O]==O)
            assert not future or now
            assert not (own and now) or future
            stats[now,future,own and now] += 1
assert sum(stats.values())==4096*25
print('PASS 102400 partial-system comparisons grouped by current answers, all future answers, and self-updating read with current answers:',sorted(stats.items()))

# Literal append works as a reflection of the prior order when the
# appended suffix is common and known. A monoid quotient need not.
words = sum((list(product('XY',repeat=k)) for k in range(5)),[])
for a,b,c in product(words,repeat=3):
    assert (a+c == b+c) == (a==b) == (c+a == c+b)
# The congruence mapping words to their letter sets is associative and
# has both an identity and an absorber. Distinct classes can be merged.
read = frozenset
assert read('X')!=read('Y')
assert read('XYX')==read('XYY') and read('XXY')==read('YXY')
print('PASS Literal prefix and suffix cancellation. A letter-set quotient defeats both. No reductions assumed at P1.')
