"""New conditional fluid-model experiments; not recovery of the original simulator.
No live traffic is generated. Python 3, numpy, scipy, pandas, networkx.
"""
from pathlib import Path
import json, time, itertools, platform, resource
import numpy as np
import pandas as pd
import networkx as nx
from scipy.stats import t as student_t, wilcoxon

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'results'; OUT.mkdir(exist_ok=True)
INTENSITIES=[0,.25,.5,.75,1.]
SEEDS=list(range(20))
SCHEMES=['SP','SP-S','Equal3-S','EAGLE-S','EAGLE-noS']

def topology(n):
    # Two explicitly NEW graphs. Not claimed to reproduce archived topology.
    g=nx.Graph(); g.add_nodes_from(range(n))
    for a in range(n):
        for off in [1,3]:
            b=(a+off)%n
            if a!=b:g.add_edge(a,b)
    for a,b in g.edges:
        g[a][b]['capacity']=80+10*((a*7+b*3)%8)
        g[a][b]['delay']=2+((a*3+b*5)%4)
    return g

class Model:
    def __init__(self,n,candidates=5):
        if candidates < 1: raise ValueError('candidates must be positive')
        self.candidates=candidates
        self.n=n; self.g=topology(n); self.edges=list(self.g.edges)
        self.eid={tuple(sorted(e)):i for i,e in enumerate(self.edges)}
        self.cap=np.array([self.g[a][b]['capacity'] for a,b in self.edges],float)
        self.delay=np.array([self.g[a][b]['delay'] for a,b in self.edges],float)
        # 44 flows, sources distinct from services; protected service n-1.
        self.sources=[0,1,2,3,5]; self.targets=list(range(n-4,n))
        self.pairs=[(self.sources[f%5],self.targets[(f//5)%4]) for f in range(44)]
        self.paths=[]; self.owner=[]; self.first=[]
        for f,(a,b) in enumerate(self.pairs):
            ps=list(itertools.islice(nx.shortest_simple_paths(self.g,a,b,weight='delay'),candidates))
            if len(ps)!=candidates: raise ValueError('insufficient simple paths')
            self.first.append(len(self.paths));self.paths.extend(ps);self.owner.extend([f]*len(ps))
        self.inc=np.zeros((len(self.paths),len(self.edges)))
        for j,p in enumerate(self.paths):
            for a,b in zip(p,p[1:]):self.inc[j,self.eid[tuple(sorted((a,b)))]]=1
        self.first=np.array(self.first);self.owner=np.array(self.owner)
        self.groups=np.arange(len(self.paths)).reshape(44,candidates)
        self.attack_inc=np.zeros((5,len(self.edges)))
        for k,a in enumerate(self.sources):
            p=nx.shortest_path(self.g,a,n-1,weight='delay')
            for x,y in zip(p,p[1:]):self.attack_inc[k,self.eid[tuple(sorted((x,y)))]]=1
        pd.DataFrame([{'a':a,'b':b,**self.g[a][b]} for a,b in self.edges]).to_csv(OUT/f'topology_{n}.csv',index=False)

    def run(self,seed,intensity,scheme,residual=.2,beta=3.2,active=3,weights=(.25,.45,.20,.10),hashing=False,trace=False,persistent=False):
        active=min(active,self.candidates)
        rng=np.random.default_rng(seed)
        demands=rng.lognormal(0,.35,(60,44));demands=demands/demands.sum(axis=1)[:,None]*125
        random_hash=rng.random((60,44))
        attack_parts=rng.dirichlet(np.ones(5),60)
        u=np.zeros(len(self.cap)); risk=u.copy();records=[];pinned=None
        cpu0=time.process_time();wall0=time.perf_counter()
        for sec in range(60):
            attack=240*intensity if 20<=sec<50 else 0.
            # Controlled suppression schedule shared by every -S scheme:
            # onset 22, cleared 52. Conditional intervention, not detector output.
            on=intensity>0 and 22<=sec<52 and scheme.endswith('-S')
            a=attack*attack_parts[sec]*(residual if on else 1.)
            attackload=a@self.attack_inc
            if scheme in ['SP','SP-S']:
                w=np.zeros((44,self.candidates));w[:,0]=1.
            elif scheme=='Equal3-S':
                w=np.zeros((44,self.candidates));w[:,:active]=1/active
            else:
                # Risk uses labelled suspicious traffic in this conditional experiment.
                # It is an idealized measurement, NOT a validated detector.
                cost=weights[0]*self.delay/self.delay.max()+weights[1]*u*u+weights[2]*risk+weights[3]*(1. if attack else 0.)*u
                pc=(self.inc@cost).reshape(44,self.candidates)
                chosen=np.argsort(pc,axis=1)[:,:active]
                v=np.take_along_axis(pc,chosen,axis=1);v=np.exp(-beta*(v-v.min(axis=1)[:,None]));v/=v.sum(axis=1)[:,None]
                w=np.zeros_like(pc);np.put_along_axis(w,chosen,v,axis=1)
            if hashing:
                idx=(random_hash[sec,:,None]>np.cumsum(w,axis=1)).sum(axis=1);idx=np.minimum(idx,self.candidates-1)
                if persistent:
                    if pinned is None:pinned=idx.copy()
                    idx=pinned
                w=np.eye(self.candidates)[idx]
            rates=(demands[sec,:,None]*w).ravel()
            load=rates@self.inc+attackload
            u=load/self.cap
            risk=np.divide(attackload,load,out=np.zeros_like(load),where=load>0)
            # Bottleneck proportional admission: each path's rate multiplied by
            # min(1, C_e / offered_e) over its links. Conservative fluid model.
            link_admit=np.minimum(1.,1/np.maximum(u,1e-15))
            admit=np.min(np.where(self.inc>0,link_admit[None,:],1.),axis=1)
            delivered=rates*admit
            actual_b=delivered@self.inc
            attack_admit=np.min(np.where(self.attack_inc>0,link_admit[None,:],1.),axis=1)
            actual_a=(a*attack_admit)@self.attack_inc
            assert np.all(actual_b+actual_a<=self.cap+1e-7),'capacity conservation'
            # Finite 100-packet queue occupancy surrogate q=K*u/(1+u).
            # This is a delay proxy, not TCP or packet-level measured delay.
            qdelay=100*12000/(self.cap*1e6)*1000*u/(1+u)
            pdelay=self.inc@(self.delay+qdelay)
            delay=float(np.dot(delivered,pdelay)/max(delivered.sum(),1e-12))
            records.append(dict(time=sec,pdr=delivered.sum()/125,throughput=delivered.sum(),delay_proxy_ms=delay,
                                max_offered_util=u.max(),benign_congestion_loss=125-delivered.sum(),
                                benign_suppression_loss=0.,attack_offered=attack,attack_admitted=a.sum(),mitigation=int(on)))
        df=pd.DataFrame(records);test=df[(df.time>=20)&(df.time<50)]
        ret={k:float(test[k].mean()) for k in ['pdr','throughput','delay_proxy_ms','max_offered_util','benign_congestion_loss','benign_suppression_loss']}
        ret.update(seed=seed,topology=self.n,intensity=intensity,scheme=scheme,residual=residual,beta=beta,active=active,hashing=hashing,
                   cpu_ms=(time.process_time()-cpu0)*1000,wall_ms=(time.perf_counter()-wall0)*1000)
        if trace:df.to_csv(OUT/f'trace_{self.n}_{scheme}.csv',index=False)
        return ret

def summary(df,name,groups):
    rows=[]
    for key,g in df.groupby(groups):
        if not isinstance(key,tuple):key=(key,)
        row=dict(zip(groups,key))
        for metric in ['pdr','throughput','delay_proxy_ms','max_offered_util','benign_congestion_loss','benign_suppression_loss','cpu_ms','wall_ms']:
            x=g[metric].to_numpy();mean=x.mean();half=student_t.ppf(.975,len(x)-1)*x.std(ddof=1)/np.sqrt(len(x)) if len(x)>1 else 0
            row[metric]=mean;row[metric+'_ci95']=half
        row['n']=len(g);rows.append(row)
    pd.DataFrame(rows).to_csv(OUT/name,index=False)

def main():
    models=[Model(12),Model(24)];core=[]
    for m in models:
        for intensity,seed,scheme in itertools.product(INTENSITIES,SEEDS,SCHEMES):
            core.append(m.run(seed,intensity,scheme,trace=(seed==0 and intensity==.75)))
        print('core complete',m.n,flush=True)
    df=pd.DataFrame(core);df.to_csv(OUT/'per_seed_core.csv',index=False)
    summary(df,'summary_core.csv',['topology','intensity','scheme'])
    # All residual levels and all intensities, with paired seeds.
    sweep=[]
    for m,resid,intensity,seed,scheme in itertools.product(models,np.arange(0,.501,.05),INTENSITIES,SEEDS,['SP-S','Equal3-S','EAGLE-S']):
        sweep.append(m.run(seed,intensity,scheme,residual=float(resid)))
    ss=pd.DataFrame(sweep);ss.to_csv(OUT/'per_seed_residual_sweep.csv',index=False)
    summary(ss,'summary_residual.csv',['topology','residual','intensity','scheme'])
    print('residual complete',flush=True)
    sensitivity=[]
    settings=[('beta',0),('beta',1),('beta',6),('active',1),('active',5),('weights',(.25,.65,0,.10)),('weights',(.25,.25,.40,.10)),('hashing',True)]
    for m,intensity,seed,(field,val) in itertools.product(models,INTENSITIES,SEEDS,settings):
        row=m.run(seed,intensity,'EAGLE-S',**{field:val});row['setting']=f'{field}={val}';sensitivity.append(row)
    se=pd.DataFrame(sensitivity);se.to_csv(OUT/'per_seed_sensitivity.csv',index=False)
    summary(se,'summary_sensitivity.csv',['topology','intensity','setting'])
    tests=[]
    for (top,intensity),g in df.groupby(['topology','intensity']):
        for baseline in ['SP-S','Equal3-S']:
            for metric in ['throughput','delay_proxy_ms','max_offered_util']:
                x=g[g.scheme=='EAGLE-S'].sort_values('seed')[metric].to_numpy();y=g[g.scheme==baseline].sort_values('seed')[metric].to_numpy();d=x-y
                nz=d[d!=0]
                if len(nz):
                    from scipy.stats import rankdata
                    ranks=rankdata(abs(nz));effect=float((ranks[nz>0].sum()-ranks[nz<0].sum())/ranks.sum());p=float(wilcoxon(d,method='auto').pvalue)
                else:p=1.;effect=0.
                tests.append(dict(topology=top,intensity=intensity,baseline=baseline,metric=metric,p=p,rank_biserial=effect,mean_delta=d.mean()))
    tests=pd.DataFrame(tests);order=np.argsort(tests.p.to_numpy());adj=np.maximum.accumulate(tests.p.to_numpy()[order]*(len(tests)-np.arange(len(tests))));tests['holm_p']=np.minimum(1,pd.Series(adj,index=order).sort_index().to_numpy());tests.to_csv(OUT/'paired_tests.csv',index=False)
    (OUT/'environment.json').write_text(json.dumps({'python':platform.python_version(),'platform':platform.platform(),'numpy':np.__version__,'networkx':nx.__version__,'rss_peak_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'main_runs':len(df),'residual_runs':len(ss),'sensitivity_runs':len(se),'created':'2026-11-29'},indent=2))
    print('all finished',len(df),len(ss),len(se),flush=True)

if __name__=='__main__':main()
