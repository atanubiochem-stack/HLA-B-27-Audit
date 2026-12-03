# Data Dictionary (`./data/`)

All patient-level and encounter-level files are strictly de-identified prior to release (`DER-0001..DER-2475`, `VAL-0001..VAL-1011`, `HS-0001..HS-0562`, `PAIR-01..PAIR-57`). Hospital Central Registration (CR) numbers, patient names, and free-text personal identifiers have been removed under Institutional Ethics Committee approval (`IEC/AIIMS/Kalyani/certificate/2025/385`; `NECRBHR EC/NEW/INST/2023/WB/0371`).

## 1. De-Identified Clinical Cohorts & Repeat Audits

### `cohort_2024_2025_derivation_deid.csv` (`2,475` unique index patients x `26` columns)
- `study_id`: Pseudonym (`DER-0001` to `DER-2475`).
- `year`: Calendar year (`2024` or `2025`).
- `age_years`: Patient age in years at index HLA-B27 test.
- `gender`: Biological sex (`M` / `F`).
- `dept`: Referring clinical department.
- `patientstatus`: Encounter care setting (`OPD` / `IPD`).
- `hla_dt`: Specimen collection/index timestamp.
- `hla_pos`: Binary HLA-B27 SSP-PCR outcome (`1` = Positive, `0` = Negative).
- `enc_tot`: Total HLA-B27 encounters for the patient within the derivation wave.
- `crp_num`, `crp_flag`, `crp_diff`, `crp_elev`, `crp_14d`: Closest Serum CRP (`mg/L`), censoring state (`numeric`, `left_censored`, `right_censored`, `missing`), time offset relative to HLA-B27 (`days`; negative = CRP drawn before HLA-B27), binary elevation (`>5.0 mg/L`), and `±14`-day availability indicator (`True`/`False`).
- `esr_num`, `esr_diff`, `esr_elev`, `esr_14d`: Closest Q1/Q3 2024 ESR (`mm/h`), day offset, uniform binary elevation (`>20.0 mm/h`), and `±14`-day availability indicator.
- `any_marker_14d`, `both_markers_14d`, `any_marker_elev_14d`: Composite `±14`-day CRP/ESR availability and elevation indicators.
- `rf_num`, `rf_flag`, `rf_diff`, `rf_pos`, `rf_14d`: Closest Rheumatoid Factor (`IU/mL`), censoring state, day offset, seropositivity (`>14.0 IU/mL`), and `±14`-day availability indicator.

### `cohort_2026_validation_deid.csv` (`1,011` unique validation patients x `29` columns)
- Same core biomarker schema as derivation, plus:
  - `val_dt`: LIS result validation timestamp.
  - `is_dec2025_draw_val2026`: Indicates the `25` December 5–31, 2025 draws finalized during January–March 2026.
  - `is_prior_2024_2025_patient`: Marks the `15` cross-period repeat patients excluded to form the strictly incident 2026 validation cohort (`n = 996`).
  - `esr_flag`: ESR censoring flag across the `9` 2026 ESR LIS exports.

### `repeat_encounters_audit_deid.csv` (`57` repeat requisition pairs x `12` columns)
- `Repeat_Scope`, `Patient_Pseudonym`, `Age_Enc1`, `Sex`, `Dept_Enc1`, `Date_Enc1`, `Result_Enc1`, `Dept_Enc2`, `Date_Enc2`, `Result_Enc2`, `Interval_Days`, `Concordant`.

## 2. Institutional hsCRP & Paired Method Comparison (`hsCRP` Audit)

- `hscrp_cohort_distribution_deid.csv` (`562` deduplicated Ortho Vitros `Two-Point Rate Immunoturbidimetric` hsCRP assays, Dec 2023–Nov 2026; `8` columns): `hsCRP_Deid_ID`, `year`, `dept`, `patientstatus`, `machinename`, `val_raw`, `hs_num` (`mg/L`), `hs_type` (`lt` `<0.300`, `gt` `>15` or `>155`, `exact`).
- `hscrp_vs_conv_paired_deid.csv` (`57` 2026 paired Vitros Fixed-Point CRP vs. hsCRP draws `<=24 h`, including `5` same-tube splits; `15` columns): `Pair_ID`, `Window_Group`, `same_tube`, `diff_h`, `abs_h`, `dept`, `patientstatus`, `machinename_conv`, `machinename_hs`, `crp_raw`, `crp_num`, `crp_type`, `val_raw`, `hs_num`, `hs_type`.
- `hscrp_audit_summary_deid.csv` (`15` summary metrics x `2` columns).

## 3. Analytical Internal QC & Orthogonal RT-PCR Verification

- `vitros_crp_monthly_cv_2025_2026.csv` (`14` months, Aug 2025–Sep 2026 x `5` columns): `Month`, `Vitros_46000847_L1_CV`, `Vitros_46000847_L2_CV`, `Vitros_46001742_L1_CV`, `Vitros_46001742_L2_CV`.
- `rt_pcr_repeat_verification_deid.xlsx`: Raw exported multi-sheet dataset from **Bio-Rad CFX Opus 96 Dx** (`CFX Maestro v2.3.25.0413`, serial `783BR20677`) running **Hi-PCR HLA-B27 Probe PCR Kit (`HiMedia MBPCR202`)** across `14` plate wells (`A09–G10`: `2` NTC, `2` Pos Ctrl, and duplicate wells for all `5` available archived discordant extracts: `25/616`, `26/461`, `24/656`, `24/566`, `25/731`). Sheets: `QuantRFU-FAM`, `QuantRFU-HEX`, `QuantCq-0`, `QuantSum-0`, `EndPoint-FAM`, `EndPoint-HEX`, `AllelicD-ADSheet`, `Run Information`, etc.
- `rt_pcr_repeat_summary_deid.csv` (`14` wells x `9` columns): `Well`, `Content`, `Sample`, `FAM_Cq`, `HEX_Cq`, `FAM_End_RFU`, `HEX_End_RFU`, `Subject_Pair`, `RT_PCR_Verdict`.

## 4. Derived Manuscript & TRIPOD Validation Tables

- `tripod_logit_equations.csv`: Complete Newton-Raphson IRLS regression weights (`Beta`, `SE`, `aOR`, `p_value`, `Recal_2026_Intercept`) for Models B and C.
- `dca_2026_validation.csv`: Decision Curve Analysis (`1%–45%` thresholds) comparing Recalibrated Model C, Recalibrated Model B, and Test-All in incident `2026` validation (`n = 642`).
- `clinchem_table1_baseline_specialty.csv`, `clinchem_table2_biomarker_stratification.csv`, `clinchem_table3_multivariable_tripod.csv`: Tables 1–3 formatted for *Clinical Chemistry*.
- `manuscript_table1_baseline.csv` through `manuscript_table6_discordant_repeats.csv` and `option1_statistical_report.txt`: Complete reproducible statistical verification tables and audit printout.
