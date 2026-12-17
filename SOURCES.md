# Sources for the CFA Level I notes

Accessed 17 December 2026. Scope so far: Quantitative Methods (pilot).

**How sources were used.** Every note was written from scratch. All sources are *read-only cross-checks*: no passage was adapted, so no share-alike text is included. An automated check for shared 8-word runs against the local copies of OpenStax, OpenIntro, QuantEcon, Tidy Finance and PyPortfolioOpt found only stock phrases (for example "is the mean and is the standard deviation"). Wikipedia, NIST, MIT, S&P and FSB pages were not part of that automated check.

**Not used.** CFA Institute curriculum text, Learning Ecosystem content, mock exams or question banks, and paid prep-provider material. A 2027 curriculum errata PDF appeared in search results and was not opened, because it would contain curriculum text.

## Structure and scope (CFA Institute public pages)

| Title | URL | Licence | Used for |
|---|---|---|---|
| Level I exam page | https://www.cfainstitute.org/programs/cfa-program/candidate-resources/level-i-exam | © CFA Institute | Weights, exam format |
| 2027 Level I topic outline (PDF) | https://www.cfainstitute.org/sites/default/files/2027levelitopicoutline_online.pdf | © CFA Institute | Module titles, scope. Outcome statements are not reproduced |
| 2027 curriculum update (PDF) | https://www.cfainstitute.org/sites/default/files/curriculum-update-2027.pdf | © CFA Institute | What changed in 2027 |
| 2027 curriculum announcement | https://www.cfainstitute.org/about/press-room/2026/cfa-institute-announces-updates-to-cfa-program-curriculum | © CFA Institute | Applies to exams from February 2027 |

## Open textbooks and courses

| Title | Publisher | URL | Licence | Notes |
|---|---|---|---|---|
| Principles of Finance 2e | OpenStax | https://github.com/openstax/osbooks-principles-finance | CC BY-NC-SA 4.0 | 01, 02, 03, 04, 06, 07, 11, 13, 14, 15 |
| Introductory Business Statistics 2e | OpenStax | https://github.com/openstax/osbooks-introductory-statistics-bundle | CC BY-NC-SA 4.0 | 02, 06, 07, 08, 09, 10, 12, 13, 14 |
| OpenIntro Statistics | OpenIntro | https://github.com/OpenIntroStat/openintro-statistics | CC BY-SA 3.0 | 06, 07, 08, 09, 10, 13, 14 |
| A First Course in Quantitative Economics with Python | QuantEcon | https://github.com/QuantEcon/lecture-python-intro | Not stated in the repository; confirm before adapting anything | 04, 05, 06, 07, 08, 09, 12 |
| Tidy Finance | Scheuch, Voigt, Weiss, Frey | https://github.com/tidy-finance/website | CC BY-NC-SA 4.0 | 11, 14 |
| 15.401 Finance Theory I (options and fixed-income lectures) | MIT OpenCourseWare | https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/ | CC BY-NC-SA | 05. Search extracts only, documents not opened |

**Correction to the brief.** It lists OpenStax as CC BY. The licence files of all three OpenStax books checked here say CC BY-NC-SA 4.0. Any future passage adapted from them must be labelled non-commercial and share-alike.

## Reference pages

| Title | Publisher | URL | Licence | Notes |
|---|---|---|---|---|
| Rate of return | Wikipedia | https://en.wikipedia.org/wiki/Rate_of_return | CC BY-SA 4.0 | 01, 02, 03 |
| Time-weighted return | Wikipedia | https://en.wikipedia.org/wiki/Time-weighted_return | CC BY-SA 4.0 | 03 |
| Stock market index | Wikipedia | https://en.wikipedia.org/wiki/Stock_market_index | CC BY-SA 4.0 | 03 |
| Forward rate | Wikipedia | https://en.wikipedia.org/wiki/Forward_rate | CC BY-SA 4.0 | 05 |
| Interest rate parity | Wikipedia | https://en.wikipedia.org/wiki/Interest_rate_parity | CC BY-SA 4.0 | 05. Formula did not display; reasoning only |
| Downside risk | Wikipedia | https://en.wikipedia.org/wiki/Downside_risk | CC BY-SA 4.0 | 06. Formula did not display; definition only |
| Modern portfolio theory | Wikipedia | https://en.wikipedia.org/wiki/Modern_portfolio_theory | CC BY-SA 4.0 | 11, 14 |
| Bootstrapping (statistics) | Wikipedia | https://en.wikipedia.org/wiki/Bootstrapping_(statistics) | CC BY-SA 4.0 | 12 |
| Spearman's rank correlation coefficient | Wikipedia | https://en.wikipedia.org/wiki/Spearman%27s_rank_correlation_coefficient | CC BY-SA 4.0 | 10 |
| Simple linear regression | Wikipedia | https://en.wikipedia.org/wiki/Simple_linear_regression | CC BY-SA 4.0 | 13, 14 |
| Binomial options pricing model | Wikipedia | https://en.wikipedia.org/wiki/Binomial_options_pricing_model | CC BY-SA 4.0 | Opened, not relied on: formulas did not display |
| Measures of Skewness and Kurtosis | NIST/SEMATECH | https://www.itl.nist.gov/div898/handbook/eda/section3/eda35b.htm | U.S. government publication | 06 |
| Index Mathematics Methodology | S&P Dow Jones Indices | https://www.spglobal.com/spdji/en/documents/methodologies/methodology-index-math.pdf | © S&P, all rights reserved. Read-only | 03. First two-thirds of the document |
| AI and machine learning in financial services (2017) | Financial Stability Board | https://www.fsb.org/2017/11/artificial-intelligence-and-machine-learning-in-financial-service/ | © FSB. Read-only | 15. Summary page, not the full report |

## Software used to recompute results

SciPy, NumPy, statsmodels, scikit-learn, numpy-financial (BSD); QuantLib (BSD-style); empyrical-reloaded (Apache 2.0); PyPortfolioOpt (MIT).

## How each formula was confirmed

**A** = two published sources. **B** = one published source plus an independent library or direct calculation. **C** = no published source here; derived and checked numerically.

| Note | Formula | Level | Basis | Flag in note |
|---|---|---|---|---|
| 01 | Real/nominal link, additive form | A | OpenStax Finance; Wikipedia (concept) | Yes |
| 01 | Real/nominal link, exact ratio; after-tax real return | C | Derived | Yes |
| 02 | Holding period return, annualising, geometric mean | A | OpenStax Finance and Statistics; Wikipedia | No |
| 02 | Log return | B | Wikipedia; arithmetic | No |
| 02 | Harmonic mean | B | SciPy; share-count check | No |
| 02 | Leveraged return | C | Derived | Yes |
| 03 | Money-weighted return | A | OpenStax (IRR); Wikipedia; numpy-financial | No |
| 03 | Time-weighted return | B | Wikipedia (two articles); arithmetic | No |
| 03 | Index level, divisor, total return index | A | S&P; Wikipedia | No |
| 04 | PV, annuity, bond, perpetuity, Gordon growth | A | OpenStax; QuantEcon; QuantLib | No |
| 04 | Two-stage growth | B | OpenStax; arithmetic | No |
| 05 | Forward rate | B | Wikipedia; QuantLib; MIT (concept) | No |
| 05 | Forward exchange rate | B | Wikipedia (reasoning); two-route cash-flow check | Yes |
| 05 | One-period option value | B | MIT (method); replication solved numerically; put-call parity | No |
| 06 | Variance, standard deviation, percentiles | A | OpenStax; OpenIntro | No |
| 06 | MAD, coefficient of variation | B | SciPy; arithmetic | No |
| 06 | Semi-deviation divisor | Conflict | Wikipedia (no divisor given); empyrical uses n | Yes |
| 06 | Skewness, kurtosis | Conflict on divisor | NIST uses n; OpenStax uses n - 1 | Yes |
| 06 | Covariance, correlation | A | OpenStax; OpenIntro | No |
| 07 | Discrete moments, uniform, binomial, normal | A | OpenStax; OpenIntro | No |
| 07 | Lognormal mean and variance | B | QuantEcon (mean); SciPy; simulation | No |
| 07 | t-distribution moments | B | SciPy | Yes |
| 08 | Conditional probability, Bayes | A | OpenIntro; OpenStax; QuantEcon | No |
| 08 | Total variance and covariance | C | Simulation | Yes |
| 09 | Standard error, z and t intervals, sample size | A | OpenStax; OpenIntro | Yes (n of 30) |
| 10 | t, pooled t, paired t, chi-square, F, correlation tests | A | OpenStax; OpenIntro; SciPy | No |
| 10 | Spearman's coefficient | B | Wikipedia; SciPy | Yes |
| 11 | Portfolio return and variance, CAL | A | Wikipedia; Tidy Finance | No |
| 11 | Minimum-variance weight, two assets | B | Tidy Finance (matrix form); numerical optimiser | No |
| 11 | Mean-variance utility | A | Tidy Finance; PyPortfolioOpt | Yes |
| 11 | Optimal risky share | C | Derived from utility | Yes |
| 12 | Lognormal price step, Monte Carlo average | A | QuantEcon; OpenStax (standard error) | No |
| 12 | Bootstrap standard error | B | Wikipedia (method); SciPy; full enumeration | No |
| 13 | Least squares, R-squared, standard error of estimate | A | OpenStax; OpenIntro; Wikipedia; statsmodels | SSR naming |
| 13 | F-statistic from SSR and SSE | B | statsmodels; equals t squared | No |
| 14 | Slope test | A | OpenStax; Wikipedia; statsmodels | No |
| 14 | Prediction interval | Conflict | OpenStax Statistics and statsmodels agree; OpenStax Finance labels the last denominator differently | Yes |
| 14 | CAPM, beta | A | OpenStax; Wikipedia; Tidy Finance | No |
| 14 | Log-lin, lin-log, log-log meaning | B | OpenStax Statistics; calculus | No |
| 15 | Precision, recall, accuracy | B | scikit-learn | Background only |

Definitions without a formula that rest on general knowledge and not on a source above: gross and net return (02), types of sampling bias (09), the Vs of big data, learning types and language models (15). Notes 02 and 15 flag this.
