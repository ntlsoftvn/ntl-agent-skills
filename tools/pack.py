#!/usr/bin/env python3
"""Maintainer tool: check the skills and build upload files for apps that cannot add the marketplace from Git.

    python3 tools/pack.py [--out dist]

Checks every skill in plugins/ntl/skills/: front matter name = folder name, ntl.json parses with a version
1.2.3 and its requires exist, every relative Markdown link outside templates/ resolves (side by side and inside each zip).

Writes
  dist/ntl.plugin             the plugin folder as a zip (.claude-plugin/plugin.json at its root), for Claude Cowork
  dist/<skill>.zip            one self-contained skill per zip, for ChatGPT Work (Skills > Upload), the same as the
                              hub's "full" zip: a single folder <skill>/ with every skill it requires (ntl.json,
                              and what those require) copied into <skill>/<other>/, their SKILL.md without front
                              matter so the zip holds 1 skill; `SKILL_DIR/../<other>` and ../<other>/ links are
                              rewritten to match. ntl-style gets no zip: only other skills use it.
"""
import argparse, json, re, shutil, sys, tempfile, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "ntl"
SKILLS = PLUGIN / "skills"
STYLE = "ntl-style"
SKIP = {".DS_Store", "__pycache__", "node_modules", ".index.build.html"}
FRONT = re.compile(r"\A---\n(.*?)\n---\n+", re.S)
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
TEXT = (".md", ".html", ".txt")


def files(base):
    for f in sorted(base.rglob("*")):
        if f.is_file() and not any(p in SKIP or p.endswith(".pyc") for p in f.relative_to(base).parts):
            yield f


def zip_dir(src, out, prefix=""):
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files(src):
            z.write(f, f"{prefix}{f.relative_to(src).as_posix()}")


def requires(name):
    nj = SKILLS / name / "ntl.json"
    return json.loads(nj.read_text(encoding="utf-8")).get("requires", []) if nj.exists() else []


def closure(name):
    out, queue = [], list(requires(name))
    while queue:
        r = queue.pop(0)
        if r != name and r not in out:
            out.append(r)
            queue.extend(requires(r))
    return out


def check_skill(d):
    errors = []
    m = FRONT.match((d / "SKILL.md").read_text(encoding="utf-8"))
    if not m or not re.search(rf"(?m)^name:\s*{re.escape(d.name)}\s*$", m.group(1)):
        errors.append(f"{d.name}/SKILL.md: front matter name must be {d.name}")
    try:
        nj = d / "ntl.json"
        version = json.loads(nj.read_text(encoding="utf-8")).get("version", "") if nj.exists() else ""
        if not re.fullmatch(r"\d+\.\d+\.\d+", version):
            errors.append(f"{d.name}/ntl.json: version must be set as 1.2.3")
        for r in requires(d.name):
            if not (SKILLS / r / "SKILL.md").exists():
                errors.append(f"{d.name}/ntl.json: requires missing skill {r}")
    except json.JSONDecodeError as e:
        errors.append(f"{d.name}/ntl.json: {e}")
    return errors


def dangling(base):
    out = []
    for f in files(base):
        if f.suffix == ".md" and "templates" not in f.relative_to(base).parts:
            for target in LINK.findall(f.read_text(encoding="utf-8")):
                if not re.match(r"^[a-z]+:", target) and not (f.parent / target).resolve().exists():
                    out.append(f"{f.relative_to(base)} → {target}")
    return out


def rewrite(text, depth, deps):
    for d in deps:
        text = text.replace(f"`SKILL_DIR/../{d}`", f"`SKILL_DIR/{d}`")
        text = text.replace("../" * (depth + 1) + d + "/", "../" * depth + d + "/")
    return text


def pack_skill(d, out_dir):
    deps = closure(d.name)
    with tempfile.TemporaryDirectory() as td:
        dst = Path(td) / d.name
        shutil.copytree(d, dst, ignore=shutil.ignore_patterns(*SKIP, "*.pyc", "ntl.json"))
        for f in files(dst):
            if f.suffix in TEXT:
                depth = len(f.relative_to(dst).parts) - 1
                f.write_text(rewrite(f.read_text(encoding="utf-8"), depth, deps), encoding="utf-8")
        for r in deps:
            od = dst / r
            shutil.copytree(SKILLS / r, od, ignore=shutil.ignore_patterns(*SKIP, "*.pyc", "ntl.json"))
            sk = od / "SKILL.md"
            sk.write_text(FRONT.sub("", sk.read_text(encoding="utf-8"), count=1), encoding="utf-8")
        bad = dangling(dst)
        if bad:
            sys.exit(f"dangling links in {d.name}.zip:\n  " + "\n  ".join(bad))
        out = out_dir / f"{d.name}.zip"
        zip_dir(Path(td), out)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(ROOT / "dist"))
    a = ap.parse_args()
    skills = sorted(d for d in SKILLS.iterdir() if (d / "SKILL.md").exists())
    errors = [e for d in skills for e in check_skill(d)] + [f"dangling link {x}" for x in dangling(SKILLS)]
    if errors:
        sys.exit("\n".join(errors))
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    p = out / "ntl.plugin"
    zip_dir(PLUGIN, p)
    print(f"✓ {p} ({p.stat().st_size / 1e6:.1f} MB)")
    for d in skills:
        if d.name != STYLE:
            z = pack_skill(d, out)
            print(f"✓ {z} ({z.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
