import unicodedata
import unittest

import epitran


class TestFrenchAccentedE(unittest.TestCase):
    """The base <e> of è/ê/ë must not be rewritten by the schwa rules."""

    def setUp(self):
        self.epi = epitran.Epitran('fra-Latn')

    def test_accented_e(self):
        cases = {
            'mère': 'mɛʀ',
            'père': 'pɛʀ',
            'sèche': 'sɛʃ',
            'crème': 'kʀɛm',
            'mobilisèrent': 'mɔbilizɛʀɑ̃',
            'être': 'ɛtʀ',
            'forêt': 'fɔʀɛ',
            'Noël': 'nɔɛl',
        }
        for word, expected in cases.items():
            for form in ('NFC', 'NFD'):
                with self.subTest(word=word, form=form):
                    result = self.epi.transliterate(unicodedata.normalize(form, word))
                    self.assertEqual(result, unicodedata.normalize('NFC', expected))

    def test_no_stray_accents_in_segments(self):
        segments = self.epi.trans_list('mobilisèrent')
        self.assertEqual(segments, ['m', 'ɔ', 'b', 'i', 'l', 'i', 'z', 'ɛ', 'ʀ', 'ɑ̃'])

    def test_unaccented_e_unchanged(self):
        for word, expected in (('semaine', 'səmɛn'), ('petit', 'pəti'), ('école', 'ekɔl')):
            with self.subTest(word=word):
                self.assertEqual(self.epi.transliterate(word), expected)
