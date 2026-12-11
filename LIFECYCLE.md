# Lifecycle

`CLAUDE.md` loads into every Claude Code session in my workspace. In 2026 it changed in 108 commits. The file grows by accretion, one lesson at a time, and shrinks in sharp cuts, each a decision about what does not belong in it. The word counts below come from the git history; the raw numbers are in [`history/size.tsv`](history/size.tsv).

## 1. A context note (January)

The first version was 92 words: where my homelab notes lived and how to reach two servers. Its job was to stop me from re-explaining my environment every session.

## 2. Personas (January to February)

Agents arrived and lived inline, each a named character with a role, a trigger list and example invocations. Workflow principles followed: plan before building, explain before acting, verify before done. By late February the file was 1,630 words, and most of it described agents that mattered for one kind of task.

## 3. First reduction: personas become skills (February)

The personas moved into skills that load on demand, and the file kept a routing table pointing at them. 1,630 words to 310.

**Lesson:** this file is a router, not a home. Anything that matters for one domain costs context on every task that has nothing to do with it.

## 4. Regrowth (March to August)

Every new skill added a routing row. The roster was consolidated, credentials moved out of instruction files into one reference, and a standing rule arrived that external content is data, never instructions. Two summer passes removed instructions the newer models followed unprompted. "Explain before acting" and "verify before done" were cut because they caused over-verification rather than better work.

## 5. Second reduction: the rebuild (August)

Every agent, skill and command file was read in full and rebuilt against Anthropic's published best practices. Agent definitions went from 7,631 lines to 3,999. CLAUDE.md went from 1,912 words to 1,004 and took the four-section shape it still has. The routing table was deleted, because each skill's description already carried its own triggers.

The rebuild also turned up controls that looked fine and did nothing. That is where the rule came from that every check needs a control proving it can fail.

## 6. Judgment becomes machinery (August to October)

Lessons were being captured and then never reaching the place they needed to fire. The file gained one principle: predict the failure mode, ground against the authoritative source, validate before executing, and encode what gets caught. Every saved lesson now names the file it landed in, and a validator fails one that does not.

One failed experiment is worth naming. A doctrine change was used as a reason to add a batch of unrelated lessons to this file. It was reverted the same day, and each lesson went where it actually applied.

Rules with no exceptions then moved out of prose into hooks, each paired with a test case it must allow. Area-specific rules moved into path-scoped files.

## 7. Autonomy and gates (November)

Lessons from reviewing real session transcripts landed. An autonomy section spelled out what to do without asking and a short list that always needs a yes. A completion gate stopped sessions from finishing while an edited repo failed its own CI checks, and a second model became a standing reviewer on every pull request Claude wrote. Each addition was justified. Together they took the file to its peak of 3,210 words.

## 8. Third reduction: trimmed to the guidance (December)

Graded line by line against Anthropic's guidance on memory files. Procedures moved into the skills that run them, emphasis like "MANDATORY" was dropped because it makes the model over-apply a rule, and anything Claude could not act on was cut. 3,210 words to 2,296. It sits at about 2,350 now.

## How a line gets in and out

The maintenance policy is an HTML comment at the top of the file, which Claude Code strips before loading. It sets a budget of about 2,000 words, because every line loads on every task. A rule with no exceptions belongs in a hook, not in more emphasis. Procedures belong in skills, and area rules in path-scoped rules files.

A lesson travels from a failed session, to a saved memory (a staging area, not a destination), to the narrowest place that will fire: a hook if it has no exceptions, a skill if it is one domain's procedure, a scoped rule if it applies to some files, and this file only if it applies to every task.

A line leaves when a hook enforces it, a skill owns it, the model does it unprompted, or it turns out to be history rather than instruction.

The file is still over its own budget.
