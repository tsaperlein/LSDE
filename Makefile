.PHONY: check report

check:
	python3 scripts/check_materials.py

report:
	cd report && latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir=build main.tex
