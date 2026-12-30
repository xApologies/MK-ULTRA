"""ER183. Finite conditional recovery on supplied observations, not a generator.

All states must contain the information needed to splice compatible histories.
All input edges must be licensed in the comparison family. No data here attest
admission at P1. Position is one-based in the route. An empty output tuple
certifies no independent X entries on the block. None means unknown coverage.
"""
from dataclasses import dataclass
from collections import defaultdict, deque

@dataclass(frozen=True)
class Block:
    source: object
    target: object
    word: tuple
    portal: object
    stage: object = None
    writes: object = None
    identity: object = None

def closure(seeds, adjacency):
    seen = set(seeds)
    todo = list(seen)
    while todo:
        for v in adjacency[todo.pop()]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
    return seen

class Support:
    """Product of a finite comparison graph with an observed exact word."""
    def __init__(self, word, initial, final, blocks):
        word=tuple(word)
        n=len(word)
        sources={(0,z) for z in initial}
        sinks={(n,z) for z in final}
        arcs=[]
        post,pre=defaultdict(list),defaultdict(list)
        for b in blocks:
            k=len(b.word)
            for i in range(n-k+1):
                j=i+k
                if word[i:j]!=b.word: continue
                x,y=(i,b.source),(j,b.target)
                arcs.append((x,y,b))
                post[x].append(y)
                pre[y].append(x)
        reach=closure(sources,post)
        coreach=closure(sinks,pre)
        self.starts=sources & coreach
        self.ends=sinks & reach
        self.edges=[(x,y,b) for x,y,b in arcs if x in reach and y in coreach]
        self.n=n
    def at(self,position):
        if not 1<=position<=self.n: raise IndexError(position)
        return [(x,y,b,position-x[0]) for x,y,b in self.edges
                if x[0]<position<=y[0]]
    def x_word(self):
        """Return a unique covered X word or an explicit failure status."""
        if not self.ends: return ('empty family',None)
        if any(b.writes is None for x,y,b in self.edges):
            return ('coverage unknown',None)
        succ=defaultdict(list)
        for x,y,b in self.edges: succ[x].append((y,b.writes))
        prefix={s:() for s in self.starts}
        todo=deque(self.starts)
        while todo:
            x=todo.popleft()
            for y,w in succ[x]:
                p=prefix[x]+w
                if y in prefix:
                    if prefix[y]!=p:return ('different words',None)
                else:
                    prefix[y]=p
                    todo.append(y)
        answers={prefix[y] for y in self.ends}
        if len(answers)!=1:return ('different words',None)
        return ('unique',answers.pop())

def limits(word,rows):
    """Extremal matches if every increasing symbol match is allowed."""
    def greedy(w,r):
        j=0
        out=[]
        for token in w:
            while j<len(r) and r[j]!=token: j+=1
            if j==len(r):return None
            out.append(j+1)
            j+=1
        return tuple(out)
    early=greedy(word,rows)
    if early is None:return None
    late=tuple(len(rows)+1-j for j in reversed(greedy(word[::-1],rows[::-1])))
    return early,late

