# Anatomy of an NTL skill (shared)

How every NTL skill is laid out. Other kinds of plugin on the hub (subagents, MCP entries) and their review: `component-review.md`. The hub checks the mechanical parts on upload.

## Plugins on the hub

Every skill is one plugin on NTL Agent Plugin Hub, with 1 to 5 lowercase English tags (`general` for everyone, then what it is about: `report`, `meeting`, `sales`, `training`, …). Kits group plugins for a team or a job (`ntl-sales`). The shared style is its own plugin, `ntl-style`; skills that use it declare it in `ntl.json` and the hub installs it next to them.

- A skill every team can use gets `general`; add the tags people would filter by.
- Before creating a skill, look for one on the hub that already does most of the job (the hub's `search` tool or its catalog); extending it (a new mode, a new template) beats a near-copy. The hub flags uploads that are nearly the same as an existing plugin.

## Folder

```
<name>/
  SKILL.md          front matter + the workflow, ≤ ~150 lines
  ntl.json          tags, requires (optional but usual)
  references/       rules for this document type, one topic per file, linked from SKILL.md
  templates/        files copied into the user's folder and filled in
  examples/         fictional, complete examples (build scripts, sample outputs)
```

- `<name>`: lowercase-with-dashes, a noun for what it makes (`proposal`, `release-notes`), unique on the hub. Official NTL skills live in the `ntl-agent-skills` repo (`plugins/ntl/skills/`) and start with `ntl-` (`ntl-style`, `ntl-slides`, `ntl-proposal`, `ntl-training`); the hub imports them from there.
- `ntl.json`:

  ```json
  { "tags": ["sales", "docs"], "requires": ["ntl-style"] }
  ```

  `title`, `version` and `clients` are optional; the hub sets the next version itself.
- Shared style is never copied into a skill: refer to `NTL_STYLE/references/…`, `NTL_STYLE/assets/…`, `NTL_STYLE/scripts/…`. Shared files are edited only in the `ntl-style` plugin.

## Front matter

```yaml
---
name: <name>
description: <What it makes, for whom, in which format, in NTL style - its main parts>. Use for requests such as "<English phrase>", "<English phrase>", "<cụm tiếng Việt>", "<cụm tiếng Việt>", or when <situation>.
---
```

- The description decides when the agent picks the skill. Put the trigger phrases staff really type, in English **and** Vietnamese, including informal ones ("làm biên bản", "note cuộc họp").
- Under 800 characters (hard limit 1024): long descriptions crowd out other skills.
- Say what the skill is **not** for when a neighbouring skill is easy to confuse ("not for proposal decks; use ntl-proposal").

## Body

Sections in this order; leave out the ones that don't apply.

1. **Title and one line**: what the result is and the single idea behind how it is made ("built as a real .pptx with a script so it can be rebuilt after every review").
2. **Paths**: exactly these lines (the hub rewrites the second when it bundles `ntl-style` into a "full" zip for Claude Desktop and ChatGPT):
   - `SKILL_DIR`: the folder containing this `SKILL.md`.
   - `NTL_STYLE`: `SKILL_DIR/../ntl-style` (the ntl-style plugin, installed next to this skill): shared style in `NTL_STYLE/references/`, logos and fonts in `NTL_STYLE/assets/`, tools in `NTL_STYLE/scripts/`.
3. **Inputs**: what to ask, with a question tool if the agent has one, otherwise in chat; echo the answers back before working. Always ask the output folder; never guess it. Numbers and facts come from the user's sources, never invented.
4. **Read**: the shared references needed (`NTL_STYLE/references/writing.md` always; `brand.md`, `pptx.md`, `html.md`, `diagrams.md` as needed) and the skill's own references.
5. **Steps**: numbered, each one action with its tool or script. Long rules go to `references/`, not here.
6. **Checks**: what to verify before delivering (render and look at every page, cross-check numbers, links).
7. **Name and deliver**: the file name pattern and what to report (path, version, what was checked and what was not).
8. **Revisions** (if the document goes through review rounds): edit the source, never the generated file.
9. **Feedback**: copy this section unchanged:

> ## Feedback
>
> If during this task the user corrected the result in a way that will apply next time too ("không dùng bullet", "luôn ghi số trang", a wrong rule or a missing step), say at the end in one line which rule you would add to this skill and offer to send the updated skill to NTL Agent Plugin Hub (through the hub's MCP server if this agent is connected to it, otherwise the upload page). Don't send anything without the user's yes.

## Writing the skill text

- Agent-neutral: works in Claude (Code, Desktop, Cowork) and Codex / ChatGPT Work. Say "ask with a question tool if the agent has one, otherwise in chat"; don't name client-specific tools. Client-specific settings only when really needed, with the condition stated.
- Instructions in English (both agents follow them best); output language as the document needs (customer documents English by default, internal and training documents Vietnamese).
- Imperative, short, one rule per line; give the reason when a rule is not obvious.
- Reuse the shared scripts (`ntl_deck.py` for .pptx, `build_html.py` for HTML → PDF, `render.sh`, `compare.py`); a skill adds a script only for what they don't cover.

## Content rules

- No client names, client data, real people's personal data or NDA material anywhere: templates, examples, references. Examples are fictional ("Project Lotus", "Công ty ABC").
- Rules learned from one document type stay in that skill; rules that apply to every document go into the shared references in the `ntl-style` plugin.
