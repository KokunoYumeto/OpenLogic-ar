# ماذا لو؟
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: wi-screen-ar-classical.pdf wi-print-ar-classical.pdf wi-print-cover-ar-classical.pdf index.html

print: wi-print-ar-classical.pdf wi-print-cover-ar-classical.pdf

# the cover reads the number of pages of the print version
wi-print-cover-ar-classical.pdf: wi-print-ar-classical.pdf

%-ar-classical.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html wi-screen-ar-classical.pdf
	convert wi-screen-ar-classical.pdf[0] wi.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c wi-screen.tex wi-print.tex wi-print-cover.tex
