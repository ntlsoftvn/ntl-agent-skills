# Rules for working on ntl-agent-skills

One plugin (`plugins/ntl`) serves Claude (Code, Cowork) and Codex / ChatGPT Work. Skills are written once and shared; never copy a skill per client.

## Where things go

- NTL style shared by every skill lives only at plugin level: `references/` (brand, writing + writing-en/vi/ja, pptx, html, diagrams, xlsx), `assets/` (logo, fonts, style.css, html_slides.css), `scripts/` (ntl_deck.py, ntl_html_slides.py, build_html.py, render.sh, setup_python.sh, compare.py, preview_svg.py, check_text.py). A skill never keeps its own copy of these.
- A skill is `plugins/ntl/skills/<name>/` with `SKILL.md` (front matter `name`, `description` with the trigger phrases in English and Vietnamese) and its own `references/`, `templates/`, `examples/`.
- A skill that needs slides uses the `slides` skill (`PLUGIN/skills/slides/…`) instead of its own build and check steps; it keeps only what its slides say. Layout and slide-building rules learned in any skill go into the slides skill. `tools/pack.py` copies a skill named this way into the standalone zip.
- Skills refer to shared files as `PLUGIN/…` (defined in SKILL.md as `SKILL_DIR/../..`) or with relative links (`../../../references/x.md` from a skill's reference). Keep that exact `PLUGIN` definition line: `tools/pack.py` rewrites it for the standalone zips.
- Skill text is agent-neutral: when input is needed, "ask with a question tool if the agent has one, otherwise in chat". Client-specific settings (Claude `allowed-tools`, Codex `agents/openai.yaml`) only when really needed, with the condition stated.
- New shared rules learned while making a document go into the shared references; rules for one document type go into that skill.

## Content rules

- No client names, client data or NDA material in templates, examples or references; examples are fictional.
- Templates copied from `ntl-training-hub` keep its look: after changing `assets/style.css` or a template, build the old and the new version and run `scripts/compare.py` (0 text differences, no page > 1% pixels for structural changes).

## Releasing a change

1. Check front matter, links (`python3 tools/pack.py` fails on dangling plugin links) and `claude plugin validate .`.
2. When distributed content changes, bump the version in all three places together: `.claude-plugin/marketplace.json` (plugin entry), `plugins/ntl/.claude-plugin/plugin.json`, `plugins/ntl/.codex-plugin/plugin.json`.
3. Test locally (README "Thử bản local"), then commit and push. Users update the marketplace in their app and start a new session; say that a running session does not pick up the change.
4. If fallback files are needed, run `python3 tools/pack.py` and share `dist/` (not committed).
