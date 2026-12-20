# إعدادات latexmk للنص الكامل والكتب الدراسية والأقسام
$pdf_mode = 4;

# يُضاف رمز اللغة إلى اسم ملف PDF: open-logic-complete-ar.pdf
$jobname = '%A-ar';

# مسرد الكتب الدراسية
add_cus_dep('glo','gls',0,'olgloss');
sub olgloss {
  my ($base)=@_;
  return system('makeindex','-s',"$base.ist",'-t',"$base.glg",'-o',"$base.gls","$base.glo");
}
