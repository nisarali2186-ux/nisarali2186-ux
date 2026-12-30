# Code and results: How long should a benign recording be?

**Author:** Nisar Ali, Sir Syed University of Engineering and Technology, Karachi, Pakistan ([ORCID](https://orcid.org/0009-0003-2308-8041))

**Status:** this folder holds the first study. An extended version of the paper, *"Keeping a false-alarm budget in network intrusion detection: recording length, stricter targets, and online thresholds under bursty traffic"*, was submitted to the International Journal of Network Management (Wiley) on 30 December 2026 and is under review. It has not been accepted or published. The manuscript is not posted here. For the main results, see the [project page](../../projects/benign-recording.md).

| File | Content |
|---|---|
| `PROTOCOL.md` | Rules, settings and criteria fixed before the full run |
| `thr.py` | The five threshold rules and the evaluation loop |
| `get_data.py` | Downloads the public data |
| `exp_sim.py`, `exp_iot.py`, `exp_cesnet.py` | Simulation, IoT sites, confirmation |
| `exp_half.py` | Stricter targets on the IoT sites (post hoc) |
| `results/` | Summary tables behind the figures and tables |

## Run

```
pip install numpy pandas scipy scikit-learn
python get_data.py data
python exp_sim.py data
python exp_iot.py data
python exp_cesnet.py data
python exp_half.py data
```

On two CPU cores the experiments took about 4 minutes (simulation and confirmation together), 9 minutes (IoT sites) and 2 minutes (stricter targets), plus the download. Each script writes one row per deployment and rule to the `data` folder.

`cesnet_miss_rates.csv` has intervals from a bootstrap over institutions, as the protocol specified. `cesnet_miss_rates_calendar.csv` has the wider intervals over calendar periods that the paper reports.

Data: IoT-PRISM (doi:10.5281/zenodo.24382005) and CESNET-TimeSeries24 (doi:10.5281/zenodo.13382427), both CC BY 4.0. The data are not redistributed here.

## Licence and credit

- **Code:** MIT.
- **Data:** IoT-PRISM by H. N. Noura and O. Salman, and CESNET-TimeSeries24 by J. Koumar, K. Hynek, T. Čejka and P. Šiška. Please cite them. The tables in `results/` were computed from these datasets.
- Claude (Anthropic) was used to help design the study, write and run the code, and analyze the results.
