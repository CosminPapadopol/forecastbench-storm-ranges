"""Draw the ten totals on one percentage scale. Only the standard library is needed."""

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def draw(totals):
    # The limits leave room for labels on each side of the observed values.
    if len(totals) != 10 or not all(80 <= x <= 145 for x in totals):
        raise ValueError("Check the chart scale and row count for this data")

    def position(value):
        return 63 + (value - 80) * 9

    centre = position(100)
    series = ", ".join(f"{n}%" for n in sorted(totals))
    chart = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="720" height="388" '
        'viewBox="0 0 720 388" role="img" aria-labelledby="title description">',
        '<title id="title">Sum of four probabilities for each forecaster</title>',
        f'<desc id="description">Ten totals in ascending order. {series}.</desc>',
        '<rect width="720" height="388" fill="#f7f9fa" rx="12"/>',
        '<g font-family="Arial, Helvetica, sans-serif" fill="#162e40">',
        '<text x="30" y="39" font-size="23" font-weight="bold">Four answers per person</text>',
        '<text x="30" y="66" font-size="17" fill="#435b6c">Each row shows one forecaster’s total.</text>',
    ]
    for tick in range(80, 141, 10):
        x = position(tick)
        colour = "#15746c" if tick == 100 else "#d7dfe3"
        chart.append(f'<path d="M{x} 87V337" stroke="{colour}"/>')
        chart.append(
            f'<text x="{x}" y="366" font-size="16" text-anchor="middle" '
            f'fill="{colour if tick == 100 else "#435b6c"}">{tick}%</text>'
        )
    for i, value in enumerate(sorted(totals)):
        x, y = position(value), 99 + i * 25
        colour = "#096c62" if value == 100 else "#263f58"
        if value != 100:
            chart.append(f'<path d="M{centre} {y}H{x}" stroke="#7392a6" stroke-width="2.5"/>')
        chart.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{colour}"/>')
        label_x, align = (x - 13, "end") if value < 100 else (x + 13, "start")
        chart.append(
            f'<text x="{label_x}" y="{y + 6}" font-size="17" font-weight="bold" '
            f'text-anchor="{align}" fill="{colour}">{value}%</text>'
        )
    return "\n".join(chart + ["</g>", "</svg>", ""])


if __name__ == "__main__":
    data = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    (HERE / "totals.svg").write_bytes(draw(data["complete_totals_percent"]).encode("utf-8"))
