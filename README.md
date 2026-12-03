# Diagnostic Yield Erosion and C-Reactive Protein Risk Stratification in HLA-B27 Testing

Reproducible de-identified datasets, TRIPOD temporal validation code, Decision Curve Analysis, dual-analyzer Vitros CRP quality-control audit, institutional high-sensitivity CRP (hsCRP) method comparison, and **Bio-Rad CFX Opus 96 Dx** orthogonal RT-PCR verification scripts accompanying:

> **When more testing finds less: diagnostic yield erosion and C-reactive protein risk stratification in HLA-B27 testing**  
> Sumit Mukherjee, Suvajit Mondal, Sujaya Mazumder, Sibasish Sahoo, Ibanylla K. H. Hadem, Kalyan Goswami, and Atanu Kumar Dutta*  
> All India Institute of Medical Sciences (AIIMS), Kalyani, West Bengal 741245, India (`atanu.biochem@aiimskalyani.edu.in`)

---

## Key Audit & Validation Summary
1. **35-Month Cohorts (`n = 3,471` unique patients):** `2,475` derivation (2024–2025) and `996` strictly incident temporal validation (2026) patients. HLA-B27 positivity declined monotonically across 2024 (`24.14%`), 2025 (`22.19%`), and 2026 (`18.57%`, *P* = 0.002) alongside falling CRP co-testing (`74.26%` to `64.46%`) and within-clinic threshold loosening in Rheumatology (`31.63%` to `23.97%`) and General Medicine (`17.65%` to `8.40%`).
2. **ESR–CRP Paradox & Age Modification:** CRP `>5.0 mg/L` (`>0.50 mg/dL`) doubled positivity (OR `2.86`, *P* < 0.001), strongly under age 45 (`OR 3.51`) vs. `>=45 y` (`OR 1.60`, *P*_interaction < 0.001). Conversely, isolated ESR elevation (`>20 mm/h` with normal CRP; `79.4%` female) yielded `11.76%` (`aOR 1.76`, *P* = 0.08), and RF co-ordering diluted yield (`16.36%` vs. `24.93%`).
3. **Temporal Validation & Decision Curve Net Benefit:** Frozen continuous `log10(CRP)` Model C achieved `2026` validation AUC `0.739` (`slope 0.978`), restored calibration cleanly after intercept updating (`-0.314`; `CITL 0.000`, `O:E 1.000`, Brier `0.1413`), and avoided `+6.5` to `+18.9` net tests per `100` patients at `10%–15%` risk thresholds. Because `~27%` of positives had normal CRP, advisory prompts and duplicate blocks are recommended over rigid hard rejections.
4. **Vitros Drift, hsCRP Gap & RT-PCR Verification:** 14-month dual-analyzer Vitros QC logs (`median Level 1 CV 7.05%`, peaking at `10.4%`) explained the 2024 `5.1–5.5 mg/L` boundary cluster; institutional hsCRP (`n = 562`, `0.300 mg/L` LLOQ) showed `72.06%` inpatient ordering (`99.91%` HLA-B27 non-coverage) and `0.834` Passing-Bablok slope (`n = 57` paired `2026` draws, Spearman `rho = 0.9406`); orthogonal **Bio-Rad CFX Opus 96 Dx** RT-PCR (**Hi-PCR HLA-B27 Probe PCR Kit, `MBPCR202`**) resolved all `3` repeat reversals (`3/57`) as laboratory/post-extraction gel errors.

---

## Repository Structure

```text
.
├── CITATION.cff                               # Citation metadata
├── DATA_DICTIONARY.md                         # Column-level documentation of all 23 CSV/XLSX datasets
├── LICENSE                                    # MIT (code) & CC BY 4.0 (de-identified derived data)
├── README.md
├── reproduce_all.py                           # One-command public reproducibility runner (Stage-2)
├── requirements.txt                           # Pinned Python 3.14.7 dependencies
├── data/                                      # 23 strictly de-identified datasets & summary tables
└── scripts/
    ├── stage2_reproducible_analysis/          # Executes 100% from ./data/ (stats, TRIPOD, 300/600-DPI plots)
    │   ├── statistical_helpers.py
    │   ├── compute_manuscript_tables_complete.py
    │   ├── figure_export_utils.py
    │   ├── generate_manuscript_figures.py
    │   ├── generate_figS3.py
    │   ├── generate_figS6.py
    │   ├── generate_figS7_hscrp.py
    │   └── generate_clinchem_figures.py
    ├── stage1_lis_extraction_restricted/      # Reference LIS parsing scripts (require private hospital files)
    │   ├── run_manuscript_option1_analysis.py
    │   ├── analyze_hscrp_and_method_comparison.py
    │   └── generate_figS5.py
    └── stage3_manuscript_packaging/           # Word manuscript, checklist & lint builders
        ├── build_clinchem_submission_package.py
        ├── build_clinchem_checklists.py
        ├── assemble_clinchem_folder.py
        └── lint_clinchem_audit.py
```

---

## Quick Start: Reproduce Statistical Checks & Figures

```bash
pip install -r requirements.txt
python reproduce_all.py
```

All statistical models, `2026` validation diagnostics, and figures will be regenerated into `./outputs/` directly from `./data/`.

> **Note on Ethics & Data Governance:** Under Institutional Ethics Committee approval (`IEC/AIIMS/Kalyani/certificate/2025/385`; `NECRBHR EC/NEW/INST/2023/WB/0371`), raw hospital e-Hospital LIS exports (`.xls`/`.xlsx` containing identifiable Central Registration numbers and patient names) and uncropped clinical batch agarose gel photographs are withheld from public upload. Stage-1 scripts in `scripts/stage1_lis_extraction_restricted/` are included transparently for methodological inspection.
