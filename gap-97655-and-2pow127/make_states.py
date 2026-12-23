from tau_exact_division import *
c,w,P,s=enumerate_space(False)
with open('states7.txt','w') as f:
 for layer in P:
  for k in layer:
   if max(k)<=10**9:print(len(k),*k,file=f)
