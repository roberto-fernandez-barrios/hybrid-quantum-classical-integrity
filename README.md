# Observational Indistinguishability and Integrity Blind Regions in Hybrid Quantum-Classical Workflows

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.22750616-blue.svg)](https://doi.org/10.5281/zenodo.22750616)
[![CI](https://github.com/roberto-fernandez-barrios/hybrid-quantum-classical-integrity/actions/workflows/tests.yml/badge.svg)](https://github.com/roberto-fernandez-barrios/hybrid-quantum-classical-integrity/actions/workflows/tests.yml)
[![Python 3.10](https://img.shields.io/badge/python-3.10-blue.svg)](https://www.python.org/downloads/release/python-31016/)
[![License: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)

Reproducibility artifact for claim-relative integrity auditing and
observational blind regions in hybrid quantum-classical workflows.

**Status:** preprint prepared for submission to *IEEE Transactions on
Dependable and Secure Computing* · **Archived release:**
[`1.3.9`](https://doi.org/10.5281/zenodo.22750616)
(`paper15-q1-v1.3.9`) · **Scope:** bounded, simulator-based quantum
instantiation; no QPU-assurance or production-deployment claim.

[Paper PDF](https://github.com/roberto-fernandez-barrios/hybrid-quantum-classical-integrity/releases/download/paper15-q1-v1.3.9/paper15_tdsc_submission.pdf)
· [Supplement PDF](https://github.com/roberto-fernandez-barrios/hybrid-quantum-classical-integrity/releases/download/paper15-q1-v1.3.9/paper15_tdsc_supplement.pdf)
· [GitHub release](https://github.com/roberto-fernandez-barrios/hybrid-quantum-classical-integrity/releases/tag/paper15-q1-v1.3.9)
· [Verify](#quick-verification)
· [Full replay](REPRODUCIBILITY.md#2-full-reproduction)
· [Cite](#citation)

## What this work studies

Hybrid quantum-classical workflows combine data, preprocessing, parameterized
circuits, kernel estimation, classical learning, evaluation labels, and
reported conclusions. The work studies **observational indistinguishability**:
distinct integrity interventions can remain inseparable when they induce the
same information available to an auditor.

It formalizes **claim-relative integrity** within a declared intervention and
reference lattice, characterizes **structural blind regions**, and explains how
**trusted-reference granularity** determines which claims the available
evidence can separate. The repository provides a bounded hybrid
quantum-classical instantiation using simulated quantum-kernel workflows,
network-security datasets, calibrated decision rules, and adaptive stress
tests, together with the paper, supplement, code, tests, frozen derived
evidence, and cryptographic manifests.

## Main contributions

- Auditability is information-relative: indistinguishable interventions cannot
  be separated from the baseline using the declared view alone.
- Structural blind regions shrink monotonically as trusted evidence refines the
  observable view; evidence sufficiency and necessity remain relative to the
  claim and declared reference lattice.
- Trusted same-batch scalar, aggregate, and item-aligned references separate
  different conclusion, aggregate-integrity, and item-identity claims.
- The bounded evaluation includes an adaptive cluster-preserving stress test
  and a preregistered geometry-aligned sensitivity, without extending its
  conclusions to QPU or deployed operational assurance.

## Quick access

| Resource | Location |
|---|---|
| Main paper | [Release PDF (author preprint)](https://github.com/roberto-fernandez-barrios/hybrid-quantum-classical-integrity/releases/download/paper15-q1-v1.3.9/paper15_tdsc_submission.pdf) |
| Supplement | [Release PDF](https://github.com/roberto-fernandez-barrios/hybrid-quantum-classical-integrity/releases/download/paper15-q1-v1.3.9/paper15_tdsc_supplement.pdf) |
| Current release | [Version 1.3.9](https://doi.org/10.5281/zenodo.22750616) |
| GitHub release | [`paper15-q1-v1.3.9`](https://github.com/roberto-fernandez-barrios/hybrid-quantum-classical-integrity/releases/tag/paper15-q1-v1.3.9) |
| Exact tagged source | [`paper15-q1-v1.3.9` source tree](https://github.com/roberto-fernandez-barrios/hybrid-quantum-classical-integrity/tree/paper15-q1-v1.3.9) |
| Version history | [Zenodo concept record](https://doi.org/10.5281/zenodo.22550852) |
| Reproducibility | [Setup, verification, datasets, and full replay](REPRODUCIBILITY.md) |
| Artifact verification | [Quick instructions](#quick-verification) and [compact-artifact README](publication/artifact/README.md) |
| Current source | [`src/`](src/) |
| Citation and licensing | [CITATION.cff](CITATION.cff) · [LICENSING.md](LICENSING.md) |

Use the immutable tag together with the version DOI for exact scientific
reproduction. Use `main` for subsequent repository documentation and
public-facing maintenance.

## Quick verification

Python 3.10 is the reference interpreter. From the repository root, create the
locked environment:

```bash
python -m venv .venv
python -m pip --python .venv install -r requirements-lock.txt
python -m pip --python .venv install -e . --no-deps
```

Then run the test suite and fail-closed compact-artifact verifier:

```bash
.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider
.venv/Scripts/python.exe -m src.experiments.verify_publication_artifact --root publication/artifact
```

On Linux or macOS, replace `.venv/Scripts/python.exe` with
`.venv/bin/python`. These checks require no raw benchmark data and do not rerun
the experiments. The release contract is 497 tests, 11 evidence manifests, 115
manifested outputs, and 275 files in the artifact-wide manifest; authoritative
counts and PDF hashes are in
[publication/RELEASE_STATUS.md](publication/RELEASE_STATUS.md).

## Full replay

Full replay is separate from quick verification. It requires the public
CICIDS2017, UNSW-NB15, and ToN-IoT source files and executes the recorded,
resumable experiment queues. Follow [REPRODUCIBILITY.md](REPRODUCIBILITY.md)
from the immutable `paper15-q1-v1.3.9` tag when reproducing the archived
scientific artifact.

## What is in this repository?

| Path | Purpose |
|---|---|
| [`publication/tdsc/`](publication/tdsc/) | Main manuscript and supplement source, generated tables and figures, and clean build script |
| [`publication/artifact/`](publication/artifact/) | Self-contained compact verification artifact with frozen, manifested evidence |
| [`src/`](src/) | Workflow, attack, integrity, dataset, and experiment implementations |
| [`tests/`](tests/) | Regression, formal, consistency, and reproducibility tests |
| [`scripts/`](scripts/) | Dataset verification and supporting reproducibility utilities |
| `data/` (local, ignored) | Raw/staged dataset location; public-source and hash instructions are in the reproducibility guide |
| [`manuscript/`](manuscript/) | Formal and methodological documentation, preregistrations, amendments, and result provenance |
| [`output/pdf/`](output/pdf/) | Current working-tree copies of the paper and supplement preprints |

Generated data, raw benchmark files, experiment workspaces, caches, and local
submission administration are intentionally excluded from Git.

## Release identity and history

| Field | Value |
|---|---|
| Version | `1.3.9` |
| Immutable tag | `paper15-q1-v1.3.9` |
| Version DOI | [10.5281/zenodo.22750616](https://doi.org/10.5281/zenodo.22750616) |
| Concept DOI | [10.5281/zenodo.22550852](https://doi.org/10.5281/zenodo.22550852) |
| Immutable predecessor | [Zenodo version 1.3.8](https://doi.org/10.5281/zenodo.22706167) |

Version `1.3.9` is a documentation and presentation hygiene release. It adds no
scientific evidence and changes no theorem, dataset, model, attack,
calibration, policy, or quantum result. Version `1.3.8` and all earlier tags,
DOIs, and release assets remain immutable. Earlier release notes remain under
[`publication/`](publication/) as explicitly historical records.

## Scientific scope

The artifact establishes integrity conclusions only relative to the declared
views, trusted references, intervention classes, and frozen finite design. It
does not establish physical-QPU security, calibrated device-noise coverage,
provider attestation, scheduling or multi-tenancy protection, side-channel
resistance, production authentication, or deployed incident operations.

Exact-statevector execution is an ideal-simulation acceleration, and the
finite-shot conditions are binomial fidelity-estimation emulators rather than
measurements from a QPU or calibrated backend.

## Citation

Citation metadata is provided in [CITATION.cff](CITATION.cff).

- Version: `1.3.9`
- Version DOI: [10.5281/zenodo.22750616](https://doi.org/10.5281/zenodo.22750616)
- Concept DOI: [10.5281/zenodo.22550852](https://doi.org/10.5281/zenodo.22550852)
- Immutable source tag: [`paper15-q1-v1.3.9`](https://github.com/roberto-fernandez-barrios/hybrid-quantum-classical-integrity/releases/tag/paper15-q1-v1.3.9)

Use the version DOI when citing the exact archived artifact. The concept DOI is
the permanent entry point for the Zenodo version history.

## ATHENA-AEGIS context

This work is associated with ATHENA-AEGIS (Advanced Secure Technologies for
Hybrid Quantum-Classical Environments and Applications), grant
PID2024-155693NB-C43, funded by MICIU/AEI/10.13039/501100011033 and by ERDF/EU.
Within the University of Deusto / DeustoTech subproject, it contributes to
workflow integrity and verification and validation (V&V); it does not claim
coverage of the complete ATHENA-AEGIS project.

## License

Software is licensed under [Apache License 2.0](LICENSE). Derived evidence,
figures, tables, and documentation are licensed under
[CC BY 4.0](LICENSE-DATA). Manuscript sources and PDFs are author preprints and
are excluded from both licenses pending the IEEE publishing agreement; see
[LICENSING.md](LICENSING.md) for the precise file-level scope.
