"""
One-command public reproducibility runner for the HLA-B27 diagnostic stewardship audit.
Executes all Stage-2 statistical verification and figure-generation scripts directly from ./data/
into ./outputs/ without requiring restricted institutional raw LIS files.
"""
import os
import sys
import subprocess

REPO_ROOT = os.path.abspath(os.path.dirname(__file__))
S2_DIR = os.path.join(REPO_ROOT, "scripts", "stage2_reproducible_analysis")
OUT_DIR = os.path.join(REPO_ROOT, "outputs")
os.makedirs(OUT_DIR, exist_ok=True)

steps = [
    ("Computing cohort summary, marker stratification, and TRIPOD model checks", "compute_manuscript_tables_complete.py", "reproduced_tables_report.txt"),
    ("Generating primary & drift figures (300 DPI)", "generate_manuscript_figures.py", None),
    ("Generating LIS stewardship workflow diagram (Fig S3)", "generate_figS3.py", None),
    ("Generating Bio-Rad CFX Opus 96 Dx RT-PCR verification figure (Fig S6 / ClinChem S9)", "generate_figS6.py", None),
    ("Generating institutional hsCRP audit & Passing-Bablok figure (Fig S7 / ClinChem S10)", "generate_figS7_hscrp.py", None),
]

for desc, script_name, log_name in steps:
    print(f"==> {desc} ({script_name})...")
    spath = os.path.join(S2_DIR, script_name)
    res = subprocess.run([sys.executable, "-B", spath], cwd=S2_DIR, capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stdout)
        print(res.stderr)
        raise RuntimeError(f"Failed executing {script_name} (exit {res.returncode})")
    if log_name:
        with open(os.path.join(OUT_DIR, log_name), "w", encoding="utf-8") as lf:
            lf.write(res.stdout)
        print(f"    Saved console summary -> outputs/{log_name}")
    else:
        for ln in res.stdout.strip().splitlines():
            print("   ", ln)

fig_dir = os.path.join(OUT_DIR, "figures_300dpi")
pngs = sorted([f for f in os.listdir(fig_dir) if f.endswith(".png")]) if os.path.isdir(fig_dir) else []
print(f"\nREPRODUCIBILITY RUN COMPLETE (EXIT 0): {len(pngs)} figures generated in outputs/figures_300dpi/.")
