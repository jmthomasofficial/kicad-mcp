from __future__ import annotations

from kicad_mcp.models.verdict import Finding, SuggestedFix, VerdictReport


def test_verdict_report_contract_fields_for_design_failure() -> None:
    report = VerdictReport(
        text="DRC summary",
        summary="DRC has one issue.",
        verdict="FAIL",
        findings=[
            Finding(
                id="clearance-1",
                severity="error",
                location="J1",
                description="Clearance issue",
                suggested_fix=SuggestedFix(tool="run_drc", args={"save_report": True}),
            )
        ],
        next_action="Fix DRC findings and rerun.",
        metadata={"report_path": "output/drc_report.json", "available": True, "violations": 1},
    )
    payload = report.model_dump()

    assert payload["verdict"] == "FAIL"
    assert payload["findings"][0]["id"] == "clearance-1"
    assert "severity" in payload
    assert "issue_kind" in payload
    assert "retryable" in payload
    assert "evidence" in payload
    assert "remediation" in payload
