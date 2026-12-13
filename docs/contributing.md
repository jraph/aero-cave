# Contributor coordination

The working agreement in [AGENTS.md](../AGENTS.md) governs all contributors. GitHub is the only shared task coordination record. No particular agent or execution environment owns a role.

## Roles

| Role | Responsibility |
|---|---|
| Owner | Scope decisions, competing claims, approval, merge and closure |
| Knowledge lead | Source inspection, canonical units, syllabus mapping and scoped recall |
| Implementation lead | Repository edits, build, generated artifacts, PWA and tests |
| Assurance reviewer | Independent source comparison, applicability, semantic coverage and traceability |
| Validation reviewer | Independent regression, numerical evidence, CI and release/offline review |

One lead owns implementation of a claimed scope at a time. A contributor can serve multiple roles; self-check is not independent review. Assign independent review to a different contributor when required by the owner or risk. Do not imply independence merely because a role changes.

## Task lifecycle

1. At session start, reconcile current main, issue status/claims, dependencies and open/merged PRs. Read the latest owner decisions and relevant repository skills. Report unavailable tools or sources.
2. Claim an issue once, stating lead role, branch, scope and blockers. Use a separate worktree when local Git is available (e.g. `git worktree add ../aero-cave-40 -b 40-contributor-coordination origin/main`). For an existing branch, use that branch instead of creating a competing one. For an agreed batch, choose a primary issue and link secondary issues.
3. Check overlap before modifying source files, especially shared syllabus, ontology, generated index and worker. Coordinate integration on the primary issue; never overwrite unmerged work. Regenerate shared outputs from the integrated source, not by manually merging generated data.
4. Verify the claimed scope and record actual results. If a contributor cannot clone, build or run checks, mark them pending and transfer the next action to a contributor with those capabilities. Remote edits are not a substitute for a verified build.
5. Hand off on the primary issue when the next action changes hands. Record PR-specific findings on the PR. A batch can finish without completing its parent issue. Do not mark the whole issue In review before its acceptance criteria are met.
6. Owner merges and closes. Use plain issue references in PR descriptions, not closing keywords. Reconcile owner actions at the next session.

Use native issue status if available; otherwise record Open / In progress / Blocked / In review explicitly in the claim or handoff comment. Avoid creating parallel status systems. A blocked task remains open with the dependency and next action recorded.

## Handoff template

```markdown
**#<issue> — <scope>** · <PR or commit link>
- Delivered and decided: <changes and decisions>
- Verified: <checks, evidence, source editions and results>
- Remaining: <gaps, blockers, unresolved decisions>
- Next action: <role> — <specific action>
```

For lead transfers, add the new role and branch to the claim. Do not post routine progress comments that repeat commit history.

## Evidence discipline

- **Verified:** identify the exact source/edition, section, reviewed scope and test result where relevant.
- **Inferred:** distinguish derivations, editorial mappings, mathematical approximations and hypotheses from direct authority.
- **Unverified:** identify missing evidence, currency or aircraft/operator context; retain provisional markers until resolved.
- Coverage status C/P/M describes mapping coverage, not source verification. CI success establishes only the checks actually performed. Actual aircraft authorization and current operational applicability are separate.
- Keep source evidence in CONTENT_REVIEW.md and linked review reports, not a duplicate backlog. Link official sources; do not publish private or unlicensed materials. A contributor without access to a source must not claim to have inspected it.
- Preserve bilingual language pattern, stable unit IDs, canonical knowledge and recall, and source-to-generated-output consistency. Follow the existing authoring skills.
- Do not disclose identities of automated contributors in public history or add automated attribution. Preserve human attribution.

## Shared records

| Record | Purpose |
|---|---|
| [Roadmap #35](https://github.com/jraph/aero-cave/issues/35) | Phases, dependencies and exit criteria |
| GitHub issues | Scope, claims, decisions, status, handoffs |
| Pull requests | Implementation diff, checks and review findings |
| [CONTENT_REVIEW.md](../CONTENT_REVIEW.md) | Material source and content verification register |
| Review documents in docs/ | Detailed evidence and residual risk |
| .agents/skills/ | Domain-specific authoring and maintenance instructions |
| .collab/ (ignored) | Local personal scratch notes only |

No new agent registry, task database, tracked scratch notes or orchestration runtime is required.
