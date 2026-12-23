from tau_exact_division import enumerate_space,choices
import json
for div in (False,True):
 c,w,P,s=enumerate_space(div)
 Z=set(c)
 for K in P[6]:
  for x in choices(K,div,None):
   for a in (*K,x):
    Z.update((x+a,x*a,abs(x-a)))
    if div:
     if x%a==0:Z.add(x//a)
     if a%x==0:Z.add(a//x)
 Z.discard(0)
 print(div,len(Z),min(set(range(1,100000))-Z),flush=True)
 if not div:A=Z
 else:
  D=Z-A;print('gains',len(D),sorted(D)[:30],flush=True)
  open('gains8.json','w').write(json.dumps(sorted(D)))
