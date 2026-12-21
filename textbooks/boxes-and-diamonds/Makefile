# الصناديق والماسات
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: bd-screen-ar.pdf bd-print-ar.pdf bd-print-cover-ar.pdf index.html

print: bd-print-ar.pdf bd-print-cover-ar.pdf

# the cover reads the number of pages of the print version
bd-print-cover-ar.pdf: bd-print-ar.pdf

%-ar.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html bd-screen-ar.pdf
	convert bd-screen-ar.pdf[0] bd.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c bd-screen.tex bd-print.tex bd-print-cover.tex
