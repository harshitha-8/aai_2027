"""Small Overleaf project: active manuscript dependencies, editable figure and audit notes."""
from pathlib import Path
import argparse,zipfile,re
ROOT=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();a.add_argument('--out',type=Path,default=ROOT/'releases/AgriAI2027_Overleaf_Source.zip');opt=a.parse_args();source=ROOT/'manuscript'
files=[source/p for p in ['main.tex','routing_table_rows.tex','references.bib','aaai2027.sty','aaai2027.bst']]
tex=(source/'main.tex').read_text();files += [source/p for p in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}',tex)]
assert all(p.is_file() for p in files);opt.out.parent.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(opt.out,'w',zipfile.ZIP_DEFLATED) as z:
 for p in files:z.write(p,p.relative_to(source).as_posix())
 for name in ['REVIEW_RESPONSE.md','CITATION_AUDIT.md','REPRODUCIBILITY.md']:z.write(ROOT/'docs'/name,name)
 # Optional independently compilable architecture; main.tex uses its ready PDF.
 arch=(ROOT/'figures_src/verification_architecture.tex').read_text().replace('../manuscript/figures/assets/','../figures/assets/')
 z.writestr('figures_src/verification_architecture.tex',arch)
 for name in ['Box.sty','LICENSE']:z.write(ROOT/'figures_src/plotneuralnet'/name,'figures_src/plotneuralnet/'+name)
 for name in ['public_input.png','public_preview.png','public_fast_mask.png','public_rf_mask.png','architecture_public_provenance.json']:z.write(source/'figures/assets'/name,'figures/assets/'+name)
 z.writestr('README_OVERLEAF.txt','Import ZIP as a NEW Overleaf project. Main document: main.tex. Compiler: pdfLaTeX. BibTeX automatic. Six pages including 29 references. Official AAAI 2027 style files are unchanged. Title: Accept, Refine, or Defer: Budgeted Verification of Cotton-Area Measurements. Review response, citation audit and reproducibility notes are separate Markdown files, not appended to the six-page paper. Active figure PDFs are ready; optional editable TikZ architecture under figures_src uses PlotNeuralNet Box.sty (MIT license included). Public illustrations: Adke et al. 2022, CC BY 4.0. This is an AI-assisted author-review draft. Local lint masks and specialist outcomes remain outstanding. Raw data, model weights, caches, page renders and compiled paper PDF are excluded. Repository visibility is unchanged; public code release after acceptance is a plan.\n')
with zipfile.ZipFile(opt.out) as z:
 assert z.testzip() is None and 'main.tex' in z.namelist();n=len(z.namelist())
assert opt.out.stat().st_size<5_000_000
print(f'{opt.out}: {opt.out.stat().st_size:,} bytes; {n} files')
