# Open Logic Project, Classical Arabic localization (clone it as locale/ar-classical of an OpenLogic checkout)
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk on whichever tex file you want to compile
# The job of this makefile is to compile *everything*

# Requires latexmk https://www.ctan.org/pkg/latexmk/ and LuaLaTeX.
# The file latexmkrc chooses LuaLaTeX and adds -ar-classical to the names of the PDFs.
# The index page also requires pandoc http://pandoc.org/

.PHONY : FORCE_MAKE all everything textbooks clean clean-all

ALLTEXFILES = open-logic-debug.tex open-logic-complete.tex \
	$(shell grep 'INPUT content/.*/.*\.tex' open-logic-debug-ar-classical.fls | uniq | sed 's/INPUT //g' )

ALLPDFFILES = $(ALLTEXFILES:.tex=-ar-classical.pdf)

all: open-logic-debug-ar-classical.pdf open-logic-complete-ar-classical.pdf index.html

everything: $(ALLPDFFILES) index.html

TEXTBOOKS = sets-logic-computation incompleteness-computability boxes-and-diamonds set-theory intermediate-logic what-if sequents-proofs-types

textbooks: FORCE_MAKE
	for text in $(TEXTBOOKS) ; do \
		$(MAKE) -C textbooks/$$text all ;\
	done

%-ar-classical.pdf : %.tex FORCE_MAKE
	latexmk -r latexmkrc -cd $<

clean:
	latexmk -r latexmkrc -cd -c $(ALLTEXFILES)

clean-all:
	latexmk -r latexmkrc -cd -C $(ALLTEXFILES)

index.html: FORCE_MAKE
	cp INDEX.md index-ar-classical.md
# The list of every part, chapter and section is left out: its links need a PDF of every section (make everything).
# To print it again, take the # off the next two lines.
#	echo "<h2>الأقسام والفصول والأقسام الفرعية</h2>" >> index-ar-classical.md
#	../../misc/htmltoc content content | sed -e "1d" -e 's/\.pdf>/-ar-classical.pdf>/g' >> index-ar-classical.md
	echo "<p>مراجعة Git <code>" >> index-ar-classical.md
	grep shash .git/gitHeadInfo.gin |sed 's/[^{]*{\([^}]*\)},/\1/' >>index-ar-classical.md
	grep authsdate .git/gitHeadInfo.gin |sed 's/[^{]*{\([^}]*\)},/(\1)/' >> index-ar-classical.md
	echo "</code></p>" >> index-ar-classical.md
	pandoc index-ar-classical.md --template ../../misc/index-template.html -o index.html
