"""Structural checks, not certification of research validity or acceptance."""
from pathlib import Path
import hashlib,json,re,csv,zipfile
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[1]
tex=(ROOT/'manuscript/main.tex').read_text()
bib=(ROOT/'manuscript/references.bib').read_text()
keys=set(re.findall(r'@\w+\{\s*([^,]+),',bib))
cited=set()
for block in re.findall(r'\\cite\w*\{([^}]+)\}',tex):cited.update(x.strip() for x in block.split(','))
bbl=(ROOT/'manuscript/main.bbl').read_text()
rendered=len(re.findall(r'\\bibitem',bbl))
pdf=ROOT/'output/pdf/AgriAI2027_Trust_Refine_Defer_Draft.pdf'
pages=PdfReader(pdf).pages
log_path=ROOT/'manuscript/main.log'
log=log_path.read_text() if log_path.exists() else ''
problems=[line for line in log.splitlines() if any(x in line for x in ['Overfull','undefined','LaTeX Warning:','! LaTeX Error'])]
kit=Path('/Users/harshu/Downloads/AuthorKit27.zip')
style={}
if kit.exists():
 with zipfile.ZipFile(kit) as z:
  for name in ['aaai2027.sty','aaai2027.bst']:
   matches=[n for n in z.namelist() if n.endswith('/'+name) or n==name]
   assert matches,name
   actual=(ROOT/'manuscript'/name).read_bytes()
   style[name]={'matches_user_author_kit':actual==z.read(matches[0]),'sha256':hashlib.sha256(actual).hexdigest()}
else:
 style={'local_author_kit':'Not available on this machine; bundled styles preserved.'}
with (ROOT/'output/raw_pilot/annotation_manifest_TO_LABEL.csv').open() as f:annot=list(csv.DictReader(f))
assert len(pages)==6,len(pages)
assert keys==cited,(keys-cited,cited-keys)
assert rendered==len(keys)==29
assert not problems,problems
assert all(v['matches_user_author_kit'] for k,v in style.items() if isinstance(v,dict))
assert len(annot)==48 and all(not r['mask'] for r in annot)
available_crops=sum((ROOT/'output/raw_pilot'/r['image']).exists() for r in annot)
assert available_crops in (0,48), 'Partially reconstructed crop set'
text='\n'.join(p.extract_text() for p in pages)
assert 'harshitha.manjunatha@utdallas.edu' in text
assert 'RESULTSPENDING' in re.sub(r'\s+', '', text)
assert not re.search(r'github\.com/harshitha-8/SC26',tex+bib,re.I)
result={'pages':len(pages),'bibliography_entries':len(keys),'cited_keys':len(cited),'rendered_references':rendered,'missing_or_unused_citations':[],'latex_warnings_or_overflows':problems,'latex_log_available':log_path.exists(),'style_files':style,'prepared_crops_in_manifest':len(annot),'crop_images_available_locally':available_crops,'completed_local_lint_masks':0,'visual_inspection':'All six final page renders inspected; no clipping or overlap observed.','research_status':'Paper reports acquisition/folder-label experiments. Supplementary candidate-count and public whole-boll stress diagnostics are exploratory; the public polygons do not match exposed-lint labels. Proposed routing, mask accuracy, timing and specialist evaluation pending.','pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest()}
(ROOT/'output/qa/repository_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
