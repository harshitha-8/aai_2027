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
 for name in ['REVIEW_RESPONSE.md','CITATION_AUDIT.md','REPRODUCIBILITY.md','FINAL_REVIEW.md','PRIOR_REVIEWS_RESPONSE.md','COMPARATIVE_SCIENTIFIC_REVIEW.md','TEST_FIGURE_REVISION.md','LATEST_REVIEW_RESPONSE.md','COMPLETION_REVIEW_RESPONSE.md','PRESENTATION_REVIEW_RESPONSE.md','FINAL_FIGURE_REVIEW.md','UAV_ACQUISITION_STRIP.md','FINAL_SCIENTIFIC_ASSESSMENT.md','SELF_CITATION_AND_LAYOUT_REVIEW.md','INTERVAL_AND_SCOPE_REVIEW.md']:z.write(ROOT/'docs'/name,name)
 # Optional independently compilable architecture; main.tex uses its ready PDF.
 arch=(ROOT/'figures_src/verification_architecture_paper.tex').read_text().replace('../manuscript/figures/assets','../figures/assets')
 z.writestr('figures_src/verification_architecture_paper.tex',arch)
 z.write(ROOT/'figures_src/verification_architecture_paper_picture.tex','figures_src/verification_architecture_paper_picture.tex')
 for name in ['Box.sty','LICENSE']:z.write(ROOT/'figures_src/plotneuralnet'/name,'figures_src/plotneuralnet/'+name)
 z.write(ROOT/'docs/ARCHITECTURE_OVERLEAF.md','ARCHITECTURE_OVERLEAF.md')
 for name in ['evaluated_public_input.png','evaluated_public_preview.png','evaluated_public_fast.png','evaluated_public_rf.png','evaluated_public_provenance.json']:z.write(source/'figures/assets'/name,'figures/assets/'+name)
 for p in sorted((ROOT/'results/interval_review').glob('*')):
  if p.is_file() and not p.name.startswith('._'):z.write(p,'ANALYSIS/interval_review/'+p.name)
 for name in ['development_feature_ablation.csv','sensitivity_summary.json']:z.write(ROOT/'results/comparative_review'/name,'ANALYSIS/'+name)
 z.write(ROOT/'research/comparative_review_2026_11_17/additional_analysis_protocol.json','ANALYSIS/additional_analysis_protocol.json')
 for name in ['dense_curves.csv','compute_operating_points.csv','provenance.json','figure_specification.json']:z.write(ROOT/'results/dense_test_routing'/name,'ANALYSIS/dense_test_routing/'+name)
 for p in sorted((ROOT/'results/area_calibration_review').glob('*')):
  if p.is_file() and not p.name.startswith('._'):z.write(p,'ANALYSIS/area_calibration_review/'+p.name)
 z.write(ROOT/'releases/AgriAI2027_Reviewer_Reproduction.zip','REVIEWER_REPRODUCTION.zip')
 for p in sorted((ROOT/'results/completion_review').glob('*')):
  if p.is_file() and not p.name.startswith('._'):z.write(p,'ANALYSIS/completion_review/'+p.name)
 z.writestr('READ_BEFORE_SUBMISSION.txt','Author-confirmed printed placeholders remain in main.tex: ProfessorName, ProfessorAffiliation, ProfessorEmail. Complete them manually before upload. Repository remains private. Share REVIEWER_REPRODUCTION.zip only through a permitted reviewer-access route; it has not been uploaded automatically. Current Figure 2 uses explicitly requested 8-point labels and 7-point operating-point annotations, a documented exception to general 9-point author-kit guidance. Scientific limitations remain: one public dataset, 40 test images, weak estimators, and no measured agricultural decision outcome. No new statistics were computed for the plot; all paired intervals are cached. No 227-image routing cross-validation result is claimed. See FINAL_SCIENTIFIC_ASSESSMENT.md.\n')
 z.writestr('README_OVERLEAF.txt','Import as a NEW Overleaf project. Main document main.tex; compiler pdfLaTeX. Current paper is six pages including 18 references, four figures, three tables and Algorithm 1. Supplied AAAI 2027 style files are unchanged. Table captions are below tables. Architecture illustrates the evaluated public 500x500 input. The acquisition crop strip and identical-value table are removed; their finding is retained in the Introduction. The public-data architecture and cached paired-interval plot are the active revised figures. The new calibration, area-prior and randomized-order timing analyses are post-hoc, with original model weights unchanged. Replace the three Professor fields in main.tex before submission. See INTERVAL_AND_SCOPE_REVIEW.md for the latest scope and figure review. See SELF_CITATION_AND_LAYOUT_REVIEW.md for the preceding citation, shared-data, caption and layout revision. See FINAL_SCIENTIFIC_ASSESSMENT.md for the preceding review response and remaining empirical limitations. See FINAL_FIGURE_REVIEW.md for the exact figure requests and font-size exception; see PRESENTATION_REVIEW_RESPONSE.md for preceding comments, numerical checks and reviewer-sharing step. See LATEST_REVIEW_RESPONSE.md for earlier review points and remaining empirical limits. Full data/code remain in the repository; analysis summaries and editable architecture sources are included. AI-assisted author-review manuscript; no acceptance or human-only authorship certification.\n')
with zipfile.ZipFile(opt.out) as z:
 assert z.testzip() is None and 'main.tex' in z.namelist();n=len(z.namelist())
assert opt.out.stat().st_size<49_000_000
print(f'{opt.out}: {opt.out.stat().st_size:,} bytes; {n} files')
