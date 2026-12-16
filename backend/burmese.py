"""Burmese/Myanmar NLP analysis using the rule-based burmesenlp package."""

from typing import Any

from burmesenlp import process, syllable_tokenize

from .common import ENTITY_DESCRIPTIONS, locate_entities, pos_rows
from .wordnet_analysis import wordnet_entries

BURMESE_SAMPLE = (
    "ဒေါ်အောင်ဆန်းစုကြည် ရန်ကုန်တက္ကသိုလ်တွင် စာသင်ယူခဲ့သည်။ "
    "ကျောင်းသားများသည် မနက်ဖြန် စာကြည့်တိုက်သို့ သွားကြမယ်။"
)

BURMESE_STOPWORDS = {
    "က", "ကို", "မှာ", "တွင်", "ထဲ", "မှ", "သို့", "နဲ့", "နှင့်", "၏", "အား", "အ",
    "သည်", "တယ်", "ပါ", "ပါတယ်", "မယ်", "လား", "နော်", "ရှင်", "ဟု", "တို", "ဖို့",
    "ပြီး", "ပြီ", "နေ", "ကြ", "ခဲ့", "လည်း", "ပဲ", "သေ", "ချင်", "နိုင်", "ရ", "စေ",
    "ကျွန်တော်", "ကျွန်မ", "ငါ", "သူ", "သူမ", "ကျုပ်တို့", "ကျွန်ုပ်တို့", "အဲ့ဒီ", "ဒီ", "ဟု",
    "မှာ", "ထဲ", "အထဲ", "အပေါ်", "အောက်", "အပြင်", "အတွင်း", "နား", "အနား", "ရင်", "လျှင်",
    "တို့", "ဒို့", "များ", "တွေ", "ချုပ်", "စီ", "တိုင်း", "လုံး", "ရုံ", "သာ", "တော့", "တော့မယ်",
}

MORPHEME_ROLES = {
    "များ": "plural marker",
    "တွေ": "plural/collective marker",
    "ဒို့": "plural/collective marker",
    "ကို": "object or direction postposition",
    "က": "subject/topic postposition",
    "မှာ": "location postposition",
    "တွင်": "formal location postposition",
    "မှ": "source postposition",
    "သို့": "direction postposition",
    "နဲ့": "comitative/instrumental marker",
    "နှင့်": "formal comitative/instrumental marker",
    "သည်": "postposition or sentence-final marker depending on context",
    "တယ်": "sentence-final particle",
    "မယ်": "future/prospective marker",
    "ပါတယ်": "polite sentence-final particle",
    "ခဲ့": "past/perfect auxiliary",
    "နေ": "progressive auxiliary",
    "ကြ": "plural/imperative particle",
    "ပြီး": "completive/conjunctive particle",
    "ပြီ": "completive particle",
    "ချင်": "desiderative auxiliary",
    "နိုင်": "abilitative auxiliary",
    "လို": "desiderative or necessitative auxiliary",
    "တို့": "plural/collective marker",
    "ပါ": "politeness or emphasis particle",
    "လား": "question particle",
    "နော်": "softening or confirmation particle",
    "လည်း": "additive/focus particle",
    "ပဲ": "restrictive or emphatic particle",
    "ဖို့": "purposive marker",
}

DERIVATIONAL_ENDINGS = {
    "ခြင်း": "nominalizing suffix",
    "မှု": "nominalizing suffix",
    "ရာ": "place/result-forming suffix",
    "သူ": "agent/person-forming suffix",
    "နည်း": "manner/method-forming suffix",
}

BURMESE_SEMANTIC_LEXICON = {
    "ကျောင်း": {"english_concept": "school", "wordnet_pos": "n", "category": "educational institution", "related": ["တက္ကသိုလ်", "ကျောင်းသား", "ဆရာ"], "note": "General school or place of basic education."},
    "တက္ကသိုလ်": {"english_concept": "university", "wordnet_pos": "n", "category": "educational institution", "related": ["ကျောင်း", "ကျောင်းသား", "ပါမောက္ခ"], "note": "Higher-education institution."},
    "ကျောင်းသား": {"english_concept": "student", "wordnet_pos": "n", "category": "person", "related": ["ကျောင်း", "တက္ကသိုလ်", "ဆရာ"], "note": "A learner at a school or university."},
    "ဆရာ": {"english_concept": "teacher", "wordnet_pos": "n", "category": "person", "related": ["ကျောင်းသား", "ကျောင်း"], "note": "Teacher or instructor; context can also make it an honorific."},
    "ဆရာမ": {"english_concept": "teacher", "wordnet_pos": "n", "category": "person", "related": ["ဆရာ", "ကျောင်းသား"], "note": "Female teacher or female instructor."},
    "စာအုပ်": {"english_concept": "book", "wordnet_pos": "n", "category": "artifact", "related": ["စာ", "စာကြည့်တိုက်"], "note": "A physical or written book."},
    "စာကြည့်တိုက်": {"english_concept": "library", "wordnet_pos": "n", "category": "place", "related": ["စာအုပ်", "ကျောင်း"], "note": "Place where books and information resources are kept."},
    "ရန်ကုန်": {"english_concept": "city", "wordnet_pos": "n", "category": "proper place", "related": ["မြို့", "မြန်မာနိုင်ငံ"], "note": "Yangon is represented through the general WordNet concept city because proper places need gazetteer knowledge."},
    "မြို့": {"english_concept": "city", "wordnet_pos": "n", "category": "place", "related": ["ရွာ", "နိုင်ငံ"], "note": "Urban settlement or town/city depending on context."},
    "ရွာ": {"english_concept": "village", "wordnet_pos": "n", "category": "place", "related": ["မြို့", "နိုင်ငံ"], "note": "Village or rural settlement."},
    "နိုင်ငံ": {"english_concept": "country", "wordnet_pos": "n", "category": "political place", "related": ["မြို့", "အစိုးရ"], "note": "Country or state."},
    "လူ": {"english_concept": "person", "wordnet_pos": "n", "category": "person", "related": ["ကျောင်းသား", "ဆရာ"], "note": "Person or human being."},
    "ရေ": {"english_concept": "water", "wordnet_pos": "n", "category": "substance", "related": ["သောက်ရေ", "မြစ်"], "note": "Water as a substance."},
    "မနက်ဖြန်": {"english_concept": "tomorrow", "wordnet_pos": "n", "category": "time", "related": ["ဒီနေ့", "မနက်"], "note": "The day after today."},
    "ဒီနေ့": {"english_concept": "today", "wordnet_pos": "n", "category": "time", "related": ["မနက်ဖြန်", "မနေ့က"], "note": "The current day."},
    "မနေ့က": {"english_concept": "yesterday", "wordnet_pos": "n", "category": "time", "related": ["ဒီနေ့", "မနက်ဖြန်"], "note": "The day before today."},
    "သွား": {"english_concept": "go", "wordnet_pos": "v", "category": "motion verb", "related": ["လာ", "ရောက်"], "note": "Move away from the speaker or toward a destination."},
    "လာ": {"english_concept": "come", "wordnet_pos": "v", "category": "motion verb", "related": ["သွား", "ရောက်"], "note": "Move toward the speaker or reference point."},
    "ယူ": {"english_concept": "take", "wordnet_pos": "v", "category": "action verb", "related": ["ပေး", "ရယူ"], "note": "Take or receive; in combinations it can support study/learning meanings."},
    "ပေး": {"english_concept": "give", "wordnet_pos": "v", "category": "transfer verb", "related": ["ယူ", "လှူ"], "note": "Give or transfer something to someone."},
    "စား": {"english_concept": "eat", "wordnet_pos": "v", "category": "consumption verb", "related": ["သောက်", "ထမင်း"], "note": "Eat or consume food."},
    "သောက်": {"english_concept": "drink", "wordnet_pos": "v", "category": "consumption verb", "related": ["စား", "ရေ"], "note": "Drink liquid."},
    "စာသင်": {"english_concept": "study", "wordnet_pos": "v", "category": "education verb", "related": ["ကျောင်း", "ကျောင်းသား", "စာ"], "note": "Depending on context, စာသင် can mean study/learn or teach; this educational entry uses the learning sense."},
    "စာ": {"english_concept": "writing", "wordnet_pos": "n", "category": "language/artifact", "related": ["စာအုပ်", "စာသင်"], "note": "Highly ambiguous: writing, letter, lesson, literature, or academic subject depending on context."},
}


def normalize_pair_rows(rows):
    return [(item[0], item[1]) for item in rows]


VERB_ENDING_TOKENS = {"ခဲ့", "နေ", "မယ်", "တယ်", "ပါတယ်", "ပြီ", "ကြ", "ချင်", "နိုင်"}
SUBJECT_MARKERS = {"က", "သည်"}


def enhance_chunk_rows(chunks, words, tagged):
    rows = []
    for chunk in chunks:
        row = dict(chunk)
        row["tokens"] = list(chunk.get("tokens", []))
        row["pos_tags"] = list(chunk.get("pos_tags", []))
        row["features"] = dict(chunk.get("features", {}))
        rows.append(row)
    rows.sort(key=lambda item: item.get("start", 0))

    for row in rows:
        tokens = row.get("tokens", [])
        pos_tags = row.get("pos_tags", [])
        if len(tokens) >= 2 and tokens[-1] in SUBJECT_MARKERS and pos_tags and pos_tags[0] in {"NOUN", "PROPN", "PRON"}:
            row["type"] = "NP"
            row["features"]["case_role"] = "subject/topic"
        if tokens and tokens[-1] in MORPHEME_ROLES:
            row["features"]["final_particle_role"] = MORPHEME_ROLES[tokens[-1]]

    covered = set()
    for row in rows:
        covered.update(range(row.get("start", 0), row.get("end", -1) + 1))

    pos_lookup = {index: tag for index, (_, tag) in enumerate(tagged)}
    for index, token in enumerate(words):
        if index in covered or token not in VERB_ENDING_TOKENS:
            continue
        previous = next(
            (row for row in rows if row.get("type") == "VP" and row.get("end") == index - 1),
            None,
        )
        if previous:
            previous["tokens"].append(token)
            previous["pos_tags"].append(pos_lookup.get(index, "PART"))
            previous["end"] = index
            previous["text"] = "".join(previous["tokens"])
            previous["features"]["merged_clause_ending"] = token
            if token in MORPHEME_ROLES:
                previous["features"]["final_particle_role"] = MORPHEME_ROLES[token]
            covered.add(index)

    return rows


class BurmeseAnalyzer:
    def morphology(self, words):
        rows = []
        for token in words:
            syllables = syllable_tokenize(token)
            roles = []
            for syllable in syllables:
                if len(syllables) == 1 and syllable in MORPHEME_ROLES:
                    roles.append({"morpheme": syllable, "role": MORPHEME_ROLES[syllable]})
                elif syllable in DERIVATIONAL_ENDINGS:
                    roles.append({"morpheme": syllable, "role": DERIVATIONAL_ENDINGS[syllable]})

            derivational = [item for item in roles if item["morpheme"] in DERIVATIONAL_ENDINGS]
            if token in MORPHEME_ROLES:
                kind = "bound grammatical morpheme"
                note = MORPHEME_ROLES[token]
                root = "-"
            elif derivational and len(syllables) > 1:
                kind = "derived multi-syllabic word"
                root = "".join(syllables[:-1]) or syllables[0]
                note = "A derivational ending was detected; the root is a candidate formed from the preceding syllables, not a guaranteed dictionary lemma."
            elif len(syllables) > 1:
                kind = "multi-syllabic word"
                root = syllables[0]
                note = "Shown as a syllable/morpheme sequence; the first syllable is only a root candidate because Burmese compounds need dictionary context."
            else:
                kind = "single-syllable form"
                root = token
                note = "No affix was separated by this educational rule-based analyzer."

            rows.append(
                {
                    "token": token,
                    "root": root,
                    "stem": root,
                    "lemma": root,
                    "syllables": syllables,
                    "structure": " + ".join(syllables),
                    "morphemes": roles,
                    "kind": kind,
                    "changed": bool(roles),
                    "note": note,
                }
            )
        return rows

    def wordnet(self, words):
        pairs = []
        for token in words:
            item = BURMESE_SEMANTIC_LEXICON.get(token)
            if item:
                pairs.append((token, item["english_concept"], item.get("wordnet_pos")))

        data = wordnet_entries(pairs, max_terms=40)
        for entry in data.get("entries", []):
            item = BURMESE_SEMANTIC_LEXICON.get(entry["term"], {})
            entry["semantic_category"] = item.get("category", "")
            entry["related_terms"] = item.get("related", [])
            entry["burmese_note"] = item.get("note", "")
            entry["lookup_mode"] = "curated Burmese-to-English WordNet bridge"

        content_terms = [
            token
            for token in words
            if token not in BURMESE_STOPWORDS and any(character.isalpha() for character in token)
        ]
        data.setdefault("coverage", {})["content_terms"] = len(set(content_terms))
        data["coverage"]["mapped_burmese_terms"] = len(pairs)
        data["coverage"]["unmapped_content_terms"] = sorted(set(content_terms) - set(BURMESE_SEMANTIC_LEXICON))
        data["notes"] = [
            "A complete Burmese WordNet is not bundled with this project, so common Burmese words are connected to WordNet through a small curated Burmese-to-English educational lexicon.",
            "Unmapped Burmese words are reported rather than guessed; expand BURMESE_SEMANTIC_LEXICON to improve coverage for a specific lesson or domain.",
        ]
        return data

    def analyze(self, text):
        doc = process(text)
        data = doc.to_dict()
        words = list(data["words"])
        syllables = list(data["syllables"])
        sentences = list(data["sentences"])
        tagged = normalize_pair_rows(data["pos_tags"])

        kept, removed = [], []
        for token in words:
            if token in BURMESE_STOPWORDS:
                removed.append(token)
            else:
                kept.append(token)

        entity_rows = []
        for entity in data["entities"]:
            label = entity["type"]
            entity_rows.append(
                {
                    "text": entity["text"],
                    "label": label,
                    "description": ENTITY_DESCRIPTIONS.get(label, label.lower()),
                    "start_token": entity["start"],
                    "end_token": entity["end"],
                    "attributes": entity.get("attributes", {}),
                }
            )
        entity_rows = locate_entities(text, entity_rows)

        enhanced_chunks = enhance_chunk_rows(data["chunks"], words, tagged)
        chunk_rows = [
            {
                "type": chunk["type"],
                "text": chunk["text"],
                "tokens": chunk["tokens"],
                "pos_tags": chunk["pos_tags"],
                "start": chunk["start"],
                "end": chunk["end"],
                "features": chunk.get("features", {}),
            }
            for chunk in enhanced_chunks
        ]
        wordnet_data = self.wordnet(words)

        return {
            "language": "burmese",
            "language_label": "Burmese / Myanmar",
            "input_text": text,
            "engine": "burmesenlp rule-based pipeline",
            "notes": [
                "Burmese analysis is rule-based and gazetteer-based; it is designed for education and demonstration rather than production-grade linguistic accuracy.",
                "Burmese writing often does not use spaces between words, so word segmentation is a major part of the pipeline.",
                "Chunk output is post-processed to distinguish subject/topic noun phrases from location/direction postpositional phrases and to merge orphaned verb endings when possible.",
            ],
            "summary": {
                "sentence_count": len(sentences),
                "word_token_count": len(words),
                "syllable_count": len(syllables),
                "stopword_count": len(removed),
                "chunk_count": len(chunk_rows),
                "entity_count": len(entity_rows),
                "wordnet_entry_count": wordnet_data["coverage"].get("covered_terms", 0),
            },
            "tokenization": {
                "sentences": sentences,
                "words": words,
                "syllables": syllables,
                "word_label": "Word tokens",
                "syllable_label": "Syllable tokens",
            },
            "pos_tagging": pos_rows(tagged),
            "morphological_analysis": self.morphology(words),
            "stopword_removal": {
                "kept_tokens": kept,
                "removed_stopwords": removed,
                "stopword_list_size": len(BURMESE_STOPWORDS),
            },
            "chunking": {
                "chunks": chunk_rows,
                "tree": "Burmese phrases are returned as structured token spans.",
                "grammar": "Rule-based NP/VP/PP phrase grouping",
            },
            "named_entity_recognition": entity_rows,
            "wordnet": wordnet_data,
        }
