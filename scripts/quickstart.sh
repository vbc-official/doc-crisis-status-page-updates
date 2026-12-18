#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="412"
SKILL_SLUG="doc-crisis-status-page-updates"
REPO_URL="https://github.com/vbc-official/doc-crisis-status-page-updates.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Incident Stage & Severity" "Investigating, Identified, Monitoring, Resolved, or Post-Incident Summary; severity level."
  printf '  - %s: %s\n' "Customer-Visible Impact" "Affected regions, features, error symptoms, and approximate percentage or segment impacted."
  printf '  - %s: %s\n' "Workarounds & Mitigation" "Any safe customer workaround and current engineering action underway."
  printf '  - %s: %s\n' "Next Update Cadence" "Time interval or exact UTC timestamp for the next scheduled communication."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Stage-appropriate status page updates (Investigating, Identified, Monitoring, Resolved) or External RCA."
  printf '%s\n' "2. [ ] Customer-visible impact, affected regions/features, and UTC timestamps clearly stated."
  printf '%s\n' "3. [ ] Explicit next-update commitment included in all active updates."
  printf '%s\n' "4. [ ] Internal jargon, hostnames, and speculative root causes removed."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
