After the 2008 financial crisis, real pay in Britain, counting bonuses, took more than a decade to recover. Adjusted for inflation, average weekly total pay peaked at £516 (in 2015 prices) in March 2008; it first passed that level in late 2020, during the pandemic, but kept slipping back below it until early 2024. In October 2026 the average employee earned £762 a week in cash, or £529 in 2015 prices. This dataset gives average weekly earnings in Great Britain for the whole economy, total and regular pay, in cash and adjusted for inflation, monthly since 2000, from the Office for National Statistics.

## What stands out

- **Cash pay is now two and a half times what it was in 2000** (£305 a week in January 2000, £762 in October 2026), but in real terms it has risen by only about a quarter (£420 to £529).
- **Real total pay reached a record in spring 2026**, £535 a week in 2015 prices.
- **Without bonuses, pay recovered sooner.** Real regular pay passed its pre-crisis peak of £473 a week in August 2020, and has stayed above it since January 2023.
- **The 2020 jump is partly an illusion**: during the pandemic many low-paid jobs disappeared, which lifted the average for those still at work.

## Data

- `data/weekly-earnings.csv`: one row per month from January 2000: average weekly total pay (including bonuses) and regular pay (excluding bonuses), in pounds, seasonally adjusted, and both in real terms at 2015 prices.

Average weekly earnings come from the ONS Monthly Wages and Salaries Survey of employers and cover employees in Great Britain (not Northern Ireland), before tax. The self-employed and the armed forces are left out. Arrears are excluded. ONS converts pay to real terms by adjusting for consumer price inflation. The latest months are provisional and revised in later releases.

## Source and licence

Office for National Statistics, [Average weekly earnings](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/datasets/averageweeklyearnings), series KAB9, KAI7, A3WX and A2FC. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), as is this package.

## Upkeep

Updated monthly. A GitHub Actions job checks ONS every week, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes.
