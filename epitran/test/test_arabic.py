

import unittest

import epitran


class TestArabic(unittest.TestCase):
    def setUp(self):
        self.epi = epitran.Epitran('ara-Arab')

    def test_Iraq(self):
        tr = self.epi.transliterate('العراق')
        self.assertEqual(tr, 'alʕraːq')

    def test_Quran(self):
        tr = self.epi.transliterate('القرآن')
        self.assertEqual(tr, 'alqrʔaːn')

    def test_(self):
        tr = self.epi.transliterate('محمد')
        self.assertEqual(tr, 'mħmd')

    def test_teh_marbuta(self):
        # Teh marbuta is pronounced /a/ in pausal form.
        self.assertEqual(self.epi.transliterate('علقانة'), 'ʕlqaːna')
        self.assertEqual(self.epi.transliterate('مدرسة'), 'mdrsa')

    def test_hamza(self):
        self.assertEqual(self.epi.transliterate('سماء'), 'smaːʔ')

    def test_alif_maksura(self):
        self.assertEqual(self.epi.transliterate('على'), 'ʕlaː')

    def test_no_arabic_script_in_output(self):
        for word in ('علقانة', 'مدرسة', 'سماء', 'على'):
            with self.subTest(word=word):
                self.assertFalse(
                    any('\u0600' <= c <= '\u06ff' for c in self.epi.transliterate(word)))
