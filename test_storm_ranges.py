"""Small constructed examples and independent checks of the published summary."""

import json
import unittest
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from statistics import mean
from xml.etree import ElementTree

from plot import draw
from storm_ranges import RANGES, extract, summarise


HERE = Path(__file__).resolve().parent
QUESTIONS = [{"id": key, "source": "polymarket"} for key in RANGES.values()]


def ballot(person, percentages):
    return [
        dict(q, user_id=person, direction=None, resolution_date=None,
             forecast=Decimal(points) / 100)
        for q, points in zip(QUESTIONS, percentages)
    ]


def score(*answers):
    rows = [item for i, vector in enumerate(answers, 1) for item in ballot(i, vector)]
    return summarise(extract(QUESTIONS, rows))


class TestForecasts(unittest.TestCase):
    def test_equal_and_opposite_errors(self):
        data = score([20] * 4, [30] * 4)
        self.assertEqual(data["sum_of_means_percent"], 100)
        self.assertEqual(data["complete_totals_percent"], [80, 120])
        self.assertEqual(data["exactly_100"], 0)

    def test_partial_responses_are_never_filled_in(self):
        data = score([25] * 4, [75])
        self.assertEqual(data["answers"], 5)
        self.assertEqual(data["complete_totals_percent"], [100])
        self.assertEqual(data["sum_of_means_percent"], 125)

    def test_rounding_band_includes_both_endpoints(self):
        data = score(*([25, 25, 25, final] for final in [22, 23, 25, 27, 28]))
        self.assertEqual(data["exactly_100"], 1)
        self.assertEqual(data["within_two_points"], 3)

    def test_no_complete_set(self):
        with self.assertRaisesRegex(ValueError, "No complete"):
            score([50, 50], [25])

    def test_duplicate_question_or_answer(self):
        row = ballot(1, [25])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            extract(QUESTIONS, row + row)
        with self.assertRaisesRegex(ValueError, "one question"):
            extract(QUESTIONS + QUESTIONS[:1], row)

    def test_ignore_unrelated_records(self):
        rows = ballot(1, [0, 0, 0, 100])
        extras = [dict(rows[0], source="different"), dict(rows[0], id=["a", "b"])]
        self.assertEqual(extract(QUESTIONS, rows + extras), extract(QUESTIONS, rows))

    def test_unexpected_values(self):
        row = ballot(1, [25])[0]
        for x in [Decimal("-0.01"), Decimal("1.1"), Decimal("0.001"), True, None, "20"]:
            with self.subTest(value=x), self.assertRaises(ValueError):
                extract(QUESTIONS, [dict(row, forecast=x)])

    def test_published_aggregates(self):
        data = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
        counts = list(data["by_range"].values())
        self.assertEqual(sum(r["n"] for r in counts), 57)
        all_means = sum(Fraction(r["sum_points"], r["n"]) for r in counts)
        self.assertEqual(round(float(all_means), 6), data["sum_of_means_percent"])
        totals = data["complete_totals_percent"]
        self.assertEqual(len(totals), 10)
        self.assertEqual(sum(r["complete_sum_points"] for r in counts), sum(totals))
        self.assertEqual(mean(totals), 101.7)
        self.assertEqual(totals.count(100), 4)
        self.assertEqual(sum(98 <= n <= 102 for n in totals), 6)
        self.assertEqual(draw(totals), (HERE / "totals.svg").read_text(encoding="utf-8"))
        plot = ElementTree.fromstring(draw(totals))
        self.assertEqual(len(plot.findall(".//{*}circle")), len(totals))


if __name__ == "__main__":
    unittest.main()
