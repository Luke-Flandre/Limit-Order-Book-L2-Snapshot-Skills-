#!/usr/bin/env python3
"""Export SKILL.md and its directly linked Markdown references using stdlib only."""

import argparse
from pathlib import Path
import re
import sys


LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")


def build_export(skill_dir: Path) -> str:
    root = skill_dir.resolve()
    entry_path = root / "SKILL.md"
    entry = entry_path.read_text(encoding="utf-8")
    frontmatter = re.match(r"\A---\n(.*?)\n---(?:\n|$)", entry, re.DOTALL)
    if not frontmatter or not all(
        re.search(rf"^{key}:\s*\S", frontmatter[1], re.MULTILINE)
        for key in ("name", "description")
    ):
        raise ValueError("SKILL.md needs frontmatter with name and description.")

    references = list(dict.fromkeys(
        target for _, target in LINK.findall(entry)
        if target.startswith("references/") and target.endswith(".md")
    ))
    anchors = {}
    documents = [(entry_path, entry)]
    for relative in references:
        path = (root / relative).resolve()
        path.relative_to(root / "references")
        if not path.is_file():
            raise ValueError(f"Missing reference: {relative}")
        anchor = "reference-" + Path(relative).with_suffix("").as_posix().replace("/", "-")
        if anchor in anchors.values():
            raise ValueError(f"Duplicate export anchor: {relative}")
        anchors[path] = anchor
        documents.append((path, path.read_text(encoding="utf-8")))

    parts = []
    for path, content in documents:
        def rewrite(match):
            label, target = match.groups()
            if target.startswith(("https://", "http://", "#")):
                return match[0]
            resolved = (path.parent / target).resolve()
            resolved.relative_to(root)
            if resolved not in anchors:
                raise ValueError(
                    f"Unsupported local link in {path.name}: {target}. "
                    "Link each whole Markdown reference directly from SKILL.md."
                )
            return f"[{label}](#{anchors[resolved]})"

        rewritten = LINK.sub(rewrite, content).rstrip()
        if path in anchors:
            rewritten = f'<a id="{anchors[path]}"></a>\n\n{rewritten}'
        parts.append(rewritten)
    return "\n\n---\n\n".join(parts) + "\n"


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=root.parent / "Snapshot_building.skills")
    parser.add_argument("--check", action="store_true", help="Check export freshness without writing.")
    args = parser.parse_args()
    try:
        output = args.output.resolve()
        if output.is_relative_to(root):
            raise ValueError("Export destination must be outside the maintained skill directory.")
        expected = build_export(root).encode("utf-8")
        if args.check:
            if not output.is_file() or output.read_bytes() != expected:
                raise ValueError("Export is missing or stale; regenerate it with the same output path.")
            print(f"Export is current: {output}")
        else:
            output.write_bytes(expected)
            print(f"Exported: {output}")
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
