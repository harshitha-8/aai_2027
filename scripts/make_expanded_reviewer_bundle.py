"""Cached numerical addendum; public records only; no repository publication."""
from pathlib import Path
import io,zipfile,json,hashlib
from archive_inputs import reviewer_archive_bytes
R=Path(__file__).resolve().parents[1];out=R/'releases/AgriAI2027_Writing_Review_Reproduction.zip'
readme='''# Expanded reviewer reproduction package

Read docs/WRITING_AND_FOLD_REVIEW.md for the latest presentation review and docs/EXPANDED_EVALUATION_REVIEW.md for the experimental results. The archive is available for author-controlled sharing on request; supplementary upload support has not been verified.

This package contains cached public numerical evidence for the frozen 40-image experiment, five-fold RF and HGB outer evaluations on 227 eligible images, and the additional post-hoc native-area calibration control. It is not a second dataset or field validation. Repository visibility is unchanged. No private UAV images, GPS tables, credentials or Git history are included.

Use Python 3.12, install requirements_recorded.txt, then run:

    python scripts/reproduce_expanded_cached.py --out replay_output

The command reconstructs cached routing/prior actions and checks all pooled/per-fold MAEs, parent-bootstrap intervals, repeated-seed random distributions and native-calibration results. It needs no raw images or model loading. The fitted models are included for inspection; load joblib files only from a trusted source.

Public imagery/annotations: Adke et al. (2022), Sensors 22(10):3688, https://doi.org/10.3390/s22103688 ; data https://doi.org/10.6084/m9.figshare.19665096.v1 , CC BY 4.0. Reference masks are whole-boll polygon unions, not lint area or boll-count labels. Raw public images are not included in this cache-only ZIP. Full retraining scripts require the configured public dataset paths in the original checkout and refuse to overwrite completed studies. Source-parent filename groups are not verified independent plants or fields.

The new studies are explicitly post-hoc. Native-area OLS calibration was specified after inspecting HGB fold-0 area bias; it changes neither masks nor routing. Conditional bootstrap intervals do not include fitting variability. No HGB inference timings were measured.

The author must share this ZIP through a permitted reviewer route; it has not been uploaded to a conference automatically. Professor placeholders remain in the paper at the author's request and must be completed manually. No oral-selection or acceptance claim is made.
'''
# Package the fitted study's recorded environment, not this packaging machine.
requirements=(R/'research/posthoc_nested_grouped_cv_2026_11_18/requirements_recorded.txt').read_text()
entries={}
# The retained package embeds all frozen inputs, so older ZIPs may be retired.
with zipfile.ZipFile(io.BytesIO(reviewer_archive_bytes(R, 'AgriAI2027_Reviewer_Reproduction.zip'))) as z:
 for name in z.namelist():
  if name in ['README_REVIEWER.md','requirements_recorded.txt','PACKAGE_SHA256.json']:continue
  entries[name]=z.read(name)
for directory in ['results/posthoc_nested_grouped_cv_2026_11_18','results/posthoc_boosted_refiner_2026_11_18','results/posthoc_refiner_calibration_2026_11_18']:
 for p in (R/directory).rglob('*'):
  if p.is_file() and not p.name.startswith('._') and p.suffix in ['.csv','.json','.joblib']:entries[p.relative_to(R).as_posix()]=p.read_bytes()
for directory in ['research/posthoc_nested_grouped_cv_2026_11_18','research/posthoc_boosted_refiner_2026_11_18']:
 for name in ['protocol.json','calibration_addendum_protocol.json']:
  p=R/directory/name
  if p.exists():entries[p.relative_to(R).as_posix()]=p.read_bytes()
for rel in ['docs/WRITING_AND_FOLD_REVIEW.md','research/writing_and_fold_review_2026_11_18/rounding_audit.json','research/writing_and_fold_review_2026_11_18/selected_public_cases.csv','research/writing_and_fold_review_2026_11_18/fold_figure_specification.json','research/writing_and_fold_review_2026_11_18/public_case_specification.json','docs/EXPANDED_EVALUATION_REVIEW.md','experiments/posthoc_nested_grouped_cv.py','experiments/posthoc_boosted_refiner.py','experiments/replay_posthoc_grouped_cv.py','experiments/replay_boosted_refiner.py','experiments/calibrate_posthoc_native_refiners.py','scripts/reproduce_expanded_cached.py','scripts/fetch_public_routing_data.py','scripts/fetch_figshare_cotton_validation.py','results/public_cotton_stress_test/manifest.csv','research/cvf_beyond_green_2026_11_18/publisher_export.bib']:
 entries[rel]=(R/rel).read_bytes()
entries['README_REVIEWER.md']=readme.encode();entries['requirements_recorded.txt']=requirements.encode()
checks={n:hashlib.sha256(b).hexdigest() for n,b in entries.items()}
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for n,b in entries.items():z.writestr(n,b)
 z.writestr('PACKAGE_SHA256.json',json.dumps(checks,indent=2)+'\n')
print(out,out.stat().st_size)
