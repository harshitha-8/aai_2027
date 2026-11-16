"""Standalone Overleaf architecture project with actual PlotNeuralNet dependency."""
from pathlib import Path
import zipfile,argparse
R=Path(__file__).resolve().parents[1];a=argparse.ArgumentParser();a.add_argument('--out',type=Path,default=R.parent/'AgriAI2027_Architecture_TikZ.zip');args=a.parse_args()
wrapper=(R/'figures_src/verification_architecture_paper.tex').read_text().replace('../manuscript/figures/assets','assets').replace('verification_architecture_paper_picture.tex','architecture.tex')
with zipfile.ZipFile(args.out,'w',zipfile.ZIP_DEFLATED) as z:
 z.writestr('main.tex',wrapper);z.write(R/'figures_src/verification_architecture_paper_picture.tex','architecture.tex')
 for name in ['Box.sty','LICENSE']:z.write(R/'figures_src/plotneuralnet'/name,'plotneuralnet/'+name)
 for name in ['uav_pre_input.png','uav_post_input.png','uav_post_preview.png','uav_post_fast_mask.png','uav_post_rf_mask.png','architecture_uav_provenance.json']:z.write(R/'manuscript/figures/assets'/name,'assets/'+name)
 z.write(R/'manuscript/figures/verification_pipeline.pdf','architecture.pdf');z.write(R/'manuscript/figures/verification_pipeline.png','preview.png');z.write(R/'docs/ARCHITECTURE_OVERLEAF.md','README.md')
with zipfile.ZipFile(args.out) as z:assert z.testzip() is None
print(f'{args.out}: {args.out.stat().st_size:,} bytes')
