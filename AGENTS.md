# Rules for working on ntl-agent-skills

One plugin (`plugins/ntl`) serves Claude (Code, Cowork) and Codex / ChatGPT Work. Skills are written once and shared; never copy a skill per client.

## Where things go

This repo is the single source of the official NTL plugins. NTL Agent Plugin Hub (`ntl-agent-plugin-hub`) pins it as the submodule `content/ntl-agent-skills` and imports every `plugins/ntl/skills/<name>/` as the plugin `<name>` when it starts (a new, blue-ticked version when the files changed). So the skill folders keep the hub layout: skills side by side, each one a hub plugin. The hub refuses new versions of these plugins from its own upload page and agents and points people to this repo (`repository` in `.claude-plugin/plugin.json`, folder `plugins/<plugin>/skills/<name>` on `main`): colleagues propose changes as issues (`.github/ISSUE_TEMPLATE/change.md`) and maintainers make them as pull requests here, as in README "Đóng góp". A pull request for an issue names it (`Closes #12`).

- A skill is `plugins/ntl/skills/ntl-<name>/` with `SKILL.md` (front matter `name: ntl-<name>`, the folder name; `description` with the trigger phrases in English and Vietnamese), `ntl.json` (`version`, `tags`, `requires`, `title`, read by the hub) and its own `references/`, `templates/`, `examples/`. How to write one: `ntl-style/references/skill-anatomy.md`.
- NTL style shared by every skill lives only in the `ntl-style` skill: `references/` (brand, writing + writing-en/vi/ja, pptx, html, diagrams, xlsx, skill-anatomy, component-review), `assets/` (logo, fonts, style.css, html_slides.css), `scripts/` (ntl_deck.py, ntl_html_slides.py, build_html.py, render.sh, setup_python.sh, compare.py, preview_svg.py, svg_arrows.py, check_text.py). A skill never keeps its own copy of these. `plugins/ntl/assets/icon.png` is only the plugin icon.
- Skills refer to another skill as `SKILL_DIR/../<name>`, defined once in SKILL.md (`NTL_STYLE` = `SKILL_DIR/../ntl-style`, `SLIDES` = `SKILL_DIR/../ntl-slides`), or with relative links (`../../ntl-style/references/x.md` from a skill's reference), and name it in `requires` of `ntl.json`. Keep those definition lines with the path in backticks: the hub's "full" zips and `tools/pack.py` put every required skill inside the skill folder and rewrite `SKILL_DIR/../<name>` to `SKILL_DIR/<name>`. Scripts find a skill they use in both places (next to them and inside the zip).
- A skill that needs slides uses `ntl-slides` instead of its own build and check steps; it keeps only what its slides say. Layout and slide-building rules learned in any skill go into `ntl-slides`.
- Skill text is agent-neutral: when input is needed, "ask with a question tool if the agent has one, otherwise in chat". Client-specific settings (Claude `allowed-tools`, Codex `agents/openai.yaml`) only when really needed, with the condition stated.
- New shared rules learned while making a document go into the shared references; rules for one document type go into that skill.

## Content rules

- No client names, client data or NDA material in templates, examples or references; examples are fictional.
- Templates copied from `ntl-training-hub` keep its look: after changing `ntl-style/assets/style.css` or a template, build the old and the new version and run `ntl-style/scripts/compare.py` (0 text differences, no page > 1% pixels for structural changes).

## Releasing a change

1. Run `python3 tools/pack.py` (fails on a front matter `name` that is not the folder name, a missing `requires` and dangling links, side by side and inside each zip) and `claude plugin validate .`. Run the example decks and `build_html.py init` once side by side and once inside a zip from `dist/`.
2. Every skill has its own version, `version` in its `ntl.json`, and the hub publishes it as exactly that version: raise it in every skill whose files changed (patch for fixes, minor for new rules or routes) and leave the others; the hub does not publish a changed skill whose version was not raised. The plugin version is the release of the whole set: when distributed content changes, bump it in all three places together: `.claude-plugin/marketplace.json` (plugin entry), `plugins/ntl/.claude-plugin/plugin.json`, `plugins/ntl/.codex-plugin/plugin.json`.
3. Test locally (README "Thử bản local"), then commit and push. Users update the marketplace in their app and start a new session; say that a running session does not pick up the change.
4. If fallback files are needed, run `python3 tools/pack.py` and share `dist/` (not committed).
5. To ship it on the hub, bump the submodule in `ntl-agent-plugin-hub` (`git -C content/ntl-agent-skills pull`, commit) and deploy the hub: it publishes the changed skills as new versions on start.
