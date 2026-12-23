from tau_exact_division import enumerate_space,choices
import json
c,w,P,s=enumerate_space(False)
D=set(json.load(open('gains8.json')))
Z=set(c)
for K in P[7]:
 for x in choices(K,False,None):
  Z.add(x)
  for a in (*K,x):
   Z.add(x+a);Z.add(x*a);Z.add(abs(x-a))
Z.discard(0)
print(len(Z),min(set(range(1,100000))-Z),len(D-Z),sorted(D-Z)[:40])
json.dump(dict(pure_through_9=len(Z),first_missing=min(set(range(1,100000))-Z),gap_two=sorted(D-Z)),open('gap9.json','w'))
