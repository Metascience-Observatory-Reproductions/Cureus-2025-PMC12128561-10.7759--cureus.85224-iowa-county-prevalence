# Reproducing data in "Prevalence of Cardiometabolic Disease in Iowa: A County-Level Analysis of Ethnic Disparities and Screening Gaps" with a random number generator

**Summary**

- **Reproduced:** all 792 cells of eight columns of the paper's Table 2 (99 Iowa counties × White, Black, Hispanic, Asian and Native American share, and diabetes, hypertension and hyperlipidemia prevalence), at the printed one-decimal precision.
- **Recipe:** NumPy's legacy generator, `np.random.seed(0)`, one uniform draw per cell, each column drawn as `np.random.uniform(low, high, 99)` from consecutive blocks of one stream.
- **What the paper says:** the values are "publicly available county-level data" drawn from "IDHHS surveillance reports and County Health Rankings". The article contains none of the words simulated, random, synthetic or seed, and no disclosure of generated values.
- **Supporting observation:** the text's quoted ranges (diabetes 6.1-10.9%, hypertension 28.1-39.0%, hyperlipidemia 25.2-39.9%) are the minimum and maximum of the generated columns; Table 2's ethnic shares sum to more than 100% in 73 of 99 counties.

## Paper

Pedagarla C., Pradeep A., Pradeep R. "Prevalence of Cardiometabolic Disease in Iowa: A County-Level Analysis of Ethnic Disparities and Screening Gaps." *Cureus* 2025; 17(6): e85224.
[doi:10.7759/cureus.85224](https://doi.org/10.7759/cureus.85224) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12128561).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 2, "Iowa Counties by Ethnicity and Disease Prevalence", lists the 99 counties. Its caption says: "This table provides demographic and disease prevalence data for each of Iowa’s 99 counties, by percentage, with regard to White residents (%), Black residents (%), Hispanic residents (%), Asian residents (%), Native American residents (%), adult diabetes prevalence (%), adult hypertension prevalence (%), adult hyperlipidemia prevalence (%), and screening desert status (Yes/No)." It continues: "These data were used to explore relationships between ethnic composition and cardiometabolic disease prevalence, and to compare disease burdens across screening desert and non-desert counties."

The Methods (Study design) call the work "a cross-sectional ecological study analyzing publicly available county-level data from all 99 counties in Iowa", and the Disease and demographic variables section says "All prevalence data were drawn from IDHHS surveillance reports and County Health Rankings". Demographics are attributed to the American Community Survey 2017-2021 estimates. The paper has no data availability statement. `table2.csv` is Table 2 as printed; `table1.csv` is Table 1.

## Finding

The eight columns are reproduced exactly, **792 of 792 cells**, by one program:

```python
import numpy as np

np.random.seed(0)
diabetes       = np.random.uniform(6, 11, 99)      # draws   0-98
hypertension   = np.random.uniform(28, 39, 99)     # draws  99-197
hyperlipidemia = np.random.uniform(25, 40, 99)     # draws 198-296
# draws 297-494: two blocks of 99 values that Table 2 does not print
white          = np.random.uniform(70, 95, 99)     # draws 495-593
black          = np.random.uniform(0.5, 10, 99)    # draws 594-692
hispanic       = np.random.uniform(1, 30, 99)      # draws 693-791
asian          = np.random.uniform(0.2, 6, 99)     # draws 792-890
native         = np.random.uniform(0.1, 3, 99)     # draws 891-989
# each value then printed to one decimal
```

- **Ranges.** Each column is uniform over a round interval: White 70-95, Black 0.5-10, Hispanic 1-30, Asian 0.2-6, Native American 0.1-3, diabetes 6-11, hypertension 28-39, hyperlipidemia 25-40. These are the roundest bounds that reproduce all 99 printed values of the column; nearby bounds may fit too.
- **Order.** The blocks follow each other in one stream, so one program drew them in this order: the three disease columns first, then the five ethnic columns. County *i* of the table takes draw *i* of each block.
- **Printing.** Values are rounded to one decimal. The paper drops a trailing zero, so "80" and "10" in Table 2 stand for 80.0 and 10.0.
- **Not described as simulated.** The paper does not say that these values were simulated or generated (`python checks.py`, check 11).
- **Chance level.** Check 9 estimates the probability that 99 unrelated one-decimal values equal each generated column; the figures run from about 10^-145 to 10^-244 per column.

Run `python replay.py` (NumPy only). It regenerates every cell, writes `compare.csv` and exits non-zero on any mismatch:

    792 of 792 cells reproduced (Table 2, 8 columns x 99 counties, np.random.seed(0), uniform draws 0-98, 99-197, 198-296, 495-989).

## Published vs generated values

First three counties and the last, generated values rounded as printed. `compare.csv` has all 99 counties, with the exact generated value and the difference for every cell.

<table>
<tr><th rowspan="2">County</th><th rowspan="2"></th><th colspan="5">Ethnic composition</th><th colspan="3">Adult prevalence</th></tr>
<tr><th>White (%)</th><th>Black (%)</th><th>Hispanic (%)</th><th>Asian (%)</th><th>Native American (%)</th><th>Diabetes Prevalence (%)</th><th>Hypertension Prevalence (%)</th><th>Hyperlipidemia Prevalence (%)</th></tr>
<tr><td rowspan="2">Adair</td><td>published</td><td>76.8</td><td>3.4</td><td>12.7</td><td>3.7</td><td>1.5</td><td>8.7</td><td>28.1</td><td>25.9</td></tr>
<tr><td>generated</td><td>76.8</td><td>3.4</td><td>12.7</td><td>3.7</td><td>1.5</td><td>8.7</td><td>28.1</td><td>25.9</td></tr>
<tr><td rowspan="2">Adams</td><td>published</td><td>81.4</td><td>10</td><td>16.2</td><td>0.9</td><td>1.4</td><td>9.6</td><td>35.5</td><td>31.5</td></tr>
<tr><td>generated</td><td>81.4</td><td>10.0</td><td>16.2</td><td>0.9</td><td>1.4</td><td>9.6</td><td>35.5</td><td>31.5</td></tr>
<tr><td rowspan="2">Allamakee</td><td>published</td><td>80</td><td>3.9</td><td>11.6</td><td>5.9</td><td>1.7</td><td>9</td><td>31</td><td>29.7</td></tr>
<tr><td>generated</td><td>80.0</td><td>3.9</td><td>11.6</td><td>5.9</td><td>1.7</td><td>9.0</td><td>31.0</td><td>29.7</td></tr>
<tr><td rowspan="2">Wright</td><td>published</td><td>83.2</td><td>5.6</td><td>8.2</td><td>2.8</td><td>2.3</td><td>10.1</td><td>30.8</td><td>26.5</td></tr>
<tr><td>generated</td><td>83.2</td><td>5.6</td><td>8.2</td><td>2.8</td><td>2.3</td><td>10.1</td><td>30.8</td><td>26.5</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The text's ranges are the columns' extremes.** The Results and the abstract give diabetes 6.1%-10.9%, hypertension 28.1%-39.0% and hyperlipidemia 25.2%-39.9%. These are exactly the minimum and maximum of the three Table 2 columns, which are the first three blocks of the stream.
2. **Ethnic shares exceed 100%.** The five shares sum to 82.1-133.9 per county (mean 106.8); 73 of 99 counties sum to more than 100%. White alone is between 70.1 and 94.5 in every county.
3. **The columns are unrelated to each other.** The largest absolute correlation among the 28 column pairs is 0.325 (Asian vs Black). Between ethnic shares and disease prevalence it ranges from -0.318 (Hispanic vs hypertension) to +0.236 (Black vs hyperlipidemia). The Results say "Counties with higher concentrations of Hispanic, Black, or Native American residents often had higher disease burdens."
4. **Named counties do not match the text.** The Results give Buena Vista and Marshall as each above 15% Hispanic with diabetes above 10%, and Crawford as above 15% Hispanic. Table 2 has Buena Vista at 3.5% Hispanic and 10.0% diabetes, Marshall at 11.8% and 6.7%, Crawford at 13.6%. The Results also say Appanoose, Monona and Decatur had diabetes above 9.5% and hypertension above 36%; Table 2 has 8.7 and 36.1, 10.1 and 37.4, and 6.7 and 34.7. Of the 43 counties above 15% Hispanic, 6 have diabetes above 9.5%.
5. **Table 1 is internally regular.** Poverty % is `10 + (row mod 10)` and Uninsured % is `5 + (row mod 5)` in all 99 rows (so no county has an uninsured rate above 15%); BP screening is "Y" in all 99. The "Screening Desert" column follows the stated rule in all 99 rows, and the 19 desert counties average 17.6% poverty and 7.6% uninsured, as the text says. Table 2's "Screening Desert" column is identical to Table 1's.
6. **Table 1 counts differ from the text.** HbA1c screening is available in 25 counties in Table 1 and 24 in the text; lipid screening in 20 and 18; both agree on 5 counties with all three services and 59 with neither HbA1c nor lipid. The Results name Appanoose and Monona as meeting all desert criteria; Table 1 lists both as "No".
7. **Table 1 does not come from the same stream.** Its numeric columns found no match in the `rngdetect` screen (`screen/out/`), and seed 0's first 30,000 draws contain no 99-draw window that splits any Yes/No column by a threshold (check 10).

## Not explained

- **Draws 297-494.** Two blocks of 99 draws between hyperlipidemia and White share match no printed column. They could be columns that were drawn and not published, or draws made for another purpose. The `rngdetect` screen of Table 1's Population, Poverty % and Uninsured % found no match in any indexed stream, so those blocks are not Table 1 columns.
- **Table 1.** Population, the Yes/No columns and the cyclic poverty and uninsured columns are not reproduced by any generator we tried (screen output in `screen/out/`, check 10). Their regularity (observation 5) is a pattern, not a generator match.
- **Which program.** Seed 0 with `uniform` is the simplest reading of the stream; an equivalent draw by any other program would give the same numbers.
- **Disclosed AI use.** The Acknowledgements say the authors used "AI-assisted tools to support data compilation, synthesis, and manuscript preparation". The paper does not say what was compiled this way.

## Open checks

- Compare Table 2 with the County Health Rankings, ACS 2017-2021 and IDHHS county figures the Methods cite. We did not download them.
- Ask whether Table 2 is a placeholder table that was meant to be replaced.
- Check whether the authors hold the underlying county file.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## Technical notes

- The generator is NumPy's legacy `RandomState` (Mersenne Twister), seeded with 0. `np.random.uniform(low, high, n)` returns `low + (high - low) * u` for `n` consecutive 53-bit doubles `u`; `replay.py` takes all 990 draws at once and cuts them into 99-draw blocks.
- MATLAB's `rng(0)` and R's `set.seed(0)` give different streams, so there is no `replay.m` or `replay.R`.
- A cell counts as reproduced when `round(generated, 1)` equals the published value. The largest absolute difference between published and generated is 0.0499 (`compare.csv`), just under half a printed step.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column 'White (%)' | `np.random.seed(0)`, then `70 + 25 * np.random.random_sample(594)` | — | 495–593 | 99 of 99 |
| F1B2 | Table 2, column 'Black (%)' | `np.random.seed(0)`, then `0.5 + 9.5 * np.random.random_sample(693)` | — | 594–692 | 99 of 99 |
| F1B3 | Table 2, column 'Hispanic (%)' | `np.random.seed(0)`, then `1 + 29 * np.random.random_sample(792)` | — | 693–791 | 99 of 99 |
| F1B4 | Table 2, column 'Asian (%)' | `np.random.seed(0)`, then `0.2 + 5.8 * np.random.random_sample(891)` | — | 792–890 | 99 of 99 |
| F1B5 | Table 2, column 'Native American (%)' | `np.random.seed(0)`, then `0.1 + 2.9 * np.random.random_sample(990)` | — | 891–989 | 99 of 99 |
| F1B6 | Table 2, column 'Diabetes Prevalence (%)' | `np.random.seed(0)`, then `6 + 5 * np.random.random_sample(99)` | — | 0–98 | 99 of 99 |
| F1B7 | Table 2, column 'Hypertension Prevalence (%)' | `np.random.seed(0)`, then `28 + 11 * np.random.random_sample(198)` | — | 99–197 | 99 of 99 |
| F1B8 | Table 2, column 'Hyperlipidemia Prevalence (%)' | `np.random.seed(0)`, then `25 + 15 * np.random.random_sample(297)` | — | 198–296 | 99 of 99 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table2.csv`, `table1.csv` | Tables 2 and 1 as printed, with the paper's column names |
| `replay.py` | regenerates the 792 cells with NumPy and compares each; writes `compare.csv` |
| `compare.csv` | published, generated and difference for every cell |
| `checks.py` | the supporting observations above |
| `screen/` | `table1_numeric.csv` and the saved `rngdetect screen` output for it |
| `requirements.txt`, `.gitignore` | NumPy; `sources/` is not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "No external funding or institutional support was used in the completion of this work."
