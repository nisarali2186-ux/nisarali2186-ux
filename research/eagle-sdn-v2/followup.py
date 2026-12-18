"""Additional candidate-pool and lifetime-affinity tests. No network traffic."""
from pathlib import Path
import time,json,itertools
import pandas as pd
import numpy as np
from experiment import Model,summary
from experiment_original import Model as Original
ROOT=Path(__file__).resolve().parent; OUT=ROOT/'results'

def main():
    # Verify the generalization preserves every default model metric.
    before=Original(24).run(7,.75,'EAGLE-S')
    after=Model(24).run(7,.75,'EAGLE-S')
    metrics=['pdr','throughput','delay_proxy_ms','max_offered_util','benign_congestion_loss']
    assert all(before[k]==after[k] for k in metrics)
    rows=[];timings=[]
    for n,k in itertools.product([12,24],[1,3,5,8]):
        start=time.perf_counter();m=Model(n,candidates=k);elapsed=(time.perf_counter()-start)*1000
        timings.append(dict(topology=n,candidates=k,construction_wall_ms=elapsed,note='Single model construction including graph, CSV and path enumeration; not controller latency'))
        for intensity,seed in itertools.product([0,.25,.5,.75,1.],range(20)):
            row=m.run(seed,intensity,'EAGLE-S');row.update(setting='candidate_pool',candidates=k,persistent=False);rows.append(row)
        print('candidate pool complete',n,k,flush=True)
    for n in [12,24]:
        m=Model(n)
        for intensity,seed in itertools.product([0,.25,.5,.75,1.],range(20)):
            row=m.run(seed,intensity,'EAGLE-S',hashing=True,persistent=True)
            row.update(setting='lifetime_pinned',candidates=5,persistent=True);rows.append(row)
        print('pinned flow complete',n,flush=True)
    df=pd.DataFrame(rows);df.to_csv(OUT/'per_seed_followup.csv',index=False)
    summary(df,'summary_followup.csv',['topology','intensity','setting','candidates'])
    pd.DataFrame(timings).to_csv(OUT/'path_construction_timing.csv',index=False)
    (OUT/'followup_verification.json').write_text(json.dumps(dict(default_metrics_unchanged=True,additional_runs=len(df),candidate_pool_runs=800,lifetime_pinned_runs=200,capacity_assertion='every model window',pinned_policy='A path drawn once at t=0 for each of 44 logical flows, retained for all 60 windows; no failures or expiry; not adaptive migration or OpenFlow validation'),indent=2))
    print('followup finished',len(df),flush=True)
if __name__=='__main__':main()
