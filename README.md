# Kaggle Companion

A thin plugin configuration for [Kaggle's official MCP server](https://www.kaggle.com/mcp). No duplicated Kaggle API implementation, relay, or hosted credentials.

- [Installation and compatibility](https://cheeseonamonkey.github.io/kaggle-companion/)
- MCP transport: Streamable HTTP
- Endpoint: `https://www.kaggle.com/mcp`

## Setup

On an eligible ChatGPT web account, open Plugins → Add custom MCP server and enter the endpoint. Complete provider authentication if prompted. A client supporting bearer authentication may instead configure a token from [Kaggle settings](https://www.kaggle.com/settings) in its secure credential store. Do not commit or paste tokens into chat.

For ZIP-based plugin clients, download the plugin archive from Releases.

## Compatibility

GitHub Pages serves only this installation guide. Kaggle runs the MCP server itself. ChatGPT currently documents imported MCP plugins as potentially desktop-only, even for remote HTTPS servers, and direct custom MCP registration as web-only with account/plan restrictions. Hosting the files here does not change those restrictions.

The unauthenticated browser CORS preflight to Kaggle's MCP endpoint returned HTTP 405 (POST only), so a static in-browser MCP client is not implemented. No authenticated connection or native Android invocation has been verified.

[ChatGPT custom MCP availability](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) · [Desktop-only import behavior](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github)

Unofficial community integration; not affiliated with Kaggle or OpenAI.
