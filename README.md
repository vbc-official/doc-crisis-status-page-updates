# Writing Transparent Status Page and Customer Incident Updates (Viết cập nhật Status Page và thông báo sự cố khách hàng minh bạch)

> **Category / Danh mục:** Technical & Business Writing | **Repository:** `vbc-official/doc-crisis-status-page-updates` | **License:** MIT

- **EN:** Drafts calm, transparent status page updates, customer incident advisories, and post-incident summaries (RCAs) that build trust through clear impact scope, cadence, and verified facts.
- **VI:** **Viết cập nhật Status Page và thông báo sự cố khách hàng minh bạch** - Soạn cập nhật trang trạng thái bình tĩnh, thông báo sự cố khách hàng và báo cáo hậu sự cố RCA nhằm củng cố niềm tin qua phạm vi ảnh hưởng, tần suất và dữ liệu đã xác thực.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Writing Transparent Status Page and Customer Incident Updates** (**Viết cập nhật Status Page và thông báo sự cố khách hàng minh bạch**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Publishing real-time status page updates during an active service outage, degradation, or security incident.
- Writing a customer-facing post-incident summary (external RCA) after service restoration.
- Creating pre-approved incident communication templates for on-call and support teams.

**Sample Prompts (EN / VI):**
- *"Use `doc-crisis-status-page-updates` to execute Writing Transparent Status Page and Customer Incident Updates for my current project."*
- *"Áp dụng skill `doc-crisis-status-page-updates` (Viết cập nhật Status Page và thông báo sự cố khách hàng minh bạch) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Writing Transparent Status Page and Customer Incident Updates."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Clarity and empathy without spin: state what is broken, who is affected, and what you are doing right now in plain English.
- Facts only, never speculate: communicate only confirmed observations and next update times; never guess a root cause mid-incident.
- Predictable cadence: every active update must commit to a concrete time for the next update (e.g., 'Next update in 30 minutes or sooner').

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Incident Stage & Severity** | Investigating, Identified, Monitoring, Resolved, or Post-Incident Summary; severity level. |
| **Customer-Visible Impact** | Affected regions, features, error symptoms, and approximate percentage or segment impacted. |
| **Workarounds & Mitigation** | Any safe customer workaround and current engineering action underway. |
| **Next Update Cadence** | Time interval or exact UTC timestamp for the next scheduled communication. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Incident Stage & Severity": "<Investigating, Identified, Monitoring, Resolved,>",
  "Customer-Visible Impact": "<Affected regions, features, error symptoms, and >",
  "Workarounds & Mitigation": "<Any safe customer workaround and current enginee>",
  "Next Update Cadence": "<Time interval or exact UTC timestamp for the nex>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: State the Impact Scope Immediately
  - Open with the exact user-visible symptom, affected services/regions, and start time in UTC.
  - Clarify what is NOT affected when helpful (e.g., 'Data integrity is unaffected; API reads remain operational').

### Step 2: Describe Current Action and Safe Workarounds
  - State the current incident phase (Investigating / Identified / Monitoring / Resolved) and the concrete mitigation in progress.
  - Provide any verified workaround; if none exists, state that clearly.

### Step 3: Commit to the Next Update Timestamp
  - End every active incident post with an explicit commitment: 'We will provide our next update by HH:MM UTC (in 30 minutes).'
  - Maintain consistent terminology across status page, support macros, and social channels.

### Step 4: Write the Resolution Confirmation
  - Confirm full restoration with the exact UTC resolution time and total duration.
  - Thank customers briefly and state if a formal Post-Incident Summary will follow.

### Step 5: Draft the Customer-Facing Post-Incident Summary (External RCA)
  - Summarize Impact, Timeline (UTC), Root Cause (in plain, blame-free terms), and 3-5 concrete Corrective Actions with target dates.
  - Strip internal hostnames, employee names, and sensitive security details before external release.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- 4-Part Active Update Formula: [Status + Impact Scope] + [Current Action] + [Workaround if any] + [Next Update UTC Time].
- Zero Blame & Zero Jargon: Replace internal codenames ('Pod-7b OOMKilled') with customer terms ('elevated 503 errors on EU checkout APIs').
- UTC Standard: Always include UTC timestamps alongside local time if used.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Going silent for hours during an active outage because 'there is nothing new to report.'
- [!] Promising 'fully resolved' prematurely before monitoring confirms stability.
- [!] Writing defensive excuses ('Due to an unprecedented third-party glitch...') instead of owning the customer experience.

### Verification Checklist
- [ ] Stage-appropriate status page updates (Investigating, Identified, Monitoring, Resolved) or External RCA.
- [ ] Customer-visible impact, affected regions/features, and UTC timestamps clearly stated.
- [ ] Explicit next-update commitment included in all active updates.
- [ ] Internal jargon, hostnames, and speculative root causes removed.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/doc-crisis-status-page-updates.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\doc-crisis-status-page-updates` (Windows) or `~/.gemini/config/plugins/doc-crisis-status-page-updates` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/doc-crisis-status-page-updates/` into `.agents/skills/doc-crisis-status-page-updates` or `.claude/skills/doc-crisis-status-page-updates`.

### Repository Layout / Cấu trúc tệp
```text
doc-crisis-status-page-updates/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/doc-crisis-status-page-updates/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
