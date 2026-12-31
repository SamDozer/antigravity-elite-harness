"""Install selected skill folders from trusted local sources. Python 3.11+."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import sys

ADDY = """doubt-driven-development source-driven-development
observability-and-instrumentation performance-optimization context-engineering
ci-cd-and-automation deprecation-and-migration documentation-and-adrs
shipping-and-launch""".split()
MATT = """grill-me grill-with-docs improve-codebase-architecture
grilling domain-modeling codebase-design""".split()
HOME = Path.home()
CODEX = Path(os.environ.get("CODEX_HOME") or HOME / ".codex")
SHARED = HOME / ".agents/skills"
DEST = {"claude": HOME / ".claude/skills", "antigravity": HOME / ".gemini/config/skills"}


def sources(target):
    result = {"gitnexus-impact-analysis": SHARED / "gitnexus-impact-analysis"}
    if target == "claude":
        result["i-have-adhd"] = SHARED / "i-have-adhd"
    for plugin, names in [
        ("agent-skills/agent-skills", ADDY),
        ("trailofbits/property-based-testing", ["property-based-testing"]),
        ("mattpocock/mattpocock-skills", MATT),
    ]:
        root = CODEX / "plugins/cache" / plugin
        versions = sorted((p for p in root.glob("*") if p.is_dir()
                           and re.fullmatch(r"\d+\.\d+\.\d+", p.name)),
                          key=lambda p: tuple(map(int, p.name.split("."))), reverse=True)
        for name in names:
            if target == "antigravity" and name == "codebase-design":
                # The harness ships this dependency. Add it only if absent.
                if (DEST[target] / name / "SKILL.md").is_file():
                    validate(DEST[target] / name, name)
                    continue
            for v in versions:
                candidates = [v / "skills" / sub / name for sub in ("", "engineering", "productivity")]
                match = next((p for p in candidates if (p / "SKILL.md").is_file()), None)
                if match:
                    result[name] = match
                    break
            else:
                raise ValueError(f"Missing {name} in {root}")
    return result


def linked(path):
    return path.is_symlink() or getattr(path.stat(), "st_file_attributes", 0) & 1024


def validate(folder, name):
    if not folder.is_dir() or linked(folder):
        raise ValueError(f"Missing or linked skill folder: {folder}")
    md = folder / "SKILL.md"
    if linked(md):
        raise ValueError(f"Linked entry: {md}")
    parts = md.read_text(encoding="utf-8-sig").split("---", 2)
    if (len(parts) != 3 or parts[0].strip() or not parts[2].strip()
            or not re.search(r"(?m)^name:\s*['\"]?" + re.escape(name) + r"['\"]?\s*$", parts[1])
            or not re.search(r"(?m)^description:\s*\S", parts[1])):
        raise ValueError(f"Unexpected metadata: {md}")


def render(path):
    if path.name != "SKILL.md":
        return path.read_bytes()
    text = path.read_text(encoding="utf-8-sig")
    text = text.replace('the Skill tool twice, for "grilling" and "domain-modeling"',
                        'both skills by reading ../grilling/SKILL.md and ../domain-modeling/SKILL.md')
    for name in ["grilling", "codebase-design"]:
        text = text.replace(f'the Skill tool with "{name}"', f'the skill at ../{name}/SKILL.md')
    return text.encode("utf-8")


def inventory(folder, source=False):
    files = {}
    for p in sorted(folder.rglob("*")):
        rel = p.relative_to(folder)
        if linked(p):
            raise ValueError(f"Refusing linked content: {p}")
        if any(x.startswith(".") or x in ("__pycache__", "node_modules", "venv")
               for x in rel.parts) or p.suffix.lower() in (".pyc", ".pyo"):
            continue
        if p.is_file():
            if p.suffix.lower() not in ".md .json .yaml .yml .svg .toml".split():
                raise ValueError(f"Review unexpected file: {p}")
            files[rel] = hashlib.sha256(render(p) if source else p.read_bytes()).hexdigest()
    return files


def install(target, dest, apply):
    jobs = []
    conflicts = []
    for name, src in sources(target).items():
        validate(src, name)
        hashes = inventory(src, source=True)
        out = dest / name
        if out.is_symlink() or out.exists():
            validate(out, name)
            if inventory(out) != hashes:
                conflicts.append(name)
            continue
        jobs.append((name, src, out, hashes))
    if conflicts:
        print("Preserving different existing copies:", ", ".join(conflicts))
    print(target, "new folders:", len(jobs), "at", dest)
    for name, src, out, hashes in jobs:
        print(name, len(hashes), "files from", src)
    if apply and jobs:
        dest.mkdir(parents=True, exist_ok=True)
        if linked(dest):
            raise ValueError(f"Linked destination: {dest}")
        created = []
        try:
            for name, src, out, hashes in jobs:
                out.mkdir()
                created.append(out)
                for rel in hashes:
                    (out / rel).parent.mkdir(parents=True, exist_ok=True)
                    if str(rel) == "SKILL.md":
                        (out / rel).write_bytes(render(src / rel))
                    else:
                        shutil.copy2(src / rel, out / rel)
                validate(out, name)
                if inventory(out) != hashes:
                    raise ValueError(f"Copy verification failed: {name}")
        except BaseException:
            for out in reversed(created):
                shutil.rmtree(out)
            raise
        print("Verified new folders:", len(created))
    return not conflicts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Default is preview only")
    parser.add_argument("--dest", type=Path, help="Alternate skills directory for testing")
    args = parser.parse_args()
    target = "antigravity"
    dest = args.dest or DEST[target]
    return 0 if install(target, dest, args.apply) else 2


if __name__ == "__main__":
    sys.exit(main())
