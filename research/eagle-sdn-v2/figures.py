from pathlib import Path
import numpy as np
import pandas as pd
import networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve
R=Path(__file__).resolve().parent/'results';F=R.parent/'manuscript/figures';F.mkdir(exist_ok=True,parents=True)
plt.rcParams.update({'font.size':10,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
s=pd.read_csv(R/'summary_core.csv')
fig,ax=plt.subplots(2,2,figsize=(10,6.6),layout='constrained')
for col,n in enumerate([12,24]):
 for scheme in ['SP','SP-S','Equal3-S','EAGLE-S','EAGLE-noS']:
  d=s[(s.topology==n)&(s.scheme==scheme)]
  ax[0,col].errorbar(d.intensity*100,d.pdr*100,yerr=d.pdr_ci95*100,marker='o',capsize=2,label=scheme)
  ax[1,col].errorbar(d.intensity*100,d.delay_proxy_ms,yerr=d.delay_proxy_ms_ci95,marker='o',capsize=2)
 ax[0,col].set(title=f'{n} switches',ylabel='Benign delivery (%)');ax[1,col].set(xlabel='Attack intensity (%)',ylabel='Delay proxy (ms)')
ax[0,0].legend(fontsize=8);fig.savefig(F/'new_performance.pdf');plt.close(fig)
t=pd.read_csv(R/'summary_residual.csv');fig,ax=plt.subplots(1,2,figsize=(10,3.2),layout='constrained')
for col,n in enumerate([12,24]):
 d=t[(t.topology==n)&(t.intensity==.75)]
 for name in ['SP-S','Equal3-S','EAGLE-S']:
  a=d[d.scheme==name];ax[col].plot(a.residual*100,a.pdr*100,marker='.',label=name)
 ax[col].set(title=f'{n} switches at 75% intensity',xlabel='Common residual attack (%)',ylabel='Benign delivery (%)')
ax[0].legend();fig.savefig(F/'new_residual.pdf');plt.close(fig)
w=pd.read_csv(R/'insdn_windows.csv');w=w[w.split=='test'];fpr,tpr,_=roc_curve(w.label,w.score)
h=pd.read_csv(R/'hard_cases.csv');h=h[(h.threshold==.64)&(h.persistence==2)].groupby('kind')[['recall','fpr']].mean()
fig,ax=plt.subplots(1,2,figsize=(10,3.5),layout='constrained');ax[0].plot(fpr,tpr);ax[0].plot([0,1],[0,1],ls='--',color='gray');ax[0].set(xlabel='False positive rate',ylabel='True positive rate',title='InSDN raw score ROC')
h.plot.bar(ax=ax[1]);ax[1].set(title='Synthetic stress cases',ylabel='Rate');ax[1].tick_params(axis='x',rotation=28);fig.savefig(F/'new_detector.pdf');plt.close(fig)
fig,ax=plt.subplots(2,1,figsize=(9,4.8),layout='constrained')
for scheme in ['SP-S','Equal3-S','EAGLE-S']:
 d=pd.read_csv(R/f'trace_24_{scheme}.csv');ax[0].plot(d.time,d.throughput,label=scheme);ax[1].plot(d.time,d.max_offered_util)
ax[0].set(ylabel='Benign Mbit/s');ax[0].legend();ax[1].set(xlabel='Time (s)',ylabel='Max. offered utilization')
for a in ax:a.axvspan(20,49,alpha=.1,color='red');a.axvline(22,ls='--',color='gray')
fig.savefig(F/'new_trace.pdf');plt.close(fig)
# Exact topology figure; complete per-link values also in CSV.
fig,ax=plt.subplots(1,2,figsize=(12,6),layout='constrained')
for a,n in zip(ax,[12,24]):
 d=pd.read_csv(R/f'topology_{n}.csv');g=nx.from_pandas_edgelist(d,'a','b',edge_attr=True);pos=nx.circular_layout(g)
 nx.draw_networkx(g,pos,ax=a,node_size=220,font_size=8,node_color='#e5edf5',edge_color='#aaa')
 if n==12:
  nx.draw_networkx_edge_labels(g,pos,{(int(r.a),int(r.b)):f'{int(r.capacity)}/{int(r.delay)}' for r in d.itertuples()},ax=a,font_size=6)
 a.set_title(f'{n} switches and {len(d)} links');a.axis('off')
fig.savefig(F/'new_topology.pdf');plt.close(fig)
print('Five vector figures generated')
