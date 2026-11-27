# A two-minute MQTT experiment walkthrough

## Start with evidence

From a fresh checkout, with Python 3.10 or newer:

```sh
python3 verify_evidence.py evidence/ci-20261127
```

No Docker or credentials are needed to reanalyze this saved run. For a fresh
live experiment, use the README's dedicated-lab procedure or manually run the
`Live virtual-endpoint reproduction` Actions workflow.

## Presentation sequence

1. **0:00–0:30:** State the distinction: broker delivery expiry and an
   application's execution deadline apply at different stages.
2. **0:30–1:00:** Run the verifier. Show the paired short-deadline conditions:
   queued baseline, admission-only checking, and execution-time checking.
3. **1:00–1:30:** Open `measurement.py` and explain why a native button state
   change, linked by HA context, is required to count an execution.
4. **1:30–2:00:** Show the raw event journal and environment record. State the
   limits: virtual endpoint, controlled worker occupancy, one deployment setup.

## Work-sample description

“A reproducible MQTT 5/Home Assistant experiment with causal event collection,
execution-deadline classification, tamper-detection regression tests, and a
disposable CI reproduction. A fresh five-repetition run produced 40 trial rows;
all five queued short-deadline commands executed late, while execution-time
checks rejected all five corresponding commands.”

The phrase “tamper-detection” here refers to consistency checks on deliberately
altered local fixtures, not cryptographic authentication of the journal. Use
the description with an accurate account of your contribution and attribution.
Do not present this as a physical-device result or evidence of a broker defect.

## Inspect the implementation

- `run.py`: live observer, broker control, trials, and environment capture.
- `measurement.py`: causal classification and timing exclusions.
- `verify_evidence.py`: saved-journal reclassification and consistency checks.
- `tests/`: classifier and verifier regression cases.
- `scripts/bootstrap_ci.py`: disposable stock HA/MQTT setup through official APIs.
- `evidence/ci-20261127/`: fresh raw evidence and provenance.
