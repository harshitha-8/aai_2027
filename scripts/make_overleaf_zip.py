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
 for name in ['REVIEW_RESPONSE.md','CITATION_AUDIT.md','REPRODUCIBILITY.md','FINAL_REVIEW.md','PRIOR_REVIEWS_RESPONSE.md','COMPARATIVE_SCIENTIFIC_REVIEW.md','TEST_FIGURE_REVISION.md']:z.write(ROOT/'docs'/name,name)
 # Optional independently compilable architecture; main.tex uses its ready PDF.
 arch=(ROOT/'figures_src/verification_architecture_paper.tex').read_text().replace('../manuscript/figures/assets','../figures/assets')
 z.writestr('figures_src/verification_architecture_paper.tex',arch)
 z.write(ROOT/'figures_src/verification_architecture_paper_picture.tex','figures_src/verification_architecture_paper_picture.tex')
 for name in ['Box.sty','LICENSE']:z.write(ROOT/'figures_src/plotneuralnet'/name,'figures_src/plotneuralnet/'+name)
 z.write(ROOT/'docs/ARCHITECTURE_OVERLEAF.md','ARCHITECTURE_OVERLEAF.md')
 for name in ['uav_pre_input.png','uav_post_input.png','uav_post_preview.png','uav_post_fast_mask.png','uav_post_rf_mask.png','architecture_uav_provenance.json']:z.write(source/'figures/assets'/name,'figures/assets/'+name)
 z.write(ROOT/'results/reviewer_revision/local_uav_figure_provenance.json','LOCAL_UAV_FIGURE_PROVENANCE.json')
 z.write(source/'figures/local_uav_case_gallery.pdf','EXTRA_FIGURES/Local_UAV_RGB_Fast_RF_Gallery.pdf')
 z.write(ROOT/'results/reviewer_revision/local_uav_case_diagnostics.csv','LOCAL_UAV_DIAGNOSTICS.csv')
 z.write(ROOT/'results/feature_visualization/paper_figure_provenance.json','FEATURE_MAP_PROVENANCE.json')
 z.write(ROOT/'docs/FEATURE_VISUALIZATION_DECISION.md','FEATURE_VISUALIZATION_DECISION.md')
 for name in ['development_feature_ablation.csv','sensitivity_summary.json']:z.write(ROOT/'results/comparative_review'/name,'ANALYSIS/'+name)
 z.write(ROOT/'research/comparative_review_2026_11_17/additional_analysis_protocol.json','ANALYSIS/additional_analysis_protocol.json')
 for name in ['dense_curves.csv','compute_operating_points.csv','provenance.json','figure_specification.json']:z.write(ROOT/'results/dense_test_routing'/name,'ANALYSIS/dense_test_routing/'+name)
 z.writestr('README_OVERLEAF.txt','Import ZIP as a NEW Overleaf project. Main document: main.tex. Compiler: pdfLaTeX. BibTeX automatic. Six pages including 26 references in standard 10 pt text; four figures and three tables. Includes grouped development ablation and post-hoc random-assignment sensitivity, with original final models unchanged. Architecture on page 2; exploratory acquisition map on page 3; test-only risk/compute plots on page 4; full UAV gallery on page 5. Official AAAI 2027 style files are unchanged. Title: Accept, Refine, or Defer: Budgeted Verification of Cotton-Area Measurements. Review response, citation audit and reproducibility notes are separate Markdown files, not appended to the six-page paper. Active figure PDFs are ready; optional editable PlotNeuralNet-based TikZ architecture under figures_src uses own local UAV crop illustrations. Local predicted masks have no independent references; they do not establish accuracy. EXTRA_FIGURES contains a separate export of the full six-case gallery, not appended to the six-page manuscript. Public numerical benchmark remains separately cited. This is an AI-assisted author-review draft. Local lint masks and specialist outcomes remain outstanding. Raw data, model weights, caches, page renders and compiled paper PDF are excluded. Repository visibility is unchanged; public code release after acceptance is a plan.\n')
with zipfile.ZipFile(opt.out) as z:
 assert z.testzip() is None and 'main.tex' in z.namelist();n=len(z.namelist())
assert opt.out.stat().st_size<5_000_000
print(f'{opt.out}: {opt.out.stat().st_size:,} bytes; {n} files')
