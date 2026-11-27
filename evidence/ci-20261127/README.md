# Fresh CI reproduction — 26 November 2026 (America/New_York)

Run directory: `20261127T005645Z-cb7890` (27 November UTC).

- [GitHub Actions run 45919566397](https://github.com/AYUSHMIT/mqtt-expiry-actuation-pilot/actions/runs/45919566397)
- Experiment checkout: `b1e016d8978dadd90a995129b5808d0eecfa747a`
- Original Actions artifact ID: `15164202712`
- Downloaded ZIP SHA-256: `7c7d1f56a2fa637a5ae910bbb5b17ef585ce1999bd52271bd60a886e5afe2efa`

The four evidence files were extracted unchanged from the Actions artifact.
This directory preserves them beyond the artifact's 30-day retention period.
The original September evidence in `../canonical-5rep/` remains separate.

## Observed result

Five repetitions completed on the pinned stock Mosquitto/Home Assistant stack:

| Condition | Result |
| --- | --- |
| Broker persistent-session expiry control | 5/5 passed |
| Idle short deadline | 5/5 on-time virtual actuations |
| Queued short deadline | 5/5 late virtual actuations |
| Queued long deadline | 5/5 on-time virtual actuations |
| Parallel short deadline | 5/5 on-time virtual actuations |
| Admission-only short-deadline check | 5/5 late virtual actuations |
| Execution-time short-deadline check | 5/5 rejected |
| Execution-time long-deadline check | 5/5 on-time virtual actuations |

All 40 rows were collected in a fresh disposable lab. The offline verifier then
reclassified the 35 application trials and checked the five recorded broker
outcomes and summary. Reanalysis passed both in CI and after artifact download.

This is a virtual-button experiment with configured eight-second worker
occupancy. It does not test a physical actuator, claim a protocol violation,
or independently establish a new research contribution.

## Recheck

From the repository root:

```sh
python3 verify_evidence.py evidence/ci-20261127
sha256sum -c evidence/ci-20261127/SHA256SUMS.txt
```

`environment.json` records actual image IDs/digests and hashes of files present
at execution. Later documentation changes do not alter that historical record.
The checksum manifest here covers the four downloaded evidence files.
