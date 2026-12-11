# Engine for العربية التراثية; give the engine explicitly in content subdirectories.
$pdf_mode = 4;

# BEGIN OLP COVERAGE PREFLIGHT
# A clone needs Python 3.11+ and the unchanged upstream beside locale/<langid>.
if (-e 'tools/update_coverage.py' && -e '../../sty/open-logic.sty') {
  my $olp_coverage_python = $ENV{'PYTHON'} || 'python3';
  system($olp_coverage_python, 'tools/update_coverage.py', '--upstream', '../..') == 0
    or die "Open Logic coverage preflight failed; no build was started.\n";
}
# END OLP COVERAGE PREFLIGHT

# Keep source filenames; identify this language on every output.
$jobname = '%A-ar-classical';

# BEGIN OLP CREDIT FIELD LOADER V1
die "Unexpected original credit-field engine command.\n" unless $lualatex eq 'lualatex %O %S';
$lualatex = 'lualatex %O "\AddToHook{begindocument/before}[olp-credit-field-loader]{\input{\olpath/locale/\ollangid/open-logic-credit-field-direction.sty}}\input{%S}"';
# END OLP CREDIT FIELD LOADER V1
