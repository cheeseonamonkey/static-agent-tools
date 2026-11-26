---
name: code-cleanup
description: Use for refactoring, abstraction, consolidation and maintainability improvements, especially in JavaScript, Python, C sharp and Nim.
---

# Code Cleanup

Understand existing code, callers, project conventions and tests before proposing changes.

- Find duplicate responsibilities, unnecessary indirection, tight coupling, overly complex functions and architectural drift.
- Prefer reuse, consolidation, composition and cohesive extraction. Abstract only when a meaningful shared responsibility exists. Avoid speculative frameworks and parallel implementations.
- Choose the smallest coherent change that improves maintainability while preserving observable behavior. Separate intentional behavior changes.
- Review callers, contracts, failure paths and edge cases; run relevant tests when available. Recheck the final diff for drift, accidental complexity and regressions.

If edits were not requested, prioritize concrete recommendations. If editing, report what changed, what was tested and remaining risks.

Optional: `python scripts/code_graph.py PATH --cleanup` (relative to this skill directory) identifies structural duplicate candidates and syntactic branch counts. Requires Python and tree-sitter-language-pack==0.13.0; use direct source inspection if unavailable. Metrics are evidence, not instructions to rewrite. Never execute analyzed source.
