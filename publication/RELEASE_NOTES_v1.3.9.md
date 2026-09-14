# Version 1.3.9 — documentation and presentation hygiene release

Concept DOI: 10.5281/zenodo.22550852. Version DOI: recorded in
`publication/DOI_STATUS.md` at publication. Immutable predecessor: v1.3.8,
DOI 10.5281/zenodo.22706167, tag `paper15-q1-v1.3.8`.

Version 1.3.9 is a documentation and presentation hygiene release. It removes stale current-state numbers from reader-facing documentation, corrects one unused generated macro inconsistency, clarifies Gate-A and P3 wording, expands ATHENA HSaaS terminology, and aligns presentation with the already published v1.3.8 evidence. No scientific observation, theorem, dataset, model, attack, calibration result, policy result, quantum result, or previous evidence file is changed.

In particular:

- current reader-facing documents (`THREAT_MODEL_CARD.md`, `ADVERSARY_MODEL.md`,
  `HSaaS_DEMONSTRATOR.md`, `FORMAL_CORE.md`) quote only the corrected v1.3.7
  quantities (conformal rates 0.056 / 0.059 / 0.048 / 0.055; trusted total
  617 = 532 + 85; overlap 44; net additional 41, 3.42 pp; aligned label
  response 343/2,700 and 1,183/2,700), and version-stamped records that keep
  historical values carry a HISTORICAL / SUPERSEDED marker;
- the generated macro `\ContainFiveStrictIXFY` is derived from the declared
  regime coverage (0.66, equal to P2, instead of the previous 1.00), and Table 2
  marks P3 abstention cells as abstention by construction;
- the 27–39 % served fractions are attributed to the Gate-A adaptive grid; the
  P3 definition sentence is grammatical; HSaaS is expanded as Hybrid Software as
  a Service; the ATHENA fleet-management case study (WP5) and the subproject's
  subsequent operational work are named; gate names are introduced on first
  use; check counters carry explicit subjects; figure legends name calibration
  rules by construction;
- two bibliography entries were re-verified against primary editorial sources
  on 2026-09-14; and
- a fail-closed documentation consistency gate
  (`tests/test_v139_documentation_hygiene.py`) protects the above.

This is not a scientific corrective release. Every prior tag, release, DOI and
historical evidence tree remains immutable.
