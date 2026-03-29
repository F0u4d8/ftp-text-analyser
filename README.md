# Text Analysis Application

A Python-based application that analyzes text and provides various statistics including vocabulary richness, sentence length, word count, and verb tenses. It can read text manually entered or from a text file, and allows exporting the results to JSON or CSV formats.

## Features

- **Analyze manual input:** Type or paste your text directly into the application.
- **Analyze text from file:** Provide a path to a `.txt` file to analyze its contents.
- **Detailed Statistics:**
  - Basic stats (character, word, and sentence counts)
  - Sentence & word length averages
  - Vocabulary richness and Type-Token Ratio
  - Top 10 most frequent words
  - Basic verb tense heuristics (present, past, future)
  - Estimated reading time (based on 200 words per minute)
- **Export Results:** Save your analysis results securely into `.json` or `.csv` files.

## Prerequisites

- Python 3.x installed on your system.

## How to Run the Program

1. Open your terminal or command prompt.
2. Navigate to the directory containing the application files. For example:
   ```bash
   cd path/to/this/folder
   ```
3. Run the main application file using Python:
   ```bash
   python main.py
   ```
   *(Note: Depending on your Python installation, you might need to use `python3 main.py`)*
4. You will see a text-based menu. Follow the on-screen prompts by entering a choice (1-6) to use the tool!

## Example Usage

After running the program, choose option `2` to analyze a text file. Enter `sample.txt` or `simulated_input.txt` (if available in the same folder) to see the analysis in action. Then, use option `4` or `5` to export the results!
