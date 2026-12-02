

import unicodedata
import unittest

import epitran


class TestPolish(unittest.TestCase):
    def setUp(self):
        self.epi = epitran.Epitran('pol-Latn')

    def test_dania(self):
        tr = self.epi.transliterate('dania')
        self.assertEqual(tr, 'daɲa')

    def test_dan(self):
        tr = self.epi.transliterate('dań')
        self.assertEqual(tr, 'daɲ')

    def test_danii(self):
        tr = self.epi.transliterate('Danii')
        self.assertEqual(tr, 'daɲji')

    def test_mania(self):
        tr = self.epi.transliterate('Mania')
        self.assertEqual(tr, 'maɲa')

    def test_mani(self):
        tr = self.epi.transliterate('Mani')
        self.assertEqual(tr, 'maɲi')

    def test_manii(self):
        tr = self.epi.transliterate('manii')
        self.assertEqual(tr, 'maɲji')

    def test_kat(self):
        tr = self.epi.transliterate('kąt')
        self.assertEqual(tr, 'kɔnt')

    def test_geba(self):
        tr = self.epi.transliterate('gęba')
        self.assertEqual(tr, 'ɡɛmba')

    def test_piec(self):
        tr = self.epi.transliterate('pięć')
        self.assertEqual(tr, 'pjɛɲt͡ɕ')

    def test_nie(self):
        tr = self.epi.transliterate('nie')
        self.assertEqual(tr, 'ɲɛ')

    def test_szybko(self):
        tr = self.epi.transliterate('szybko')
        self.assertEqual(tr, 'ʂɨpkɔ')

    def test_dziadek(self):
        tr = self.epi.transliterate('dziadek')
        self.assertEqual(tr, 'd͡ʑadɛk')

    def test_jas(self):
        tr = self.epi.transliterate('Jaś')
        self.assertEqual(tr, 'jaɕ')

    def test_gienek(self):
        tr = self.epi.transliterate('Gienek')
        self.assertEqual(tr, 'ɡʲɛnɛk')

    def test_akcjonariusz(self):
        tr = self.epi.transliterate('akcjonariusz')
        self.assertEqual(tr, 'akt͡sjɔnarjuʂ')

    def test_rz_digraph_unchanged(self):
        for word, ipa in (('rzeka', 'ʐɛka'), ('żaba', 'ʐaba'), ('może', 'mɔʐɛ')):
            with self.subTest(word=word):
                self.assertEqual(self.epi.transliterate(word), ipa)

    def test_r_followed_by_z_with_diacritic(self):
        # <ż> and <ź> are single letters, so <rż> is /rʐ/, not <rz> + stray dot.
        for word, ipa in (('skarżyć', 'skarʐɨt͡ɕ'),
                          ('drży', 'drʐɨ'),
                          ('zmarźnięta', 'zmarʑɲɛnta')):
            for form in ('NFC', 'NFD'):
                with self.subTest(word=word, form=form):
                    self.assertEqual(
                        self.epi.transliterate(unicodedata.normalize(form, word)), ipa)

    def test_digraph_final_z_before_diacritic_keeps_both_letters(self):
        # Word-final obstruents are devoiced by the postprocessor.
        for word, ipa in (('rż', 'rʂ'), ('rź', 'rɕ'), ('sż', 'sʂ'),
                          ('sź', 'sɕ'), ('cż', 't͡sʂ'), ('cź', 't͡sɕ')):
            with self.subTest(word=word):
                self.assertEqual(self.epi.transliterate(word), ipa)
