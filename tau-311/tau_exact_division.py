"""Exact integer straight-line arithmetic, no magnitude cap through depth 7.

Only positive values are stored, WLOG for signed integer intermediate programs:
absolute sums/differences/products/quotients can be obtained from magnitudes.
Zero and duplicate values provide no new positive value. Start at 1.
"""
from collections import Counter
from pathlib import Path
import itertools,json,time

def choices(K,division,cap):
    seen=set(K);out={}
    for i,a in enumerate(K):
        for b in K[i:]:
            vals=[(a+b,'+',a,b),(b-a,'-',b,a),(a*b,'*',a,b)]
            if division and b%a==0:vals.append((b//a,'/',b,a))
            for v,op,x,y in vals:
                if v>0 and v not in seen and (cap is None or v<=cap):out.setdefault(v,(op,x,y))
    return out

def enumerate_space(division,cap=None,depth=7):
    K={(1,):None};parents=[K];cost={1:0};w={};stats=[dict(depth=0,states=1,integers=1)]
    for d in range(1,depth+1):
        next_states={}
        for s in K:
            for t,recipe in choices(s,division,cap).items():
                new=tuple(sorted((*s,t)))
                if t not in cost:cost[t]=d;w[t]=(s,t,recipe)
                if new not in next_states:next_states[new]=(s,t,recipe)
        K=next_states;parents.append(K)
        stats.append(dict(depth=d,states=len(K),integers=len(cost),new=sum(v==d for v in cost.values())))
    return cost,w,parents,stats

def replay(pr,division,cap=None):
    K={1}
    for v,(op,a,b) in pr:
        assert a in K and b in K and a>0 and b>0
        if op=='+':ans=a+b
        elif op=='-':ans=a-b
        elif op=='*':ans=a*b
        else:assert division and op=='/' and a%b==0;ans=a//b
        assert ans==v and v>0 and (cap is None or v<=cap);K.add(v)
    return K

def reconstruct(t,info,parents):
    data=info[t];rev=[(data[1],data[2])];s=data[0]
    for layer in range(len(s)-1,0,-1):
        p,v,recipe=parents[layer][s];rev.append((v,recipe));s=p
    return list(reversed(rev))

def finish_eight(pure,parents,targets):
    pending=set(targets);found={}
    for K in parents[7]:
        if not pending:break
        S=set(K)
        for t in list(pending):
            r=None
            for a in K:
                if t-a in S:r=('+',a,t-a);break
                if t+a in S:r=('-',t+a,a);break
                if t%a==0 and t//a in S:r=('*',a,t//a);break
            if r is not None:
                found[t]=(K,t,r);pending.remove(t)
    return {t:reconstruct(t,found,parents) for t in found}

def main():
    start=time.monotonic();audit={}
    for cap in (100000,None):
        p,pw,pp,ps=enumerate_space(False,cap);d,dw,dp,ds=enumerate_space(True,cap)
        gains=sorted(v for v,k in d.items() if p.get(v,99)>k)
        assert min(gains)==311 and all(d[v]==7 for v in gains)
        assert all(p.get(v)==d.get(v) and p.get(v,99)<=7 for v in range(1,311))
        assert p.get(311,99)>7 and d[311]==7
        if cap is None:
            eight=finish_eight(p,pp,gains)
        else:
            # The primary theorem needs no magnitude cap. The bound is kept
            # only to reproduce the earlier benchmark comparison.
            eight={}
        records=[]
        for v in gains:
            td=reconstruct(v,dw,dp);assert len(td)==7 and v in replay(td,True,cap)
            r=dict(value=v,tau_div=7,tau_lower=8,division_witness=td)
            if v in eight:
                pr=eight[v];assert len(pr)==8 and v in replay(pr,False,cap);r.update(tau_exact=8,pure_witness=pr)
            records.append(r)
        audit['unbounded' if cap is None else str(cap)]=dict(pure=ps,division=ds,gains=records,lower_integers=310,
              below_311_cost_histogram=dict(sorted(Counter(p[v] for v in range(1,311)).items())))
        print('cap',cap,'gains',gains,'pure_depth8_confirmed',len(eight),'elapsed',time.monotonic()-start,flush=True)
        del p,pw,pp,d,dw,dp
    # Explicit short, human-readable witnesses for the smallest separator.
    D=[(2,('+',1,1)),(3,('+',2,1)),(5,('+',3,2)),(25,('*',5,5)),(625,('*',25,25)),(622,('-',625,3)),(311,('/',622,2))]
    P=[(2,('+',1,1)),(3,('+',2,1)),(4,('+',2,2)),(12,('*',3,4)),(13,('+',12,1)),(156,('*',12,13)),(312,('+',156,156)),(311,('-',312,1))]
    assert 311 in replay(D,True) and 311 in replay(P,False)
    audit['smallest']=dict(value=311,tau=8,tau_div=7,division_witness=D,pure_witness=P)
    audit['elapsed_seconds']=time.monotonic()-start
    Path('tau_exact_division_audit.json').write_text(json.dumps(audit,indent=2))
if __name__=='__main__':main()
