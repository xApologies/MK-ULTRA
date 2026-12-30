"""ER144. Test symbolic equality of all positive one-step primitive rows.
0 and 1 are distinct output labels. None means not admitted. No rates are set.
"""
from collections import Counter
from itertools import product

def op_support(mask):
    return {k for k,y in enumerate(mask) if y is not None}

def numerator_times_normalizer(left,right):
    # Compare vector polynomials after cross-multiplication. Each independent
    # positive primitive variable is indexed by its event in the common dictionary.
    return Counter((left[i],tuple(sorted((i,j)))) for i in op_support(left)
                   for j in op_support(right))

def same_law(left,right):
    return numerator_times_normalizer(left,right)==numerator_times_normalizer(right,left)

def predicted(left,right):
    return left == right or len((set(left)|set(right))-{None})==1

for n in (1,2,3,4,5):
    profiles = [x for x in product([None,0,1],repeat=n) if op_support(x)]
    match = drift = 0
    for left,right in product(profiles,repeat=2):
        ok = same_law(left,right)
        if ok != predicted(left,right):
            raise ValueError((left,right))
        match += ok
        drift += ok and op_support(left)!=op_support(right)
    expected = 2*(2**n-1)**2 + (3**n-1)-2*(2**n-1)
    if match!=expected or drift!=match-len(profiles):
        raise ArithmeticError(n)
    print(n,"event labels,",len(profiles)**2,"ordered pairs,",match,
          "universally matching,",drift,"matching across different supports")
