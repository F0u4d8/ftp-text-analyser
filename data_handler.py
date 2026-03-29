"""
Simple data export for JSON and CSV.
"""

import json
import csv


class DataHandler:
    def save_to_json(self, data: dict, filename: str) -> None:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def save_to_csv(self, data: dict, filename: str) -> None:
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["metric", "value"])
            for key, value in data.items():
                writer.writerow([key, value])
