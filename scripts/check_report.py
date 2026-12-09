"""Check the built LSDE report against the submission's technical rules."""

import re
import subprocess
import sys
from pathlib import Path

from pypdf import PdfReader
from pypdf.errors import PyPdfError

REPORT = Path(__file__).resolve().parents[1] / "report"
BUILD = REPORT / ".build"
SOURCE = REPORT / "latex"
A4_POINTS = (210 * 72 / 25.4, 297 * 72 / 25.4)
LOG_WARNING = re.compile(
    r"^!|^(?:Over|Under)full \\[hv]box|^.+?\bwarning\b\s*[:(]", re.IGNORECASE
)


def word_counts() -> dict[str, int]:
    command = [
        "texcount", "-merge", "-sub=part", "-sum=1,1,0,0,0,0,0", "-q",
        r"-template={SUB?{TITLE}: {SUM}\n?SUB}", "main.tex",
    ]
    result = subprocess.run(
        command, cwd=SOURCE, capture_output=True, text=True, check=True
    )
    diagnostics = [
        line for line in result.stderr.splitlines()
        if line.strip() and not line.startswith("SUMWEIGHTS:")
    ]
    if "!!!" in result.stdout or diagnostics:
        raise ValueError(f"TeXcount reported a problem:\n{result.stdout}{result.stderr}")
    return {
        title: int(words)
        for title, words in re.findall(r"^(.+?): (\d+)$", result.stdout, re.MULTILINE)
    }


def bibliography_words(aux: str, page_text: list[str]) -> tuple[int, int]:
    # The report uses a single numbered bibliography. Assign each entry to
    # the part that cites it so the shared page is counted only once.
    if r"\abx@aux@cite{" not in aux:
        return 0, 0
    part_one, part_two = aux.split(r"\newlabel{report:part2}", 1)
    citation_pattern = r"^\\abx@aux@cite\{0\}\{([^}]+)\}"
    first_keys = set(re.findall(citation_pattern, part_one, re.MULTILINE))
    second_keys = set(re.findall(citation_pattern, part_two, re.MULTILINE))
    ordered_keys = re.findall(r"^\\abx@aux@defaultrefcontext\{0\}\{([^}]+)\}", aux, re.MULTILINE)
    text = "\n".join(page_text)
    _, heading, references = text.partition("\nReferences\n")
    if not heading:
        raise ValueError("The compiled report has citations but no References heading.")
    references = references.split("\nSubmission details", 1)[0]
    entries = re.split(r"(?m)^ *\[(\d+)\] *", references)
    totals = [0, 0]
    if len(entries) != 2 * len(ordered_keys) + 1:
        raise ValueError("The numbered references could not be matched to citation keys.")
    for number, entry in zip(entries[1::2], entries[2::2]):
        key = ordered_keys[int(number) - 1]
        if key not in first_keys and key not in second_keys:
            raise ValueError(f"Could not attribute reference {number} to a report part.")
        words = re.sub(r"(?m)^ *\d+ *$", "", entry).split()
        totals[0 if key in first_keys else 1] += len(words)
    return totals[0], totals[1]


def part_page(pdf: PdfReader, aux: str, part: int) -> int:
    label = next(
        line for line in aux.splitlines() if line.startswith(rf"\newlabel{{report:part{part}}}")
    )
    destination = label.rsplit("}{", 2)[-2]
    return pdf.get_destination_page_number(pdf.named_destinations[destination])


def link_targets(page) -> set[str]:
    targets = set()
    for reference in page.get("/Annots", ()):
        annotation = reference.get_object()
        action = annotation.get("/A", {})
        if action.get("/S") == "/GoTo" and isinstance(action.get("/D"), str):
            targets.add(action["/D"])
    return targets


def check_report() -> list[str]:
    aux = (BUILD / "main.aux").read_text()
    log = (BUILD / "main.log").read_text(errors="replace")
    pdf = PdfReader(REPORT / "coursework-report.pdf")
    part1_start, part2_start = (part_page(pdf, aux, part) for part in (1, 2))
    if not 0 <= part1_start < part2_start < len(pdf.pages):
        raise ValueError("The compiled Part 1 and Part 2 page boundaries are invalid.")

    errors = [f"LaTeX: {line}" for line in log.splitlines() if LOG_WARNING.search(line)]
    draft_todos = log.splitlines().count("Report draft TODO")
    if draft_todos:
        errors.append(f"{draft_todos} draft TODOs remain in the compiled report.")
    for filename in re.findall(r"^Report missing figure: (.+)$", log, re.MULTILINE):
        errors.append(f"Figure placeholder remains for {filename}.")
    if r"\abx@aux@cite{" in aux:
        bib_log = (BUILD / "main.blg").read_text(errors="replace")
        errors.extend(
            f"Biber: {line}" for line in bib_log.splitlines()
            if re.search(r"\b(?:WARN|ERROR|FATAL) -", line)
        )

    all_links = set().union(*(link_targets(page) for page in pdf.pages))
    page_text = [page.extract_text(extraction_mode="layout") for page in pdf.pages]
    counts = word_counts()
    part1_references, part2_references = bibliography_words(aux, page_text)
    part1_words = counts["Part 1"] + part1_references
    part2_words = counts["Part 2"] + part2_references
    part2_words += counts["Submission details"]
    part1_pages = part2_start
    part2_pages = len(pdf.pages) - part2_start
    for part, words, pages, min_words, max_words, max_pages in (
        (1, part1_words, part1_pages, 500, 800, 2),
        (2, part2_words, part2_pages, 0, 2500, 18),
    ):
        print(
            f"Part {part}: {words} words / {min_words}–{max_words}, {pages} pages / {max_pages}",
            flush=True,
        )
        if not min_words <= words <= max_words:
            errors.append(f"Part {part} is outside its {min_words}–{max_words} word limit.")
        if not 1 <= pages <= max_pages:
            errors.append(f"Part {part} exceeds its {max_pages}-page limit.")
    print(f"Combined: {len(pdf.pages)} pages / 20", flush=True)
    if len(pdf.pages) > 20:
        errors.append("The combined report exceeds its 20-page limit.")

    captions = {
        destination
        for line in aux.splitlines()
        if line.startswith(r"\@writefile{lof}{\contentsline {figure}")
        for destination in re.findall(r"\{(figure\.[^{}]+)\}", line)
    }
    labels = {
        destination: label
        for label, destination in re.findall(r"\\newlabel\{([^{}]+)\}.*?\{(figure\.[^{}]+)\}", aux)
    }
    figure_count = re.search(r"^Report figure count: (\d+)$", log, re.MULTILINE)
    if figure_count is None:
        errors.append("The LaTeX log is missing the figure count.")
    elif int(figure_count[1]) > len(captions):
        errors.append("Each figure float needs a numbered caption.")
    for destination in sorted(captions):
        if destination not in labels:
            errors.append(f"{destination} has no LaTeX label.")
        if destination not in all_links:
            errors.append(f"{labels.get(destination, destination)} has no linked cross-reference in the PDF.")

    for number, (page, text) in enumerate(zip(pdf.pages, page_text), 1):
        sides = sorted((float(page.mediabox.width), float(page.mediabox.height)))
        if any(abs(actual - expected) > 0.1 for actual, expected in zip(sides, A4_POINTS)):
            errors.append(f"PDF page {number} is not A4.")
        if not any(character.isalpha() for character in text):
            errors.append(f"PDF page {number} has no extractable text apart from numbering.")
    return errors


if __name__ == "__main__":
    try:
        problems = check_report()
    except (OSError, ValueError, KeyError, StopIteration, PyPdfError, subprocess.CalledProcessError) as error:
        sys.exit(f"Report check could not complete: {error}")
    if problems:
        sys.exit("\n".join(f"FAIL: {problem}" for problem in problems))
    print("Report checks passed.")
