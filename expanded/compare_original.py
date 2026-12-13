"""Optional external check: python compare_original.py path/to/model/src/model.py"""
from model import *
from importlib.util import module_from_spec,spec_from_file_location
import hashlib
p=Path(sys.argv[1])
raw=p.read_bytes().replace(b'\r\n',b'\n').rstrip()+b'\n'
sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
assert sha=='0eb3f03dc175cdd9d00efbd044d6408960f53607'
spec=spec_from_file_location('old',p)
old=module_from_spec(spec);sys.modules['old']=old;spec.loader.exec_module(old)
err=[]
for B,z,dp,k,xi in product([.5,1.,2.],[0.,.5,.9],[0.,2.5,10.],[0.,.25,.75],[0.,.1]):
 for key,q in zip(named,old.named_arrangements()):
  s=state(replace(named[key],B=B,zeta=z),dp=dp,k=k,xi=xi)
  t=old.Technology(budget=B,activity_complementarity=z,support_capacity_productivity=dp,commitment_strength=k,turnover_decay=xi)
  r=old.evaluate(1.,q,t)
  err.append(max(abs(s[u]-r['normalized_rate' if u=='R' else u]) for u in ['h','n','A','D','R','v']))
assert len(err)==972 and max(err)<1e-8
(OUT/'original_check.json').write_text(json.dumps(dict(blob=sha,rows=len(err),max_difference=max(err)),indent=2))
print(len(err),max(err))

