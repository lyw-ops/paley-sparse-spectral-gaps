# SPDX-License-Identifier: MIT
# Fix timestamps and suppress shell escape. The bibliography is in main.tex.
export SOURCE_DATE_EPOCH := 1797897600
export FORCE_SOURCE_DATE := 1
export TZ := UTC
LATEX := pdflatex -interaction=nonstopmode -halt-on-error -file-line-error -no-shell-escape
.PHONY: all pdf build check clean
all: pdf

pdf: build
	cp build/main.pdf paper/main.pdf

build:
	mkdir -p build
	cp paper/main.tex build/main.tex
	cd build && for pass in 1 2 3 ; do \
		$(LATEX) main.tex > run.log || { tail -60 run.log ; exit 1 ; } ; \
	done
	@if grep -E 'Overfull|undefined|multiply defined|Missing character|Rerun to get|Warning:' build/main.log ; then exit 1 ; fi
	@grep 'Output written' build/main.log

check: build
	python3 -B checks.py
	cmp build/main.pdf paper/main.pdf

clean:
	rm -f build/main.aux build/main.log build/main.out build/main.pdf build/main.tex build/run.log
