.PHONY: check check-evidence report report-check test-automation

REPORT_LATEXMK = latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir=../.build

check:
	python3 scripts/check_materials.py

check-evidence:
	shasum -a 256 -c --quiet evidence/.verification/SHA256SUMS

# MacTeX's universal Biber launcher can fail to extract its ARM executable.
# Use the installed binary's native slice for the duration of the build.
report:
	@cd report/latex || exit; \
	if biber --version >/dev/null 2>&1; then \
		$(REPORT_LATEXMK) main.tex; \
	elif [ "$$(uname -s)-$$(uname -m)" = Darwin-arm64 ] && command -v biber >/dev/null; then \
		biber_path=$$(command -v biber); \
		biber_tmp=$$(mktemp -d "$${TMPDIR:-/tmp}/lsde-biber.XXXXXX") || exit; \
		trap 'rm -f "$$biber_tmp/biber"; rmdir "$$biber_tmp"' EXIT; \
		lipo "$$biber_path" -thin arm64 -output "$$biber_tmp/biber" && \
		PATH="$$biber_tmp:$$PATH" $(REPORT_LATEXMK) main.tex; \
	else \
		biber --version; \
	fi
	cp report/.build/main.pdf report/.build/coursework-report.pdf
	mv report/.build/coursework-report.pdf report/coursework-report.pdf

report-check: report
	python3 scripts/check_report.py

test-automation:
	PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s wordfreq/automation -p 'test_*.py'
