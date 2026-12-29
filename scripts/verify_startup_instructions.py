"""Compare one explicitly approved local instructions file with the public block."""
import argparse
from pathlib import Path
import stat

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "AGENTS.research.template.md"
LIMIT = 1024 * 1024
MARKER = "governed-research-workflow:routing-"


def read_local(path: Path) -> str:
    if (not path.is_absolute() or ".." in path.parts or path.drive.startswith("\\\\")
            or path.name not in ("AGENTS.md", "AGENTS.override.md")):
        raise ValueError
    for part in [*reversed(path.parents), path]:
        info = part.lstat()
        if (stat.S_ISLNK(info.st_mode)
                or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
            raise ValueError
    if not stat.S_ISREG(info.st_mode) or info.st_size > LIMIT:
        raise ValueError
    with path.open("rb") as stream:
        data = stream.read(LIMIT + 1)
    if len(data) > LIMIT or b"\0" in data:
        raise ValueError
    return data.decode("utf-8-sig").replace("\r\n", "\n")


def check(path: Path) -> str:
    lines = read_local(path).split("\n")
    block = TEMPLATE.read_text(encoding="utf-8").rstrip("\n").split("\n")
    markers = [i for i, line in enumerate(lines) if MARKER in line]
    if not markers:
        return "no marked block; review existing policy"
    if len(markers) != 2 or lines[markers[0]:markers[1] + 1] != block:
        return "review required: changed, incomplete or repeated block"
    return "exact block matched"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--file", type=Path, required=True, help="absolute local AGENTS.md or AGENTS.override.md")
    args = parser.parse_args()
    try:
        result = check(args.file)
    except (ValueError, OSError):
        print("Cannot check this file. Review path, type, size and UTF-8 encoding.")
        return 2
    print(result + "; host loading and invocation not verified")
    return 0 if result == "exact block matched" else 1


if __name__ == "__main__":
    raise SystemExit(main())
