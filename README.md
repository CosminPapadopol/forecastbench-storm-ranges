# Do the four forecasts add up?

Cosmin Papadopol · Constanța, Romania

## ForecastBench, 21 July 2024

Forecasting Research Institute, [ForecastBench](https://github.com/forecastingresearch/forecastbench-datasets). The four Polymarket questions on the 2024 Atlantic hurricane season. Survey probabilities converted to percentages and aggregated. Data, results and graph [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

| Question as asked | Replies | Mean of all replies | Mean for the same ten people |
|:---|---:|---:|---:|
| “Will there be less than 16 named storms during Atlantic Hurricane Season?” | 13 | 8.38% | 8.10% |
| “Will there be between 16 and 20 named storms during Atlantic Hurricane Season?” | 15 | 27.93% | 29.00% |
| “Will there be between 21 and 25 named storms during Atlantic Hurricane Season?” | 14 | 43.07% | 44.10% |
| “Will there be more than 25 named storms during Atlantic Hurricane Season?” | 15 | 20.27% | 20.50% |
| **Sum of unrounded means** | | **99.66%** | **101.70%** |

Of 21 superforecasters I get 10 complete sets of answers, 4 of which add up to 100% (6 if I allow for rounding to the nearest percentage point). The time of each reply isn’t given.

![Ten individual totals of 85%, 86%, 99%, 99%, 100%, 100%, 100%, 100%, 107% and 141%.](totals.svg)

**29 December 2026** · 22 questions in my original comparison, 4 on the number of named storms in the Atlantic.

| No. of questions answered | 1 | 2 | 3 | 4 | Total |
|:---|---:|---:|---:|---:|---:|
| Superforecasters | 7 | 2 | 2 | 10 | 21 |
| Replies | 7 | 4 | 6 | 40 | 57 |

## Check the numbers

[Calculation](storm_ranges.py) · [Figures by interval](results.json) · Python 3.10 or later

```sh
python -m unittest -v
python storm_ranges.py
```

For an offline check, save the raw files as [questions.json](https://github.com/forecastingresearch/forecastbench-datasets/blob/35ccb75f37aad11847a876d48957a2a5284e3a74/datasets/question_sets/2024-07-21-human.json) and [forecasts.json](https://github.com/forecastingresearch/forecastbench-datasets/blob/35ccb75f37aad11847a876d48957a2a5284e3a74/datasets/forecast_sets/2024-07-21/2024-07-21.ForecastBench.human_super_individual.json) in `source/`.

```sh
python storm_ranges.py --source-dir source
python plot.py
```

## Reference

Ezra Karger, Houtan Bastani, Chen Yueh-Han, Zachary Jacobs, Danny Halawi, Fred Zhang and Philip E. Tetlock (2025). [ForecastBench: A Dynamic Benchmark of AI Forecasting Capabilities](https://iclr.cc/virtual/2025/poster/28507). ICLR 2025.
