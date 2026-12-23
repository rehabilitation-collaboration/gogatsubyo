# Is Gogatsubyo Real?

A 16-Year Analysis of Monthly Suicide Patterns in Japan

**Corrected and rewritten (December 2026).** The present version of the paper, its code and results are in [`v3/`](v3/README.md), and [`CORRECTIONS.md`](CORRECTIONS.md) lists what was corrected. The version first posted on SSRN (abstract 7112321) is kept under the tag `v1.0-as-posted`, and the corrected version of 11 December 2026 under `v2.0-corrected`.

Everything below this notice, and the files outside `v3/` other than `CORRECTIONS.md` and `data/`, belong to those earlier versions and are kept unchanged for the record.

## Overview

This repository contains the data, analysis code, and manuscript for our study examining whether gogatsubyo (五月病, "May sickness") — a widely recognized Japanese cultural concept — can be seen in population-level suicide statistics.

## Key Findings

- May suicides are significantly elevated relative to December (IRR=1.282, P<0.001); no difference from March was detected in all ages, but May was higher than March under age 20 and at 80 and over
- The 20–29 age group has the lowest May estimate, but it is not detectably different from that of the other ages combined; the age groups differ mainly because the estimate is highest at 70–79
- Work-related suicides rise in May, also among 20–29-year-olds, but so do suicides with several other causes, and no difference from March was detected; whether school-related suicides exceed those in December depends on the model, and they are less frequent in May than in March
- These data neither confirm nor refute gogatsubyo

## Data Sources

- **Suicide statistics**: Ministry of Health, Labour and Welfare "Basic Data on Suicide in Communities" (2009–2024)
- **Population data**: Statistics Bureau of Japan (2009–2024)

## Repository Structure

```
data/           - Processed data files and the Vital Statistics and population source files
scripts/        - Analysis and visualization code
output/         - Figures, tables, and manuscript PDF
manuscript.md   - Full manuscript text
```

## Requirements

- Python 3.14.3
- numpy 2.4.2, scipy 1.17.1, statsmodels 0.14.6, matplotlib 3.10.8, openpyxl 3.1.5, xlrd 2.0.2, weasyprint 68.1, markdown 3.10.2

## How to Reproduce

Run from the repository root, in this order:

```
python scripts/download_mhlw_zips.py          # monthly MHLW files (192 zips, about 300 MB) -> data/mhlw_monthly_zips/
python scripts/parse_monthly_data.py          # -> data/suicide_monthly_age_sex_cause.csv
python data/population/parse_population.py    # -> data/population/population_by_age_group_2009_2024.csv
python scripts/exploratory.py                 # Table 1
python scripts/analysis.py                    # Tables 2 and 3
python scripts/sensitivity.py                 # Table 4
python scripts/correction_checks.py           # the other numbers in the text -> output/correction_checks.json
python scripts/manuscript_figures.py          # Figures 1 to 3
python scripts/generate_pdf.py                # output/manuscript.pdf
```

The first two steps can be skipped: the parsed CSV files are in the repository. The MHLW files are the national tables by date of suicide (provisional for 2009–2017, final for 2018–2024).

## Series

This study is part of the "Japanese Folk Beliefs and Public Health Data" series:
1. [Yakudoshi (厄年)](https://github.com/rehabilitation-collaboration/yakudoshi-v2)
2. [Rokuyo × Birth (六曜)](https://github.com/rehabilitation-collaboration/rokuyo-birth)
3. [Higan Temperature (彼岸)](https://github.com/rehabilitation-collaboration/higan-temperature)
4. **Gogatsubyo (五月病)** ← this repository

## License

CC BY 4.0

## Author

Mizuki Shirai, MHS — Specified Nonprofit Corporation Rehabilitation Collaboration
