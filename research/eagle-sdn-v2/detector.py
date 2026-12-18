"""Public InSDN capture-window stress test. No trained classifier or live attack."""
from pathlib import Path
from zipfile import ZipFile
from collections import Counter
import json,hashlib
import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score,confusion_matrix
ROOT=Path(__file__).resolve().parent; OUT=ROOT/'results'

def entropy(values):
    c=np.array(list(Counter(values).values()),float)
    if len(c)<=1:return 0.
    p=c/c.sum();return float(-(p*np.log2(p)).sum()/np.log2(len(c)))

def persist(scores,threshold,on=2,off=2):
    state=False;hi=lo=0;states=[];episodes=0
    for score in scores:
        if score>threshold:
            hi+=1;lo=0
            if not state and hi>=on:state=True;episodes+=1
        else:
            hi=0;lo+=1
            if state and lo>=off:state=False
        states.append(state)
    return np.array(states),episodes

def metrics(y,p):
    tn,fp,fn,tp=confusion_matrix(y,p,labels=[0,1]).ravel()
    precision=tp/max(1,tp+fp);recall=tp/max(1,tp+fn)
    return dict(tp=int(tp),tn=int(tn),fp=int(fp),fn=int(fn),precision=precision,recall=recall,
                f1=2*precision*recall/max(1e-12,precision+recall),fpr=fp/max(1,fp+tn))

def main():
    src=ROOT/'data/InSDN_DatasetCSV.zip';rows=[]
    with ZipFile(src) as z:
        for name in z.namelist():
            if not name.endswith('.csv'):continue
            d=pd.read_csv(z.open(name),usecols=['Src IP','Dst IP','Timestamp','Label'])
            d['Label']=d.Label.str.strip();d['time']=pd.to_datetime(d.Timestamp,format='mixed',dayfirst=True).dt.floor('min')
            for stamp,g in d.groupby('time',sort=True):
                flood=g.Label.isin(['DoS','DDoS']).any();benign=g.Label.eq('Normal').all()
                # Exclude attack-only windows that contain no DoS/DDoS.
                if not(flood or benign):continue
                rows.append(dict(capture=Path(name).stem,time=str(stamp),rows=len(g),src_count=g['Src IP'].nunique(),
                                 dst_count=g['Dst IP'].nunique(),hsrc=entropy(g['Src IP']),hdst=entropy(g['Dst IP']),
                                 rate=len(g)/60,label=int(flood),ddos_rows=int(g.Label.eq('DDoS').sum())))
    w=pd.DataFrame(rows).sort_values(['capture','time']).reset_index(drop=True)
    normal=w[w.capture=='Normal_data'];cut=int(.6*len(normal));cal=normal.iloc[:cut]
    mu=cal.rate.mean();sd=max(cal.rate.std(ddof=0),1e-9)
    def score(g,weights=(.42,.38,.20)):
        z=np.clip((g.rate-mu)/sd-1,-700,700)
        return weights[0]*g.hsrc+weights[1]*(1-g.hdst)+weights[2]/(1+np.exp(-z))
    w['score']=score(w);w['split']='test';w.loc[cal.index,'split']='calibration'
    tau_cal=max(.64,float(np.quantile(w.loc[cal.index,'score'],.99)))
    results=[];all_test=w[w.split=='test'].copy()
    for tau in [.64,tau_cal]:
        for on in [1,2,3]:
            for off in [1,2,3]:
                pred=[];ys=[];episode0=0
                for capture,g in all_test.groupby('capture',sort=True):
                    # Only adjacent minutes can accumulate persistence; reset at gaps.
                    times=pd.to_datetime(g.time);segments=(times.diff().dt.total_seconds().fillna(60)>60).cumsum()
                    for _,block in g.groupby(segments):
                        p,ep=persist(block.score.to_numpy(),tau,on,off);pred.extend(p);ys.extend(block.label)
                        if capture=='Normal_data':episode0+=ep
                row=metrics(np.array(ys),np.array(pred));row.update(threshold=tau,on=on,off=off,benign_episodes=episode0)
                results.append(row)
    pd.DataFrame(results).to_csv(OUT/'insdn_operating_points.csv',index=False)
    w.to_csv(OUT/'insdn_windows.csv',index=False)
    auc=float(roc_auc_score(all_test.label,all_test.score))
    (OUT/'insdn_protocol.json').write_text(json.dumps(dict(source='https://aseados.ucd.ie/datasets/SDN/InSDN_DatasetCSV.zip',
        sha256=hashlib.sha256(src.read_bytes()).hexdigest(),calibration_windows=cut,test_windows=len(all_test),
        benign_test=int((all_test.label==0).sum()),flood_test=int(all_test.label.sum()),raw_score_auc=auc,
        rate_mean=mu,rate_std=sd,calibrated_threshold=tau_cal,timestamp_resolution='one minute',
        window_rule='capture file and timestamp; unobserved gaps reset persistence; other-attack-only windows excluded',
        interpretation='Capture-window stress test of the published score, not 1-second packet replay or an end-to-end mitigation measurement'),indent=2))
    # Fully specified synthetic hard cases; 20 preattack, 30 event, 10 recovery.
    gen=[];srng=np.random.default_rng(840)
    for seed in range(20):
        rng=np.random.default_rng(seed)
        for kind in ['distributed','few_source','multi_target','pulsing','flash_crowd','benign']:
            scores=[];truth=[]
            for t in range(60):
                on=20<=t<50 and kind!='benign'
                attack=on and kind!='flash_crowd' and (kind!='pulsing' or t%2==0)
                hs=.3;hd=.8;zr=0.
                if on:
                    hs,hd,zr={'distributed':(.98,.05,10),'few_source':(0.,.05,10),'multi_target':(.98,.98,10),
                              'pulsing':(.98,.05,10) if attack else (.3,.8,0),'flash_crowd':(.98,.05,10)}[kind]
                hs=float(np.clip(hs+rng.normal(0,.015),0,1));hd=float(np.clip(hd+rng.normal(0,.015),0,1));zr+=rng.normal(0,.1)
                a=.42*hs+.38*(1-hd)+.20/(1+np.exp(-(zr-1)));scores.append(a);truth.append(attack)
            for tau in [.60,.64,.70]:
                for persistence in [1,2,3]:
                    p,ep=persist(scores,tau,persistence,persistence);r=metrics(np.array(truth),p)
                    # Hypothetical port-wide residual-20% suppression can damage all
                    # 125 Mbit/s benign demand in flagged seconds; explicit policy model.
                    r.update(seed=seed,kind=kind,threshold=tau,persistence=persistence,episodes=ep,
                             benign_drop_mbit=float(p.sum()*125*.8),recovery_flag_seconds=int(p[50:].sum()))
                    gen.append(r)
    pd.DataFrame(gen).to_csv(OUT/'hard_cases.csv',index=False)
    print(json.dumps(dict(auc=auc,test=len(all_test),cal=cut)))
if __name__=='__main__':main()
