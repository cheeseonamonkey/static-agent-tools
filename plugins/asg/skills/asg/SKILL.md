---
name: asg
description: Use for structural reasoning about JavaScript, Python, C sharp and Nim code, including relationships between symbols, calls and dependencies.
---

# ASG

Build a small abstract semantic graph of the relevant source. Start with actual files; follow definitions, containment, imports, calls and dependencies rather than reasoning from names alone.

Use the graph to trace behavior, understand architecture, identify affected callers and explain change impact. Keep the working graph proportional to the question. Inspect source before asserting a relationship. Mark unresolved references and distinguish syntactic call candidates from resolved semantic edges.

Optionally run the bundled read-only script: `python scripts/code_graph.py PATH` (relative to this skill directory). It uses Python and tree-sitter-language-pack==0.13.0. If the runtime permits, install that dependency; if unavailable, inspect source directly and build a small graph manually. Never execute the analyzed code. Report parse errors and unresolved binding.
