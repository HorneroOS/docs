#!/usr/bin/env python3
"""Report EN/ES Markdown coverage and detect orphan pages and bypassed translations."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ES_ROOT = ROOT / "es"
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def check_file(md: pathlib.Path) -> list[str]:
    """Return error strings for any link in `md` that bypasses an existing es/ translation."""
    errors: list[str] = []
    text = md.read_text(encoding="utf-8")
    for lineno, line in enumerate(text.splitlines(), 1):
        for match in LINK_RE.finditer(line):
            raw_target = match.group(1).strip()
            if (
                not raw_target
                or raw_target.startswith(("http://", "https://", "mailto:", "#"))
            ):
                continue
            target_path = raw_target.split("#", 1)[0]
            if not target_path.endswith(".md"):
                continue
            resolved = (md.parent / target_path).resolve()
            try:
                rel_to_root = resolved.relative_to(ROOT)
            except ValueError:
                continue
            # Only flag links that escape es/ into the EN tree when an es/ counterpart exists
            # (skip intentional self-links to the page's own canonical English source).
            if rel_to_root.parts and rel_to_root.parts[0] != "es":
                es_counterpart = ES_ROOT / rel_to_root
                if es_counterpart.exists() and es_counterpart.resolve() != md.resolve():
                    rel_md = md.relative_to(ROOT)
                    errors.append(
                        f"{rel_md}:{lineno}: link `{raw_target}` points to EN "
                        f"`{rel_to_root}` but Spanish translation `es/{rel_to_root}` exists"
                    )
    return errors


def report_parity(spanish_files: list[pathlib.Path]) -> int:
    """Print coverage and return the number of Spanish pages without a source."""
    english: set[pathlib.Path] = set()
    for path in ROOT.rglob("*.md"):
        relative = path.relative_to(ROOT)
        if (
            path.is_file()
            and relative.parts[0] != "es"
            and not any(part.startswith(".") for part in relative.parts)
        ):
            english.add(relative)
    spanish = {path.relative_to(ES_ROOT) for path in spanish_files}
    missing = english - spanish
    orphaned = spanish - english
    print(
        f"EN/ES coverage: {len(english & spanish)}/{len(english)} English doc(s) translated; "
        f"{len(spanish)} Spanish doc(s), {len(missing)} missing, {len(orphaned)} orphaned"
    )
    for relative in sorted(missing):
        print(f"missing Spanish translation: es/{relative.as_posix()} (source: {relative.as_posix()})")
    for relative in sorted(orphaned):
        print(f"orphan Spanish translation: es/{relative.as_posix()} (no source at {relative.as_posix()})")
    return len(orphaned)


def main() -> int:
    """Scan all Markdown files under es/ and report translation parity."""
    all_errors: list[str] = []
    files = sorted(path for path in ES_ROOT.rglob("*.md") if path.is_file())
    orphan_count = report_parity(files)
    for md in files:
        all_errors.extend(check_file(md))
    for err in all_errors:
        print(err)
    print(f"checked {len(files)} Spanish doc(s), {len(all_errors)} bypassed translation(s)")
    return 1 if all_errors or orphan_count else 0


if __name__ == "__main__":
    sys.exit(main())
