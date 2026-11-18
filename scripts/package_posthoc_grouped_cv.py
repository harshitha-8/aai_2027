"""Create a new cached-reviewer addendum; never replace the frozen paper bundles."""
from pathlib import Path
import hashlib,json,zipfile,importlib.metadata
R=Path(__file__).resolve().parents[1]
OUT=R/'releases/AgriAI2027_Posthoc_GroupedCV_Reviewer.zip'
S=R/'results/posthoc_nested_grouped_cv_2026_11_18'
P=R/'research/posthoc_nested_grouped_cv_2026_11_18'
readme='''# Post-hoc grouped-evaluation addendum (18 November 2026)

Read research/posthoc_nested_grouped_cv_2026_11_18/REPORT.md first.
This is a separate cached numerical reproduction package, not an Overleaf project or an updated manuscript. All frozen manuscript text, figures, tables, PDFs and previous ZIPs remain unchanged. It covers the authorized post-hoc internal evaluation on all 227 eligible public images, five parent-hash-bin outer folds and fixed inner train/development splits. It is not external validation or a second dataset.

## Check the numbers without images

Use a fresh Python 3.12 environment, install requirements_recorded.txt, then run:

    python experiments/replay_posthoc_grouped_cv.py --out replay_output

This reconstructs all routing/area-control actions from cached inner-development and outer predictions, verifies parent separation and capacities, and replays pooled/per-fold MAEs, paired 2,000-parent-bootstrap intervals and 1,000-seed random distributions. It does not read public images or deserialize models. Verification logs and the initial protocol are included. The ZIP has no Git history, credentials or private UAV images/metadata.

## Scope of reproduction

Public source: Adke et al. (2022), Sensors 22(10):3688,
https://doi.org/10.3390/s22103688 . Images/annotations:
https://doi.org/10.6084/m9.figshare.19665096.v1 , CC BY 4.0.
The measured target is whole-boll polygon-union image area, not lint area or counts. Source-parent filename groups are not verified sites/plants. All 44 previously inspected validation parents remain excluded.

The new training script and five fitted model bundles are supplied for inspection. Full image-based retraining uses experiments/posthoc_nested_grouped_cv.py in the original Git checkout, with the public data path configured there; it refuses to overwrite a completed study. Fetch scripts and the previous public validation manifest are included for provenance. Raw public images/masks are not in this cache-only ZIP. Forest/feature extraction provenance, source hashes and package versions are in the protocol. No new inference timing was measured; elapsed fitting times are not latency benchmarks.

Only load joblib model files from a source you trust. The replay command above does not load them.

The repository remains private. This ZIP must be attached or otherwise shared with reviewers by the author; its creation does not make it reviewer-accessible. The supplied CVF BibTeX is saved separately, without modifying the manuscript bibliography. No acceptance or oral-selection claim is made.
'''
(P/'README_REVIEWER.md').write_text(readme)
packages=['numpy','pandas','scikit-learn','scipy','Pillow','joblib','threadpoolctl']
requirements='\n'.join(name+'=='+importlib.metadata.version(name) for name in packages)+'\n'
(P/'requirements_recorded.txt').write_text(requirements)
paths=[]
for root in [S,P]:
 for p in root.rglob('*'):
  if p.is_file() and not p.name.startswith('._') and p.suffix in ['.csv','.json','.joblib','.md','.txt'] and p.name != 'bundle_verification.json':
   paths.append(p)
for rel in ['experiments/posthoc_nested_grouped_cv.py','experiments/replay_posthoc_grouped_cv.py',
 'experiments/report_posthoc_grouped_cv.py','experiments/run_public_routing.py','experiments/evaluate_masks.py',
 'scripts/fetch_public_routing_data.py','scripts/fetch_figshare_cotton_validation.py','scripts/package_posthoc_grouped_cv.py',
 'results/public_routing_v1/manifest.csv','results/public_cotton_stress_test/manifest.csv',
 'research/cvf_beyond_green_2026_11_18/publisher_export.bib','research/cvf_beyond_green_2026_11_18/retrieval_record.json']:
 paths.append(R/rel)
manifest={p.relative_to(R).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
with zipfile.ZipFile(OUT,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 z.writestr('README_REVIEWER.md',readme);z.writestr('requirements_recorded.txt',requirements)
 for p in paths:z.write(p,p.relative_to(R).as_posix())
 z.writestr('PACKAGE_SHA256.json',json.dumps(manifest,indent=2)+'\n')
print(OUT,OUT.stat().st_size)
