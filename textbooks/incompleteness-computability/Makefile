# عدم الاكتمال وقابلية الحساب
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: ic-screen-ar-classical.pdf ic-print-ar-classical.pdf ic-print-cover-ar-classical.pdf index.html

print: ic-print-ar-classical.pdf ic-print-cover-ar-classical.pdf

# the cover reads the number of pages of the print version
ic-print-cover-ar-classical.pdf: ic-print-ar-classical.pdf

%-ar-classical.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html ic-screen-ar-classical.pdf
	convert ic-screen-ar-classical.pdf[0] ic.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c ic-screen.tex ic-print.tex ic-print-cover.tex
