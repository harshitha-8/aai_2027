"""Generate manuscript table rows from measured policy_summary.csv."""
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
x=pd.read_csv(ROOT/'results/public_routing_v1/policy_summary.csv').set_index('policy')
labels={'fast_only':'Fast only','refine_all':'RF refine all','random_routing':'Random','clipping_rule':'Clipping rule','disagreement_only':'Disagreement','error_router':'Error router'}
rows=[]
for key,label in labels.items():
 r=x.loc[key];rows.append(f'{label} & {r.area_mae_pp:.2f} & {100*r.auto_coverage:.0f} & {100*r.refine_rate:.0f} & {r.ms_per_input:.2f} '+chr(92)*2)
text='\n'.join(rows)+'\n';(ROOT/'manuscript/routing_table_rows.tex').write_text(text)
p=ROOT/'manuscript/main.tex';s=p.read_text();begin='% BEGIN MEASURED ROUTING ROWS';end='% END MEASURED ROUTING ROWS'
assert s.count(begin)==s.count(end)==1
p.write_text(s[:s.index(begin)+len(begin)]+'\n'+text+s[s.index(end):])
print('Updated six measured table rows.')
