#!/usr/bin/env python3
"""Check every blueprint in this repository before anyone imports it.

Home Assistant accepts a blueprint by URL, so a mistake here is found by the
person importing it, on their instance, with an error that names a line number
and not much else. These are the checks that can be made without a running
Home Assistant:

  * the file is valid YAML, with the custom tags (!input, !secret, !include)
    understood rather than choked on;
  * the blueprint block carries the keys Home Assistant requires;
  * and, the one worth having, every !input used in the automation body is
    actually declared in blueprint.input. A typo there passes a YAML parser,
    passes a reading, and fails at import time.
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

REQUIRED_BLUEPRINT_KEYS = ("name", "domain")
BLUEPRINT_DIR = Path("blueprints")


class Input(str):
    """An !input reference, kept as the name it points at."""


def _input(loader: yaml.Loader, node: yaml.Node) -> Input:
    return Input(loader.construct_scalar(node))


def _opaque(loader: yaml.Loader, node: yaml.Node) -> str:
    """Other Home Assistant tags: parse, do not interpret."""
    if isinstance(node, yaml.ScalarNode):
        return str(loader.construct_scalar(node))
    return ""


class HassLoader(yaml.SafeLoader):
    pass


HassLoader.add_constructor("!input", _input)
for tag in ("!secret", "!include", "!include_dir_list", "!include_dir_merge_list",
            "!include_dir_named", "!include_dir_merge_named", "!env_var"):
    HassLoader.add_constructor(tag, _opaque)


def collect_inputs(node: object, found: set[str]) -> None:
    if isinstance(node, Input):
        found.add(str(node))
    elif isinstance(node, dict):
        for key, value in node.items():
            collect_inputs(key, found)
            collect_inputs(value, found)
    elif isinstance(node, list):
        for value in node:
            collect_inputs(value, found)


def declared_inputs(block: dict) -> set[str]:
    """Names a user can fill in, flattened out of their sections.

    blueprint.input mixes two kinds of entry at the same level: an input, and
    a section that holds more inputs under its own 'input' key. Only the
    leaves are referable by !input; the section names are not, which is why
    they must not be counted either as declared or as unused.
    """
    names: set[str] = set()
    for name, body in (block or {}).items():
        if isinstance(body, dict) and isinstance(body.get("input"), dict):
            names |= declared_inputs(body["input"])
        else:
            names.add(name)
    return names


def check(path: Path) -> list[str]:
    problems: list[str] = []
    try:
        doc = yaml.load(path.read_text(encoding="utf-8"), Loader=HassLoader)
    except yaml.YAMLError as err:
        return [f"not valid YAML: {err}"]

    if not isinstance(doc, dict) or "blueprint" not in doc:
        return ["no top-level 'blueprint' block"]

    meta = doc["blueprint"]
    if not isinstance(meta, dict):
        return ["'blueprint' is not a mapping"]

    for key in REQUIRED_BLUEPRINT_KEYS:
        if key not in meta:
            problems.append(f"blueprint.{key} is missing")

    declared = declared_inputs(meta.get("input") or {})
    used: set[str] = set()
    collect_inputs({k: v for k, v in doc.items() if k != "blueprint"}, used)
    # Defaults and selectors inside blueprint.input may reference other inputs.
    collect_inputs(meta.get("input") or {}, used)

    for name in sorted(used - declared):
        problems.append(f"!input {name} is used but not declared in blueprint.input")

    unused = sorted(declared - used)
    if unused:
        # Not fatal on its own: an input nothing reads does nothing, but it is
        # shown to the user and asked for, which is worse than noise.
        problems.append(f"declared but never used: {', '.join(unused)}")

    return problems


def main() -> int:
    files = sorted(BLUEPRINT_DIR.rglob("*.yaml"))
    if not files:
        print(f"no blueprints found under {BLUEPRINT_DIR}/", file=sys.stderr)
        return 1

    failed = False
    for path in files:
        problems = check(path)
        if problems:
            failed = True
            print(f"FAIL {path}")
            for problem in problems:
                print(f"       {problem}")
        else:
            print(f"ok   {path}")

    print(f"\n{len(files)} blueprints checked")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
