"""Shared WordNet and educational semantic-relation helpers."""

from nltk.corpus import wordnet


def clean_name(name):
    return name.split(".")[0].replace("_", " ")


def format_synset_link(synset):
    return {
        "name": synset.name(),
        "label": clean_name(synset.name()),
        "definition": synset.definition(),
    }


def synset_details(synset, focus_term):
    lemmas = []
    antonyms = []
    for lemma in synset.lemmas():
        label = lemma.name().replace("_", " ")
        if label not in lemmas:
            lemmas.append(label)
        for antonym in lemma.antonyms():
            label = antonym.name().replace("_", " ")
            if label not in antonyms:
                antonyms.append(label)

    synonyms = [item for item in lemmas if item.lower() != focus_term.lower()]
    return {
        "name": synset.name(),
        "pos": synset.pos(),
        "definition": synset.definition(),
        "examples": synset.examples()[:2],
        "lemmas": lemmas[:8],
        "synonyms": synonyms[:8],
        "antonyms": antonyms[:6],
        "hypernyms": [format_synset_link(item) for item in synset.hypernyms()[:3]],
        "hyponyms": [format_synset_link(item) for item in synset.hyponyms()[:3]],
    }


def wordnet_entries(term_pos_pairs, max_terms=30, max_synsets=3):
    entries = []
    covered = 0
    seen = set()

    for display_term, lookup_term, pos in term_pos_pairs:
        lookup = (lookup_term or "").strip().lower().replace(" ", "_")
        if not lookup or lookup in seen:
            continue
        seen.add(lookup)
        if len(entries) >= max_terms:
            break

        try:
            synsets = wordnet.synsets(lookup, pos=pos or None)
        except LookupError:
            return {
                "available": False,
                "entries": [],
                "coverage": {"candidate_terms": len(seen), "covered_terms": 0},
                "notes": ["NLTK WordNet data is not installed; run `python -m nltk.downloader wordnet`."],
            }

        if synsets:
            covered += 1
        entries.append(
            {
                "term": display_term,
                "lookup_term": lookup.replace("_", " "),
                "pos": pos or "any",
                "status": "covered" if synsets else "not_found",
                "synsets": [synset_details(item, lookup) for item in synsets[:max_synsets]],
            }
        )

    return {
        "available": True,
        "entries": entries,
        "coverage": {
            "candidate_terms": len(seen),
            "covered_terms": covered,
            "shown_terms": len(entries),
        },
    }
