from pathlib import Path
import json
def available(S):
 return {x for a in S for b in S for x in (a+b,a-b,a*b) if x>0}
def validate(t,K):
 s={1};P=set(K)|{t}
 while t not in s:
  more=(P-s)&available(s)
  assert more,(t,K,s)
  s.update(more)
 assert len(s)-1<=10
seen=set()
for line in open('pure10_witnesses.txt'):
 t,l,*K=map(int,line.split());assert len(K)==l
 validate(t,K);seen.add(t)
missing=sorted(set(range(1,97656))-seen)
print('covered',len(seen),'missing',missing)
assert missing==[74587,82571,91639,94343,94409,96587]
assert all(x-1 in seen for x in missing)
