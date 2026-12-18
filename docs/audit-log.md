# Portfolio audit log

Chronological record of audits and changes, moved here from `projects/release-readiness.md` on 18 December 2026 so that page can stay a short public status summary. Entries are kept as written at the time; later entries supersede earlier ones.

### Current audit result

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
