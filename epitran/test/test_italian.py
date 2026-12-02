import unittest

import epitran


class TestItalian(unittest.TestCase):
    def setUp(self):
        self.epi = epitran.Epitran('ita-Latn')

    def test_z_is_affricate(self):
        for word, expected in (('zio', 't͡sio'),
                               ('azione', 'at͡sione'),
                               ('stazione', 'stat͡sione')):
            with self.subTest(word=word):
                self.assertEqual(self.epi.transliterate(word), expected)

    def test_zz_is_geminate_affricate(self):
        for word, expected in (('pizza', 'pit͡sːa'),
                               ('motorizzazione', 'motorit͡sːat͡sione')):
            with self.subTest(word=word):
                self.assertEqual(self.epi.transliterate(word), expected)

    def test_other_geminates_unchanged(self):
        self.assertEqual(self.epi.transliterate('sotto'), 'sotːo')
