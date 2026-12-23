import json
from pathlib import Path
from tau_exact_division import replay
from witness_check import missing,seen
d=json.load(open('gap9.json'))
assert min(d['gap_two'])==97655 and len(d['gap_two'])==36
assert Path('pure9.log').read_text().split()==['states','225219','remaining','97655']
assert Path('div9.log').read_text().split()==['states','238570','remaining']+list(map(str,missing))
g=json.load(open('gains8.json'))
assert 97655 in g and len(g)==467
assert min(json.load(open('tau_exact_division_audit.json'))['unbounded']['gains'],key=lambda x:x['value'])['value']==311
assert all(t not in missing for t in d['gap_two'])
for div,steps in [(True,[('+',1,1),('+',2,2),('+',4,1),('*',5,5),('*',25,25),('*',625,625),('-',390625,5),('/',390620,4)]),(False,[('+',1,1),('+',2,1),('+',2,2),('*',3,3),('*',9,9),('-',81,3),('*',78,4),('+',312,1),('*',312,313),('-',97656,1)])]:
 P=[({'+':a+b,'-':a-b,'*':a*b,'/':a//b}[op],(op,a,b)) for op,a,b in steps]
 assert 97655 in replay(P,div)
print('Both explicit programs replayed. Census summaries and exception checks agree.')
