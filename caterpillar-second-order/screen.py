"""An exact separating evaluation; equality here would require further testing."""
from itertools import product


def profiles(n):
    def allocate(total,k):
        if k==1:
            yield (total,)
        else:
            for a in range(total+1):
                for rest in allocate(total-a,k-1):
                    yield (a,*rest)
    for k in range(1,n-1):
        for p in allocate(n-k,k):
            if p[0] and p[-1] and p<=p[::-1]:
                yield p


def jet(p,s,f):
    weights = (2,7,17,31,43)
    colors = range(len(weights))
    def mul(a,b):
        x,y,z=a
        u,v,w=b
        return x*u,x*v+y*u,x*w+y*v+z*u
    def add_edge(a,asc):
        x,y,z=a
        return (x,y+x,z+y) if asc else a
    row = None
    for i,leaf_count in enumerate(p):
        new = []
        for j in colors:
            value = (weights[j],0,0)
            for inward,number in [(True,f[i]),(False,leaf_count-f[i])]:
                asc = sum(weights[:j]) if inward else sum(weights[j+1:])
                factor = (sum(weights)-weights[j],asc,0)
                for _ in range(number):
                    value = mul(value,factor)
            if row:
                terms = [add_edge(row[h],(h<j)==s[i-1]) for h in colors if h!=j]
                value = mul(value,tuple(map(sum,zip(*terms))))
            new.append(value)
        row = new
    return tuple(map(sum,zip(*row)))


def direct_test():
    # Cross-check the recurrence against the definition on an asymmetric orientation.
    p,s,f=(1,2),(False,),(1,0)
    edges=[(1,0),(2,0),(1,3),(1,4)]
    weights=(2,7,17,31,43)
    from math import prod
    out=[0,0,0]
    for colors in product(range(len(weights)),repeat=5):
        if any(colors[u]==colors[v] for u,v in edges):
            continue
        a=sum(colors[u]<colors[v] for u,v in edges)
        term=prod(weights[i] for i in colors)
        for j,c in enumerate((1,a,a*(a-1)//2)):
            out[j]+=term*c
    assert tuple(out)==jet(p,s,f)


if __name__=='__main__':
    direct_test()
    total=0
    for n in range(3,12):
        # The t=1 invariant already distinguishes underlying caterpillars.
        count=0
        for p in profiles(n):
            seen={}
            for s in product((False,True),repeat=len(p)-1):
                for f in product(*(range(a+1) for a in p)):
                    if p==p[::-1] and (s,f)>(tuple(not a for a in s[::-1]),f[::-1]):
                        continue
                    key=jet(p,s,f)
                    if key in seen:
                        raise AssertionError((p,seen[key],(s,f),key))
                    seen[key]=(s,f)
                    count+=1
        print(n,count,flush=True)
        total+=count
    print('All separated:',total)
