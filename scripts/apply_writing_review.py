"""Reproduce the prose edit from its frozen source; choose an output explicitly."""
from pathlib import Path
import argparse,subprocess,json
R=Path(__file__).resolve().parents[1];ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
s=subprocess.check_output(['git','show','5ea87e6:manuscript/main.tex'],cwd=R,text=True)
for change in json.loads((R/'research/writing_and_fold_review_2026_11_18/prose_edits.json').read_text()):
 assert s.count(change['before'])==1,change['before'];s=s.replace(change['before'],change['after'])
a.out.write_text(s);print(a.out)
