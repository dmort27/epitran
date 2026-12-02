

import unicodedata
import unittest

import epitran


class TestPortuguese(unittest.TestCase):
    def setUp(self):
        self.epi = epitran.Epitran('por-Latn')

    def test_brasil(self):
        tr = self.epi.transliterate('Brasil')
        self.assertEqual(tr, 'bɾɐzil')

    def test_boia(self):
        tr = self.epi.transliterate('bóia')
        self.assertEqual(tr, 'bɔjɐ')

    def test_orgao(self):
        tr = self.epi.transliterate('órgão')
        self.assertEqual(tr, 'ɔɾɡɐ̃w̃')

    def test_convem(self):
        tr = self.epi.transliterate('convêm')
        self.assertEqual(tr, unicodedata.normalize('NFC', 'konvẽ'))

    def test_guitarra(self):
        tr = self.epi.transliterate('guitarra')
        self.assertEqual(tr, 'ɡʷitɐʁɐ')

    def test_nh_lh_ch_digraphs(self):
        # <nh>, <lh> and <ch> are digraphs, not <n>, <l>, <c> plus a silent <h>.
        cases = {
            'ninho': 'niɲo',
            'manhã': unicodedata.normalize('NFC', 'mɐɲɐ̃'),
            'filho': 'fiʎo',
            'bolha': 'boʎɐ',
            'chave': 'ʃɐvɛ',
            'chuva': 'ʃuvɐ',
        }
        for word, expected in cases.items():
            with self.subTest(word=word):
                self.assertEqual(self.epi.transliterate(word), expected)

    def test_initial_and_medial_h_still_silent(self):
        for word, expected in (('hora', 'oɾɐ'), ('homem', 'omɛ̃'), ('hoje', 'oʒɛ')):
            with self.subTest(word=word):
                self.assertEqual(self.epi.transliterate(word), expected)
