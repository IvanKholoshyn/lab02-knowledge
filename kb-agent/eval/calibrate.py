"""Таблиця калібрування порогу за результатами eval_retrieval.

Запуск: uv run python -m eval.calibrate
"""

import json
from pathlib import Path


def main() -> None:
    rows = json.loads(Path("eval/results.json").read_text(encoding="utf-8"))["rows"]
    inside = [r["best_distance"] for r in rows if r["expected"]]
    outside = [r["best_distance"] for r in rows if not r["expected"]]
    print(f"у базі:    найкращі відстані {min(inside):.3f} - {max(inside):.3f}")
    print(f"поза базою: найкращі відстані {min(outside):.3f} - {max(outside):.3f}\n")
    print("поріг | прийнято своїх | хибні прийняття")
    for step in range(5, 12):
        limit = step * 0.05
        ok = sum(d <= limit for d in inside)
        bad = sum(d <= limit for d in outside)
        print(f"{limit:.2f}  | {ok}/{len(inside)}          | {bad}/{len(outside)}")


if __name__ == "__main__":
    main()
