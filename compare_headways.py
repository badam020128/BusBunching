import csv
from pathlib import Path
from statistics import mean, pstdev

ROOT = Path(__file__).resolve().parent

RUNS = {
    "Baseline": "stop_metrics_notraffic.csv",
    "Speed control": "stop_metrics_notraffic_control.csv",
    "Holding only": "stop_metrics_notraffic_holding.csv",
    "Speed + holding": "stop_metrics_notraffic_control_holding.csv",
}

print(f"{'Mode':<18} {'Departures':>10} {'Mean [s]':>10} "
      f"{'SD [s]':>9} {'Max [s]':>9} {'<30 s [%]':>10}")

for mode, filename in RUNS.items():
    path = ROOT / filename
    if not path.is_file():
        raise SystemExit(f"Hiányzó CSV: {filename}")

    with path.open(newline="", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))

    headways = [float(row["headway_s"]) for row in rows if row["headway_s"]]
    if not headways:
        raise SystemExit(f"Nincs mérhető headway: {filename}")

    short_pct = 100 * sum(gap < 30 for gap in headways) / len(headways)
    print(f"{mode:<18} {len(rows):>10} {mean(headways):>10.1f} "
          f"{pstdev(headways):>9.1f} {max(headways):>9.1f} {short_pct:>10.1f}")