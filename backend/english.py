"""English NLP analysis using NLTK and spaCy."""

from typing import Any

import nltk
import spacy
from nltk import pos_tag, sent_tokenize, word_tokenize
from nltk.corpus import stopwords, wordnet
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tree import Tree

from .common import ENTITY_DESCRIPTIONS, pos_rows
from .wordnet_analysis import wordnet_entries

NLTK_RESOURCES = [
    "punkt",
    "punkt_tab",
    "averaged_perceptron_tagger",
    "averaged_perceptron_tagger_eng",
    "stopwords",
    "wordnet",
    "omw-1.4",
]

ENGLISH_SAMPLE = (
    "Professor Maria Lopez visited Stanford University in California. "
    "The researchers were developing intelligent systems that help students learn modern languages."
)


def ensure_nltk_data():
    for resource in NLTK_RESOURCES:
        try:
            nltk.download(resource, quiet=True)
        except Exception:
            pass


def penn_to_wordnet_pos(tag):
    if tag.startswith("J"):
        return wordnet.ADJ
    if tag.startswith("V"):
        return wordnet.VERB
    if tag.startswith("N"):
        return wordnet.NOUN
    if tag.startswith("R"):
        return wordnet.ADV
    return wordnet.NOUN


def approximate_english_syllables(words):
    import re

    total = 0
    for word in words:
        if not word.isalpha():
            continue
        groups = re.findall(r"[aeiouy]+", word.lower())
        total += max(1, len(groups))
    return total


class EnglishAnalyzer:
    def __init__(self):
        ensure_nltk_data()
        self.stemmer = PorterStemmer()
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words("english"))
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            self.nlp = spacy.blank("en")

    def morphology(self, tagged):
        rows = []
        for token, tag in tagged:
            lemma = self.lemmatizer.lemmatize(token.lower(), penn_to_wordnet_pos(tag))
            stem = self.stemmer.stem(token.lower())
            rows.append(
                {
                    "token": token,
                    "root": lemma,
                    "stem": stem,
                    "lemma": lemma,
                    "structure": f"{token} → lemma:{lemma} / stem:{stem}",
                    "changed": token.lower() != lemma,
                    "note": "WordNet lemmatization guided by the POS tag; Porter stemming is shown for comparison.",
                }
            )
        return rows

    def chunks(self, tagged):
        grammar = r"""
        PP: {<IN|TO><DT>?<JJ.*>*<NN.*>+}
        VP: {<MD>?<VB.*><RB.*>*<VB.*>*}
        NP: {<DT>?<JJ.*>*<NN.*>+}
        """
        parser = nltk.RegexpParser(grammar)
        tree = parser.parse(tagged)
        rows = []
        index = 0
        for node in tree:
            if isinstance(node, Tree) and node.label() in {"NP", "VP", "PP"}:
                leaves = node.leaves()
                rows.append(
                    {
                        "type": node.label(),
                        "text": " ".join(token for token, _ in leaves),
                        "tokens": [token for token, _ in leaves],
                        "pos_tags": [tag for _, tag in leaves],
                        "start": index,
                        "end": index + len(leaves) - 1,
                        "features": {"source": "NLTK RegexpParser"},
                    }
                )
            index += len(node.leaves()) if isinstance(node, Tree) else 1
        return rows, tree.pformat()

    def wordnet(self, tagged):
        pairs = []
        for token, tag in tagged:
            if not token.isalpha() or not tag.startswith(("N", "V", "J", "R")) or tag in {"NNP", "NNPS"}:
                continue
            wordnet_pos = penn_to_wordnet_pos(tag)
            lemma = self.lemmatizer.lemmatize(token.lower(), wordnet_pos)
            pairs.append((token, lemma, wordnet_pos))

        data = wordnet_entries(pairs)
        data["notes"] = [
            "WordNet entries are looked up with lemmatized content words and the POS tag, reducing incorrect senses caused by inflected forms.",
            "Proper nouns are excluded because they are handled more appropriately by named entity recognition than by WordNet.",
            "Only the first few senses per word are shown for readability; WordNet may contain additional senses.",
        ]
        return data

    def analyze(self, text):
        sentences = sent_tokenize(text)
        words = word_tokenize(text)
        tagged = pos_tag(words)
        chunk_rows, chunk_tree = self.chunks(tagged)

        kept, removed = [], []
        for token in words:
            if token.isalpha() and token.lower() in self.stop_words:
                removed.append(token)
            else:
                kept.append(token)

        doc = self.nlp(text)
        entities = [
            {
                "text": ent.text,
                "label": ent.label_,
                "description": spacy.explain(ent.label_) or ENTITY_DESCRIPTIONS.get(ent.label_, ent.label_),
                "start_char": ent.start_char,
                "end_char": ent.end_char,
                "start_token": ent.start,
                "end_token": ent.end - 1,
            }
            for ent in doc.ents
        ]

        morphology_rows = self.morphology(tagged)
        wordnet_data = self.wordnet(tagged)
        return {
            "language": "english",
            "language_label": "English",
            "input_text": text,
            "engine": "NLTK + spaCy en_core_web_sm",
            "notes": [
                "English analysis uses trained tokenization, POS tagging, and NER models.",
                "English syllable counts are vowel-group approximations intended for education, not exact phonetic measurements.",
            ],
            "summary": {
                "sentence_count": len(sentences),
                "word_token_count": len(words),
                "syllable_count": approximate_english_syllables(words),
                "stopword_count": len(removed),
                "chunk_count": len(chunk_rows),
                "entity_count": len(entities),
                "wordnet_entry_count": wordnet_data["coverage"].get("covered_terms", 0),
            },
            "tokenization": {
                "sentences": sentences,
                "words": words,
                "syllables": words,
                "word_label": "Word tokens",
                "syllable_label": "English tokens",
            },
            "pos_tagging": pos_rows(tagged),
            "morphological_analysis": morphology_rows,
            "stopword_removal": {
                "kept_tokens": kept,
                "removed_stopwords": removed,
                "stopword_list_size": len(self.stop_words),
            },
            "chunking": {
                "chunks": chunk_rows,
                "tree": chunk_tree,
                "grammar": "PP: {<IN|TO><DT>?<JJ.*>*<NN.*>+}; VP: {<MD>?<VB.*><RB.*>*<VB.*>*}; NP: {<DT>?<JJ.*>*<NN.*>+}",
            },
            "named_entity_recognition": entities,
            "wordnet": wordnet_data,
        }
