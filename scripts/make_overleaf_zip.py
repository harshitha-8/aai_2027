"""Export only manuscript dependencies with main.tex at the archive root."""
from pathlib import Path
import argparse,zipfile
ROOT=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();a.add_argument('--out',type=Path,default=ROOT/'releases/AgriAI2027_Overleaf_Source.zip');opt=a.parse_args()
source=ROOT/'manuscript'
files=[source/p for p in ['main.tex','routing_table_rows.tex','references.bib','aaai2027.sty','aaai2027.bst']]
files+=sorted(p for p in (source/'figures').glob('*.pdf') if not p.name.startswith('._'))
assert all(p.is_file() for p in files)
opt.out.parent.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(opt.out,'w',zipfile.ZIP_DEFLATED) as z:
 for p in files:z.write(p,p.relative_to(source).as_posix())
 z.writestr('README_OVERLEAF.txt','Import this ZIP as a new Overleaf project. Main document: main.tex. Compiler: pdfLaTeX. Bibliography: BibTeX (normally automatic). The title is unchanged; alternatives are provided separately. The paper is an AI-assisted six-page professor-review draft. Public whole-boll routing results are measured; local lint and specialist validation remain outstanding. Data, feature caches, page renders and compiled PDFs are excluded.\n')
with zipfile.ZipFile(opt.out) as z:
 assert z.testzip() is None
 assert 'main.tex' in z.namelist()
assert opt.out.stat().st_size<1_000_000
print(f'{opt.out}: {opt.out.stat().st_size:,} bytes; {len(files)+1} files')
