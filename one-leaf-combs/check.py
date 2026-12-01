"""Reconstruct from first and second ordered-block observations of unweighted trees."""
from functools import lru_cache
from itertools import combinations, permutations, product
from math import isqrt, prod
from random import Random


@lru_cache(maxsize=32)
def cut_table(leaves, h):
    k = len(leaves)
    edges = [(i,i+1) for i in range(k-1)]
    for i, count in enumerate(leaves):
        start = len(edges)+1
        edges.extend((i,start+j) for j in range(count))
    n = len(edges)+1
    table = {}
    for cut in combinations(range(n-1),h-1):
        parent = list(range(n))
        def root(i):
            while parent[i]!=i:
                i = parent[i]
            return i
        for e,(i,j) in enumerate(edges):
            if e not in cut:
                parent[root(i)] = root(j)
        groups = [root(i) for i in range(n)]
        names = sorted(set(groups))
        sizes = tuple(groups.count(v) for v in names)
        crossing = [(names.index(groups[edges[e][0]]),names.index(groups[edges[e][1]]),e)
                    for e in cut]
        table.setdefault(tuple(sorted(sizes)),[]).append((sizes,crossing))
    return table


@lru_cache(maxsize=8192)
def partitions(leaves,sizes):
    out = []
    for counts,edges in cut_table(leaves,len(sizes)).get(tuple(sorted(sizes)),[]):
        for p in permutations(range(len(sizes))):
            if tuple(sizes[i] for i in p)==counts:
                out.append([(p[i],p[j],e) for i,j,e in edges])
    return out


class Measurements:
    def __init__(self,leaves,signs):
        self.leaves,self.signs=tuple(leaves),signs
        self.k=len(leaves)
        self.n=sum(leaves)+self.k
        self.sums = {r:{r+sum(leaves[i:i+r]) for i in range(self.k-r+1)}
                     for r in range(1,self.k+1)}

    def terms(self,lengths,missing):
        marks=sum(missing)
        choices=({w-d for w in self.sums[r]} for r,d in zip(lengths,missing))
        for sizes in product(*choices):
            if sum(sizes)+marks==self.n:
                assert min(sizes)>=2
                yield from partitions(self.leaves,(1,)*marks+sizes)

    def signed(self,edges,pair):
        a,b=pair
        return sum(self.signs[e]*((i==a and j==b)-(i==b and j==a))
                   for i,j,e in edges)

    def linear(self,lengths,pair):
        return sum(self.signed(E,pair) for E in self.terms(lengths,[0]*len(lengths)))

    def middle(self,lengths,order):
        val=0
        for E in self.terms(lengths,[0,0,0]):
            signs=[self.signs[e]*(1 if order.index(i)<order.index(j) else -1) for i,j,e in E]
            val+=prod(signs)
        return val  # order-independent internal terms cancel in differences

    def one(self,lengths,shift,other=None):
        total=0
        for E in self.terms(lengths,[1]+[0]*(len(lengths)-1)):
            single=self.signed(E,(0,1))+shift
            total+=single*(self.signed(E,other) if other else 1)
        return total

    def two(self,lengths,shift):
        total=0
        for E in self.terms(lengths,[1,1]+[0]*(len(lengths)-2)):
            x=self.signed(E,(0,2))
            y=self.signed(E,(1,3))
            # Twice the measurement, to allow half a constant per assignment.
            total+=2*x*y+2*shift*(x+y)+shift**2
        return total//2


def reconstruct(leaves,obs,raw_total):
    k=len(leaves)
    comb=max(leaves)==1
    if comb:
        assert k>=6 and min(leaves)==1
    shift=0 if comb else 2*sum(leaves)+1
    total=raw_total+shift*sum(leaves)
    reps=range(1,k//2+1)
    def rep(r): return min(r,k-r)
    u,vabs,U,V2,diag={},{},{},{},{}
    for r in range(1,k):
        u[r]=obs.linear((r,k-r),(0,1))//2
        vabs[r]=1-abs(u[r])
        if not (comb and r==1):
            U[r]=obs.one((r,k-r),shift)
            diag[r]=obs.one((r,k-r),shift,(1,2))-u[r]*U[r]
        if not (comb and min(r,k-r)==1):
            K=obs.two((r,k-r),shift)
            V2[r]=2*total*U[r]-2*K-U[r]**2
    if comb:
        U[1]=2*total-U[k-1]
        diag[1]=diag[k-1]
        V2[1]=V2[k-1]=4-U[1]**2
    def remainder(a,b,c):
        K=obs.two((a,b,c),shift)
        return (2*K-U[a]*U[b]-2*total*(U[a]+U[b])+U[a]**2+V2[a]
                +U[b]**2+V2[b]+U[c]*(U[a]+U[b]))
    vs,ff,sf={},{},{}
    def fkey(i,j): return tuple(sorted((rep(i),rep(j))))
    for i in reps:
        vs[i,i]=vabs[i]
        ff[i,i]=V2[i]
        sf[i,i]=diag[i]
    for i,j in combinations(reps,2):
        a,b,c=i,k-i-j,j
        lengths=[a,b,c]
        q=[obs.middle(lengths,order) for order in [(1,0,2),(0,1,2),(0,2,1)]]
        possibilities=set()
        for va,vb,vc in product(*[{-vabs[d],vabs[d]} for d in lengths]):
            terms=[vb*vc-u[b]*u[c],va*vc-u[a]*u[c],va*vb-u[a]*u[b]]
            if all(q[h]-q[0]==4*(terms[h]-terms[0]) for h in (1,2)):
                possibilities.add(va*vc)
        assert len(possibilities)==1
        vs[i,j]=possibilities.pop()
        if not comb or min(a,b,c)>=2:
            ff[i,j]=(remainder(a,b,c)+remainder(b,c,a))//2
        elif i>=2:
            assert j==i+1
            ff[i,j]=isqrt(V2[i]*V2[j])
        for b,c in [(i,j),(j,i)]:
            a=k-b-c
            if not (comb and a==1):
                J=obs.one((a,b,c),shift,(1,2))
                sf[b,c]=diag[a]+diag[b]+u[a]*U[a]-u[b]*(2*total-U[b]-U[c])-J
    if comb:
        # Relate the endpoint to all interior indices using one nonzero adjacent sum.
        for r in range(2,k-2):
            t=k-1-r
            rt=ff[fkey(r,t)]
            square=V2[r]+V2[t]+2*rt
            if not square:
                continue
            observed=remainder(r,t,1)+rt
            for i in list(reps)[1:]:
                ff[1,i]=observed*(ff[fkey(r,i)]+ff[fkey(t,i)])//square
            break
        else:
            assert all(V2[i]==0 for i in list(reps)[1:])
            ff.update({(1,i):0 for i in list(reps)[1:]})
        for b,c in permutations(reps,2):
            if (b,c) not in sf:
                assert k-b-c==1 and c>=2
                J=obs.one((c,b,1),shift,(2,3))
                sf[b,c]=sf[1,c]+U[c]*(u[b]-u[1])-J
    def entry(x,y):
        a,i=x
        b,j=y
        if a==b: return (vs if a=='s' else ff)[fkey(i,j)]
        return sf[i,j] if a=='s' else sf[j,i]
    variables=list(product(('s','f'),reps))
    anchor=next((x for x in variables if entry(x,x)),None)
    values={x:(entry(x,anchor)//isqrt(entry(anchor,anchor)) if anchor else 0)
            for x in variables}
    assert all(values[x]*values[y]==entry(x,y) for x,y in product(variables,repeat=2))
    spine=[u[r]+values['s',rep(r)] for r in range(1,k)]
    prefix=[0]+[(U[r]+values['f',rep(r)])//2 for r in range(1,k)]+[total]
    return spine,[b-a for a,b in zip(prefix,prefix[1:])]


def test(leaves,spine,counts):
    k=len(leaves)
    signs=list(spine)+[(-1 if j<p else 1) for p,l in zip(counts,leaves) for j in range(l)]
    obs=Measurements(leaves,signs)
    # The 1,n-1 signed cut reads the total pendant imbalance.
    raw=sum(obs.signed(E,(0,1)) for E in partitions(tuple(leaves),(1,obs.n-1)))
    s,g=reconstruct(leaves,obs,raw)
    shift=0 if max(leaves)==1 else 2*sum(leaves)+1
    expected=[2*p-l+shift*l for p,l in zip(counts,leaves)]
    assert (s,g) in [(list(spine),expected),([-x for x in spine[::-1]],expected[::-1])]


def check_small():
    from importlib.util import module_from_spec, spec_from_file_location
    from pathlib import Path
    source=Path(__file__).resolve().parents[1]/'caterpillar-second-order'/'screen.py'
    spec=spec_from_file_location('small_caterpillar_screen', source)
    screen=module_from_spec(spec)
    spec.loader.exec_module(screen)
    screen.direct_test()
    result=0
    for k in range(2,6):
        seen=set()
        for spine in product((False,True),repeat=k-1):
            for counts in product((0,1),repeat=k):
                if (spine,counts)>(tuple(not a for a in spine[::-1]),counts[::-1]):
                    continue
                value=screen.jet((1,)*k,spine,counts)
                assert value not in seen
                seen.add(value)
        result+=len(seen)
    return result


def test_varying_light():
    # An additional case permits light stars on a spine whose arrow signs
    # read the same from both ends of a fixed left-to-right drawing.
    leaves=(1,3,1,3,1,3)
    k=len(leaves)
    rng=Random(311)
    for _ in range(24):
        half=[rng.choice((-1,1)) for _ in range(k//2)]
        spine=half+half[-2::-1]
        counts=[rng.randrange(l+1) for l in leaves]
        signs=spine+[(-1 if j<p else 1) for p,l in zip(counts,leaves) for j in range(l)]
        obs=Measurements(leaves,signs)
        shift=2*sum(leaves)+1
        expected=[2*p-l+shift*l for p,l in zip(counts,leaves)]
        # Use the known orientation of the spine established by the path lemma.
        total=shift*sum(leaves)+sum(obs.signed(E,(0,1)) for E in
                                 partitions(leaves,(1,obs.n-1)))
        prefix=[0]
        for r in range(1,k):
            a=r if r>1 else k-1
            sigma=spine[a-1]
            U=obs.one((a,k-a),shift)
            D=obs.one((a,k-a),shift,(1,2))*sigma
            F=(U+D)//2 if r>1 else total-(U-D)//2
            prefix.append(F)
        prefix.append(total)
        assert [b-a for a,b in zip(prefix,prefix[1:])]==expected


if __name__=='__main__':
    print(f'{check_small()} small comb isomorphism classes separated.')
    test_varying_light()
    print('24 varying profiles with one-leaf sites checked on palindromic spine orientations.')
    rng=Random(601)
    count=0
    for leaves in [[1]*k for k in range(6,11)]+[[2,5,2,5,2],[5,8,5,5],[2,5,5,2]]:
        for _ in range(32):
            test(leaves,[rng.choice((-1,1)) for _ in leaves[1:]],
                 [rng.randrange(l+1) for l in leaves])
            count+=1
    # Sparse, disjoint supports at the exceptional even-length middle indices.
    for spine in product((-1,1),repeat=5):
        for f in [[0,0,1,0,1,0],[1,1,1,1,1,1],[1,0,0,0,0,0]]:
            test([1]*6,spine,f)
            count+=1
    print(f'{count} orientations reconstructed, including three varying profiles.')
