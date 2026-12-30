"""Sum four Atlantic storm forecasts two ways, using the July 2024 archive."""

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from statistics import mean
from urllib.request import urlopen


HERE = Path(__file__).resolve().parent
ROUND = "2024-07-21"
REVISION = "35ccb75f37aad11847a876d48957a2a5284e3a74"
BASE = f"https://raw.githubusercontent.com/forecastingresearch/forecastbench-datasets/{REVISION}/datasets/"
SOURCES = {
    "questions.json": (
        "question_sets/2024-07-21-human.json",
        "ceff6de2cea2782926f115cb82270aafd7508640f27de0b5d79945943282731e",
    ),
    "forecasts.json": (
        "forecast_sets/2024-07-21/2024-07-21.ForecastBench.human_super_individual.json",
        "66382a5f679f7fc01ecf3b142bb02bb895c111774d58f209497e6483085629af",
    ),
}
RANGES = {
    "0 to 15": "0xa8b22d7d3402b9823aca8ba68fa9beee749049bf67b8efa0935fcb8963d5d357",
    "16 to 20": "0x573dfc705c8f4250064b3ad30d2cc43397f16c9fc5b343473c860bbd04d7a3ca",
    "21 to 25": "0xa4855d0b28960be4824c31c280d274572e176313d8efda21446cabe6bdc32efc",
    "26 or more": "0x31a5dcf98ab184ef2c167c7daaca2155242d61f841cb9ac9615f1e03c77b7732",
}


def read_source(name, directory):
    suffix, digest = SOURCES[name]
    if directory is None:
        with urlopen(BASE + suffix, timeout=45) as response:
            data = response.read()
    else:
        data = (directory / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"{name} differs from the pinned release")
    source = json.loads(data, parse_float=Decimal)
    if source["forecast_due_date"] != ROUND:
        raise ValueError(f"Unexpected round in {name}")
    return source


def selected(rows):
    for row in rows:
        key = row["id"]
        if row["source"] == "polymarket" and isinstance(key, str) and key in RANGES.values():
            yield row


def extract(questions, forecasts):
    """Match scalar question IDs. Keep only the four probabilities per respondent."""
    found = Counter(q["id"] for q in selected(questions))
    if found != Counter(RANGES.values()):
        raise ValueError("Expected one question per range")
    people = defaultdict(dict)
    for row in selected(forecasts):
        person, key, value = row["user_id"], row["id"], row["forecast"]
        if not person or row["direction"] is not None or row["resolution_date"] is not None:
            raise ValueError("Unexpected respondent or forecast type")
        if key in people[person]:
            raise ValueError("Duplicate response to the same question")
        if type(value) not in (int, Decimal) or not 0 <= value <= 1:
            raise ValueError("Expected a probability between zero and one")
        points = Fraction(value) * 100
        if points.denominator != 1:
            raise ValueError("This round was expected to use whole percentage points")
        people[person][key] = int(points)
    return list(people.values())


def summarise(people):
    complete = [p for p in people if len(p) == len(RANGES)]
    if not complete:
        raise ValueError("No complete sets of forecasts")
    totals = sorted(sum(p.values()) for p in complete)
    stats = {}
    sum_of_means = Fraction()
    for label, key in RANGES.items():
        answers = [p[key] for p in people if key in p]
        partial_sum = sum(answers)
        sum_of_means += Fraction(partial_sum, len(answers))
        stats[label] = {
            "n": len(answers),
            "sum_points": partial_sum,
            "complete_sum_points": sum(p[key] for p in complete),
        }
    return {
        "people": len(people),
        "answers": sum(map(len, people)),
        "by_range": stats,
        "sum_of_means_percent": round(float(sum_of_means), 6),
        "complete_totals_percent": totals,
        "mean_complete_percent": mean(totals),
        "exactly_100": totals.count(100),
        "within_two_points": sum(abs(t - 100) <= 2 for t in totals),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, help="Local questions.json and forecasts.json")
    args = parser.parse_args()
    questions = read_source("questions.json", args.source_dir)["questions"]
    forecasts = read_source("forecasts.json", args.source_dir)["forecasts"]
    results = summarise(extract(questions, forecasts))
    expected = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    if results != expected:
        raise SystemExit("Results differ from results.json. Check the source and scoring rule.")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
