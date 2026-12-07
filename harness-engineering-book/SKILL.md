---
name: harness-engineering-book
effort: high
description: >
  Use when writing, drafting, reviewing, or extending a chapter in the personal Harness Engineering
  book at C:\opt\learn\harness-engineering\notes\docs\book\ (built around the Learn Harness Engineering
  course and CMU 11-768). Triggers on: "write the harness chapter for X", "I finished harness topic
  B2", "I finished LHE lecture 5", "I finished project P03", "I finished CMU 11-768 assignment 1",
  "I just learned about agent loops / AGENTS.md / compaction / hooks / agent skills / sandboxing /
  feature lists / session handoffs / loop engineering / graph engineering / harness ablation /
  Meta-Harness", "add a harness chapter on X", "write the harness engineering book chapter for evals",
  any reference to a learning-path topic code (B1–B7, I1–I12, A1–A13, E1–E6) in the harness
  engineering project, or harness learning meant for the book ("explain compaction for the harness
  book"). Topic codes overlap with other book skills: use this one only when the harness project or
  its topics are clear.
---

# Harness Engineering Book: Chapter Writing

Write one synthesised chapter per learning-path topic in
`C:\opt\learn\harness-engineering\notes\docs\book\`. Each chapter combines **every source the user has
worked through** on that topic (LHE lectures and projects, CMU lectures and assignments, books, essays,
papers, current docs, and the user's own results) into one explanation that teaches toward the topic's
milestone.

Phase 3 of the `learning-path` skill invokes this skill. Read
`learning-path/references/phase3-book.md` for the full workflow. This file adds the chapter order,
invariants, toolkit and harness-specific standards.

**Every chapter covers the same three layers:**

- **Mechanism:** how it works, starting from first principles and including exactly what the model
  sees and what the harness does.
- **Built version:** a working file, hook, test or piece of code. Where it fits, show both the user's
  version (Build 1, the LHE knowledge-base app) and the builder's version (Build 2, `mini-harness`).
- **Evidence:** what it changed, with the cost and uncertainty, or a clear note that nothing has been
  measured yet. "No measurable difference" is a useful result.

**User and builder harnesses.** Say which one the chapter covers: the **user harness** around an
existing agent, the **builder harness** that turns a model into an agent, or both. The learning path
lists which topics cover each. Never credit a user's settings for something the agent already does.

---

## Chapter arc

There is one chapter per topic, numbered across all four levels. Files are named `ch<NN>-<slug>.md`.

**Don't copy the chapter list into other files.** `scripts/sync_book_index.py` creates
`docs/book/index.md` from `docs/learning-path.md`. Take each chapter's number and title from that index.

```bash
python scripts/sync_book_index.py     # regenerate; --check fails without writing
```

On 2026-11-29 the path had **38 topics**. The titles below are for orientation. If they differ from
the index, use the index:

| Level | Codes → chapters | Topics in order |
|---|---|---|
| Beginner | B1–B7 → 1–7 | what a harness is · agent loop · tools and ACI · repository as system of record · instruction files · permissions · initialization |
| Intermediate | I1–I12 → 8–19 | context budgets and caching · compaction · session continuity · scope and feature lists · feedback and guardrails · definition of done and end-to-end checks · hooks · skills · MCP · subagents · clean state · headless agents, CI and review |
| Advanced | A1–A13 → 20–32 | production harness anatomy · sandboxes · threat modelling · event logs and durable execution · SDKs and frameworks · generator–evaluator · observability · harness evaluation · ablation · cost and routing · loop engineering · parallel agents · graph engineering |
| Expert | E1–E6 → 33–38 | testing the harness · matching harnesses to models · automated optimisation · judging harness gains · team governance · software factories |

Numbering rules:

- **A written chapter's number never changes.** `sync_book_index.py` refuses to renumber one.
- Every chapter header **must** declare its topic on its own line:

  ```markdown
  > **Learning-path topic:** [The agent loop from scratch](../learning-path.md#b2-the-agent-loop-from-scratch)
  ```

  Use the topic **title** as the link text. The sync script reads the code from the anchor, and a
  chapter without this line is an error.
- **Never show a topic code (B2, I7, A9, …) in a chapter.** Codes are for the learning path. Write
  **"Chapter N"** instead, using the number from `docs/book/index.md`:
  - **Written chapter:** link to its file. When linking to a section, copy its `id="…"` from the built
    site instead of guessing it.
  - **Unwritten chapter:** link "Chapter N" to its learning-path topic, then switch to the file once
    the chapter is written.
  - Course labels ("LHE Lecture 5", "Project P03", "CMU Lecture 3", "Assignment 1 Part 2") and Mermaid
    node IDs are fine.

---

## Chapter invariants (no exceptions)

These set what each chapter must do, not how it's structured. Chapters can look very different and
still meet all six.

1. **Explain before you use.** Don't rely on a term, file, event, API, command, metric or mechanism
   until this chapter or an earlier one has named and explained it. **This is a book, not a notebook.**
   Start with `## What you should be able to do by the end`: 4–6 things the reader can check, based on
   the topic's **Milestone** ("force the harness to stop at four points and resume without repeating a
   test action"). **This list is the only fixed opening. Choose everything after it to suit the topic.**
2. **Cover all three layers:** mechanism, built version and evidence.
3. **Teach toward the milestone.** By the end, the reader should be able to do exactly what it says.
4. **Use current code that runs.** Use Python 3.12+ with `uv` for builder-harness labs, and Node.js for
   the LHE app. Pin versions. Say which commands need Git Bash, WSL, macOS or Linux. If you haven't run
   something, say so.
5. **Put every callout in the chapter body in a Material admonition**, never a `>` blockquote.
6. **End by pointing forward.** Name the next chapter by number and title (never topic code), and say
   what it builds on.

---

## Chapter shapes (choose one; there is no default)

| Shape | Use it when | Arc |
|---|---|---|
| **Problem-first** | the reader has probably seen the failure: a false "done", lost context, an agent that does too much | the failure, reproduced → cause → mechanism → fix → result |
| **Orientation-first** | the reader hasn't built anything yet and has no problem to solve | the whole system → each part → limits |
| **Mechanism-first** | the idea itself matters most: the loop, compaction, event logs, durable execution | basic model → code → what can go wrong → real harnesses |
| **Surface-first** | there's an API or file format to learn: hooks, skills, MCP, SDKs | smallest example → behaviour and edge cases → mistakes |
| **Decision-first** | the main question is which option to choose: subagents, models, frameworks, parallel work, loop or graph | the decision → criteria → options → evidence → when to change your mind |
| **Evidence-first** | studies disagree or claims need testing: instruction files, ablation, automated optimisation | the claim → how each study tested it → what they found → your test → conclusion |

A "problem this solves" section is optional. Don't invent a problem the reader hasn't had, especially
in an orientation chapter.

---

## Toolkit (use what the topic needs)

- A real failure and the part of the transcript where it happened
- A clear explanation of the mechanism, including the exact messages or hook data
- Before-and-after diffs of instruction files, settings, hooks or harness code
- User and builder versions shown side by side
- Mermaid diagrams of loops, event flows, trust boundaries, session states, worktrees or graphs
- Tables of events, permissions, failure modes or recovery points
- An annotated run that shows where it first went wrong
- Results with success, uncertainty, tokens, cost and time
- Ablation tables, including changes that made no difference or made things worse
- Comparisons of production harnesses, with links to fixed commits
- Edge cases, performance notes and common mistakes, including what each mistake looks like in a trace
- A `## Lab` based on the milestone that includes breaking something on purpose
- Exercises, a summary and references

---

## Standards

### Code and labs

- **Show the basic version before a framework.** Use the provider's SDK in `mini-harness` first, then
  show the Claude Agent SDK, OpenAI Agents SDK, Strands, Deep Agents or LangGraph version, clearly
  labelled.
- **Set the model once per lab:** `MODEL = "claude-sonnet-5-5"` (use `"claude-haiku-5-5"` for cheaper
  loops or `"claude-opus-5-5"` for the hardest reasoning). Check model IDs before writing. Don't use
  retired models or repeat the ID throughout the code.
- **Every loop needs limits** on steps, tokens or cost, and time, and must handle tool errors. Loops
  that run unattended also need a no-progress check, a lock, an off switch and a rule for when to ask
  for help.
- **Limit tool output,** and tell the model when output has been shortened and how to get the rest.
- **Keep secrets out of prompts, traces, sandboxes and git.** Load keys from a gitignored `.env` file
  in the harness process, not in the sandbox.
- **Run model-written commands in a sandbox.** Before Chapter 21 covers sandboxes, use a throwaway
  container with no credentials. A git worktree is not a security boundary.
- Put runnable labs in `labs/ch<NN>-<slug>/`, each with its own `pyproject.toml` or `package.json`. Show
  the important parts in the chapter and link to the folder.
- **Don't include CMU or Stanford assignment solutions.** Explain the idea with new code, or refer to
  the user's own work without publishing the solution.

### Security examples

Security chapters are for defence. Run every test in an isolated environment the user controls, with
harmless actions and dummy secrets. Pair each attack with a defence and a test. Report how the defence
affects **normal tasks** as well as attacks. Don't write attacks for use against real systems, and
don't rely on a prompt as the only defence.

### Evidence

- **Only say "measured" about results from the user's own runs.** Include the model, harness version or
  commit, agent version, date, number of tasks and runs, limits, cost and environment. For example (a
  format sample, not a result):
  `claude-sonnet-5-5 · mini-harness @ <commit> · <date> · 12 tasks × 3 runs · <limits> · <total cost> · Docker`
- **Never invent results.** If a test hasn't been run, include the test plan and write "not measured
  yet" in place of the result.
- Report uncertainty and cost with success rates. Compare the same tasks before and after a change.
  Don't treat repeated runs of one task as separate tasks.
- **Test the whole setup: the model, harness and environment together.** When claiming that a harness
  change helped, keep everything else the same and match the total budget. Include extra attempts, the
  evaluator and any optimisation cost.
- **Keep held-out tasks separate.** Don't use them to make changes, let the agent see them, or let it
  edit the graders. Record each time they're used.
- **Say where outside results come from.** Label them as a paper's claim, a company's own report or an
  independent replication. Include the version of any preprint.
- If you only read a paper's abstract, say so. Read the methods and results before explaining them.
- Don't average studies that used different agents, tasks or measures. Explain how they differ.

### Production harnesses

Label each claim about a real harness as **official docs**, **source code** (with a fixed commit) or
**independent research**. Don't describe hidden behaviour as fact, and don't use leaked code or prompts
as a source. Include the date and version, because these products change quickly.

### Known traps

Put newly verified facts in `docs/research-cache/version-facts.md`. These traps were current on
2026-11-29:

| Fact | What to watch for |
|---|---|
| **LHE apps P01–P06 have no tests** | `vitest run` fails by default when it finds no test files. Add tests before relying on `npm run test`. |
| **P06's `benchmark.sh` never runs the app or an agent** | Its score says nothing about the harness. Use hidden tests that run the real app. |
| **P05's scores (1.6, 3.3 and 4.9)** | Treat them as examples. The project page shows no repeated runs. |
| **P07 and P08 have no code** | Start P07 from the user's P06 result, and P08 from P07. The P07 code link returns 404. |
| **P04 is paired with L07–L08 on its page** | The learning path uses it for feedback and observability instead. |
| **Instruction-file studies disagree** | Explain their different measures. For 2602.11988, cite v3, because v1 made a stronger claim. LHE Lecture 4's advice is not settled. |
| **Claims about automated harness optimisation** | Discuss Meta-Harness and AHE alongside 2607.12227, 2610.27889 and 2605.30621. Include the good results for long games in 2607.12227. |
| **MCP 2026-07-28 is the current spec** | Don't teach the old `initialize` handshake or session header as current. BAAS uses version 1 of the SDK. |
| **The OpenTelemetry GenAI conventions moved** | Use `open-telemetry/semantic-conventions-genai`. The old page still loads, but it's no longer maintained. |
| **Pi moved** | Use `earendil-works/pi`, `docs.pi.dev` and `@earendil-works/pi-coding-agent`. |
| **Other docs moved** | Codex → `learn.chatgpt.com/docs`; Harbor → `docs.harborframework.com`; Anthropic `/engineering/` → `/research/`. |
| **CMU L15 has no recording** | `87DyyMV0kCY` is a Black Hat talk from its references. |
| **HE isn't finished** | Only Ch 1–3 were listed as available. Don't cite a later chapter's text unless the user has read it. |
| **CODX chapter numbers stop at 18** | Cite later chapters by title unless you can confirm the number. |
| **SWEG (2020) predates coding agents** | Cite it for engineering practices, not agent behaviour. |
| **A working link can still be wrong** | Check the page title and content as well as the status code. |

---

## Current versions (checked 2026-11-29)

| Component | Version |
|---|---|
| Claude Code / Codex / Pi | 2.1.332 / 0.172.0 / 1.7.0 |
| claude-agent-sdk / openai-agents | 0.2.189 / 0.26.0 |
| strands-agents / deepagents / langgraph | 1.68.0 / 0.7.43 / 1.2.24 |
| anthropic / openai | 2.14.0 / 3.60.0 |
| mcp (Python SDK) | 2.3.0 |
| harbor / inspect-ai / mini-swe-agent | 0.27.0 / 0.3.292 / 2.4.6 |
| opentelemetry-sdk / @playwright/test | 1.45.2 / 1.65.1 |

Check versions again before writing anything that depends on them, using
`https://pypi.org/pypi/<pkg>/json` or the npm registry. Don't send personal details in requests.

---

## Key patterns

1. **Find the cause before changing the harness.** Start with the trace, and identify which part
   failed.
2. **Guide the agent before it acts, then check the result.** Use fixed checks wherever they work, and
   model judgement for what they can't cover.
3. **Enforce important rules in code.** Use permissions, hooks, checks or a sandbox, because the model
   can ignore instructions. Know how each one can be bypassed.
4. **Keep important state outside the conversation.** A fresh session should be able to continue from
   files or the event log.
5. **Finish with evidence.** Limit work in progress, and have something other than the agent doing the
   work decide when it's done.
6. **Treat context as a budget.** Load details when needed, keep the start of the prompt stable, and
   check what compaction loses.
7. **Plan for failure.** Set limits, make recovery safe and avoid repeating actions.
8. **Test, simplify and test again.** Each component needs to earn its cost, and may stop doing so when
   the model changes.

---

## Prose style (avoid-ai-tells)

Write the chapter's prose following the `avoid-ai-tells` skill (`~/.claude/skills/avoid-ai-tells/SKILL.md`, especially "Book chapters and technical writing"). That means: no "In this chapter we'll delve into…" openers, no "powerful/robust/crucial" claims about the technology without showing what it does, no section endings that restate importance, and Summary takeaways a reader can act on or check. This skill's structure, callout, code, version and punctuation rules take precedence where the two differ. Before finishing, reread the chapter once for these tells. For a long chapter, `python ~/.claude/skills/avoid-ai-tells/scripts/scan_tells.py <chapter.md>` maps candidate phrases (it skips code blocks); judge each hit in context.

---

## Anti-patterns to never write

- Blaming or crediting the model or harness when the test can't separate them
- Claiming an improvement from a single run, or leaving out cost, uncertainty or the test setup
- Giving one harness extra attempts without counting them
- Using held-out tasks for tuning, or letting an agent edit its own tests or graders
- Treating an agent's "done", an untested model judge or a passing placeholder script as proof
- Presenting vendor results as independent evidence, or preprints as settled fact
- Claiming every `AGENTS.md` helps, or that none do
- Adding rules after every failure without removing any
- Running unattended loops without limits, an off switch and human approval for risky actions
- Retrying actions that affect other systems without checking whether they already happened
- Calling prompts, permission rules, worktrees or containers complete protection
- Mounting the Docker socket or passing API keys into an agent's sandbox
- Using a framework to hide the mechanism the chapter is teaching
- Recommending more agents or a graph without comparing them with a simpler option
- Including assignment solutions, secrets, leaked prompts or long quotes
- Leaving a `>` blockquote in the chapter body

---

## Callout formatting (mandatory)

In the chapter **body**, every note, definition, aside, tip, warning and version note must be a
Material admonition:

```markdown
!!! note "Title"
    Body indented four spaces.
```

Choose the type by how the reader should use it: `warning` for something likely to cause problems,
`danger` for security risks or errors that are easy to miss, `info` for clarification, `tip` for a
useful technique and `note` for extra context. Use `>` only in the chapter header, for the source,
summary, see-also and learning-path topic lines. Change any `>` in the body to an admonition as soon
as you see it. Never put an admonition inside a list item.

---

## After writing a chapter

1. Run `python scripts/sync_book_index.py`. Don't edit `docs/book/index.md` by hand.
2. In `docs/learning-path.md`, change the topic's `⬜` to `✅`.
3. Add the chapter under `Book` in `zensical.toml`.
4. Add new terms to `docs/reference/glossary.md`, with links to the chapter.
5. Add newly checked facts to `docs/research-cache/version-facts.md`.
6. Do the Phase 3 coverage check in `learning-path/references/phase3-book.md`, Step 5c. Check for
   missing content as well as incorrect claims.
7. Run Phase 5 of the `learning-path` skill to update the path.
8. Run `.venv\Scripts\python -m zensical build`, then `.venv\Scripts\python scripts/check_links.py site`.
