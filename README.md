# 401(k) Participation and Household Wealth: An Instrumental Variables Analysis

Does participating in a 401(k) cause households to hold more financial assets, or do savers just choose 401(k)s? This project answers that with two-stage least squares, using employer eligibility as the instrument. Replication and extension of Chernozhukov and Hansen (2004) for DePaul BUA 340.

**Paper:** [paper/bua340-term-paper.pdf](paper/bua340-term-paper.pdf) (corrected; the [as-submitted version](paper/bua340-term-paper-as-submitted.pdf) and [errata](paper/ERRATA.md) are alongside) · **Analysis:** [notebooks/401k-iv-analysis.ipynb](notebooks/401k-iv-analysis.ipynb)

![OLS vs IV estimates of the effect of 401(k) participation](docs/estimates.png)

## Key results

| Model | Effect of 401(k) participation on net financial assets | Robust SE | p-value |
| --- | --- | --- | --- |
| OLS, with controls | $11,965 | 1,993 | < 0.001 |
| IV / 2SLS, with controls (main estimate) | $6,621 | 2,447 | 0.007 |
| IV / 2SLS, no controls (robustness) | $27,763 | 1,985 | < 0.001 |

- Sample: 9,915 households, 1991 Survey of Income and Program Participation (SIPP). 26.2% participate in a 401(k); 37.1% are eligible.
- First stage: eligibility raises participation by 68.7 percentage points. Robust first-stage F = 7,418.8 (rule of thumb: above 10).
- OLS is about $5,344 above the IV estimate, consistent with positive omitted variable bias from unobserved saving preference.

## What is in here

- Replicates the main IV estimate (paper Task 1).
- Weak-instrument check on the first stage (paper Task 2).
- OLS vs IV comparison and omitted variable bias discussion (paper Task 3).
- Extra robustness run in the notebook: IV with no controls (see the decisions section).

## Method

```
e401 (eligibility, instrument) -> p401 (participation, treatment) -> net_tfa (net total financial assets)
controls: age, inc, educ, marr, fsize
```

First stage: `p401 ~ e401 + controls`. Second stage: `net_tfa ~ predicted p401 + controls`. Identification rests on relevance, exclusion, and monotonicity; the paper discusses each. All standard errors are heteroskedasticity-robust. Tooling: Python, pandas, statsmodels (OLS, first stage), linearmodels (`IV2SLS`).

## Decisions I made

Edit these to reflect your own reasoning before you publish.

- **2SLS, not instrumental quantile regression.** The original paper estimates effects across the wealth distribution. This project estimates the average effect for the course scope.
- **Eligibility as the instrument.** Employer policy, not the household's own saving behavior, determines eligibility, which makes the exclusion restriction plausible but not testable. The paper flags that firms offering 401(k)s may differ in other ways.
- **Robust standard errors throughout.** Asset data is heavily skewed (OLS residual skewness is about 10.9), so classical standard errors would be unreliable.
- **Kept the dollar outcome and negative values.** net_tfa and income include negatives and a long right tail; the analysis does not transform or trim them.
- **Report the no-controls IV as a robustness check.** It lands at $27,763, far above the controlled $6,621, so the estimate is sensitive to the control set. Income is the likely driver: it correlates with both eligibility (0.30) and net_tfa (0.39) in this sample.

## Run locally

```bash
git clone https://github.com/4nisarg-star/401k-iv-analysis.git
cd 401k-iv-analysis
pip install -r requirements.txt
jupyter notebook notebooks/401k-iv-analysis.ipynb
```

`data/pension.csv` is included (the 8 columns used, from the public `pension` dataset in the R `hdm` package). To rebuild it from the source: `python scripts/get_data.py`. To redraw the figure: `python scripts/make_figure.py`.

## Tests and deploy

No automated tests and no deploy; this is a static analysis repo. Verification: the notebook was re-executed end to end on the included data and reproduces every figure in the paper.

## Authors

Nisarg Brahmbhatt, Daniel Herrmann, Fajar Malik (DePaul University, BUA 340). The paper's contribution statement is in [paper/bua340-term-paper.pdf](paper/bua340-term-paper.pdf).

## References

- Chernozhukov, V., & Hansen, C. (2004). The effects of 401(k) participation on the wealth distribution: An instrumental quantile regression analysis. *Review of Economics and Statistics*, 86(3), 735-751.
- Stock, J. H., & Watson, M. W. (2019). *Introduction to Econometrics* (4th ed.). Pearson.

## License

MIT, see [LICENSE](LICENSE). Data comes from the `hdm` R package, which is open source.
