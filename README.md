# Language Crisis India: Quantitative Modeling of Language Decline and Cultural Erosion

## Overview
This project analyzes language decline in India using census time-series data and UNESCO endangerment references. It combines data engineering, statistical modeling, machine learning, clustering, and interactive analytics to identify high-risk languages and explain decline patterns.

The workflow produces:
- Cleaned and standardized language panel data
- Composite decline and vulnerability indicators
- Survival analysis outputs (Kaplan-Meier and Cox model summary)
- Forecasts for selected languages
- Random Forest decline-risk predictions
- Cluster-based decline-pattern segmentation
- An interactive Streamlit dashboard for exploration

## Objectives
- Quantify language decline trajectories over census years
- Estimate cultural erosion risk using speaker dynamics and UNESCO severity
- Identify vulnerable language groups by family and scheduled status
- Forecast short-horizon speaker trends for selected high-risk languages
- Provide decision-support outputs for policy and research use

## Repository Structure

```
Language_crisis/
  app.py
  language_decline_india.Rmd
  language_decline_india.html
  requirements.txt
  data/
    raw/
      census/
      reference/
        language_name_crosswalk.csv
        unesco_india_languages.csv
    interim/
    processed/
  outputs/
    plots/
    tables/
```

## Methodology
The analysis pipeline in `language_decline_india.Rmd` is organized into these stages:

1. Data ingestion from census Excel files
2. Language-name normalization and crosswalk-based standardization
3. UNESCO endangerment merge and panel creation
4. Feature engineering for decline and erosion metrics
5. Decline ranking and top-risk extraction
6. Survival analysis:
   - Event definition: speaker base below 10,000 or severe decline (percent change <= -50)
   - Kaplan-Meier curve and Cox proportional hazards model
7. Forecasting (time-series based) for selected languages
8. Random Forest modeling for decline probability
9. Vulnerability index construction and subgroup summaries
10. K-means clustering of decline patterns

## Data Inputs
Required source data:
- Census files in `data/raw/census/` (Excel format)
- `data/raw/reference/language_name_crosswalk.csv`
- `data/raw/reference/unesco_india_languages.csv`

Expected generated datasets:
- Interim data in `data/interim/`
- Processed panel in `data/processed/india_language_panel.csv`
- Final analytical tables in `outputs/tables/`
- Plots in `outputs/plots/`

## Key Output Artifacts
Representative outputs include:

Tables (`outputs/tables/`):
- `india_language_panel.csv` (in `data/processed/`)
- `language_risk_rankings.csv`
- `top_declining_languages_latest_year.csv`
- `survival_dataset.csv`
- `cox_model_summary.txt`
- `forecast_summary.csv`
- `rf_language_decline_predictions.csv`
- `language_vulnerability_index.csv`
- `family_vulnerability_summary.csv`
- `scheduled_status_vulnerability.csv`
- `language_clusters.csv`
- `cluster_summary.csv`

Plots (`outputs/plots/`):
- `top_declining_languages.png`
- `kaplan_meier_survival_curve.png`
- `cultural_erosion_top15.png`
- `urban_shift_top15.png`
- `rf_feature_importance.png`
- `rf_predicted_decline_languages.png`
- `vulnerability_vs_speaker_base.png`
- `family_vulnerability.png`
- `scheduled_status_vulnerability_boxplot.png`
- `cluster_elbow_method.png`
- `language_clusters.png`

## Dashboard
The Streamlit app (`app.py`) provides these sections:
- Overview
- Decline Analysis
- Urban Shift and Erosion
- Vulnerability Index
- Survival Analysis
- Forecasting
- Random Forest
- Clustering
- Language Explorer

The dashboard reads precomputed outputs from:
- `data/processed/`
- `outputs/tables/`
- `outputs/plots/`

## Prerequisites
### Python
- Python 3.10+ recommended
- Dependencies in `requirements.txt`

### R
- R 4.2+ recommended
- Core packages used by the pipeline include:
  - readxl
  - dplyr
  - tidyr
  - stringr
  - purrr
  - readr
  - ggplot2
  - janitor
  - survival
  - survminer
  - forecast
  - scales
  - randomForest
  - caret
  - cluster
  - factoextra

## Setup
### 1) Clone and enter project
```bash
git clone <your-repository-url>
cd Language_crisis
```

### 2) Set up Python environment and install dependencies
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3) Install required R packages
Run in R:
```r
install.packages(c(
  "readxl", "dplyr", "tidyr", "stringr", "purrr", "readr", "ggplot2",
  "janitor", "survival", "survminer", "forecast", "scales",
  "randomForest", "caret", "cluster", "factoextra", "rmarkdown"
))
```

## Run Instructions
### A) Run full analysis pipeline
From project root:
```bash
Rscript -e "rmarkdown::render('language_decline_india.Rmd')"
```

This regenerates processed data, analytical tables, and plots.

### B) Launch dashboard
From project root with Python environment activated:
```bash
streamlit run app.py
```

## Reproducibility Notes
- Run the R pipeline before launching the dashboard to ensure all expected artifacts are available.
- The app handles missing files gracefully, but empty sections indicate missing upstream outputs.
- Keep naming conventions in raw and reference files consistent to maximize crosswalk match quality.

## Validation Checklist
Before sharing results, verify:
- Raw census and reference files exist in required locations
- `data/processed/india_language_panel.csv` is generated
- Core outputs are present in `outputs/tables/`
- Plot assets are present in `outputs/plots/`
- Dashboard pages load without missing-data warnings

## Known Constraints
- Forecast quality depends on the number and continuity of historical observations per language.
- Some language names may remain unmatched if source labels diverge from the reference crosswalk.
- Small sample sizes in subgroup analyses can affect stability of comparative conclusions.

## Publication Readiness
This repository is structured for academic reporting and manuscript reproducibility:
- End-to-end pipeline from raw inputs to final tables and figures
- Fixed output locations for transparent review and auditability
- Documented modeling stack (survival analysis, forecasting, Random Forest, clustering)
- Scripted regeneration via a single R Markdown render command

For publication submission, it is recommended to add:
- A frozen dependency snapshot for R (for example, with `renv.lock`)
- A release tag for the exact version used in the manuscript
- A data availability statement aligned with target journal requirements
- A formal license file and citation metadata (`CITATION.cff`)

## Data Availability
The analysis uses:
- Census-based language speaker data placed in `data/raw/census/`
- UNESCO language endangerment reference metadata
- Language normalization crosswalks in `data/raw/reference/`

When publishing, include a clear statement on:
- Source authority and access date of each dataset
- Any preprocessing assumptions applied before ingestion
- Restrictions, if any, on redistribution of raw source files

## Recommended Citation
If this repository supports academic, policy, or institutional work, cite:
- The repository (including version tag or commit hash)
- The underlying source datasets (Census of India and UNESCO language endangerment references)

Template (APA style, adapt with your final details):

Author, A. A. (Year). Language Crisis India: Quantitative Modeling of Language Decline and Cultural Erosion (Version x.y.z) [Computer software]. Repository URL

BibTeX template:

```bibtex
@software{language_crisis_india,
  author  = {Author Name},
  title   = {Language Crisis India: Quantitative Modeling of Language Decline and Cultural Erosion},
  year    = {2026},
  version = {x.y.z},
  url     = {https://github.com/<user>/<repo>}
}
```

## License
Add a license file (for example, MIT, Apache-2.0, or CC BY 4.0) based on your intended usage and distribution policy.
