# إعدادات latexmk للطبعة العربية التراثية (ar-classical)
$pdf_mode = 4;

# يُضاف رمز اللغة إلى اسم ملف PDF: open-logic-complete-ar-classical.pdf
$jobname = '%A-ar-classical';

# مسرد الكتب الدراسية
# Glossary: makeindex reads a copy of the .glo with the page numbers plain (right-to-left books write
# them as \babelsublr{N}); the group headings it writes get plain labels g1, g2, ..., because for a key
# outside ASCII it writes the first byte of the first letter (the index style does not print them)
add_cus_dep('glo','gls',0,'olgloss');
sub olgloss {
  my ($base)=@_;
  open(my $in,'<:raw',"$base.glo") or return 1;
  my $t=do { local $/; <$in> }; close $in;
  my %ed = ("\xd9\xa0"=>0,"\xd9\xa1"=>1,"\xd9\xa2"=>2,"\xd9\xa3"=>3,"\xd9\xa4"=>4,
            "\xd9\xa5"=>5,"\xd9\xa6"=>6,"\xd9\xa7"=>7,"\xd9\xa8"=>8,"\xd9\xa9"=>9);
  $t =~ s/\\babelsublr\s*\{((?:[0-9ivxlcdm]|\xd9[\xa0-\xa9])+)\}/(my $d=$1)=~s|(\xd9[\xa0-\xa9])|$ed{$1}|ge;$d/gie;
  open(my $out,'>:raw',"$base-plain.glo") or return 1; print $out $t; close $out;
  my $r=system('makeindex','-s',"$base.ist",'-t',"$base.glg",'-o',"$base.gls","$base-plain.glo");
  if (open(my $g,'<:raw',"$base.gls")) {
    my $s=do { local $/; <$g> }; close $g; my $n=0;
    $s =~ s/\\glsgroupheading\{[^}]*\}/'\\glsgroupheading{g'.(++$n).'}'/ge;
    open(my $o,'>:raw',"$base.gls") or return 1; print $o $s; close $o;
  }
  return $r;
}

# With biblatex, a text needs a few more passes than the default of 5
$max_repeat = 8;

# LuaTeX keeps the fonts it has read in a cache that all documents share, with one file for each font name. It
# writes that file anew when another translation brings its own copy of the same font (Arabic and Persian do);
# that is no reason to typeset this one again.
$hash_calc_ignore_pattern{'luc'} = '^';
