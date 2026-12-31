# Portfolio audit log

Chronological record of audits and changes, moved here from `projects/release-readiness.md` on 18 December 2026 so that page can stay a short public status summary. Entries are kept as written at the time; later entries supersede earlier ones.

### EAGLE-SDN source package audit — 18 December 2026 (superseded by the full rerun below)

The Drive search located one complete anonymized EAGLE-SDN source/results package. The supplied LaTeX compiled locally into a 9-page PDF; minor layout warnings remain. The 1,000-run core output regenerated and matched all cached numerical metrics exactly, and `validate.py` passed. The follow-up script produced a 1,000-row output and verification record. The full `run_all.py` run exceeded the five-minute execution window during the residual sweep, so the 6,600 residual and 1,600 sensitivity runs were not newly reproduced. The local environment (Python 3.13.5 / NetworkX 3.6.1) differs from the pinned environment (Python 3.12.14 / NetworkX 3.7). The archive reports detector recall of 3/29 (10.34%), uses idealized labelled attack information, and reports delay as a heuristic proxy rather than packet-level measurement. The included InSDN dataset is marked CC BY-NC 4.0, so it must not be redistributed without licence review. The other project files reviewed in Drive were thesis/CV/manuscript documentation rather than verified complete source archives. A full Drive-wide inventory is not implied by keyword searches; additional folders or differently named archives may still exist.


### ZTFire independent reconstruction CI — 18 December 2026

The GitHub Actions run for commit `9797c60cfc34310538614106796337661ff5747c` completed successfully. Pytest passed, the full configured reconstruction ran with 24,000 synthetic security requests and 12,000 timing requests over 20 repetitions, and the workflow uploaded artifact `ztfire-independent-reconstruction` (JSON and CSV outputs). This confirms that the current reconstruction executes in the GitHub Actions Ubuntu/Python 3.12 environment; it does not establish exact reproduction of the thesis.

Initial generated metrics show the four modes execute and produce distinct zero-trust results. The perimeter and microsegmentation modes currently produce identical classifications under this reconstructed request generator, so the microsegmentation model and dataset topology need refinement before drawing comparative conclusions. All performance numbers are environment-specific synthetic Python measurements, not physical firewall throughput. The artifact is retained by GitHub until 18 March 2027.

The GitHub profile README was also updated with the user's education and professional experience: M.Sc. Computer Engineering (Computer Networks), SSUET (8 September 2026); B.E. Telecommunication Engineering, DUET (2024); Network Administrator Engineer at Microlinks (August 2023–present); PTCL trainee (February–March 2023); Radio Pakistan intern (December 2021–January 2022).


### Follow-up model refinement — 18 December 2026

The first CI run exposed a modelling defect: perimeter and microsegmentation had identical classifications because the generated dataset only used a single generic internal zone. The reconstruction now generates distinct corp, research, finance, IoT, and guest source zones and applies an explicit zone-to-service allow-list for microsegmentation. A regression test now asserts that microsegmentation allows fewer requests than the coarse perimeter model. This is a methodology refinement, not a thesis result. The updated commit is awaiting a fresh GitHub Actions run; the earlier successful CI run applies to the previous implementation only.


### EAGLE-SDN publication deposit preparation — 18 December 2026

Prepared a clean deposit candidate with anonymous manuscript PDF, LaTeX source, code, archived results, audit report, SHA-256 manifest, CITATION.cff and Zenodo metadata draft. The third-party InSDN dataset archive was excluded because the supplied notice identifies it as CC BY-NC 4.0; its attribution/licence notice remains. A matching metadata/checklist directory was committed under `research/eagle-sdn-deposit/`.

**Not yet published:** no Zenodo DOI has been minted and no journal submission has been made. The current manuscript remains anonymous and needs human confirmation of complete author list/order, affiliations, corresponding author, contributions, funding, conflicts, data/ethics statements and final AI-assistance disclosure. These must not be guessed from the profile. The connected tools available in this session do not provide a Zenodo deposit/upload action or GitHub Release-asset publishing action, so the package is prepared but not uploaded to Zenodo. No journal has been selected or submitted.


### EAGLE-SDN published on Zenodo — 18 December 2026

The deposit-preparation notes above are superseded. Code and per-seed results (v2.0.0, no manuscript, no InSDN data) were published on Zenodo with Nisar Ali as sole author: [doi:10.5281/zenodo.25393979](https://doi.org/10.5281/zenodo.25393979) (concept DOI 10.5281/zenodo.25393978). Before release all 10,200 runs and the follow-up studies were re-run in full and matched the archive; see [research/eagle-sdn-v2/VERIFICATION.md](../research/eagle-sdn-v2/VERIFICATION.md). The manuscript remains under double-blind journal review. The Federated IoT IDS record (doi:10.5281/zenodo.25369474) is a separate artefact.


### Final portfolio consistency review — 18 December 2026

Checked the profile README, project pages, release-status table, portfolio site and citation files against each other. Corrected stale EAGLE-SDN text (site card said code was withheld; release table listed the reproduction and DOI as outstanding; project page still carried the superseded partial-rerun notes) and toned down the TRACE-IDS status, which claimed a submission-ready state that no recovered record supports. All relative links resolve. No result, authorship or publication status was added beyond what the records show.

### Portfolio review — 19 December 2026

Added the authorization revocation preprint to the website and release table. Linked the monitoring, Oracle and Sindhi projects from the website and the EAGLE-SDN reproduction report from the profile. Distinguished the manuscript submissions from archived software and datasets. Checked the profile’s project links, PDF, dashboard screenshots and referenced repository files. No operational exports or journal supplements were added.

### Original profile layout restored — 20 December 2026

Restored the introduction, research interests, publication entries, dashboard and section layout from the profile before the portfolio redesign. Retained the revocation preprint and linked the dedicated EAGLE-SDN repository. The original research files remain available in this repository.

### Research status update — 25 December 2026

Replaced the federated study's outdated status: its first preprint was not posted by Preprints.org, and a new study (410 runs) was submitted to IEEE Transactions on Network and Service Management. Added SAT-HOPE (submitted to IEEE ICC 2027), which was missing. Corrected the thesis title to the one on the official university record. Every submission status was checked against the journal's or conference's own acknowledgement email.

### Benign recording study added — 25 December 2026

Added the study on benign recording length and false-alarm budgets, submitted to Computer Networks (Elsevier) on 25 December 2026; the status was checked against the journal's acknowledgement email. Published the code, the protocol and the summary tables under `research/benign-recording/`. The manuscript is withheld during review.

### Submission statuses updated — 30 December 2026

The federated study is no longer under review at IEEE Transactions on Network and Service Management; it was submitted to Computer Communications (Elsevier) on 30 December 2026. The benign recording study is no longer under review at Computer Networks; an extended version was submitted to the International Journal of Network Management (Wiley) on 30 December 2026. Both were checked against the journals' submission confirmations.

### Federated study status — 31 December 2026

The federated study is no longer under review at Computer Communications. It was submitted to Security and Privacy (Wiley) on 31 December 2026, under the title "Federated intrusion detection for the Internet of Things under poisoning attacks, label skew, and label errors".
