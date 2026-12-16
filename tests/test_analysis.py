import unittest

from backend import BURMESE_SAMPLE, ENGLISH_SAMPLE, analyze_text


class TestEnglishAnalysis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = analyze_text(ENGLISH_SAMPLE, "english")

    def test_summary_and_tokens(self):
        self.assertEqual(self.result["summary"]["sentence_count"], 2)
        self.assertEqual(self.result["summary"]["word_token_count"], 22)
        self.assertIn("Professor", self.result["tokenization"]["words"])

    def test_pos_and_morphology(self):
        tags = {row["token"]: row["tag"] for row in self.result["pos_tagging"]}
        morph = {row["token"]: row for row in self.result["morphological_analysis"]}
        self.assertEqual(tags["researchers"], "NNS")
        self.assertEqual(morph["researchers"]["lemma"], "researcher")
        self.assertEqual(morph["developing"]["lemma"], "develop")

    def test_chunks_and_entities(self):
        chunks = self.result["chunking"]["chunks"]
        entities = {(row["text"], row["label"]) for row in self.result["named_entity_recognition"]}
        self.assertIn("Stanford University", {row["text"] for row in chunks})
        self.assertIn("in California", {row["text"] for row in chunks if row["type"] == "PP"})
        self.assertIn("were developing", {row["text"] for row in chunks if row["type"] == "VP"})
        self.assertIn(("Maria Lopez", "PERSON"), entities)
        self.assertIn(("Stanford University", "ORG"), entities)

    def test_wordnet(self):
        entries = {row["term"]: row for row in self.result["wordnet"]["entries"]}
        self.assertGreaterEqual(self.result["wordnet"]["coverage"]["covered_terms"], 10)
        self.assertIn("visited", entries)
        self.assertEqual(entries["visited"]["lookup_term"], "visit")
        self.assertTrue(entries["visited"]["synsets"])
        self.assertIn("definition", entries["visited"]["synsets"][0])


class TestBurmeseAnalysis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = analyze_text(BURMESE_SAMPLE, "burmese")

    def test_summary_and_tokens(self):
        self.assertEqual(self.result["summary"]["sentence_count"], 2)
        self.assertEqual(self.result["summary"]["word_token_count"], 19)
        self.assertEqual(self.result["summary"]["syllable_count"], 32)
        self.assertIn("ကျောင်းသား", self.result["tokenization"]["words"])

    def test_pos_chunks_and_entities(self):
        tags = {row["token"]: row["tag"] for row in self.result["pos_tagging"]}
        chunks = self.result["chunking"]["chunks"]
        entities = {(row["text"], row["label"]) for row in self.result["named_entity_recognition"]}
        self.assertEqual(tags["ကျောင်းသား"], "NOUN")
        self.assertEqual(tags["တွင်"], "POSTP")
        self.assertIn("ယူခဲ့သည်", {row["text"] for row in chunks})
        self.assertIn("သွားကြမယ်", {row["text"] for row in chunks})
        self.assertEqual(next(row for row in chunks if row["text"] == "ကျောင်းသားများသည်")["type"], "NP")
        self.assertIn(("ဒေါ်အောင်ဆန်းစုကြည်", "PERSON"), entities)
        self.assertIn(("ရန်ကုန်တက္ကသိုလ်", "UNIVERSITY"), entities)

    def test_burmese_morphology(self):
        rows = {row["token"]: row for row in self.result["morphological_analysis"]}
        self.assertEqual(rows["ကျောင်းသား"]["syllables"], ["ကျောင်း", "သား"])
        self.assertEqual(rows["များ"]["kind"], "bound grammatical morpheme")
        self.assertEqual(rows["စာကြည့်တိုက်"]["morphemes"], [])

    def test_stopwords(self):
        removed = self.result["stopword_removal"]["removed_stopwords"]
        self.assertIn("တွင်", removed)
        self.assertIn("မယ်", removed)
        self.assertIn("များ", removed)

    def test_burmese_wordnet_semantics(self):
        entries = {row["term"]: row for row in self.result["wordnet"]["entries"]}
        self.assertIn("တက္ကသိုလ်", entries)
        self.assertEqual(entries["တက္ကသိုလ်"]["lookup_term"], "university")
        self.assertTrue(entries["တက္ကသိုလ်"]["synsets"])
        self.assertIn("curated", entries["တက္ကသိုလ်"]["lookup_mode"])


class TestDispatcher(unittest.TestCase):
    def test_invalid_language(self):
        with self.assertRaises(ValueError):
            analyze_text("test", "french")


if __name__ == "__main__":
    unittest.main()
