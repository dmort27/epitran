
import unittest

import epitran


def assemble_ipa(xs):
    return ''.join([x[3] for x in xs])


class TestDutch(unittest.TestCase):
    def setUp(self):
        self.epi = epitran.Epitran('nld-Latn')

    def _derivation(self, orth, correct):
        attempt = assemble_ipa(self.epi.word_to_tuples(orth))
        self.assertEqual(attempt, correct)

    def test_bernhard(self):
        self._derivation('Bernhard', 'bɛrnhɑrt')

    def test_utrecht(self):
        self._derivation('Utrecht', 'ʏtrɛxt')

    def test_lodewijk(self):
        self._derivation('Lodewijk', 'loːdeːʋɛjk')

    def test_random(self):
        self._derivation('ertogenbosch', 'ɛrtoːɣɛnbɔs')

    def test_schr_keeps_x(self):
        self._derivation('schreef', 'sxreːf')
        self._derivation('schrik', 'sxrɪk')
        self._derivation('beschrijving', 'bɛsxrɛjvɪŋ')

    def test_sch_before_vowel_and_word_final(self):
        self._derivation('school', 'sxoːl')

    def test_ng_is_velar_nasal(self):
        self._derivation('ring', 'rɪŋ')
        self._derivation('lang', 'lɑŋ')
        self._derivation('koningsdag', 'koːnɪŋsdɑx')
        self._derivation('jongste', 'jɔŋsteː')
        self._derivation('zingen', 'zɪŋɛn')

    def test_ij_before_vowel_is_not_lengthened(self):
        self._derivation('bij', 'bɛj')
        self._derivation('bijeenkomst', 'bɛjeːnkɔmst')
        self._derivation('bijenkorf', 'bɛjɛnkɔrf')

    def test_digraph_final_vowel_is_not_lengthened_again(self):
        self._derivation('die', 'diː')
        self._derivation('twee', 'tʋeː')
        self._derivation('idee', 'iːdeː')
        self._derivation('familie', 'faːmiːliː')
        self._derivation('bieden', 'biːdɛn')
        self._derivation('tweede', 'tʋeːdeː')
        self._derivation('zeeman', 'zeːmɑn')
        self._derivation('maanen', 'maːnɛn')
        self._derivation('ooren', 'oːrɛn')
        self._derivation('eilanden', 'ɛjlɑndɛn')

    def test_onset_clusters_are_not_devoiced(self):
        self._derivation('drie', 'driː')
        self._derivation('brood', 'broːt')
        self._derivation('blauw', 'blaw')
        self._derivation('dwaas', 'dʋaːs')
        self._derivation('groen', 'ɣruːn')
        self._derivation('glas', 'ɣlɑs')

    def test_coda_devoicing_still_applies(self):
        self._derivation('hond', 'hɔnt')
        self._derivation('handdoek', 'hɑntduːk')
        self._derivation('hoedje', 'huːtjeː')
        self._derivation('dag', 'dɑx')
        self._derivation('lopen', 'loːpɛn')
