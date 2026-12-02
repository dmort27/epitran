import unittest

import epitran


class TestMandarinLatn(unittest.TestCase):
    """Pinyin final üe is a front vowel [yɛ] (Lee & Zee 2003, JIPA 33(1))."""

    def setUp(self):
        self.epi = epitran.Epitran('cmn-Latn')

    def test_ue_after_palatals(self):
        self.assertEqual(self.epi.transliterate('jue'), 't͡ɕy̯ɛ')
        self.assertEqual(self.epi.transliterate('que'), 't͡ɕʰy̯ɛ')
        self.assertEqual(self.epi.transliterate('xue'), 'ɕy̯ɛ')

    def test_ue_after_l_and_n(self):
        for spelling in ('lüe', 'lue', 'lve'):
            self.assertEqual(self.epi.transliterate(spelling), 'ly̯ɛ')
        for spelling in ('nüe', 'nue', 'nve'):
            self.assertEqual(self.epi.transliterate(spelling), 'ny̯ɛ')

    def test_yue_unchanged(self):
        self.assertEqual(self.epi.transliterate('yue'), 'y̯ɛ')

    def test_other_finals_unchanged(self):
        self.assertEqual(self.epi.transliterate('xu'), 'ɕy')
        self.assertEqual(self.epi.transliterate('ju'), 't͡ɕy')
        self.assertEqual(self.epi.transliterate('ke'), 'kʰɤ')
