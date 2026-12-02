"""Verify supplied application and dataset files against their local ZIP archives."""
from pathlib import Path
from zipfile import ZipFile
import sys

root = Path(__file__).resolve().parents[1]
errors = []
for name in ("data", "lsde-wordfreq-app"):
    archive = root / "materials" / "archives" / f"{name}.zip"
    with ZipFile(archive) as bundle:
        count = 0
        for member in bundle.infolist():
            path = Path(member.filename)
            if member.is_dir() or "__MACOSX" in path.parts or path.name == ".DS_Store":
                continue
            local = root / path
            if not local.is_file() or local.read_bytes() != bundle.read(member):
                errors.append(str(path))
            count += 1
        print(f"{name}: checked {count} supplied files")
if errors:
    sys.exit("Missing or changed files:\n" + "\n".join(errors))
