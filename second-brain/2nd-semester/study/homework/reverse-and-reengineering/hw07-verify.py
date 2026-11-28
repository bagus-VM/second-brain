#!/usr/bin/env python3
"""hw07-verify.py - points-to solvers for Reverse- and Reengineering HW7.

Two independent solvers over the same constraint lists:

  andersen()    - naive monotone fixpoint over subset constraints (the
                  textbook reading of the deck's constraint table)
  steensgaard() - unary-term unification with union-find (the deck's
                  slide 27-31 algorithm)

Each program is written once as normalised TIP statements; the constraint
lists are generated from the statements, so the printed constraints are the
ones actually solved. Expected sets come from the hand solution in hw07.md
and are asserted at the end.

Run: python3 hw07-verify.py
"""

from itertools import product

# ---------------------------------------------------------------- constraint
# ('addr', X, cell)   X = &cell      -> pt(X) gains &cell
# ('alloc', X, site)  X = alloc-i    -> pt(X) gains &alloc-i
# ('copy', X, Y)      X = Y          -> pt(X) superset pt(Y)
# ('load', X, Y)      X = *Y         -> pt(X) superset pt(c) for c in pt(Y)
# ('store', X, Y)     *X = Y         -> pt(c) superset pt(Y) for c in pt(X)

def gen_andersen(stmts):
    return stmts  # statements are already in exactly the constraint shape


def show(cs):
    out = []
    for c in cs:
        k = c[0]
        if k == 'alloc':
            out.append(f"pt({c[1]}) >= {{alloc-{c[2]}}}")
        elif k == 'addr':
            out.append(f"pt({c[1]}) >= {{&{c[2]}}}")
        elif k == 'copy':
            out.append(f"pt({c[1]}) >= pt({c[2]})")
        elif k == 'load':
            out.append(f"for every l in pt({c[2]}): pt({c[1]}) >= pt(l)")
        elif k == 'store':
            out.append(f"for every l in pt({c[1]}): pt(l) >= pt({c[2]})")
    return out


# ------------------------------------------------------------------ Andersen
def andersen(cs, cells, verbose=False):
    pt = {c: set() for c in cells}
    rounds = 0
    while True:
        rounds += 1
        changed = False
        for c in cs:
            k = c[0]
            if k == 'alloc':
                new = {f'alloc-{c[2]}'}
                tgt = c[1]
            elif k == 'addr':
                new = {c[2]}
                tgt = c[1]
            elif k == 'copy':
                new, tgt = set(pt[c[2]]), c[1]
            elif k == 'load':
                new, tgt = set(), c[1]
                for p in pt[c[2]]:
                    new |= pt[p]
            else:  # store
                src = set(pt[c[2]])
                for p in pt[c[1]]:
                    if not src <= pt[p]:
                        pt[p] |= src
                        changed = True
                continue
            if not new <= pt[tgt]:
                pt[tgt] |= new
                changed = True
        if not changed:
            return pt, rounds
        if verbose:
            print('   round', rounds, {
                k: sorted(v) for k, v in pt.items()
            })
        assert rounds < 50, 'no fixed point?'


# --------------------------------------------------------------- Steensgaard
class Steens:
    """Term variables unified with union-find; one unary constructor &t."""

    def __init__(self, cells):
        self.parent = {c: c for c in cells}
        self.pointee = {}          # class representative -> class it points to
        self.unions = 0

    def find(self, x):
        r = x
        while self.parent[r] != r:
            r = self.parent[r]
        while self.parent[x] != r:  # path compression
            self.parent[x], x = r, self.parent[x]
        return r

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        self.parent[rb] = ra
        self.unions += 1
        pa, pb = self.pointee.pop(ra, None), self.pointee.pop(rb, None)
        if pa is not None and pb is not None:
            self.union(pa, pb)      # term axiom: &t1 = &t2 implies t1 = t2
            self.pointee[ra] = self.find(pa)
        elif pa is not None or pb is not None:
            self.pointee[ra] = self.find(pa if pa is not None else pb)

    def link(self, a, b):
        """a's term becomes &b, i.e. pt(a) gains b."""
        ra = self.find(a)
        if ra in self.pointee:
            self.union(self.pointee[ra], b)
        else:
            self.pointee[ra] = self.find(b)

    def pt_of(self, x, cells):
        r = self.find(x)
        if r not in self.pointee:
            return set()
        target = self.find(self.pointee[r])
        return {c for c in cells if self.find(c) == target}


def steensgaard(cs, cells):
    s = Steens(cells)
    for c in cs:
        if c[0] == 'alloc':
            s.parent.setdefault(f'alloc-{c[2]}', f'alloc-{c[2]}')
    for _ in range(len(cs) + 1):
        before = (dict(s.parent), dict(s.pointee))
        for c in cs:
            k = c[0]
            if k == 'alloc':
                s.link(c[1], f'alloc-{c[2]}')
            elif k == 'addr':
                s.link(c[1], c[2])
            elif k == 'copy':
                s.union(c[1], c[2])
            elif k in ('load', 'store'):
                # X = *Y and *X = Y are the same unification: Y, X share a
                # fresh alpha with X's pointee respectively the source.
                deref, other = (c[2], c[1]) if k == 'load' else (c[1], c[2])
                if s.find(deref) not in s.pointee:
                    # fresh alpha: give the dereferenced term one
                    s.pointee[s.find(deref)] = s.find(f'fresh-{deref}')
                    s.parent.setdefault(f'fresh-{deref}', f'fresh-{deref}')
                s.union(other, s.pointee[s.find(deref)])
        if before == (s.parent, s.pointee):
            break
    return s


# ------------------------------------------------------------------ programs
def report(name, stmts, cells, expect_a, expect_s=None):
    cells = cells + [f'alloc-{c[2]}' for c in stmts if c[0] == 'alloc']
    print('=' * 72)
    print(name)
    print('-' * 72)
    print('Andersen constraints:')
    for line in show(stmts):
        print('  ' + line)
    pa, rounds = andersen(stmts, cells)
    print(f'Andersen fixed point after {rounds} sweeps:')
    for c in cells:
        print(f'  pt({c}) = {{{", ".join(sorted(pa[c]))}}}')
    for c, want in expect_a.items():
        assert pa[c] == want, f'{name}: Andersen pt({c}) = {pa[c]}, want {want}'

    if expect_s is not None:
        s = steensgaard(stmts, cells)
        print(f'Steensgaard: {s.unions} unions')
        for c in cells:
            print(f'  pt({c}) = {{{", ".join(sorted(s.pt_of(c, cells)))}}}')
        for c, want in expect_s.items():
            got = s.pt_of(c, cells)
            assert got == want, f'{name}: Steensgaard pt({c}) = {got}, want {want}'


# Q1: z=&x; w=&a; a=42; if (a>b) { *z=&a; y=&b; } else { x=&b; y=w; }
Q1 = [
    ('addr', 'z', 'x'),
    ('addr', 'w', 'a'),
    ('addr', 't1', 'a'),   # t1 = &a  (temp for the store *z = &a)
    ('store', 'z', 't1'),
    ('addr', 'y', 'b'),
    ('addr', 'x', 'b'),
    ('copy', 'y', 'w'),
]
report('Q1  z=&x; w=&a; if (a>b) { *z=&a; y=&b; } else { x=&b; y=w; }',
       Q1, ['a', 'b', 'x', 'y', 'z', 'w', 't1'],
       {'z': {'x'}, 'w': {'a'}, 'x': {'a', 'b'}, 'y': {'a', 'b'},
        'a': set(), 'b': set(), 't1': {'a'}},
       {'z': {'x', 't1'}, 'w': {'a', 'b'}, 'x': {'a', 'b'}, 'y': {'a', 'b'},
        't1': {'a', 'b'}})

# Q2: a=&c; c=&b; b=&a; b=a; *b=c; d=*a;
Q2 = [
    ('addr', 'a', 'c'),
    ('addr', 'c', 'b'),
    ('addr', 'b', 'a'),
    ('copy', 'b', 'a'),
    ('store', 'b', 'c'),
    ('load', 'd', 'a'),
]
report('Q2  a=&c; c=&b; b=&a; b=a; *b=c; d=*a;',
       Q2, ['a', 'b', 'c', 'd'],
       {'a': {'c', 'b'}, 'b': {'a', 'c', 'b'}, 'c': {'b'},
        'd': {'a', 'b', 'c'}},
       {'a': {'a', 'b', 'c', 'd'}, 'b': {'a', 'b', 'c', 'd'},
        'c': {'a', 'b', 'c', 'd'}, 'd': {'a', 'b', 'c', 'd'}})

# Q3: a=alloc-1; while (1==1) { b=&a; a=b; }
Q3 = [
    ('alloc', 'a', 1),
    ('addr', 'b', 'a'),
    ('copy', 'a', 'b'),
]
report('Q3  a=alloc; while (1==1) { b=&a; a=b; }',
       Q3, ['a', 'b'],
       {'a': {'alloc-1', 'a'}, 'b': {'a'}},
       {'a': {'alloc-1', 'a', 'b'}, 'b': {'alloc-1', 'a', 'b'}})

# ------------------------------------------------- deck example (slide 10/24)
DECK = [
    ('alloc', 'p', 1),
    ('copy', 'x', 'y'),
    ('copy', 'x', 'z'),
    ('store', 'p', 'z'),
    ('copy', 'p', 'q'),
    ('addr', 'q', 'y'),
    ('load', 'x', 'p'),
    ('addr', 'p', 'z'),
]
report('deck slide 10  p=alloc; x=y; x=z; *p=z; p=q; q=&y; x=*p; p=&z;',
       DECK, ['p', 'q', 'x', 'y', 'z'],
       {'p': {'alloc-1', 'y', 'z'}, 'q': {'y'}, 'x': set(),
        'y': set(), 'z': set()},
       {'p': {'alloc-1', 'x', 'y', 'z'}, 'q': {'alloc-1', 'x', 'y', 'z'}})

print('=' * 72)
print('ALL CHECKS PASSED')
