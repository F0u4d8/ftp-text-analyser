"""
Text Analysis Application - Main Module
Analyzes text statistics: vocabulary, sentence length, and verb tenses.
"""

import os
import sys

from analyzer import TextAnalyzer
from utils import validate_input
from data_handler import DataHandler


class TextAnalysisApp:
    """Main application class for text analysis."""

    def __init__(self):
        self.analyzer = TextAnalyzer()
        self.data_handler = DataHandler()
        self.current_text = ""
        self.current_results = None

    def display_menu(self):
        print("\n" + "=" * 60)
        print("TEXT ANALYSIS APPLICATION".center(60))
        print("=" * 60)
        print("1. Analyze text from manual input")
        print("2. Analyze text from file")
        print("3. View current analysis results")
        print("4. Export results to JSON")
        print("5. Export results to CSV")
        print("6. Exit")
        print("-" * 60)

    def analyze_manual_input(self):
        print("\nEnter your text (press Enter twice to finish):")
        lines = []
        empty_count = 0
        while True:
            line = input()
            if line == "":
                empty_count += 1
                if empty_count >= 2:
                    break
            else:
                empty_count = 0
                lines.append(line)

        text = " ".join(lines)
        if not validate_input(text):
            print("Error: input text is too short or empty.")
            return

        self.current_text = text
        self.current_results = self.analyzer.full_analysis(text)
        self._display_results()

    def analyze_from_file(self):
        path = input("Enter path to text file: ").strip()
        if not os.path.exists(path):
            print(f"Error: file '{path}' not found.")
            return

        try:
            with open(path, "r", encoding="utf-8") as f:
                text = f.read()
        except Exception as exc:
            print(f"Error reading file: {exc}")
            return

        if not validate_input(text):
            print("Error: file is empty or too short.")
            return

        self.current_text = text
        self.current_results = self.analyzer.full_analysis(text)
        self._display_results()

    def _display_results(self):
        if self.current_results is None:
            print("No analysis available.")
            return

        r = self.current_results

        print("\n" + "=" * 60)
        print("ANALYSIS RESULTS".center(60))
        print("=" * 60)

        print("\nBASIC STATISTICS")
        print("-" * 60)
        print(f"Characters (with spaces):    {r['characters_with_spaces']}")
        print(f"Characters (no spaces):      {r['characters_without_spaces']}")
        print(f"Total words:                 {r['total_words']}")
        print(f"Unique words:                {r['unique_words']}")
        print(f"Sentences:                   {r['total_sentences']}")

        print("\nSENTENCE & WORD LENGTH")
        print("-" * 60)
        print(f"Average word length:         {r['avg_word_length']:.2f}")
        print(f"Average sentence length:     "
              f"{r['avg_sentence_length']:.2f} words")

        print("\nVOCABULARY")
        print("-" * 60)
        print(f"Type-Token Ratio:            {r['type_token_ratio']:.3f}")
        print(f"Vocabulary richness:         {r['vocabulary_richness']:.1f}%")

        print("\nTOP 10 WORDS")
        print("-" * 60)
        for i, (w, c) in enumerate(r["top_10_words"], start=1):
            print(f"{i:2d}. {w:<15} {c:4d}")

        print("\nVERB TENSES (very simple heuristic)")
        print("-" * 60)
        v = r["verb_analysis"]
        print(f"Present tense approx count:  {v['present_tense']}")
        print(f"Past tense approx count:     {v['past_tense']}")
        print(f"Future tense approx count:   {v['future_tense']}")

        print("\nREADING TIME")
        print("-" * 60)
        print(f"Estimated reading time:      "
              f"{r['reading_time_minutes']:.2f} minutes "
              f"(200 wpm)")

    def view_results(self):
        if self.current_results is None:
            print("No results yet. Analyze some text first.")
            return
        self._display_results()

    def export_json(self):
        if self.current_results is None:
            print("No results to export.")
            return
        name = input("JSON file name (default: results.json): ").strip()
        name = name or "results.json"
        if not name.endswith(".json"):
            name += ".json"
        self.data_handler.save_to_json(
            {"text": self.current_text, "analysis": self.current_results},
            name,
        )
        print(f"Results exported to {name}")

    def export_csv(self):
        if self.current_results is None:
            print("No results to export.")
            return
        name = input("CSV file name (default: results.csv): ").strip()
        name = name or "results.csv"
        if not name.endswith(".csv"):
            name += ".csv"
        self.data_handler.save_to_csv(self.current_results, name)
        print(f"Results exported to {name}")

    def run(self):
        while True:
            self.display_menu()
            choice = input("Choose (1-6): ").strip()
            if choice == "1":
                self.analyze_manual_input()
            elif choice == "2":
                self.analyze_from_file()
            elif choice == "3":
                self.view_results()
            elif choice == "4":
                self.export_json()
            elif choice == "5":
                self.export_csv()
            elif choice == "6":
                print("Goodbye.")
                sys.exit(0)
            else:
                print("Invalid choice, try again.")


if __name__ == "__main__":
    app = TextAnalysisApp()
    app.run()
