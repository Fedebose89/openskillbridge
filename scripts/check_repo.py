#!/usr/bin/env python3
"""Lightweight repository checks for the current (mockup + docs) stage.

Verifies: required files exist, JSON files parse, YAML files parse,
internal Markdown links point to existing files, mockup present,
and no obvious real API keys are committed.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REQUIRED = [
    "README.md", "README.it.md", "LICENSE", "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md", "SECURITY.md", "SUPPORT.md", "CHANGELOG.md",
    "mockup/index.html", "docs/PRODUCT_SPEC.md", "docs/ARCHITECTURE.md",
    "docs/BYOK_AI_ENGINES.md", "docs/ROADMAP.md",
]
errors = []

for rel in REQUIRED:
    if not (ROOT / rel).is_file():
        errors.append(f"missing required file: {rel}")

for path in ROOT.rglob("*.json"):
    if ".git" in path.parts:
        continue
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"invalid JSON {path.relative_to(ROOT)}: {exc}")

try:
    import yaml
except ImportError:
    yaml = None
if yaml:
    for path in list(ROOT.rglob("*.yml")) + list(ROOT.rglob("*.yaml")) + list(ROOT.rglob("*.cff")):
        if ".git" in path.parts:
            continue
        try:
            yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"invalid YAML {path.relative_to(ROOT)}: {exc}")

link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
for path in ROOT.rglob("*.md"):
    if ".git" in path.parts:
        continue
    text = path.read_text(encoding="utf-8")
    for target in link_re.findall(text):
        target = target.strip().split("#")[0].split(" ")[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        if not (path.parent / target).resolve().exists():
            errors.append(f"broken link in {path.relative_to(ROOT)}: {target}")

secret_re = re.compile(r"sk-(or-v1-)?[A-Za-z0-9]{20,}")
for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts or path.suffix in {".png", ".jpg", ".zip"}:
        continue
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        continue
    if secret_re.search(text):
        errors.append(f"possible real API key in {path.relative_to(ROOT)}")

if errors:
    print("FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("All repository checks passed.")
