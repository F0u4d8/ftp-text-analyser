"""
Comprehensive pytest test suite for the Text Analysis Application.
"""

import os
import pytest
from analyzer import TextAnalyzer
from data_handler import DataHandler
from utils import (
    preprocess_text,
    tokenize_words,
    tokenize_sentences,
    validate_input
)


@pytest.fixture
def analyzer():
    return TextAnalyzer()


@pytest.fixture
def data_handler():
    return DataHandler()


# --- Test utils.py ---
def test_preprocess_text():
    assert preprocess_text("  hello   world  ") == "hello world"
    assert preprocess_text("no extra spaces") == "no extra spaces"
    assert preprocess_text("") == ""


def test_tokenize_words():
    assert tokenize_words("Hello, World! 123") == ["hello", "world", "123"]
    assert tokenize_words("Python is great-ish.") == [
        "python", "is", "great", "ish"
    ]


def test_tokenize_sentences():
    text = "Hello! How are you? I'm fine. And you"
    sentences = tokenize_sentences(text)
    assert len(sentences) == 4
    assert sentences[0] == "Hello"


def test_validate_input():
    # Long text to pass validation
    long_text = "This is a valid text because it is long enough."
    assert validate_input(long_text) is True
    assert validate_input("Too short") is False
    assert validate_input("") is False
    assert validate_input(123) is False


# --- Test analyzer.py ---
def test_analyzer_basic_counts(analyzer):
    text = "Python is great. Python is easy."
    r = analyzer.full_analysis(text)
    assert r["total_words"] == 6
    assert r["total_sentences"] == 2
    assert r["unique_words"] == 4
    assert r["characters_with_spaces"] == 32
    assert r["characters_without_spaces"] == 27


def test_analyzer_verb_analysis(analyzer):
    text = "I am happy. I was sad. I will work today."
    r = analyzer.full_analysis(text)
    v = r["verb_analysis"]
    assert v["present_tense"] == 2  # "am" and "work"

    assert v["past_tense"] == 1     # "was"
    assert v["future_tense"] == 1   # "will"


def test_analyzer_empty_text(analyzer):
    r = analyzer.full_analysis("")
    assert r["total_words"] == 0
    assert r["avg_word_length"] == 0.0
    assert r["avg_sentence_length"] == 0.0
    assert r["type_token_ratio"] == 0.0


# --- Test data_handler.py ---
def test_save_to_json_csv(data_handler, tmp_path):
    data = {"metric_a": 10, "metric_b": 20}
    json_file = tmp_path / "test.json"
    csv_file = tmp_path / "test.csv"

    data_handler.save_to_json(data, str(json_file))
    assert os.path.exists(json_file)

    data_handler.save_to_csv(data, str(csv_file))
    assert os.path.exists(csv_file)
