"""Documentation and presentation hygiene gates (release 1.3.9).

Release 1.3.9 changes no scientific observation, theorem, dataset, model,
attack, calibration result, policy result or quantum result. These gates fail
closed on the documentary defects it removed, so that they cannot reappear:

* a current-state reader-facing document quotes a superseded quantity
  (the pre-correction conformal rates 0.056 / 0.058 / 0.048 / 0.053, the
  historical trusted-cost decomposition 629 / 46 / 39 / 3.25 pp, the
  pre-correction served counts 4,365 / 4,390 or the 28--39 % Gate-A range)
  without a historical qualifier in the same sentence;
* a version-stamped historical record lacks a prominent HISTORICAL or
  SUPERSEDED marker;
* the artifact snapshot of a reader-facing document drifts from its source;
* a generated policy-P3 macro is not the value recomputed from the manifested
  evidence with the declared regime coverage;
* the 27--39 % served fractions are attributed to the full intervention grid
  instead of the Gate-A adaptive grid;
* the P3 definition sentence, the HSaaS expansion, the first use of a gate
  name, the Table 1 root primitives, the Table 2 abstention cells and the
  named check counters regress.

The tests need only the repository text files and the compact artifact
evidence that the repository tracks.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

CURRENT_DOCUMENTS = [
    "manuscript/THREAT_MODEL_CARD.md",
    "manuscript/ADVERSARY_MODEL.md",
    "manuscript/HSaaS_DEMONSTRATOR.md",
    "manuscript/FORMAL_CORE.md",
    "README.md",
    "REPRODUCIBILITY.md",
    "CHANGELOG.md",
    "publication/tdsc/README.md",
    "publication/tdsc/SUPPLEMENT_README.md",
    "publication/tdsc/CLAIMS_TRACEABILITY.md",
    "publication/tdsc/main.tex",
    "publication/tdsc/supplement.tex",
    "manuscript/v137_jsd_label_geometry_result_summary.md",
]
HISTORICAL_DOCUMENTS = [
    "manuscript/METHODOLOGICAL_AMENDMENT_1.3.2.md",
    "manuscript/paper15_v13_result_summary.md",
    "manuscript/paper15_v12_policy_result_summary.md",
    "manuscript/FINAL_REPORT_v137.md",
    "manuscript/JSD_DEFECT_AUDIT_v137.md",
]
SNAPSHOT_DOCUMENTS = [
    "manuscript/THREAT_MODEL_CARD.md",
    "manuscript/ADVERSARY_MODEL.md",
    "manuscript/HSaaS_DEMONSTRATOR.md",
    "manuscript/FORMAL_CORE.md",
]
STALE_PATTERNS = {
    "pre-correction conformal rates": r"0\.056\s*/\s*0\.058\s*/\s*0\.048\s*/\s*0\.053",
    "historical trusted total": r"\b629\s*(?:/|of)\s*(?:the\s+)?1,?200\b",
    "historical overlap": r"\b46\b[^.\n]{0,60}\boverlap|\boverlap[^.\n]{0,60}\b46\b",
    "historical net additional": r"\b39\s+net\b|\b39/1,?200\b",
    "historical increment": r"3\.25\s*(?:pp|percentage)",
    "pre-correction served I_XF": r"\b4,365\b",
    "pre-correction served I_XFY": r"\b4,390\b",
    "pre-correction Gate-A served range": r"\b28\s*(?:--|–|-)\s*39\s*\\?%",
}
QUALIFIER = re.compile(
    r"historical|superseded|pre-correction|previous|prior to the correction|before the (?:jsd )?correction|"
    r"1\.3\.0 regeneration|1\.3\.0 (?:record|value)|v1\.3\.2/v1\.3\.6|corrected (?:to|values are)|->",
    re.I,
)
CURRENT_VALUES = {
    "manuscript/THREAT_MODEL_CARD.md": ("0.056 / 0.059 / 0.048 / 0.055", "617", "44", "41", "3.42", "343/2,700", "1,183/2,700"),
    "manuscript/ADVERSARY_MODEL.md": ("617/1,200", "44", "41/1,200", "3.42", "343/2,700", "1,183/2,700"),
    "manuscript/HSaaS_DEMONSTRATOR.md": ("0.056 / 0.059 /\n0.048 / 0.055", "617", "44", "41 net", "3.42", "343/2,700", "1,183/2,700"),
}


def _read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def _sentences(text: str) -> list[str]:
    pieces = re.split(r"(?<=[.!?])\s+|\n(?=\s*[-*|>])|\n\s*\n", text)
    return [re.sub(r"\s+", " ", piece) for piece in pieces if piece.strip()]


class TestStaleReaderFacingNumbers:
    @pytest.mark.parametrize("rel", CURRENT_DOCUMENTS)
    def test_current_document_has_no_unqualified_superseded_quantity(self, rel: str) -> None:
        for sentence in _sentences(_read(rel)):
            for name, pattern in STALE_PATTERNS.items():
                if re.search(pattern, sentence) and not QUALIFIER.search(sentence):
                    pytest.fail(f"{rel}: {name} quoted as current: {sentence[:200]!r}")

    @pytest.mark.parametrize("rel", sorted(CURRENT_VALUES))
    def test_current_document_quotes_the_corrected_quantities(self, rel: str) -> None:
        text = _read(rel)
        for value in CURRENT_VALUES[rel]:
            assert value in text, (rel, value)

    @pytest.mark.parametrize("rel", HISTORICAL_DOCUMENTS)
    def test_historical_record_carries_a_prominent_marker(self, rel: str) -> None:
        head = "\n".join(_read(rel).splitlines()[:3]).upper()
        assert "HISTORICAL" in head or "SUPERSEDED" in head, rel

    @pytest.mark.parametrize("rel", SNAPSHOT_DOCUMENTS)
    def test_artifact_snapshot_matches_source(self, rel: str) -> None:
        snapshot = ROOT / "publication/artifact/manuscript" / Path(rel).name
        if not snapshot.exists():
            pytest.skip("publication artifact has not been assembled")
        canonical = lambda data: data.replace(b"\r\n", b"\n")  # noqa: E731 - checkouts may differ in EOL only
        assert canonical(snapshot.read_bytes()) == canonical((ROOT / rel).read_bytes()), rel

    def test_athena_terminology_is_expanded_and_operational_work_is_named(self) -> None:
        main = re.sub(r"\s+", " ", _read("publication/tdsc/main.tex"))
        assert "HSaaS (Hybrid Software as a Service" in main
        assert "Hybrid Security as a Service" not in main
        assert "does not constitute deployed HSaaS validation" in main
        assert "ATHENA fleet-management case study (WP5)" in main
        assert "subsequent operational work of the ATHENA-AEGIS subproject" in main
        assert "separate longitudinal work" not in main and "separate operational work" not in main
        for rel in ("manuscript/THREAT_MODEL_CARD.md", "manuscript/ADVERSARY_MODEL.md", "manuscript/HSaaS_DEMONSTRATOR.md"):
            text = _read(rel)
            assert "subsequent operational work of the ATHENA-AEGIS subproject" in text, rel
            assert "Paper 2.5" not in text, rel
        assert "Hybrid Software as a Service" in _read("manuscript/HSaaS_DEMONSTRATOR.md")


class TestGeneratedPolicyMacros:
    def _macros(self) -> dict[str, str]:
        values: dict[str, str] = {}
        for rel in ("publication/tdsc/tables/policy_macros.tex", "publication/tdsc/tables/v137_correction_macros.tex"):
            for name, value in re.findall(r"\\(?:newcommand|renewcommand)\{\\([A-Za-z]+)\}\{([^}]*)\}", _read(rel)):
                values[name] = value
        return values

    def test_strict_containment_at_tau_005_is_recomputed_from_evidence(self) -> None:
        import pandas as pd
        from src.hsaas.policy import Evidence, decide

        evidence = ROOT / "publication/artifact/evidence/jsd_correction/jsd_corrected_observations.csv"
        if not evidence.exists():
            pytest.skip("compact artifact evidence is not present")
        observations = pd.read_csv(evidence, low_memory=False)
        core = observations[observations["correction_scope"] == "core_original"]
        material = pd.to_numeric(core["delta_bal_acc"]).abs() > 0.05
        macros = self._macros()
        keys = {"I_X": "IX", "I_XF": "IXF", "I_Ym": "IYm", "I_XFY": "IXFY"}
        for regime, key in keys.items():
            union = core[f"fire_union__{regime}"].astype(bool).to_numpy()
            family = core[f"fire_family__{regime}"].astype(bool).to_numpy()
            for policy, prefix in (("union_uncalibrated", "Union"), ("family_calibrated", "Family"), ("family_calibrated_strict", "Strict")):
                interrupted = [
                    decide(policy, regime, Evidence(union_fire=bool(u), family_fire=bool(f))).action != "allow"
                    for u, f in zip(union, family)
                ]
                contained = sum(1 for m, i in zip(material.to_numpy(), interrupted) if m and i)
                expected = f"{contained / int(material.sum()):.2f}"
                assert macros[f"ContainFive{prefix}{key}"] == expected, (regime, policy, expected)
        assert macros["ContainFiveStrictIXFY"] == macros["ContainFiveFamilyIXFY"] == "0.66"
        for key in ("IX", "IXF", "IYm"):
            assert macros[f"ContainFiveStrict{key}"] == "1.00"

    def test_generator_derives_p3_from_declared_coverage(self) -> None:
        source = _read("src/experiments/make_v137_tables.py")
        assert "unverified_boundaries" in source
        assert "fire = pd.Series(True, index=core.index)\n                material_five" not in source

    def test_table_two_marks_abstention_by_construction(self) -> None:
        table = _read("publication/tdsc/tables/m_v137_policy.tex")
        for regime in (r"$\mathcal I_X$", r"$\mathcal I_{XF}$", r"$\mathcal I_{Y_m}$"):
            row = next(line for line in table.splitlines() if line.startswith(regime + " & P3 abst."))
            assert r"n/a$^{\ddagger}$" in row, row
            assert "1.000" not in row, row
        assert "abstention by construction, not a detector false-action rate" in table


class TestMainWording:
    def test_gate_a_served_fractions_are_attributed_to_the_adaptive_grid(self) -> None:
        main = re.sub(r"\s+", " ", _read("publication/tdsc/main.tex"))
        for sentence in _sentences(main):
            if re.search(r"27\s*(?:--|–|-)\s*39\s*\\?%", sentence):
                assert re.search(r"Gate~?A|adaptive|cluster-preserving", sentence), sentence
                assert not re.search(r"summarize the prespecified equal-weight intervention grid", sentence), sentence
        assert "The 27--39\\% served fractions summarize the prespecified Gate~A adaptive cluster-preserving intervention grid" in main

    def test_p3_definition_sentence_is_grammatical(self) -> None:
        main = re.sub(r"\s+", " ", _read("publication/tdsc/main.tex"))
        assert "dimensions, variant, which holds" not in main
        assert "P3, the \\emph{sensor-coverage-complete} policy relative to the declared evidence dimensions, which abstains (holds) whenever a mandatory protected boundary" in main
        assert "P3 fails closed on missing coverage, not on insufficient power" in main
        assert "P3 guarantees no minimum detection power" in main

    def test_gate_names_are_introduced_on_first_use(self) -> None:
        main = _read("publication/tdsc/main.tex")
        first = {gate: main.index(f"Gate~{gate}") for gate in ("A", "N", "F", "D", "1")}
        context = {gate: main[max(0, pos - 90): pos + 8] for gate, pos in first.items()}
        assert "stress test (Gate~A)" in context["A"], context["A"]
        assert "null-calibration rule (Gate~N" in context["N"], context["N"]
        assert "Gate~F (decision-level calibration)" in context["F"] + main[first["F"]: first["F"] + 40], context["F"]
        assert "Gate~D (the decision layer)" in context["D"] + main[first["D"]: first["D"] + 40], context["D"]
        assert "first gate (Gate~1)" in context["1"], context["1"]

    def test_table_one_roots_are_state_primitives(self) -> None:
        main = _read("publication/tdsc/main.tex")
        assert "$X,P,C,K,f$" not in main
        assert "$X,P,C,E,\\xi,g,f$; item-aligned $y^{\\star}$ if declared" in main

    def test_check_counters_have_explicit_subjects(self) -> None:
        main = re.sub(r"\s+", " ", _read("publication/tdsc/main.tex"))
        supplement = re.sub(r"\s+", " ", _read("publication/tdsc/supplement.tex"))
        assert "twelve policy-evidence consistency checks" in main
        assert "nine quantum-gate acceptance checks" in main and "nine quantum-gate acceptance checks" in supplement
        assert "eight prototype acceptance checks" in supplement
        assert "14/14 Gate-N acceptance checks" in supplement
        assert "five Gate-D consistency checks D1--D5" in supplement
        for bare in ("; twelve consistency checks", "all nine acceptance checks", "eight strict acceptance checks", "(14/14 acceptance checks)", "five consistency checks D1"):
            assert bare not in main and bare not in supplement, bare

    def test_materiality_wording_names_the_structural_endpoint(self) -> None:
        main = re.sub(r"\s+", " ", _read("publication/tdsc/main.tex"))
        assert "conclusion-changing ($\\tau\\to0^{+}$) label interventions" in main
        assert "a conclusion-changing ($\\tau\\to0^{+}$) observation decided \\texttt{allow}" in main
        assert "Earlier versions used the positive part" not in main

    def test_figure_legend_names_rules_by_construction(self) -> None:
        source = _read("src/experiments/make_q1_policy_figures.py")
        assert "Union (1.1.0)" not in source and "Family 1.2.0" not in source
        assert "Asymmetric (superseded)" in source and "Union (uncalibrated)" in source

    def test_supplement_qualifies_the_pre_correction_rates(self) -> None:
        supplement = re.sub(r"\s+", " ", _read("publication/tdsc/supplement.tex"))
        assert "0.056 / 0.058 / 0.048 / 0.053 under the pre-correction JSD sensor" in supplement
        assert "\\FprFamilyIX{} / \\FprFamilyIXF{} / \\FprFamilyIYm{} / \\FprFamilyIXFY{}" in supplement


class TestTargetedReferenceAudit:
    def test_v139_audit_records_the_two_checked_entries(self) -> None:
        with (ROOT / "publication/tdsc/reference_audit_v1.3.9.csv").open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        keys = {row["bibtex_key"] for row in rows}
        assert keys == {"Bensoussan2026Squeeziness", "FernandezBarrios2026Certificates"}
        assert all(row["verified_date"] == "2026-09-14" and row["primary_source"] for row in rows)

    def test_squeeziness_uses_publisher_toc_metadata_without_an_unregistered_doi(self) -> None:
        bib = _read("publication/tdsc/references.bib")
        entry = re.search(r"@inproceedings\{Bensoussan2026Squeeziness,(.*?)\n\}", bib, re.S)
        assert entry
        body = entry.group(1)
        assert "An Information Theoretical Metric for Quantum Software Testability" in body
        assert "publisher = {ACM}" in body
        assert "To appear" in body
        assert "doi" not in body.lower()

    def test_certificates_companion_remains_a_submitted_manuscript(self) -> None:
        bib = _read("publication/tdsc/references.bib")
        entry = re.search(r"@misc\{FernandezBarrios2026Certificates,(.*?)\n\}", bib, re.S)
        assert entry
        body = entry.group(1)
        assert "Submitted manuscript" in body and "arxiv" not in body.lower()
        assert "software artifact, not the article" in body
