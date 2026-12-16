"""Language dispatcher for the bilingual NLP analyzer."""

from functools import lru_cache

from .burmese import BurmeseAnalyzer
from .english import EnglishAnalyzer


@lru_cache(maxsize=1)
def english_analyzer():
    return EnglishAnalyzer()


@lru_cache(maxsize=1)
def burmese_analyzer():
    return BurmeseAnalyzer()


def analyze_text(text: str, language: str):
    normalized = language.strip().lower()
    if normalized in {"en", "english"}:
        return english_analyzer().analyze(text)
    if normalized in {"my", "mm", "burmese", "myanmar"}:
        return burmese_analyzer().analyze(text)
    raise ValueError("language must be 'english' or 'burmese'")
