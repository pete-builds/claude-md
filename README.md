# CLAUDE.md: A Governed Agentic Engineering Harness

**11 months of practical use | 108 commits | ~60 skills and commands | 3 major architectural reductions**

## The Objective

Build an environment where AI agents can perform increasingly complex engineering work with progressively less human supervision, while maintaining security, reliability, accountability, and maintainability.

**The intelligence comes from the model. The reliability must come from the engineering around it.**

**Prove it, don't trust it.**

## Why I'm Sharing This

Much of the conversation around agentic AI focuses on model intelligence, coding capability, and autonomy.

I wanted to document another aspect: what happens when you engineer the environment in which those models operate.

This repository is not a universal template, a prompt collection, or a finished agent framework. It is a snapshot of a working system shaped by hundreds of engineering decisions and continuous practical use.

The commit history is as important as the resulting file. It documents the experimentation, failures, simplification, and architectural changes that produced it.

## How I Got Here

On January 21, 2026, I created a 92-word file that told Claude where to find my homelab documentation and how to connect to two servers.

Today, that file is the governance layer for an agentic engineering environment spanning software development, infrastructure management, security, automation, open-source projects, and production deployments.

My professional background is in systems engineering. I approached AI agents the same way I approach any technical system: establish boundaries, observe behavior, identify failure modes, implement controls, and continuously improve reliability.

Every failure, false assumption, unnecessary intervention, and operational limitation presented an opportunity to improve the system. Sometimes that meant adding an instruction. Sometimes it meant removing one. Increasingly, it meant replacing instructions with executable controls.

What began as a simple context file evolved into a governed agentic engineering harness.

## The Evolution

![CLAUDE.md word count at each commit](history/size.svg)

| Metric | Result |
|---|---:|
| Original instruction file | 92 words |
| Commits to CLAUDE.md | 108 |
| Peak instruction size | 3,210 words |
| Current instruction size | ~2,350 words |
| Major architectural reductions | 3 |
| Specialized skills and commands | ~60 |
| Agent definition lines before rebuild | 7,631 |
| Agent definition lines after rebuild | 3,999 |

The growth represents accumulated operational knowledge. The reductions represent learning what the model no longer needs, what belongs elsewhere, and what should be enforced rather than instructed.

As models improved, some instructions became unnecessary. Other instructions were found to be redundant or counterproductive. Entire approaches were reconsidered and rebuilt.

The full history, including failed experiments and architectural decisions, is documented in [LIFECYCLE.md](LIFECYCLE.md).

## How It Was Built

I did not design this architecture on a whiteboard in January.

Much of it emerged through daily use, experimentation, and exposure to new approaches to agentic engineering. When Anthropic engineers published best practices, I would bring that guidance into Claude and ask it to evaluate and improve my existing environment. When I encountered operational failures, I would work with Claude to identify the cause and develop lasting controls.

Over 108 commits and nearly eleven months, this became an iterative process of using AI to improve the environment in which AI operates.

The commit history documents that process: periods of organic growth interrupted by deliberate architectural reviews, significant reductions in complexity, and a gradual transition from natural-language instructions to deterministic engineering controls.

I find the resulting architecture particularly interesting because it was not the original objective. It emerged from the process of trying to make autonomous AI agents more useful, reliable, and accountable in everyday engineering work.

## What Emerged From This Process

Most `CLAUDE.md` files describe how an AI agent should work within a codebase. This one describes how agents should operate within an entire technical ecosystem.

Through repeated use and refinement, the environment developed several core capabilities.

### Governed Autonomy

Agents can independently perform routine engineering operations, including code reviews, releases, deployments, maintenance, and remediation.

Explicit authorization boundaries determine what agents can do independently, what requires human approval, and what is prohibited.

The objective is to concentrate human involvement around consequential decisions rather than routine execution.

### Deterministic Policy Enforcement

Critical instructions have progressively moved from natural language into executable hooks, validators, permissions, and CI/CD gates.

Where a rule has no exceptions, the environment should enforce it rather than depend on the model remembering it.

### Evidence-Based Verification

Agents are required to demonstrate that their work succeeded rather than simply report that it succeeded.

Verification is graduated according to operational risk, ranging from direct evidence to validated controls and independent evaluation.

A clean report and a broken verification mechanism can look identical. The environment accounts for that distinction.

### Continuous Learning

Operational failures become persistent engineering improvements.

Lessons are captured, evaluated, and translated into regression tests, hooks, scoped rules, skills, or architectural changes.

Memory serves as a staging area for operational knowledge. The objective is to convert that knowledge into mechanisms that prevent recurrence.

### Independent Assurance

AI-generated code is held to a higher verification standard because I cannot reasonably inspect every line produced by autonomous agents.

Independent code review, cross-model review, automated testing, security scanning, and completion gates provide layers of assurance beyond the judgment of the agent that performed the work.

### Specialized Orchestration

Approximately 60 skills and commands provide domain-specific capabilities without loading every procedure into every session.

Delegation is intentional rather than automatic. Additional agents are used where independence, specialization, or parallel investigation provides sufficient value to justify the overhead.

### Security and Trust Boundaries

The environment maintains separation between professional, business, and personal infrastructure.

Credential isolation, authorization boundaries, external content handling, and sensitive operations are treated as engineering concerns rather than conversational preferences.

### Operational Continuity

Work spans multiple machines, repositories, sessions, and models.

Persistent memory, version-controlled plans, synchronization procedures, and resumable workflows allow work to survive interrupted sessions and changes in execution environment.

### Context and Cost Optimization

Every instruction has an operational cost.

The environment is continuously refined to reduce unnecessary context consumption, excessive verification, redundant delegation, and procedural complexity.

The goal is not maximum agent activity. It is effective, reliable execution.

## The Architecture

The CLAUDE.md is the entry point to a larger, layered system.

![How a task moves through the harness: route, authorize, act, verify, gate, report, with caught failures fed back as new controls](diagrams/harness-flow.svg)

| Layer | Purpose |
|---|---|
| Governance | Policies, authorization, and operational boundaries |
| Context | Environmental and organizational knowledge |
| Orchestration | Skills, specialized agents, and workflow routing |
| Enforcement | Hooks, permissions, and deterministic validators |
| Execution | MCP, Git, infrastructure, automation, and CI/CD |
| Assurance | Testing, independent review, and verification |
| Learning | Persistent memory and conversion of failures into controls |
| Continuity | Cross-machine synchronization and session recovery |

Each layer has a distinct responsibility. The architecture reduces dependence on the model's ability to consistently follow an increasingly complex set of instructions.

## Judgment Becomes Machinery

The central engineering principle that emerged from this experience is simple: correcting a mistake is not enough.

![Judgment becomes machinery: failure, cause, correction, durable control, validation, prevention, and back again](diagrams/judgment-loop.svg)

A fix without a regression check is a repair, not a lasting improvement.

The same principle applies to the agent environment itself. When an instruction fails, an authorization boundary is unclear, or a verification mechanism produces misleading results, the harness must improve.

Over time, the objective is to reduce reliance on probabilistic model behavior by increasing deterministic engineering controls.

## From Prompt Engineering to Agent Governance

My approach to agentic AI evolved through five overlapping disciplines.

| Discipline | Focus |
|---|---|
| Prompt engineering | Communicating effectively with the model |
| Context engineering | Managing what the model knows |
| Workflow engineering | Establishing repeatable operational procedures |
| Harness engineering | Constraining, verifying, and improving agent behavior |
| Agent governance | Defining authority, accountability, and operational boundaries |

I am not training custom models or modifying Claude itself. I am using stock models and engineering the environment around them.

Models will continue to improve. Some instructions will become obsolete. New capabilities will eliminate existing workarounds.

The accumulated engineering knowledge, governance principles, and verification mechanisms should remain valuable across those transitions.

## Repository Contents

- [CLAUDE.md](CLAUDE.md): The sanitized operational instruction file.
- [LIFECYCLE.md](LIFECYCLE.md): The documented evolution of the environment.
- [History](history/): Historical measurements of the instruction file.
- [Diagrams](diagrams/): The harness flow and the judgment-becomes-machinery loop.

Sensitive and environment-specific information has been removed. The underlying skills, hooks, validators, and infrastructure remain in my private workspace.

## What's Next

The next stage is empirical measurement of the harness itself: reliability, escaped defects, human intervention rates, verification effectiveness, deployment success, and computational cost.

The goal is to establish which controls produce measurable improvements and which introduce unnecessary complexity.

This remains an ongoing engineering experiment.

## License

MIT. Take whatever is useful.
