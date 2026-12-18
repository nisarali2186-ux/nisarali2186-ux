"""Deterministic checks and public-score weight sweep used by this study."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from experiment import Model
from detector import persist,metrics
R=Path(__file__).resolve().parent/'results'
w=pd.read_csv(R/'insdn_windows.csv');out=[]
mu=w[w.split=='calibration'].rate.mean();sd=w[w.split=='calibration'].rate.std(ddof=0)
for weights in [(.42,.38,.20),(.6,.2,.2),(.2,.6,.2),(.3,.3,.4),(.5,.4,.1)]:
 for tau in [.5,.6,.64,.7,.75]:
  ys=[];pred=[]
  for _,g in w[w.split=='test'].groupby('capture'):
   z=np.clip((g.rate-mu)/sd-1,-700,700)
   g=g.copy();g['s']=weights[0]*g.hsrc+weights[1]*(1-g.hdst)+weights[2]/(1+np.exp(-z))
   seg=(pd.to_datetime(g.time).diff().dt.total_seconds().fillna(60)>60).cumsum()
   for _,b in g.groupby(seg):
    pp,_=persist(b.s.to_numpy(),tau);ys.extend(b.label);pred.extend(pp)
  row=metrics(np.array(ys),np.array(pred));row.update(weights=str(weights),threshold=tau);out.append(row)
pd.DataFrame(out).to_csv(R/'insdn_weight_sensitivity.csv',index=False)
m=Model(12);a=m.run(3,.75,'EAGLE-S');b=m.run(3,.75,'EAGLE-S')
for k in ['pdr','throughput','delay_proxy_ms','max_offered_util']:assert a[k]==b[k]
d=pd.read_csv(R/'per_seed_core.csv');assert len(d)==1000
assert np.all((d.pdr>=0)&(d.pdr<=1+1e-12))
assert metrics(np.array([0,0,1,1]),np.array([0,1,0,1]))['f1']==.5
st,ep=persist([0,.8,.8,0,0],.64);assert st.tolist()==[False,False,True,True,False] and ep==1
r=json.loads((R/'insdn_protocol.json').read_text());assert r['test_windows']==267
assert ((pd.read_csv(R/'insdn_operating_points.csv').query('on == 2 and off == 2')[['tp','tn','fp','fn']].iloc[0].to_numpy())==[3,238,0,26]).all()
(R/'verification.json').write_text(json.dumps({'deterministic_rerun':True,'capacity_conservation':'asserted in every run/window','core_rows':len(d),'pdr_bounds':True,'confusion_matrix_check':True,'hysteresis_check':True,'public_counts_checked':True},indent=2))
print('Verification passed')
