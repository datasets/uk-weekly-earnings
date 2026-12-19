After the 2008 financial crisis, real pay in Britain took twelve years to get back to its peak. Adjusted for inflation, average weekly regular pay reached £473 (in 2015 prices) in April 2008, fell back, and did not pass that level again until 2020. In October 2026 the average employee earned £762 a week in cash, or £529 in 2015 prices. This dataset gives UK average weekly earnings for the whole economy, total and regular pay, in cash and adjusted for inflation, monthly since 2000, from the Office for National Statistics.

## What stands out

- **Cash pay has two and a half times what it was in 2000** (£305 a week in January 2000, £762 in October 2026), but in real terms it has risen by only about a quarter (£420 to £529).
- **Real pay reached a record in April 2026**, £535 a week in 2015 prices.
- **The 2020 jump is partly an illusion**: during the pandemic many low-paid jobs disappeared or were furloughed, which lifted the average for those still at work.

## Data

- `data/weekly-earnings.csv`: one row per month from January 2000: average weekly total pay (including bonuses) and regular pay (excluding bonuses), in pounds, seasonally adjusted, and both in real terms at 2015 prices.

Average weekly earnings come from the ONS Monthly Wages and Salaries Survey of employers and cover employees, not the self-employed, before tax. Arrears are excluded. ONS converts to real terms with the consumer prices index including owner occupiers' housing costs (CPIH). The latest months are provisional and revised in later releases.

## Source and licence

Office for National Statistics, [Average weekly earnings](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/averageweeklyearnings), series KAB9, KAI7, A3WX and A2FC. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), as is this package.

## Upkeep

Updated monthly. A GitHub Actions job checks ONS every week, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes.
