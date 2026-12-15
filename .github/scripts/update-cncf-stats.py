import json
from pathlib import Path
from urllib.request import urlopen


DATA_URL = "https://contribcard.cncf.io/data/medyagh.json"
OUTPUT = Path(__file__).resolve().parents[2] / "assets" / "cncf-stats.svg"


def render_card(data):
    contributions = data["contributions"]
    kinds = contributions["by_kind"]
    counts = [contributions["total"], kinds["commit"], kinds["pull_request"], kinds["issue"]]
    if any(type(count) is not int or count < 0 for count in counts):
        raise ValueError("CNCF contribution counts must be non-negative integers")
    total, commits, pull_requests, issues = (f"{count:,}" for count in counts)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="450" height="195" viewBox="0 0 450 195" role="img" aria-labelledby="title description">
  <title id="title">CNCF Contributions</title>
  <desc id="description">{total} contributions: {commits} commits, {pull_requests} pull requests, {issues} issues</desc>
  <rect x="0.5" y="0.5" width="449" height="194" rx="4.5" fill="#fff" stroke="#e4e2e2"/>
  <g font-family="Verdana, sans-serif">
    <text x="25" y="35" fill="#2f80ed" font-size="18" font-weight="700">CNCF Contributions</text>
    <g fill="#333" font-size="14">
      <text x="25" y="72">Total Contributions:</text><text x="260" y="72" font-weight="700">{total}</text>
      <text x="25" y="102">Commits:</text><text x="260" y="102" font-weight="700">{commits}</text>
      <text x="25" y="132">Pull Requests:</text><text x="260" y="132" font-weight="700">{pull_requests}</text>
      <text x="25" y="162">Issues:</text><text x="260" y="162" font-weight="700">{issues}</text>
    </g>
  </g>
</svg>
"""


def main():
    with urlopen(DATA_URL, timeout=30) as response:
        card = render_card(json.load(response))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(card, encoding="utf-8")


if __name__ == "__main__":
    main()
