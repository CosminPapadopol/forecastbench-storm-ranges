# Do the four forecasts add up?

How many named storms would there be in the 2024 Atlantic hurricane season? ForecastBench asked about four possible ranges. Together they covered every possible answer, so a single forecast spread over all four should add up to 100%.

I averaged the superforecasters’ probabilities for each range and added the four means. The result was **99.66%**. I then checked who had answered which questions.

![Ten individual totals of 85%, 86%, 99%, 99%, 100%, 100%, 100%, 100%, 107% and 141%.](totals.svg)

## Who answered all four?

Of the 21 people who answered at least one of these questions, ten answered all four. **Four of those ten** gave estimates that added up to exactly 100%. Two more came to 99%.

| Named storms | Answers | Mean of all answers | Mean for the same ten people |
|:---|---:|---:|---:|
| 0 to 15 | 13 | 8.38% | 8.10% |
| 16 to 20 | 15 | 27.93% | 29.00% |
| 21 to 25 | 14 | 43.07% | 44.10% |
| 26 or more | 15 | 20.27% | 20.50% |
| **Sum of unrounded means** | | **99.66%** | **101.70%** |

The first column of means mixes different groups. When I kept the same ten people in each row, the four means added up to 101.70%. That also happens to be the average of the ten totals in the chart. Even with the same people, estimates above and below 100% can cancel out.

## How much could rounding explain?

All 57 answers use whole percentage points. Rounding four numbers to the nearest point can shift their total by at most two points. Six of the ten totals fall within that margin. Four fall outside it.

This check treats the answers as if each person gave all four estimates at once. The archive doesn’t establish that. A person could have seen new information between answers. The figures alone can’t tell us why the totals differ or who made the most accurate forecast.

## Check the numbers

Download the files and run these commands from the project directory with Python 3.10 or later. No extra packages are needed.

```sh
python -m unittest -v
python storm_ranges.py
```

The tests run offline. The second command reads about 5 MB from the public archive, checks the file hashes and compares the new calculation with [results.json](results.json). It prints the results if they match. To work offline with downloaded copies, save the two source files as `questions.json` and `forecasts.json` in a folder named `source` and run `python storm_ranges.py --source-dir source`.

[The calculation](storm_ranges.py) matches the four questions by ID and groups answers by respondent. Missing answers stay missing. The saved results contain counts, sums and the sorted totals. Run `python plot.py` to redraw the chart from those totals.

## Data

Forecasting Research Institute, [ForecastBench](https://github.com/forecastingresearch/forecastbench-datasets), 21 July 2024. [Questions](https://github.com/forecastingresearch/forecastbench-datasets/blob/35ccb75f37aad11847a876d48957a2a5284e3a74/datasets/question_sets/2024-07-21-human.json) · [Superforecaster responses](https://github.com/forecastingresearch/forecastbench-datasets/blob/35ccb75f37aad11847a876d48957a2a5284e3a74/datasets/forecast_sets/2024-07-21/2024-07-21.ForecastBench.human_super_individual.json)

I selected the four Polymarket-sourced storm questions, converted survey probabilities to percentages and aggregated them. The original data, adapted results and chart are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
