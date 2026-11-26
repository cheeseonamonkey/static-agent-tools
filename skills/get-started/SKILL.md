---
name: get-started
description: Connect to Kaggle's official MCP server and discover datasets, competitions, notebooks and accelerator quota.
---

# Kaggle Companion

Connect directly to the official Kaggle MCP endpoint at https://www.kaggle.com/mcp (Streamable HTTP). Use discovered tool schemas, not assumed tool names.

Start with read-only searches. Account-specific operations require authentication. Complete OAuth through the client's supported authorization flow, or configure a Kaggle API token in the client's secure credential settings if bearer authentication is supported. Never request a token in chat or put it into source files.

Example requests:
- Search Kaggle datasets for house prices.
- Find beginner-friendly Kaggle competitions.
- Check my Kaggle GPU quota.

Do not submit entries, upload files, launch notebooks or consume accelerator quota without an explicit request. Report authentication or tool availability failures accurately.

Imported MCP plugins may be desktop-only. On eligible ChatGPT accounts, register the endpoint directly as a custom MCP server on the web; native mobile access is not guaranteed.
