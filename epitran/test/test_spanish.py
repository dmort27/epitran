
import unittest

import epitran


def assemble_ipa(xs):
    return ''.join([x[3] for x in xs])


class TestSpanish(unittest.TestCase):
    def setUp(self):
        self.epi = epitran.Epitran(u'spa-Latn')

    def _derivation(self, orth, correct):
        attempt = assemble_ipa(self.epi.word_to_tuples(orth))
        self.assertEqual(attempt, correct)

    def test_queso(self):
        self._derivation(u'queso', u'keso')

    def test_general(self):
        self._derivation(u'general', u'xeneɾal')

    def test_cuestion(self):
        self._derivation(u'cuestión', u'kwestjon')

    def test_sabado(self):
        self._derivation(u'sábado', u'sabado')

    def test_accents_are_stripped(self):
        # Composed (NFC) and decomposed (NFD) accents give the same segments.
        for orth in (u'canci\u00f3n', u'cancio\u0301n'):
            segs = [(cat, seg, phon) for cat, _, seg, phon, _ in self.epi.word_to_tuples(orth)]
            self.assertEqual(segs, [('L', 'c', 'k'), ('L', 'a', 'a'), ('L', 'n', 'n'),
                                    ('L', 'ci', 'si'), ('L', 'o', 'o'), ('L', 'n', 'n')])

    def test_gu_before_consonant(self):
        self._derivation(u"gusta", u"ɡusta")
        self._derivation(u"algunos", u"alɡunos")
        self._derivation(u"según", u"seɡun")

    def test_gu_before_vowel(self):
        self._derivation(u"agua", u"aɡwa")
        self._derivation(u"antiguo", u"antiɡwo")
        self._derivation(u"guerra", u"ɡera")
        self._derivation(u"guía", u"ɡia")
        self._derivation(u"pingüino", u"pinɡwino")


class TestSpanishEU(unittest.TestCase):
    def setUp(self):
        self.epi = epitran.Epitran(u"spa-Latn-eu")

    def test_gu_before_consonant(self):
        self.assertEqual(self.epi.transliterate(u"gusta"), u"ɡusta")

    def test_gu_before_vowel(self):
        self.assertEqual(self.epi.transliterate(u"agua"), u"aɡwa")
