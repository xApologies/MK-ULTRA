"""ER32 | Exact checks for an exclusive transfer of one allocated record.

Run with Python 3.10 or newer. Standard library only, no network or data files.
Illustrations check deductions in finite models. No material constants are inferred.
"""
from fractions import Fraction as Q
from itertools import product
from math import prod


def require(ok, msg):
    if not ok:
        raise AssertionError(msg)


def recovery():
    # r19 section 16.546. The labels here are addresses in the example.
    A, B, C = 1, 2, 4

    def close(s):
        if s & A or s & (B | C) == B | C:
            return A | B | C
        return s

    def new(k, x):
        return close(k | x) & ~close(k)

    require(new(C, B) == A | B and new(0, B) == B, "two losses, one gain")
    require(close(A) == close(B | C) and new(B, C) != 0, "two paths")
    cases = 0
    for seed in (A, B, C):
        for i, j in product(range(8), repeat=2):
            if (i | j) & seed:
                continue
            for k in (i, j):
                require(bool(new(k, seed)) == (close(k) & seed == 0), "redundancy")
                require(close(k | seed) == close(k) | new(k, seed), "recovery partition")
            cases += 1
    print(cases, "two-background recovery cases passed")


def support():
    # Finite declared model. Other allocations can overlap the record.
    ni, nj = 3, 4
    pairs = singles = 0
    for ai, fi, aj, fj in product(range(2**ni), range(2**ni), range(2**nj), range(2**nj)):
        di = ai.bit_count() - (ai | fi).bit_count()
        dj = (aj | fj).bit_count() - aj.bit_count()
        released, gained = (fi & ~ai).bit_count(), (fj & ~aj).bit_count()
        require((di, dj) == (-released, gained), "union accounting")
        require((di + dj == 0) == (released == gained), "count conservation")
        if (di, dj) == (-1, 1):
            require(ni*Q(di, ni) + nj*Q(dj, nj) == 0, "weighted regional balance")
            require(Q(di, ni) + Q(dj, nj) != 0, "unequal denominators")
            singles += 1
        pairs += 1
    print(pairs, "paired support assignments passed,", singles, "with one net site each")


def partitions(n):
    # Each partition of the labelled sites appears once, blocks ordered by first member.
    if n == 0:
        yield ()
        return
    x = 1 << (n - 1)
    for blocks in partitions(n - 1):
        yield blocks + (x,)
        for k, block in enumerate(blocks):
            yield blocks[:k] + (block | x,) + blocks[k + 1:]


def symmetry():
    # For each proposed orbit, test the invariant normalized measure concentrated there.
    # All allowed nonnegative measures are convex combinations of these vertex measures.
    examples = same = 0
    for n in range(1, 7):
        for blocks in partitions(n):
            for change in range(1 << n):
                vertices = [Q((b & change).bit_count(), b.bit_count()) for b in blocks]
                require(sum(b.bit_count()*f for b, f in zip(blocks, vertices)) == change.bit_count(),
                        "orbit count")
                if min(vertices) == max(vertices):
                    require(vertices[0] == Q(change.bit_count(), n), "identified value")
                    same += 1
                else:
                    require(min(vertices) < Q(change.bit_count(), n) < max(vertices),
                            "different invariant measures")
                examples += 1
    print(examples, "partition/subset cases passed,", same, "with a unique value")


def persistence():
    # Rational fixtures are algebra checks, not a choice of aera weights or a local gap.
    weights = (Q(0), Q(1, 3), Q(1, 2), Q(1))
    cases = 0
    for ni, nj, wi, wj in product(range(1, 9), range(1, 9), weights, weights):
        for k, l in product(range(1, ni+1), range(nj)):
            before = wi*Q(k, ni), wj*Q(l, nj)
            after = wi*Q(k-1, ni), wj*Q(l+1, nj)
            delta = tuple(y-x for x, y in zip(before, after))
            require(delta == (-wi/ni, wj/nj), "single depth")
            require((sum(delta) == 0) == (wi*nj == wj*ni), "balance criterion")
            cases += 1
    # Vary all factors for one depth, keeping the cross term inside the difference.
    profiles = list(product((Q(0), Q(1, 2), Q(1)), repeat=5))
    for p, q in product(profiles, repeat=2):
        wp, wq = prod(p[:3])*p[4], prod(q[:3])*q[4]
        require(prod(q)-prod(p) == wp*(q[3]-p[3]) + q[3]*(wq-wp), "profile response")
    print(cases, "one-site transfers and", len(profiles)**2, "factor comparisons passed")


if __name__ == "__main__":
    recovery()
    support()
    symmetry()
    persistence()
