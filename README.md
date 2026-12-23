# claude-code-crash-course

A practice repo for learning [Claude Code](https://code.claude.com/docs), Anthropic's command-line coding agent.

## Projects

Each project lives on its own branch. Open a branch to see its code.

| Branch | What it does |
|---|---|
| [`project/custom-commands`](https://github.com/agusgnwn96/claude-code-crash-course/tree/project/custom-commands) | Custom slash commands as skills: `/dad-joke` and `/commit-code` |
| [`project/hooks-notification`](https://github.com/agusgnwn96/claude-code-crash-course/tree/project/hooks-notification) | Uses a Claude Code Stop hook to play a sound each time Claude finishes a reply |
| [`project/mcp`](https://github.com/agusgnwn96/claude-code-crash-course/tree/project/mcp) | Connects the Context7 MCP server and uses `CLAUDE.md` to make Claude look up LangGraph docs instead of answering from memory |
| [`project/context-engineering-mcp`](https://github.com/agusgnwn96/claude-code-crash-course/tree/project/context-engineering-mcp) | Shows how MCP tool descriptions use up the context window: a deliberately verbose FastMCP server next to a lean `mcp-server-fetch` config |

## Requirements

- Python 3.11 or later
- [uv](https://docs.astral.sh/uv/)
- Claude Code
