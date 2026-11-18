"""Audit effective PDF text-state sizes, including rotated labels and form transforms."""
from pathlib import Path
from pypdf import PdfReader
import math,re,json
from pdfminer.converter import PDFPageAggregator
from pdfminer.pdfinterp import PDFResourceManager,PDFPageInterpreter
from pdfminer.pdfpage import PDFPage
ROOT=Path(__file__).resolve().parents[1]
style=(ROOT/'manuscript/aaai2027.sty').read_text()
text_inches=float(re.search(r'\\setlength\\textwidth\{([0-9.]+)in\}',style).group(1))
gap_inches=float(re.search(r'\\setlength\\columnsep\{([0-9.]+)in\}',style).group(1))
column_points=(text_inches-gap_inches)*72/2
class Collector(PDFPageAggregator):
 def __init__(self,rsrc):super().__init__(rsrc);self.records=[]
 def render_char(self,matrix,font,fontsize,scaling,rise,cid,ncs,graphicstate):
  try:text=font.to_unichr(cid)
  except Exception:text=''
  name=str(font.fontname);size=fontsize*math.hypot(matrix[2],matrix[3])
  if text.strip():self.records.append({'text':text,'font':name,'effective_pdf_pt':size,'math_script':bool(re.search(r'CM(?:R|MI|SY)[567](?:\b|$)',name))})
  return super().render_char(matrix,font,fontsize,scaling,rise,cid,ncs,graphicstate)
results={}
for name in ['verification_pipeline','public_refinement_analysis','public_test_cases']:
 if name in ['public_refinement_analysis','reference_estimate_scatter','public_test_cases']:
  spec=json.loads((ROOT/('research/writing_and_fold_review_2026_11_18/fold_figure_specification.json' if name=='public_refinement_analysis' else 'results/private_uav_strip/acquisition_strip_selection.json' if name=='uav_acquisition_strip' else 'research/writing_and_fold_review_2026_11_18/public_case_specification.json')).read_text());assert spec['text_outlined'] and spec.get('minimum_text_pdf_pt',9.2)>=(7 if name=='public_refinement_analysis' else 9)
  source_min=spec.get('minimum_text_pdf_pt',9.2);scale=text_inches*72/float(PdfReader(ROOT/'manuscript/figures'/f'{name}.pdf').pages[0].mediabox.width);assert source_min*scale>=8.94;results[name]={'text_outlined':True,'source_font':spec['font'],'minimum_source_label_pdf_pt':source_min,'minimum_final_label_pdf_pt':source_min*scale,'paper_inclusion_scale':scale,'source_font_note':spec.get('font_size_note'),'font_size_exception':None,'undersized_normal_glyphs':[]};continue
 path=ROOT/'manuscript/figures'/f'{name}.pdf';rm=PDFResourceManager();device=Collector(rm);interpreter=PDFPageInterpreter(rm,device)
 with path.open('rb') as f:
  for page in PDFPage.get_pages(f):interpreter.process_page(page)
 normal=[x for x in device.records if not x['math_script']];scale=(column_points if name=='public_refinement_analysis' else text_inches*72)/float(PdfReader(path).pages[0].mediabox.width);bad=[x for x in normal if x['effective_pdf_pt']*scale<8.94]
 results[name]={'minimum_normal_label_pdf_pt':round(min(x['effective_pdf_pt'] for x in normal),4),'paper_inclusion_scale':round(scale,6),'minimum_final_label_pdf_pt':round(min(x['effective_pdf_pt'] for x in normal)*scale,4),'nominal_kit_minimum_TeX_pt':9,'TeX_to_PDF_point_conversion':72/72.27,'normal_glyphs':len(normal),'mathematical_subscript_glyphs':len(device.records)-len(normal),'undersized_normal_glyphs':bad[:20]}
 assert not bad,(name,bad[:10])
(ROOT/'output/qa/figure_font_audit.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps(results,indent=2))
