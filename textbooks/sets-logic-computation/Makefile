# المجموعات، المنطق، الحساب
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: slc-screen-ar.pdf slc-print-ar.pdf slc-print-cover-ar.pdf index.html

print: slc-print-ar.pdf slc-print-cover-ar.pdf

# the cover reads the number of pages of the print version
slc-print-cover-ar.pdf: slc-print-ar.pdf

%-ar.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html slc-screen-ar.pdf
	convert slc-screen-ar.pdf[0] slc.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c slc-screen.tex slc-print.tex slc-print-cover.tex
