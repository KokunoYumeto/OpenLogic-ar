# المنطق المتوسط
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: il-screen-ar-classical.pdf il-print-ar-classical.pdf il-print-cover-ar-classical.pdf index.html

print: il-print-ar-classical.pdf il-print-cover-ar-classical.pdf

# the cover reads the number of pages of the print version
il-print-cover-ar-classical.pdf: il-print-ar-classical.pdf

%-ar-classical.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html il-screen-ar-classical.pdf
	convert il-screen-ar-classical.pdf[0] il.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c il-screen.tex il-print.tex il-print-cover.tex
