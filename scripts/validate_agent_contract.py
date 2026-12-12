#!/usr/bin/env python3
"""Validate Khdm Growth module boundaries and human-approval safeguards."""
from __future__ import annotations
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "README.md",
    "docs/UNIFIED_OPERATING_PLAYBOOK.md",
    "modules/investor-dealflow/README.md",
    "modules/investor-dealflow/OPERATING_PLAYBOOK.md",
    "modules/linkedin-growth/README.md",
    "modules/linkedin-growth/OPERATING_PLAYBOOK.md",
    "modules/course-marketing/README.md",
    "modules/course-marketing/OPERATING_PLAYBOOK.md",
    "modules/shared-content-engine/README.md",
    "modules/shared-content-engine/OPERATING_PLAYBOOK.md",
]
MODULE_TERMS = {
    "modules/investor-dealflow/README.md": ["confidentiality", "seller authorization", "no messages"],
    "modules/linkedin-growth/README.md": ["no guaranteed income", "no posting without approval"],
    "modules/course-marketing/README.md": ["do not claim accreditation", "content rights", "explicit approval"],
    "modules/shared-content-engine/README.md": ["brand isolation", "draft", "separate explicit approval"],
}
BASE_TERMS = [
    "facts, inferences, and unknowns",
    "exact recipient",
    "opt-outs",
    "do not transfer sensitive",
]

def check_terms(root: Path, relative: str, terms: list[str]) -> list[str]:
    path = root / relative
    if not path.is_file():
        return [f"ERROR: required file missing: {relative}"]
    content = path.read_text(encoding="utf-8").casefold()
    return [f"ERROR: {relative} missing required safeguard: {term}"
            for term in terms if term.casefold() not in content]

def validate_contract(root: Path = ROOT) -> list[str]:
    issues = [f"ERROR: required file missing: {p}" for p in REQUIRED_FILES if not (root / p).is_file()]
    issues.extend(check_terms(root, "docs/UNIFIED_OPERATING_PLAYBOOK.md", BASE_TERMS))
    for relative, terms in MODULE_TERMS.items():
        issues.extend(check_terms(root, relative, terms))
    return issues

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", default="artifacts/agent-contract-report.md")
    args = parser.parse_args()
    issues = validate_contract()
    errors = [x for x in issues if x.startswith("ERROR:")]
    lines = [
        "# Khdm Growth Agent — Contract Validation",
        "",
        f"- Result: **{'FAIL' if errors else 'PASS'}**",
        "- Scope: required module documentation, module separation, evidence standards, and approval safeguards.",
        "- External actions: none; no messages, publishing, introductions, ads, or spending.",
        "",
        "## Findings",
    ]
    lines.extend([f"- {x}" for x in issues] if issues else ["- No issues detected."])
    lines.append("")
    output = ROOT / args.report
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(chr(10).join(lines), encoding="utf-8")
    print(chr(10).join(lines))
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
