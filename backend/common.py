"""Shared output helpers and linguistic metadata."""

POS_DESCRIPTIONS = {
    "NN": "common noun, singular",
    "NNS": "common noun, plural",
    "NNP": "proper noun, singular",
    "NNPS": "proper noun, plural",
    "VB": "verb, base form",
    "VBD": "verb, past tense",
    "VBG": "verb, gerund or present participle",
    "VBN": "verb, past participle",
    "VBP": "verb, non-third-person present",
    "VBZ": "verb, third-person present",
    "JJ": "adjective",
    "JJR": "comparative adjective",
    "JJS": "superlative adjective",
    "RB": "adverb",
    "IN": "preposition or subordinating conjunction",
    "DT": "determiner",
    "PRP": "personal pronoun",
    "PRP$": "possessive pronoun",
    "CC": "coordinating conjunction",
    "NOUN": "noun",
    "PROPN": "proper noun",
    "PRON": "pronoun",
    "VERB": "verb",
    "AUX": "auxiliary verb",
    "ADJ": "adjective",
    "ADV": "adverb",
    "POSTP": "postposition",
    "PART": "particle",
    "SFP": "sentence-final particle",
    "CONJ": "conjunction",
    "PUNCT": "punctuation",
    "NUM": "number",
}

ENTITY_DESCRIPTIONS = {
    "PERSON": "person",
    "ORG": "organization",
    "GPE": "geopolitical place",
    "LOC": "location",
    "DATE": "date expression",
    "TIME": "time expression",
    "TOWN": "town or city",
    "UNIVERSITY": "university or educational institution",
    "FACILITY": "building or facility",
    "NORP": "nationality, religious, or political group",
}

def pos_rows(tagged):
    return [
        {
            "token": token,
            "tag": tag,
            "description": POS_DESCRIPTIONS.get(tag, "linguistic category"),
        }
        for token, tag in tagged
    ]


def locate_entities(text, rows):
    cursor = 0
    for row in rows:
        needle = row["text"]
        start = text.find(needle, cursor)
        if start < 0:
            start = text.find(needle)
        if start >= 0:
            row["start_char"] = start
            row["end_char"] = start + len(needle)
            cursor = row["end_char"]
        else:
            row["start_char"] = None
            row["end_char"] = None
    return rows
