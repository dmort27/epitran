import unicodedata
import unittest

import epitran


class TestBodo(unittest.TestCase):
    def setUp(self):
        self.epi = epitran.Epitran("brx-Deva")

    def _assert_trans(self, src, tar):
        trans = unicodedata.normalize("NFD", self.epi.transliterate(src))
        self.assertEqual(trans, unicodedata.normalize("NFD", tar))

    def test_inherent_vowel_initial(self):
        """A word-initial consonant has /ɔ/, a final one has none."""
        self._assert_trans("हर", "hɔr")
        self._assert_trans("बर", "bɔr")

    def test_inherent_vowel_alternates(self):
        """Every second consonant of a run has /ɔ/, from the end."""
        self._assert_trans("महर", "mɔhɔr")
        self._assert_trans("थरखʼ", "tʰɔrkʰɔ")

    def test_inherent_vowel_written(self):
        """ʼ and the apostrophes typed for it are /ɔ/."""
        self._assert_trans("नʼ", "nɔ")
        self._assert_trans("न'", "nɔ")
        self._assert_trans("न’", "nɔ")

    def test_quotation(self):
        """An apostrophe that closes a quotation is left alone."""
        self._assert_trans("'हर'", "'hɔr'")

    def test_anusvara(self):
        """ं is /ŋ/, and a consonant before it has /ɔ/."""
        self._assert_trans("अं", "ɔŋ")
        self._assert_trans("बिजों", "bizɯŋ")
        self._assert_trans("दं", "dɔŋ")

    def test_diphthongs(self):
        """य and व close a diphthong."""
        self._assert_trans("जानाय", "zanai")
        self._assert_trans("जिंगाव", "ziŋɡau")
        self._assert_trans("मोदै", "mɯdɯi")
        self._assert_trans("गौ", "ɡɯu")
        self._assert_trans("जाय", "zai")
        self._assert_trans("मलय", "mɔlɔi")

    def test_glides(self):
        """य and व before a written vowel are consonants."""
        self._assert_trans("गोयै", "ɡɯjɯi")
        self._assert_trans("गावा", "ɡawa")

    def test_clusters(self):
        """Virama joins consonants."""
        self._assert_trans("लिरग्रा", "lirɡra")
        self._assert_trans("फ्रां", "pʰraŋ")
        self._assert_trans("फलन्थ", "pʰɔlɔntʰɔ")

    def test_aspirates(self):
        """Aspirated stops."""
        self._assert_trans("आफा", "apʰa")
        self._assert_trans("खामानि", "kʰamani")
        self._assert_trans("थांनानै", "tʰaŋnanɯi")

    def test_loans(self):
        """Letters used mainly in loan words."""
        self._assert_trans("शुन्य", "ʃunjɔ")
        self._assert_trans("अशख", "ɔʃɔkʰ")
        self._assert_trans("भारत", "b̤arɔt")

    def test_sentence(self):
        """Word boundaries inside a longer string."""
        self._assert_trans("बर', हर।", "bɔrɔ, hɔr।")
        self._assert_trans("नʼ हर महर", "nɔ hɔr mɔhɔr")

    def test_listed_words(self):
        """Words whose /ɔ/ the rules can't place, also with a suffix."""
        self._assert_trans("बिसमान", "bisɔman")
        self._assert_trans("रामायन", "ramajɔn")
        self._assert_trans("रामायननि", "ramajɔnni")
        self._assert_trans("शिल्प", "ʃilp")
        self._assert_trans("सरस्वती", "sɔrɔswɔti")
