# Static Agent Tools

Small, portable, skills-only plugins. No MCP server, API credentials, persistent backend, or mandatory local runtime.

| Plugin | Purpose |
| --- | --- |
| Heavy Reasoning | Adapt analytical effort to complexity; compare meaningful alternatives, refine, verify. No parameters. |
| ASG | Reason about source relationships, symbols, calls and dependencies. |
| Code Cleanup | Reuse, consolidate, simplify and refactor existing code. |

Download the independent ZIPs from [the GitHub Pages catalog](https://cheeseonamonkey.github.io/static-agent-tools/) or the latest release. Import a ZIP into a supported plugin client.

ASG and Code Cleanup support JavaScript, Python, C# and Nim. Their optional shared script uses Tree-sitter to extract syntactic relationships and structural duplicate candidates; it is not a full semantic resolver. Both work as instructions without executing the script.

Heavy Reasoning is a skill, not a model setting, inference harness, or guaranteed increase in internal reasoning tokens. ChatGPT plugin import, invocation and code execution remain subject to host support.

## Build and verify

```sh
python3 build.py
python3 -m pip install tree-sitter-language-pack==0.13.0
python3 -m unittest discover -s tests -v
```

The build bundles the same canonical analysis script into both relevant ZIPs. No separate copies are maintained.

The original Kaggle Companion remains available in repository history and its original release.
