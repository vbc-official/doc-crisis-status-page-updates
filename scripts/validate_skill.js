#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
