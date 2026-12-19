# Hub plugins and how each is reviewed (shared)

NTL Agent Plugin Hub holds three kinds of plugin (skill, subagent, MCP), grouped into kits. Each kind can do more harm than the one above it, so each needs more care before it is published. Every upload is scanned (secrets and listed client names block it; risky commands are flagged) and is published at once under the uploader's name; an admin gives a version the blue tick after checking it.

| Kind | Upload | Runs where | Can do | Who checks it for the tick |
|---|---|---|---|---|
| Skill | a folder with `SKILL.md` (+ `ntl.json`) | the user's agent | what the user's agent can already do | a hub admin |
| Subagent (Claude only) | one `<name>.md` with front matter | the user's agent, own context | same as a skill, plus its own tool list | a hub admin; check `tools:` is as narrow as the task |
| MCP entry | `server.json` + `README.md` | connects the user's agent to a server that already runs | read or change data in that system, as the user | admin + the owner of that system |

The hub never runs MCP servers: an MCP plugin only says how to connect (`remotes`) or how to start a published package locally (`packages`: npm, PyPI, Docker), and the README explains sign-in and what the tools do.

## Rules for every plugin

- No client data, personal data or credentials. Secret values (API keys, tokens) are declared as inputs (`isSecret: true` in `server.json`); the user types them at install time and the hub never stores them.
- Least privilege: read-only tools first; a tool that writes, sends or deletes says so in the README and asks the user to confirm in the agent.
- A server without sign-in is reachable by anyone who can reach its URL: only read-only tools over data every employee may see. Per-person, sensitive or NDA data, and any tool that writes, need Microsoft 365 sign-in on the server.
- The uploader owns the plugin: only the owner (or an admin) sends new versions. Others upload their own copy, under their own name.

## Subagent file

```markdown
---
name: <name>
description: <when Claude should hand work to this agent, with trigger phrases in English and Vietnamese>
tools: Read, Grep, Glob        # only what it needs; omit to inherit all
---

<instructions for the agent: its job, inputs, steps, what it returns>
```

Subagents work only in Claude. A behaviour that must also work in Codex / ChatGPT is a skill.

## MCP entry

`server.json` in the [MCP Registry format](https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json):

```json
{
  "name": "vn.ntl/wiki",
  "description": "Search the internal wiki (read-only).",
  "version": "1.0.0",
  "remotes": [{ "type": "streamable-http", "url": "https://wiki-mcp.example.internal/mcp" }]
}
```

or, for a server the user runs locally, `"packages": [{ "registryType": "npm", "identifier": "@ntl/wiki-mcp", "version": "1.0.0", "transport": { "type": "stdio" }, "environmentVariables": [{ "name": "WIKI_TOKEN", "isSecret": true }] }]`. The hub turns it into `claude mcp add`, `codex mcp add` and Cursor / Claude Desktop config for each user.
