"""Build the downloadable Partvo skill ZIP from this source tree using only Python."""

import hashlib
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "LICENSE", "README.md", "SKILL.md", "partvo-p-dot.png",
    "references/design-spec.md", "references/design-types.md",
    "references/material-selection.md", "references/measurement-and-fit.md",
    "references/printing-and-delivery.md", "scripts/check_sample.py", "scripts/hole_spacing.py",
)


def build(destination):
    with ZipFile(destination, "x") as archive:
        for name in FILES:
            file = ROOT / name
            if file.resolve() != file or not file.is_file():
                raise ValueError("Missing regular source file: " + name)
            info = ZipInfo("skills/partvo-idea-to-part/" + name, (2026, 12, 18, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, file.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)
    return hashlib.sha256(destination.read_bytes()).hexdigest()


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].endswith(".zip"):
        raise SystemExit("Pass a new output .zip file path.")
    path = Path(sys.argv[1])
    print(build(path), " ", path.name, sep="")
