from tau_exact_division import enumerate_space
for d in (0,1):
 c,w,P,s=enumerate_space(d)
 assert not set(c).intersection([74587,82571,91639,94343,94409,96587,97655])
 assert len(P[7])==(238570 if d else 225219)
 with open(f'full{d}.txt','w') as f:
  for k in P[7]:print(len(k),*k,file=f)
