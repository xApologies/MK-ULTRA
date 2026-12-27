"""aera ER31. Run with Python 3.9+; no packages, network, or input files.
Finite closure checks and exact illustrations, not a simulation of ER dynamics.
All addresses are fixed, labelled, typed seeds. A bit mask denotes a set.
"""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def singletons(bits):
    while bits:
        bit = bits & -bits
        yield bit
        bits ^= bit


def generate_count(close, before, after, delivered):
    """Minimum size of a subset of the eligible new delivered seeds. None if impossible."""
    check(close(before) == before and close(after) == after, "closed endpoints required")
    check(before & ~after == 0 and delivered & ~(after ^ before) == 0, "gain-only case")
    seeds = list(singletons(delivered))
    for k in range(len(seeds) + 1):
        for subset in combinations(seeds, k):
            if close(before | sum(subset)) == after:
                return k
    return None


def closure_check(n):
    # A finite closure family contains its top and is closed under pairwise meets.
    top = (1 << n) - 1
    covers = Counter()
    families = tests = 0
    for flags in range(1 << top):
        closed = {top} | {s for s in range(top) if (flags >> s) & 1}
        if any((a & b) not in closed for a, b in combinations(closed, 2)):
            continue
        families += 1
        close = [top] * (top + 1)
        for s in range(top + 1):
            for t in closed:
                if s & ~t == 0:
                    close[s] &= t
        for s in closed:
            for t in closed:
                if s == t or s & ~t:
                    continue
                if any(u != s and u != t and s & ~u == 0 and u & ~t == 0 for u in closed):
                    continue
                new = t ^ s
                covers[len(list(singletons(new)))] += 1
                check(generate_count(close.__getitem__, s, t, new) == 1, "cover count")
                for x in singletons(new):
                    check(close[s | x] == t, "single-seed cover recovery")
                    tests += 1
    print(n, "labels:", families, "closure systems,", sum(covers.values()), "covers,",
          tests, "individual seed checks. Covers by number of new labels:", dict(sorted(covers.items())))
    return families, sum(covers.values()), tests, sum(covers.values()) - covers[1]


def examples():
    # r19 section 16.546. a -> b, a -> c, {b,c} -> a.
    a, b, c = 1, 2, 4
    all_three = a | b | c

    def rules(s):
        return all_three if s & a or (s & (b | c)) == (b | c) else s

    check(generate_count(rules, 0, all_three, a) == 1, "source A")
    check(generate_count(rules, 0, all_three, b | c) == 2, "source BC")
    check(generate_count(rules, 0, all_three, b) is None, "insufficient seeds")
    check(generate_count(rules, b, all_three, c) == 1, "prior b")
    check(generate_count(rules, all_three, all_three, 0) == 0, "no gain")
    # No composable proper steps in a move system containing only one nonidentity arrow.
    arrows = {(0, b | c)}
    check(not any((0, u) in arrows and (u, b | c) in arrows for u in (b, c)), "factorization")
    check(generate_count(lambda s: s, 0, b | c, b | c) == 2, "atomic event, two seeds")
    print("Source closure and bundled-event examples passed.")


def balance():
    # Exact rational sequence. Adjacent steps are the only primitive arrows.
    # The organizational closure is identity; the record sets are nested prefixes.
    for n in range(128):
        gap = Q(1, 2**n)
        left, right = (1 + gap) / 2, (1 - gap) / 2
        flow = Q(1, 2**(n + 2))
        after_left, after_right = left - flow, right + flow
        check(after_left + after_right == left + right == 1, "balance")
        check(after_left - after_right == gap / 2, "contraction")
        check(after_left >= after_right and flow > 0, "direction")
        s, new = 2**n - 1, 2**n
        check(generate_count(lambda u: u, s, s | new, new) == 1, "one seed")
    print("128 exact balance steps passed. The unbounded argument is algebraic.")


def conditional_tests():
    # Artificial rational inputs exercise algebra only. No input is a physical parameter.
    checked = count = 0
    for d in range(1, 33):
        for i in range(1, d + 1):
            gap = Q(i, d)
            for j in range(-d, d + 1):
                flow = Q(j, d)
                check((abs(gap - 2 * flow) < gap) == (0 < flow < gap), "strict reduction")
                check((0 <= gap - 2 * flow < gap) == (0 < flow <= gap/2), "no reversal")
                checked += 1
    for k in range(1, 9):
        for l in range(1, 9):
            for m in range(1, 9):
                gain_weight, loss_weight, unit = Q(k, 8), Q(l, 8), Q(m, 16)
                lower = max(unit/gain_weight, unit/loss_weight)
                for h in range(1, 17):
                    delta = Q(h, 16)
                    check((gain_weight*delta >= unit and loss_weight*delta >= unit)
                          == (delta >= lower), "two local gaps")
                    count += 1
    print(checked, "balance tests and", count, "conditional local-gap tests passed.")


if __name__ == "__main__":
    for size in (3, 4):
        result = closure_check(size)
        check(result[0] == {3: 61, 4: 2480}[size], "finite closure enumeration")
    examples()
    balance()
    conditional_tests()
