"""Separate depth-first exclusion. Explicit exponent witnesses and no state merging."""
from math import isqrt
def exclude(target,budget,divide):
    visits=[0]*(budget+1)
    def dfs(K,d):
        visits[d]+=1
        # At d=0 only addition creates 2. For d>=1 the maximum can at most square.
        M=max(K)
        if d and M**(1<<(budget-d)) < target:return
        if d==budget-1:
            for a in K:
                if target-a in K or target+a in K or (target%a==0 and target//a in K) or (divide and target*a in K):raise ValueError(K)
            return
        vals=set()
        for x in K:
            for y in K:
                vals.update((x+y,x*y,x-y))
                if divide and x%y==0:vals.add(x//y)
        for x in vals:
            if x<=0 or x in K:continue
            if x==target:raise ValueError(K)
            if max(M,x)**(1<<(budget-d-1))>=target:dfs(K+(x,),d+1)
    dfs((1,),0);return visits
def verify():
    v=2
    for _ in range(7):v=v*v
    assert v//2==2**127 and v%2==0
    H={1:2}
    for a,b in [(1,1),(2,1),(3,2),(5,5),(10,10),(20,20),(40,2),(42,42),(84,42),(126,1)]:
        H[a+b]=H[a]*H[b]
    assert H[127]==2**127
if __name__=='__main__':
    verify()
    for d,div in [(8,True),(10,False)]:print(d,div,exclude(2**127,d,div),flush=True)
