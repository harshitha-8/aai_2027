"""Small active Overleaf project plus the current reviewer reproduction package."""
from pathlib import Path
import re,zipfile
from archive_inputs import reviewer_archive_bytes
R=Path(__file__).resolve().parents[1];S=R/'manuscript';out=R/'releases/AgriAI2027_Writing_Review_Overleaf.zip'
tex=(S/'main.tex').read_text()
readme='''Import this archive as a NEW Overleaf project. Main document: main.tex. Compiler: pdfLaTeX. The clean compiled PDF has six US-letter pages, three figures, four tables, one algorithm and 19 references. The AAAI 2027 .sty and .bst are byte-identical to the supplied AuthorKit27.zip.

The source preserves the original measured table cells and adds explicitly post-hoc five-fold grouped evaluation over 227 images and a 200-stage boosted-refiner check. Better IoU did not imply better raw area measurement; all unfavourable outcomes are reported. Figures use real public imagery, and the risk/outer-fold figure has 9.2 pt source labels and outlined text. No private UAV pictures or raw data are in this archive.

Author-requested printed placeholders remain in main.tex: ProfessorName, ProfessorAffiliation, ProfessorEmail. Complete those three fields manually before submission. No funding was invented. This is an AI-assisted author-review draft; no human-only-authorship or acceptance certification is made.

REVIEWER_REPRODUCTION.zip contains cached numerical evidence and a cached replay command for reviewer sharing. The repository remains private; the ZIP has not been submitted automatically. WRITING_AND_FOLD_REVIEW.md records the latest prose, figure, publisher and rounding checks. The reproduction archive is available on request; no supplementary-upload route is assumed. EXPANDED_EVALUATION_REVIEW.md records the fitting/evaluation stage.
'''
# Read before opening `out`: the fallback is embedded in that same archive.
reviewer_bytes = reviewer_archive_bytes(R, 'AgriAI2027_Writing_Review_Reproduction.zip')
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for name in ['main.tex','references.bib','aaai2027.sty','aaai2027.bst']:z.write(S/name,name)
 for name in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}',tex):z.write(S/name,name)
 z.writestr('README_OVERLEAF.txt',readme)
 z.write(R/'docs/EXPANDED_EVALUATION_REVIEW.md','EXPANDED_EVALUATION_REVIEW.md')
 z.write(R/'docs/WRITING_AND_FOLD_REVIEW.md','WRITING_AND_FOLD_REVIEW.md')
 z.writestr('REVIEWER_REPRODUCTION.zip',reviewer_bytes)
 # Optional editable public RF architecture. main.tex uses the ready PDF.
 arch=(R/'figures_src/verification_architecture_paper.tex').read_text().replace('../manuscript/figures/assets','../figures/assets')
 z.writestr('figures_src/verification_architecture_paper.tex',arch)
 for name in ['verification_architecture_paper_picture.tex','plotneuralnet/Box.sty','plotneuralnet/LICENSE']:z.write(R/'figures_src'/name,'figures_src/'+name)
 for name in ['evaluated_public_input.png','evaluated_public_preview.png','evaluated_public_fast.png','evaluated_public_rf.png','evaluated_public_provenance.json']:z.write(S/'figures/assets'/name,'figures/assets/'+name)
 for directory in ['posthoc_nested_grouped_cv_2026_11_18','posthoc_boosted_refiner_2026_11_18']:
  for name in ['policy_metrics_pooled_and_per_fold.csv','paired_comparisons_pooled_and_per_fold.csv','diagnostics.json']:z.write(R/'results'/directory/name,'ANALYSIS/'+directory+'/'+name)
with zipfile.ZipFile(out) as z:assert z.testzip() is None
assert out.stat().st_size<49_000_000
print(out,out.stat().st_size)
