#!/usr/bin/env python3
"""Python runner and input validator for doc-crisis-status-page-updates."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "412",
  "slug": "doc-crisis-status-page-updates",
  "title": "Writing Transparent Status Page and Customer Incident Updates",
  "description": "Drafts calm, transparent status page updates, customer incident advisories, and post-incident summaries (RCAs) that build trust through clear impact scope, cadence, and verified facts.",
  "category": "Technical & Business Writing",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Incident Stage & Severity",
      "detail": "Investigating, Identified, Monitoring, Resolved, or Post-Incident Summary; severity level."
    },
    {
      "field": "Customer-Visible Impact",
      "detail": "Affected regions, features, error symptoms, and approximate percentage or segment impacted."
    },
    {
      "field": "Workarounds & Mitigation",
      "detail": "Any safe customer workaround and current engineering action underway."
    },
    {
      "field": "Next Update Cadence",
      "detail": "Time interval or exact UTC timestamp for the next scheduled communication."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "State the Impact Scope Immediately",
      "actions": [
        "Open with the exact user-visible symptom, affected services/regions, and start time in UTC.",
        "Clarify what is NOT affected when helpful (e.g., 'Data integrity is unaffected; API reads remain operational')."
      ]
    },
    {
      "stepTitle": "Describe Current Action and Safe Workarounds",
      "actions": [
        "State the current incident phase (Investigating / Identified / Monitoring / Resolved) and the concrete mitigation in progress.",
        "Provide any verified workaround; if none exists, state that clearly."
      ]
    },
    {
      "stepTitle": "Commit to the Next Update Timestamp",
      "actions": [
        "End every active incident post with an explicit commitment: 'We will provide our next update by HH:MM UTC (in 30 minutes).'",
        "Maintain consistent terminology across status page, support macros, and social channels."
      ]
    },
    {
      "stepTitle": "Write the Resolution Confirmation",
      "actions": [
        "Confirm full restoration with the exact UTC resolution time and total duration.",
        "Thank customers briefly and state if a formal Post-Incident Summary will follow."
      ]
    },
    {
      "stepTitle": "Draft the Customer-Facing Post-Incident Summary (External RCA)",
      "actions": [
        "Summarize Impact, Timeline (UTC), Root Cause (in plain, blame-free terms), and 3-5 concrete Corrective Actions with target dates.",
        "Strip internal hostnames, employee names, and sensitive security details before external release."
      ]
    }
  ],
  "rules": [
    "4-Part Active Update Formula: [Status + Impact Scope] + [Current Action] + [Workaround if any] + [Next Update UTC Time].",
    "Zero Blame & Zero Jargon: Replace internal codenames ('Pod-7b OOMKilled') with customer terms ('elevated 503 errors on EU checkout APIs').",
    "UTC Standard: Always include UTC timestamps alongside local time if used."
  ],
  "pitfalls": [
    "Going silent for hours during an active outage because 'there is nothing new to report.'",
    "Promising 'fully resolved' prematurely before monitoring confirms stability.",
    "Writing defensive excuses ('Due to an unprecedented third-party glitch...') instead of owning the customer experience."
  ],
  "checklist": [
    "Stage-appropriate status page updates (Investigating, Identified, Monitoring, Resolved) or External RCA.",
    "Customer-visible impact, affected regions/features, and UTC timestamps clearly stated.",
    "Explicit next-update commitment included in all active updates.",
    "Internal jargon, hostnames, and speculative root causes removed."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
