# Airbus and Boeing in FAA Service Difficulty Reports: how does the comparison change between operators?

## What the study asks

The study uses FAA Service Difficulty Reports (SDR) from 2020 to September 2026. It asks how the Airbus/Boeing **reporting rate ratio** (IRR = Airbus / Boeing) changes from one operator to another, and how much the pooled result depends on the denominator and the statistical method.

- A reporting rate is **not** a failure risk. Operators do not report in the same way.
- The study does **not** rank the manufacturers and does not say which aircraft is safer.

Some report files and table values are in Turkish. Decision labels: `AYAKTA` = supported, `ZAYIFLADI` = partly supported, `CURUDU` = not supported. Other common words: `senaryo` = scenario (`ALT` = lower bound, `MERKEZ` = main, `UST` = upper bound), `isletmeci` = operator, `govde` = body (`Dar` = narrow, `Genis` = wide), `aksatan olay` / `n_disr` = report with a precautionary procedure code, `n_fail` = system and engine failure report, `ucak-yili` = aircraft-year.

## Folder map

| Folder | Content |
|---|---|
| `src/` | Analysis scripts |
| `data_download/` | BTS download and preparation scripts |
| `figures/` | Script for the four paper figures |
| `checks/` | FAA registry converter and independent checks |
| `data/derived/` | Derived panels, enough to rerun some models without raw data |
| `results/tables/` | Result tables. `y_*`, `z_*`, `b_*`, `t_*` belong to the current analysis |
| `results/figures/`, `results/summary.json`, numbered tables `01`-`14` | Output of the **first version** (superseded). Do not cite them |
| `docs/analysis_plans/` | Analysis plans and reports (Turkish) |
| `archive/first_version/` | Old paper and instructions |
| `tools/pdf/` | PDF build script of the old paper (not used now) |

## Data sources

| Data | Official address |
|---|---|
| FAA SDR (yearly CSV files) | https://sdrs.faa.gov and https://www.faa.gov/av-info/download_SDR |
| FAA Aircraft Registry (releasable database) | https://www.faa.gov/licenses_certificates/aircraft_certification/aircraft_registry/releasable_aircraft_download |
| BTS On-Time Performance | https://transtats.bts.gov/PREZIP/ (monthly zip files) |
| BTS Schedule B-43 Inventory | https://www.transtats.bts.gov/DL_SelectFields.aspx?gnoyr_VQ=GEH&QO_fu146_anzr=Nv4%20Pn44vr4%20Sv0n0pvny |
| BTS T-100 Segment (US carriers) | https://www.transtats.bts.gov/DL_SelectFields.aspx?gnoyr_VQ=GDM&QO_fu146_anzr=Nv4%20Pn44vr45 |

The paper uses the registry dump of 17 December 2026. The sources are updated over time, so a new download can give slightly different numbers.

## Working directories

The scripts use relative paths and expect this layout. `W` is any empty folder.

```
W/
  yeni/    <- clone of this repository (the folder name must be "yeni")
  base/    <- the first version of the repository (used by y6_rapor.py)
  bts/     <- BTS files
  is/      <- report output
  faa/     <- FAA registry files
```

```bash
git clone <this repository> W/yeni
cd W/yeni
git worktree add ../base 8966feb
mkdir -p ../bts/ay ../is ../faa ../tmp data/raw
pip install -r requirements.txt
```

Run all commands below from `W/yeni`.

## Quick run without raw data

```bash
mkdir -p data/processed ../bts
cp data/derived/b_panel.parquet data/derived/y_panel_*.parquet data/processed/
cp data/derived/ontime_ay.parquet data/derived/divert_gun.parquet ../bts/
for s in ALT MERKEZ UST; do python -I -X utf8 src/y5_models.py $s; python -I -X utf8 src/y5b_looo_yolcu.py $s; done
python -I -X utf8 src/z_A.py
python -I -X utf8 src/z_B.py
python -I -X utf8 src/z_C.py 8
python -I -X utf8 src/z_D.py
python -I -X utf8 src/b_2_modeller.py   # skips 8 acceptance tests that need the matched SDR file
```

The scripts overwrite files in `results/tables/`. Use `git diff` to compare.

All other scripts need intermediate files made from raw data.

## Full run order

Put the yearly SDR files in `data/raw/` with the names `SDR-*.csv`. Put `MASTER.txt`, `DEREG.txt` and `ACFTREF.txt` from the registry zip in `W/faa/`.

```bash
# 1. First-version pipeline (y6 compares with it; run it first because it writes numbered tables)
python -I -X utf8 src/step1_prepare.py
python -I -X utf8 src/step2_exposure.py
python -I -X utf8 src/step3_analysis.py

# 2. Registry-based panel and main models
python -I -X utf8 src/y1_sdr.py
python -I -X utf8 checks/faa_parquet.py ../faa ../faa
python -I -X utf8 src/y2_faa.py ../faa
python -I -X utf8 src/y3_match.py
python -I -X utf8 src/y4_panel.py
for s in ALT MERKEZ UST; do python -I -X utf8 src/y5_models.py $s; python -I -X utf8 src/y5b_looo_yolcu.py $s; done
python -I -X utf8 src/y6_rapor.py ..

# 3. Additional analyses
python -I -X utf8 src/z_0_tekrar.py
python -I -X utf8 src/z_A.py
python -I -X utf8 src/z_B.py
python -I -X utf8 src/z_C.py 8
python -I -X utf8 src/z_D.py
python -I -X utf8 src/z_E.py
python -I -X utf8 src/z_rapor.py

# 4. BTS data (needs curl)
python data_download/indir_ontime.py ../bts/ay ../tmp
python data_download/indir_divert_gun.py ../bts ../tmp
python data_download/indir_b43.py ../bts ../tmp
python data_download/indir_t100.py ../bts ../tmp
python data_download/kapsam.py ..
python data_download/b43_bak.py ..

# 5. Flight-based exposure
python -I -X utf8 src/b_1_panel.py
python -I -X utf8 src/b_2_modeller.py
python -I -X utf8 src/b_3_b43.py
python -I -X utf8 src/b_4_divert.py
python -I -X utf8 src/b_5_rapor.py

# 6. Exploratory: T-100 and unscheduled landing code
python -X utf8 src/t_1_t100.py
python -X utf8 src/t_2_kodA.py
python -X utf8 src/t_3_kodA_gecikme.py
python -X utf8 src/t_4_geri_donus.py

# 7. Independent checks (optional)
python checks/ek_kontrol.py ..
python checks/jk_denetim.py ..
python checks/bts_kontrol.py ..
python checks/bts_tamlik.py ..
```

`model_map.py` and `z_ortak.py` are helper modules; do not run them.

## Which script feeds which paper table

Table numbers refer to the current paper draft (main text 1-3, appendix E1-E13).

| Paper item | Script | Result files |
|---|---|---|
| Table 1 (panel) | `y4_panel.py`, `y5_models.py` | `y_unknown_yas_eksik_pay_*`; raw rates in `y02_*` |
| Table 2 (737 NG / A320ceo by operator) | `z_A.py`, `b_2_modeller.py`, `t_1_t100.py` | `z_A_*`, `b_a3_*`, `t_modeller.csv` |
| Table 3 (narrow-body pool, denominators) | `y5_models.py`, `z_C.py`, `b_2_modeller.py`, `t_1_t100.py` | `y_modeller_MERKEZ`, `z_C_*`, `b_a1*`, `b_a4_*`, `t_modeller.csv` |
| E1 (737 NG rates by operator) | no separate script; grouped from `y_panel_MERKEZ.parquet` | - |
| E2, E3 (pooled and single-operator models) | `y5_models.py` | `y_modeller_MERKEZ` |
| E4 (age measure) | `z_E.py` | `z_E_*` |
| E5 (leave-one-operator-out) | `y5_models.py`, `y5b_looo_yolcu.py` | `y_looo*` |
| E6 (lower and upper scenarios) | `y5_models.py`, `z_A.py`-`z_E.py` | `y_modeller_ALT/UST`, `z_*_UST` |
| E7 (jackknife) | `z_C.py` | `z_C_*` |
| E8 (common age groups) | `z_A.py` | `z_A_isletmeci_MERKEZ` |
| E9 (BTS departures) | `b_2_modeller.py`, `b_3_b43.py` | `b_a*`, `b_kararlar_*` |
| E10 (T-100 correction) | `t_1_t100.py` | `t_modeller.csv`, `t_t100_hucre.csv` |
| E11 (code A, text and flights) | `t_2_kodA.py`, `t_3_kodA_gecikme.py` | `t_kodA_bts.csv` |
| E12 (returns followed by SDR) | `t_3_kodA_gecikme.py` | `t_kodA_ters7.csv` |
| E13 (SDR and BTS returns per departure) | `t_4_geri_donus.py` | `t_geri_donus_irr.csv` |
| Acceptance tests and F1-F4 decisions | `y6_rapor.py` | `y_kabul_testleri.csv`, `y_karar_tablosu.csv` |

## Software

Python 3.13.0, pandas 3.1.2, numpy 2.5.5, scipy 1.18.1, statsmodels 0.15.0, patsy 1.0.3, pyarrow 26.0.1, matplotlib 3.11.2 (see `requirements.txt`).

## Known limits

- Raw SDR files, registry dumps and BTS zip files are not in the repository.
- The `y_*` intermediate files other than the panels are not included, so `b_1`, `b_3`, `b_4`, `t_*`, `y6`, `z_E` and most checks need the full run.
- On 27 December 2026, `z_A.py`, `z_B.py`, `z_D.py`, `b_2_modeller.py` and the main scenario of `y5_models.py` and `y5b_looo_yolcu.py` were rerun from `data/derived/` and gave the same model tables. The other scripts were not rerun from this package.
- `figures/make_figures.py` draws the four paper figures. Use `--data-root ..` when the clone is named `yeni`.
- The download scripts depend on the current BTS web pages and use `curl -k` (no certificate check).
- The owner name column was removed from `y_faa_audit_gen_celiski.csv`.
- BTS On-Time covers domestic flights of reporting carriers only.
- The precautionary procedure code and the code-A comparisons with BTS flights are exploratory.
