from tau_exact_division import enumerate_space,choices
from math import isqrt
def search(target,k,div):
 # Each success can be padded by keeping the set unchanged. Enumerate shorter paths by early hit.
 floors=[target]
 for _ in range(k):
  t=floors[-1];floors.append(min((t+1)//2,isqrt(t-1)+1))
 layer={(1,)}
 for i in range(1,k):
  nxt=set();f=floors[k-i]
  for s in layer:
   for x in choices(s,div,None):
    if x==target:return i
    if max(x,s[-1])<f:continue
    K=tuple(sorted((*s,x)))
    if i==k-1:
     for a in K:
      if x+a==target or abs(x-a)==target or x*a==target or (div and (x==a*target or a==x*target)):return k
    else:nxt.add(K)
  print('gate',i,'states',len(nxt),'floor',f,flush=True);layer=nxt
 return 'excluded'
if __name__=='__main__':
 for n,k,div in [(127,8,True),(127,10,False)]:
  print(n,k,div,search(2**n,k,div),flush=True)
