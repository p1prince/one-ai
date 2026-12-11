#!/usr/bin/env python3
"""Fail-closed PR guard for unexpected ONE AI source/module deletion."""
import argparse
import subprocess
import sys

PROTECTED_PREFIXES = (
    "app/src/main/", "app/src/test/", "one-ai-plugin-sdk/",
    "one-ai-plugin-testkit/", "reference-plugins/", "samples/",
)
REQUIRED_PATHS = (
    "app/src/main/AndroidManifest.xml",
    "app/build.gradle.kts",
    "one-ai-plugin-sdk/build.gradle.kts",
    "one-ai-plugin-testkit/build.gradle.kts",
    "settings.gradle.kts",
)
SOURCE_SUFFIXES = (".kt", ".java", ".xml", ".gradle", ".kts")

def run(*args):
    return subprocess.check_output(args, text=True).strip()

def protected(path):
    return path.startswith(PROTECTED_PREFIXES)

def tree_paths(rev):
    raw = run("git", "ls-tree", "-r", "--name-only", rev)
    return set(raw.splitlines())

def line_count(rev, paths):
    total = 0
    for path in paths:
        if path.endswith(SOURCE_SUFFIXES):
            try:
                total += int(run("git", "show", f"{rev}:{path}").count("\n") + 1)
            except subprocess.CalledProcessError:
                pass
    return total

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--base", required=True)
    p.add_argument("--head", required=True)
    p.add_argument("--owner-approved", choices=("true", "false"), default="false")
    a = p.parse_args()
    base_paths, head_paths = tree_paths(a.base), tree_paths(a.head)
    missing = [x for x in REQUIRED_PATHS if x not in head_paths]
    deleted = sorted(x for x in (base_paths - head_paths) if protected(x))
    baseline = [x for x in base_paths if protected(x) and x.endswith(SOURCE_SUFFIXES)]
    current = [x for x in head_paths if protected(x) and x.endswith(SOURCE_SUFFIXES)]
    removed_count = len(set(baseline) - set(current))
    inventory_drop = removed_count / max(len(baseline), 1)
    before_lines, after_lines = line_count(a.base, baseline), line_count(a.head, current)
    line_drop = max(before_lines - after_lines, 0)
    line_drop_ratio = line_drop / max(before_lines, 1)
    print(f"Protected source files: base={len(baseline)} head={len(current)} removed={removed_count}")
    print(f"Protected source lines: base={before_lines} head={after_lines} removed={line_drop}")
    print(f"Inventory reduction: {inventory_drop:.2%}; line reduction: {line_drop_ratio:.2%}")
    if deleted:
        print("Deleted protected paths:")
        print("\n".join(f"  - {x}" for x in deleted))
    failures = []
    if missing:
        failures.append("Required project paths are missing: " + ", ".join(missing))
    if deleted:
        failures.append("Protected source/module files were deleted.")
    if removed_count > 0 and inventory_drop > 0.02:
        failures.append("Protected source inventory dropped by more than 2%.")
    if line_drop > 300 and line_drop_ratio > 0.05:
        failures.append("Protected source line count dropped by more than 300 lines and 5%.")
    if failures and a.owner_approved != "true":
        print("\nSOURCE INTEGRITY GATE: FAIL")
        for item in failures:
            print(" - " + item)
        print("An owner-reviewed exception requires the owner-applied label: owner-approved-destructive-change.")
        return 1
    if failures:
        print("\nOWNER-APPROVED EXCEPTION LABEL PRESENT. Review the exact diff manually before merge.")
    else:
        print("\nSOURCE INTEGRITY GATE: PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
