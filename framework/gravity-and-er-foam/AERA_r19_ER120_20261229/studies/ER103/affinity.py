"""Type-constant incoming historical affinities on all 28 distinct pairs.
The three categories are zero, strictly between zero and one, and one.
No site angle or threshold is chosen. The relaxation allows every flip word.
"""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter

def check(ok, title):
    if not ok: raise AssertionError(title)
    print('PASS', title)

cells=((0,6),(4,2),(1,7),(5,3))  # xyz triples ordered 00,11 and 10,01 in each layer
V=range(8)
tag={v:i for i,d in enumerate(cells) for v in d}
pairs=list(combinations(V,2))
blocks=[[(i,j) for i,j in pairs if sorted((tag[i],tag[j]))==list(t)]
        for t in combinations_with_replacement(range(4),2)]

def block_cost(word,block,category):
    # 0,1,2 label the three categories. Complement interchanges only 0 and 2.
    def wrong(i,j):
        positive=(category if word[i]==word[j] else 2-category)!=0
        return positive!=((i^j).bit_count()==1)
    return sum(wrong(i,j) for i,j in block)

if __name__=='__main__':
    check(sum(map(len,blocks))==28 and len(blocks)==10,'ten endpoint blocks partition the all-pairs domain')
    check(all((x^y)==6 for x,y in cells),'the two positions in each block agree on layer and occupancy')
    counts=Counter()
    attainable=True
    extremal=True
    for word in product((0,1),repeat=8):
        a,b,c,d=(word[i]^word[j] for i,j in cells)
        errors=4+2*((a|d)+(b|c)-a*c-b*d)
        best=sum(min(block_cost(word,block,k) for k in range(3)) for block in blocks)
        attainable &= best==errors
        counts[best]+=1
        extremal &= (best==4)==(a==b==c==d)
    check(attainable,'blockwise lower bound attained in the relaxed category problem for all 256 flip words')
    check(extremal and counts=={4:32,6:192,8:32},'four errors unavoidable, attained only with all four doublets split or all four unsplit')
    print('Optimal errors per word under free type categories',dict(sorted(counts.items())))
