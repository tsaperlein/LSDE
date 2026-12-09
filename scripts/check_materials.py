"""Verify supplied application and dataset files against their local ZIP archives."""

from pathlib import Path
import sys
from zipfile import ZipFile

wordfreq = Path(__file__).resolve().parents[1] / "wordfreq"
errors = []
for supplied_name, local_name in (("data", "dataset"), ("lsde-wordfreq-app", "application")):
    archive = wordfreq / "source-archives" / f"{supplied_name}.zip"
    with ZipFile(archive) as bundle:
        count = 0
        for member in bundle.infolist():
            archived_path = Path(member.filename)
            if member.is_dir() or "__MACOSX" in archived_path.parts or archived_path.name == ".DS_Store":
                continue
            local = wordfreq / local_name / archived_path.relative_to(supplied_name)
            if not local.is_file() or local.read_bytes() != bundle.read(member):
                errors.append(str(local.relative_to(wordfreq.parent)))
            count += 1
        print(f"{local_name}: checked {count} supplied files")
if errors:
    sys.exit("Missing or changed files:\n" + "\n".join(errors))
