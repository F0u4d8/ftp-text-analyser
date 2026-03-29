"""
Utility functions for text preprocessing and tokenization.
"""

import re


def preprocess_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def tokenize_words(text: str):
    text = preprocess_text(text)
    text = text.lower()
    # keep letters and digits, replace others by space
    text = re.sub(r"[^a-z0-9]+", " ", text)
    words = [w for w in text.split() if w]
    return words


def tokenize_sentences(text: str):
    # split on . ! ? (very simple)
    sentences = re.split(r"[.!?]+", text)
    sentences = [s.strip() for s in sentences if s.strip()]
    return sentences


def validate_input(text: str) -> bool:
    if not isinstance(text, str):
        return False
    if len(text.strip()) < 10:
        return False
    return True
