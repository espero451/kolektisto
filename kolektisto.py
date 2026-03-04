# HOW TO USE:
# python3 kolektisto.py /path/ --depth 4 --ext .py .ini .yaml --exclude .git venv node_modules --output output.txt

# OR JUST:
# python3 kolektisto.py /path/

# DEFAULTS:

DEPTH = 10
EXT = [".py", ".ini", ".yaml"]
OUTPUT = "output.txt"
EXCLUDE = []

########################################################################

import argparse
from pathlib import Path


# Check whether file or any part of its relative path matches exclude patterns.
def should_exclude(path: Path, root: Path, exclude_patterns: set[str]) -> bool:
    try:
        relative = path.relative_to(root)
    except ValueError:
        return False

    parts = set(relative.parts)

    # match by:
    # - full filename
    # - folder name
    # - substring in relative path
    for pattern in exclude_patterns:
        if pattern in parts:
            return True
        if pattern in relative.name:
            return True
        if pattern in str(relative):
            return True

    return False


def scan_and_collect(
    root: Path,
    max_depth: int,
    extensions: set[str],
    exclude_patterns: set[str],
    output_file: Path,
):
    root = root.resolve()

    with output_file.open("a", encoding="utf-8") as out:
        for path in root.rglob("*"):
            if not path.is_file():
                continue
            
            if should_exclude(path, root, exclude_patterns):
                continue

            try:
                depth = len(path.relative_to(root).parents) - 1
            except ValueError:
                continue

            if depth > max_depth:
                continue

            if path.suffix.lower() not in extensions:
                continue

            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                content = path.read_text(encoding="utf-8", errors="replace")

            if not content.strip():  # if empty file
                continue

            # header printed only if not empty file
            header = f"\n\n\n#\n# File ./{path.relative_to(root)}:\n#\n\n"
            out.write(header)
            out.write(content)


def main():
    parser = argparse.ArgumentParser(description="Collect files into one output.txt")
    parser.add_argument("root", help="Root directory to scan")
    parser.add_argument(
        "--depth",
        type=int,
        default=DEPTH,
        help="Max directory depth",
    )
    parser.add_argument(
        "--ext",
        nargs="+",
        default=EXT,
        help="File extensions",
    )
    parser.add_argument(
        "--output",
        default=OUTPUT,
        help="Output file",
    )
    parser.add_argument(
            "--exclude",
            nargs="+",
            default=EXCLUDE,
            help="Files or directories to exclude",
        )

    args = parser.parse_args()

    scan_and_collect(
        root=Path(args.root),
        max_depth=args.depth,
        extensions={e.lower() for e in args.ext},
        exclude_patterns=set(args.exclude),
        output_file=Path(args.output),
    )
    
    print(f"Done! {args.output} created.")


if __name__ == "__main__":
    main()
