import csv
from pathlib import Path
from statistics import mean, pstdev

ROOT = Path(__file__).resolve().parent

MODES = {
    "Baseline": "",
    "Speed control": "_control",
    "Holding only": "_holding",
    "Speed + holding": "_control_holding",
}

RUNS = {
    f"{traffic_mode} / {label}": f"stop_metrics_{traffic_mode}{suffix}.csv"
    for traffic_mode in ("notraffic", "traffic")
    for label, suffix in MODES.items()
}

print(
    f"{'Mode':<30} {'Departures':>10} {'Mean [s]':>10} "
    f"{'SD [s]':>9} {'Max [s]':>9} {'<30 s [%]':>10}"
)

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
    print(
        f"{mode:<30} {len(rows):>10} {mean(headways):>10.1f} "
        f"{pstdev(headways):>9.1f} {max(headways):>9.1f} {short_pct:>10.1f}"
    )