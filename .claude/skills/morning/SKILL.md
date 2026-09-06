---
name: morning
description: >
  Daily morning kickoff skill. Refreshes company context (vault arrival protocol
  + `.company/CLAUDE.md`) and runs a TODO workflow that updates the personal
  dashboard at `<vault>/06_Todo/dashboard.md`. Writes a handoff entry to
  `<vault>/04_Context/AI Handoff.md` on completion so the next AI session can
  pick up cleanly. Never deletes files.
trigger: /morning
---

# /morning — Daily Morning Kickoff

## When to use

- At the start of each workday, invoke `/morning` to refresh company context and produce a prioritized Today list
- Keywords: "morning brief", "morning kickoff", "morning todo", "start the day"

## Prerequisites

- Target dashboard: `{{OWNER_NAME}}'s context vault/06_Todo/dashboard.md` (adjust path to your vault)
- Target vault: `{{OWNER_NAME}}'s context vault/` (typically alongside `.company/`)
- Execution timezone: your local timezone (default `Asia/Tokyo`; adjust to yours)
- Prior work: this skill assumes `06_Todo/dashboard.md` exists with the sections referenced below. If missing, initialize from the starter template in the repo README

---

## ⚠️ Absolute prohibitions

1. **File / folder deletion prohibited** — never use `rm`, `Remove-Item`, `del`, `git rm`
2. **`_recycle-bin/` moves also prohibited** in this skill (edit-only). Confirm with the owner before any file move
3. **Routine / automation registration prohibited** — do not call `RemoteTrigger create`, `CronCreate` from this skill
4. **Write only to `dashboard.md` and `AI Handoff.md`** — all other vault notes are read-only

---

## Workflow

### Step 0: Refresh company context (Vault Arrival Protocol)

**Purpose**: On session start, reload the company organization structure and vault context so the AI operates as a **Claude Company member** rather than a bare Claude. Skipping this leads to lost company function.

**Executable in parallel**:

1. **Re-confirm organization structure**
   - Read `.company/CLAUDE.md`
   - Load into working memory:
     - **Department list** (secretary / engineering / infra-operation / business / career-manager / english-advisor — whatever your template ships)
     - **Role → model assignments** (Opus vs. Sonnet)
     - **Skills Registry** (qa-review / anti-ai-slop / brand-voice / security-review etc.)
     - **Operating Rules** (Secretary is entry point, Auto-recording, One-file-per-day, English-first, file deletion prohibited)

2. **Vault arrival**
   - Read `{{OWNER_NAME}}'s context vault/04_Context/_My Context.md` (vault master index)
   - Read `{{OWNER_NAME}}'s context vault/04_Context/AI Handoff.md` (what other AIs did recently)
   - From `_My Context.md`'s Context File Index, selectively load only the additional `04_Context/` files this task needs (do not load everything)

3. **Fallback**: If any `04_Context/` file is empty or missing, proceed without error. Rely on `.company/CLAUDE.md` and any project-level memory the owner has configured (e.g., `MEMORY.md` in Claude Code's auto-memory).

### Step 1: State gathering (executable in parallel)

Fetch the following in parallel:

1. **Current date/time in owner's timezone**
   ```bash
   TZ=<your-timezone> date '+%Y-%m-%d %A %H:%M'
   ```
   → Fix today's absolute date (`TODAY`), two weeks ahead (`TODAY+14`), and day-of-week

2. **Read the full dashboard** (no offset/limit)
   - `{{OWNER_NAME}}'s context vault/06_Todo/dashboard.md`
   - Attend to:
     - `## Today (YYYY-MM-DD)` ← yesterday's Today (unresolved carryovers)
     - `## This Week (...)` ← Due=TODAY item candidates
     - `## Upcoming (...)` ← recent deadline references
     - `## Waiting for Response` ← follow-up expirations
     - `## Recently Completed` ← recent done work
     - `## Academic Schedule` (if applicable) ← weekly study schedule

3. **Google Calendar `TODAY` 〜 `TODAY+14`** (2-week window, if calendar MCP is configured)
   - Fetch 14 days of events
   - Use them for:
     - **Today**: time conflicts, pre-meeting prep TODOs
     - **This week (`TODAY+1` 〜 `TODAY+6`)**: proactive "prepare by day X" items
     - **Next week and beyond (`TODAY+7` 〜 `TODAY+14`)**: detect heavy weeks (multiple deadlines colliding) and warn early

4. **Per-domain schedules** (optional, read only the relevant week)
   - e.g., `{{OWNER_NAME}}'s context vault/05_Studies/{unit}/Schedule.md` for students
   - Or `{{OWNER_NAME}}'s context vault/01_Project/{project}/schedule.md` for project-driven work
   - Skip if not applicable

5. **Scan owner's recent writing** (background-fill sources)
   - **Target paths** (modified in the last 3 days):
     - `.company/career-manager/notes/{self,research,advice,plan}/**/*.md`
     - `.company/*/inbox/**/*.md`
     - `.company/*/notes/**/*.md`
     - `{{OWNER_NAME}}'s context vault/00_Inbox/**/*.md`
     - `{{OWNER_NAME}}'s context vault/01_Project/**/*.md` (**read-only**)
   - **How**: `Glob` the above → `git log --since="3 days ago" --name-only` to identify recently changed files → `Read` those
   - **Exclude**: `CLAUDE.md`, `roles/`, `_recycle-bin/`, and anything already reflected on the dashboard

### Step 1.5: Extract implicit tasks & fill in background

From notes scanned in Step 1-5, detect patterns **not yet on the dashboard**:

- "TODO", "要対応", "later", "follow up" markers
- Unresolved Q&A, pending decisions
- Meeting-log action items
- Next-step actions for in-progress applications (submissions, scheduling, decline notices)
- Owner-written phrases like "I need to X" or "I want to X"
- Deadlines stated in commitments (reply-by dates, submission dates)

Draft each implicit task in this shape:

```
- [ ] <task summary> | Priority: <estimated> | Due: <estimated or blank>
  - **Background**: <1-2 sentence summary of the source note>
  - **Source**: `<file path>` (with line number if useful)
  - **Why today**: <deadline / dependency / strategic importance>
```

**Rules**:
- Skip if a matching task is already on the dashboard (title partial match)
- If deadline unclear, leave Due blank and confirm with the owner
- Don't paste long raw excerpts — capture the essence

### Step 2: Draft the Today section + sort by execution order

Merge these into the Today draft:

**A. Move from yesterday's Today**
- `[x]` → **Move to Recently Completed** (append `| Done: YESTERDAY_DATE`, group under `### YESTERDAY (day-of-week)` sub-header)
- `[ ]` → **Carry over to today's Today**
  - If tagged `(N days carried)`, bump to N+1; otherwise append `(1 day carried)`
  - Don't change Due date (if Due is today or earlier, upgrade to 🚨)

**B. Promote from This Week**
- Items with Due=TODAY → move to Today
- Items overdue with no progress → also promote to Today (🚨 mark)

**C. Reflect calendar events**
- Today's meetings → pre-meeting prep / post-meeting follow-up TODOs
- Upcoming week: convert "prepare by day X" patterns → This Week
- Two-week horizon: detect heavy weeks (test week + 3 interviews etc.) → surface as a warning in Step 5

**D. Academic Schedule / Upcoming table**
- Assignments due this week → place in Today or This Week

**E. Waiting for Response follow-ups**
- Rows with follow-up date < TODAY → add "send follow-up" to Today

**F. Implicit tasks extracted in Step 1.5**
- With Due: place in appropriate section (Today / This Week / Upcoming)
- Without Due: place at end of Today and ask the owner for a Due date

---

**Assign execution order (`Order: N`)**:

For all items in Today, add `Order: N` and sort ascending by N.

Priority heuristic (top has highest priority):
1. **Time-fixed** (calendar events, interviews, same-day deadlines) — can't slip
2. **Blockers** (later work depends on this)
3. **Long-carried items** (long-neglected = high failure risk)
4. **Strategically important** (top-tier candidates, key relationships)
5. **Short tasks** (5-15 min, quick wins in the morning)
6. **Deep focus tasks** (2-3 hour blocks for study or development)
7. **Waiting-heavy items** (email replies, follow-ups, time-detached)

Format:
```
- [ ] 🚨 Task | Priority: high | Order: 1 | Due: YYYY-MM-DD
  - detail...
```

### Step 3: Present the draft + one-shot confirmation

Use `AskUserQuestion` to present in a single round:

```
Proposed Today (YYYY-MM-DD, execution order):

1. [ ] 🚨 <time-fixed or highest priority> ...
2. [ ] 🚨 <big carryover or blocker> ...
3. [ ] 🔴 <strategically important> ...
...
N. [ ] 🟡 <low priority / waiting> ...

【New candidates (Step 1.5 extraction)】
- [ ] 🔴 <title> | Background: <essence> | Source: <file>
- ...

【Two-week calendar warnings】
- YYYY-MM-DD Mid-Sem Test + interview on the same day → concentrate prep the week before
- ...

【Completion candidates (yesterday's Today [x])】
- <task> → Recently Completed
- ...

Update dashboard.md with this?
```

Options:
- **Update as-is**
- **Exclude some / owner overrides execution order**
- **Cancel (don't touch dashboard)**

### Step 4: Update `dashboard.md`

Following the owner's approval, `Edit` `dashboard.md`:

1. Update the Today header to `## Today (TODAY day-of-week)`
2. Replace Today contents with the new (**numbered-order sorted**) draft
3. Remove promoted items from This Week; update its header to `## This Week (TODAY 〜 SATURDAY)`
4. Add yesterday's `[x]` items to Recently Completed under a `### YESTERDAY (day-of-week)` sub-header
5. Insert Step 1.5-approved new TODOs into the correct section
6. Keep Recently Completed entries older than 8 days (do **not** delete — owner reviews)
7. Update `**Last updated**` in the header

**Reconfirm prohibitions**:
- File deletion NG
- Deleting Recently Completed entries NG (owner reviews)
- Writing to other TODO files NG
- Notes read in Step 1.5 stay read-only

### Step 5: Completion report

- What was placed in Today (count + top 3 by execution order)
- What was moved to Recently Completed
- Count and titles of Step 1.5 new TODOs
- Two-week calendar warnings (heavy weeks, deadline collisions, interview clusters)
- Waiting for Response follow-ups needed
- Notable flags (e.g., "item overdue by 5 days is still open")

### Step 6: Write back to `AI Handoff.md`

**Purpose**: When the next company AI session starts, it should see immediately what this morning kickoff produced and what remains unfinished.

**Steps**:

1. Open `{{OWNER_NAME}}'s context vault/04_Context/AI Handoff.md` (Read then Edit)
2. Append a new entry to the **top** of the `# Log` section (keep existing entries below):

```markdown
### YYYY-MM-DD - Claude Code (morning kickoff)
**Did:** Ran /morning. Vault arrival protocol confirmed. Dashboard rollover: N items in Today, M moved to Recently Completed.
**Changed:** `{{OWNER_NAME}}'s context vault/06_Todo/dashboard.md` (Today + Recently Completed updated)
**Watch out for:** [heavy-week warning if any / conflicts to flag]
**Handed off:** [big carryovers, imminent replies-waiting, 1-2 items]
```

3. Keep the entry short (4-6 lines). Don't duplicate detail that already lives in `dashboard.md`
4. **No file deletion** (append only)
5. If `AI Handoff.md` doesn't exist or is empty, create it with this as the first entry

---

## Priority markers

- 🚨 Deadline-critical (today or overdue)
- 🔴 High (Due this week, or strategically important)
- 🟡 Normal
- 🟢 Low

Format: `- [ ] Task | Priority: high/normal/low | Order: N | Due: YYYY-MM-DD`

**Priority vs. Order**:
- **Priority** (🚨/🔴/🟡/🟢) = **task importance**. Determined by Due date and strategy, stable day-to-day.
- **Order** (1, 2, 3, ...) = **today's execution order**. Set by time-of-day, dependencies, energy allocation. Reset every morning.

Example: A `Priority: high` task might be `Order: 3` because other 🚨 items need to be finished first.

---

## Dashboard formatting rules

- **Absolute dates only** (avoid "today" / "tomorrow" labels — they rot)
- Each TODO lives in exactly one section (Today / This Week / Upcoming / Recently Completed)
- Avoid manual line breaks within paragraphs (preserve copy-paste convenience)
- `Order` is only for the Today section — This Week / Upcoming don't get it (order is set each morning)

---

## Edge cases

- **`.company/CLAUDE.md` unreadable**: Report to owner and proceed. Rely on project-level memory
- **`04_Context/_My Context.md` or `AI Handoff.md` missing/empty**: Fall back to project-level memory. Continue with dashboard update. Step 6 creates the file if needed
- **Yesterday's Today header is already today's date**: Another session already ran the rollover. Only propose deltas
- **Dashboard structure broken**: Suggest repair but don't rewrite silently. Confirm with owner
- **Google Calendar unavailable / 0 events**: Skip calendar, proceed with other sources
- **Owner picks "exclude some" in Step 3**: Apply exclusions and finalize (don't re-prompt — one round only)
- **Step 1.5 finds many notes**: Cap proposals at top 5. Report "N other candidates, review separately if needed"
- **Owner overrides Order**: Respect the owner's spec over the skill's heuristic
- **Sensitive implicit tasks** (private / internal / employer-scope): dashboard is personal-material only. Exclude scope-restricted tasks

---

## References

- Dashboard: `{{OWNER_NAME}}'s context vault/06_Todo/dashboard.md`
- Company structure: `.company/CLAUDE.md`
- Vault master index: `{{OWNER_NAME}}'s context vault/04_Context/_My Context.md`
- AI handoff log: `{{OWNER_NAME}}'s context vault/04_Context/AI Handoff.md`
- Academic schedule (if applicable): `{{OWNER_NAME}}'s context vault/05_Studies/{unit}/Schedule.md`
- Notes scan sources:
  - `.company/career-manager/notes/{self,research,advice,plan}/`
  - `.company/*/inbox/`
  - `{{OWNER_NAME}}'s context vault/00_Inbox/`
  - `{{OWNER_NAME}}'s context vault/01_Project/`
