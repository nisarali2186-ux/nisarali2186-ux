from pathlib import Path
import pandas as pd,json
R=Path(__file__).parent/'results';M=R.parent/'manuscript'
s=pd.read_csv(R/'summary_core.csv');p=json.loads((R/'insdn_protocol.json').read_text());a=pd.read_csv(R/'insdn_operating_points.csv').query('on == 2 and off == 2').iloc[0]
x=s[(s.topology==24)&(s.intensity==.75)].set_index('scheme')
text=r'''At 75\% offered attack intensity, the 24-switch graph yields the outcomes in Table~\ref{tab:new75}. EAGLE-S improves delivery relative to SP-S and Equal3-S under identical residual demand. However, its delay proxy exceeds SP-S. Thus weighted routing does not dominate shortest-path suppression on every metric.
\begin{table}[H]\centering\caption{New 24-switch outcomes at 75\% intensity; mean and 95\% interval half-width over 20 seeds.}\label{tab:new75}\small
\begin{tabular}{lrrrr}\toprule Scheme & PDR (\%) & Throughput (Mbit/s) & Delay proxy (ms) & Max. offered util.\\\midrule
'''
for name,row in x.iterrows():
 vals=[f'{row.pdr*100:.3f} $\\pm$ {row.pdr_ci95*100:.3f}',f'{row.throughput:.3f} $\\pm$ {row.throughput_ci95:.3f}',f'{row.delay_proxy_ms:.3f} $\\pm$ {row.delay_proxy_ms_ci95:.3f}',f'{row.max_offered_util:.3f} $\\pm$ {row.max_offered_util_ci95:.3f}']
 text+=name+' & '+' & '.join(vals)+r'\\'+'\n'
text+=r'\bottomrule\end{tabular}\end{table}'+'\n'
tests=pd.read_csv(R/'paired_tests.csv');q=tests[(tests.topology==24)&(tests.intensity==.75)]
text+='For the 24-switch/75\\% operating point, the Holm-adjusted paired tests and signed rank-biserial effects are supplied below. Positive throughput differences favor EAGLE; positive delay or utilization differences favor the comparator.\n'
text+=r'\begin{table}[H]\centering\caption{Paired comparisons on the 24-switch graph at 75\% intensity.}\small\begin{tabular}{llrrr}\toprule Baseline & Metric & Mean difference & Holm $p$ & Effect\\\midrule'+'\n'
for r in q.itertuples():text+=f'{r.baseline} & '+{'throughput':'Mbit/s','delay_proxy_ms':'Delay proxy','max_offered_util':'Utilization'}[r.metric]+f' & {r.mean_delta:.4f} & {r.holm_p:.4g} & {r.rank_biserial:.3f}'+r'\\'+'\n'
text+=r'\bottomrule\end{tabular}\end{table}'+'\n'
text+=f'The raw InSDN score has ROC-AUC {p["raw_score_auc"]:.4f}, but its fixed operating point produces TP={int(a.tp)}, FN={int(a.fn)}, TN={int(a.tn)} and FP={int(a.fp)}. Recall is {a.recall*100:.2f}\\%, precision is {a.precision*100:.2f}\\%, and F1 is {a.f1:.4f}. No false-positive suppression episode is triggered in the 238 held-out benign minutes under this protocol. This does not establish a zero population false-positive rate. In particular, the synthetic flash crowd has the same feature profile as a distributed flood and does trigger an episode.\n'
se=pd.read_csv(R/'summary_sensitivity.csv');h=se[(se.topology==24)&(se.intensity==.75)&(se.setting=='hashing=True')].iloc[0]
text+=f'Whole-flow assignment on the 24-switch/75\\% condition gives {h.pdr*100:.3f}\\% mean delivery, compared with {x.loc["EAGLE-S","pdr"]*100:.3f}\\% for fractional allocation. This difference quantifies one finite-flow allocation effect rather than proving persistent flow affinity. The remaining parameter and residual configurations are retained in the machine-readable outputs; no single setting is declared universally optimal.\n'
cpu=pd.read_csv(R/'per_seed_core.csv');env=json.loads((R/'environment.json').read_text())
text+=f'Median simulator-run CPU time across the core is {cpu.cpu_ms.median():.2f} ms and median wall time is {cpu.wall_ms.median():.2f} ms. Peak process RSS recorded by the experiment is {env["rss_peak_kib"]} KiB on the recorded Linux host. These quantities exclude path enumeration and do not measure actual controller work.\n'
(M/'generated_results.tex').write_text(text)
alltext=''
for n in [12,24]:
 alltext+=r'\begin{table}[H]\centering\caption{All intensities on the '+str(n)+r'-switch graph. Each value is mean $\pm$ 95\% interval half-width over 20 seeds.}\scriptsize'+'\n'+r'\begin{tabular}{rlrrrr}\toprule Attack (\%) & Scheme & PDR (\%) & Mbit/s & Delay proxy (ms) & Offered util.\\\midrule'+'\n'
 for r in s[s.topology==n].itertuples():
  vals=[f'{100*r.pdr:.2f} $\\pm$ {100*r.pdr_ci95:.2f}',f'{r.throughput:.2f} $\\pm$ {r.throughput_ci95:.2f}',f'{r.delay_proxy_ms:.2f} $\\pm$ {r.delay_proxy_ms_ci95:.2f}',f'{r.max_offered_util:.3f} $\\pm$ {r.max_offered_util_ci95:.3f}']
  alltext+=f'{r.intensity*100:.0f} & {r.scheme} & '+' & '.join(vals)+r'\\'+'\n'
 alltext+=r'\bottomrule\end{tabular}\end{table}'+'\n'
(M/'all_intensities.tex').write_text(alltext)
pre=(M/'preamble.tex').read_text();body=(M/'body.tex').read_text()
(M/'EAGLE_SDN_New_Evaluation_Author_Review.tex').write_text(pre+body)
(M/'EAGLE_SDN_New_Evaluation_Blinded.tex').write_text(pre.replace('\\def\\AUTHORMODE{}','').replace('pdfauthor={Anonymous Authors}','pdfauthor={Anonymous Authors}')+body)
