"""Export the reviewed public portfolio without copying private project material."""

import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PORTFOLIO_FILES = {
    ".gitignore": ".gitignore",
    "docs/portfolio-overview.md": "README.md",
    "docs/architecture.md": "docs/architecture.md",
    "wordfreq/experiments/README.md": "experiments/README.md",
    "wordfreq/experiments/public-results.csv": "experiments/public-results.csv",
    "wordfreq/experiments/summarize.py": "experiments/summarize.py",
}
PORTFOLIO_LINKS = {
    "README.md": {
        "(architecture.md#": "(docs/architecture.md#",
        "(../wordfreq/experiments/": "(experiments/",
        "python3 wordfreq/experiments/summarize.py": "python3 experiments/summarize.py",
    },
    "experiments/README.md": {"(../../docs/": "(../docs/"},
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="New directory outside the private checkout")
    destination = parser.parse_args().destination.expanduser().resolve()
    if destination == ROOT or ROOT in destination.parents:
        parser.error("The portfolio directory must be outside the private checkout")
    if not all((ROOT / path).is_file() and (ROOT / path).resolve() == ROOT / path
               for path in PORTFOLIO_FILES):
        parser.error("A portfolio source is missing or links outside its expected location")

    contents = {}
    for source, filename in PORTFOLIO_FILES.items():
        content = (ROOT / source).read_bytes()
        for old, new in PORTFOLIO_LINKS.get(filename, {}).items():
            content = content.replace(old.encode(), new.encode())
        contents[filename] = content

    destination.mkdir()
    for filename, content in contents.items():
        target = destination / filename
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    print(destination)


if __name__ == "__main__":
    main()
