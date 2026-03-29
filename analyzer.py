"""
Core text analysis functions.
"""

from collections import Counter
from utils import tokenize_words, tokenize_sentences


class TextAnalyzer:
    """Provides text statistics: vocabulary, sentence length, verb tenses."""

    def __init__(self):
        # Very simple verb lists (for demonstration, not real NLP)
        self.present_verbs = {
            "is", "am", "are", "do", "does", "have", "has",
            "go", "goes", "play", "plays", "work", "works",
        }
        self.past_verbs = {
            "was", "were", "did", "had", "went",
            "played", "worked",
        }
        self.future_markers = {"will", "shall", "going"}

    def full_analysis(self, text: str) -> dict:
        chars_with = len(text)
        chars_without = len(text.replace(" ", ""))
        words = tokenize_words(text)
        sentences = tokenize_sentences(text)

        total_words = len(words)
        unique_words = len(set(words))
        total_sentences = len(sentences)

        avg_word_len = (
            sum(len(w) for w in words) / total_words
            if total_words > 0 else 0.0
        )
        avg_sent_len = (
            total_words / total_sentences if total_sentences > 0 else 0.0
        )

        freq = Counter(words)
        top_10 = freq.most_common(10)

        ttr = (unique_words / total_words) if total_words > 0 else 0.0
        vocab_richness = ttr * 100.0

        verb_stats = self._analyze_verbs(words)
        reading_time = total_words / 200.0  # 200 wpm

        return {
            "characters_with_spaces": chars_with,
            "characters_without_spaces": chars_without,
            "total_words": total_words,
            "unique_words": unique_words,
            "total_sentences": total_sentences,
            "avg_word_length": avg_word_len,
            "avg_sentence_length": avg_sent_len,
            "top_10_words": top_10,
            "type_token_ratio": ttr,
            "vocabulary_richness": vocab_richness,
            "verb_analysis": verb_stats,
            "reading_time_minutes": reading_time,
        }

    def _analyze_verbs(self, words):
        present = 0
        past = 0
        future = 0

        for w in words:
            wl = w.lower()
            if wl in self.present_verbs:
                present += 1
            elif wl in self.past_verbs:
                past += 1
            elif wl in self.future_markers:
                future += 1

        return {
            "present_tense": present,
            "past_tense": past,
            "future_tense": future,
        }

