import logging
import subprocess
import unittest
from unittest import mock

import epitran
from epitran import flite


class TestFliteLexLookup(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.flite = flite.FliteLexLookup()

    def test_missing_lex_lookup_returns_empty_and_warns(self):
        with (
            mock.patch.object(
                flite.subprocess,
                'check_output',
                side_effect=FileNotFoundError('lex_lookup'),
            ),
            self.assertLogs('epitran', level=logging.WARNING) as cm,
        ):
            self.assertEqual(self.flite.transliterate('Berkeley'), '')
        self.assertTrue(
            any('lex_lookup (from flite) is not installed.' in m for m in cm.output)
        )

    def test_empty_or_whitespace_output_returns_empty(self):
        for output in (b'', b'\n', b'   \n'):
            with (
                self.subTest(output=output),
                mock.patch.object(
                    flite.subprocess, 'check_output', return_value=output
                ),
            ):
                self.assertEqual(self.flite.transliterate('Berkeley'), '')

    def test_empty_parentheses_output_returns_empty(self):
        for output in (b'()\n', b'( )\n'):
            with (
                self.subTest(output=output),
                mock.patch.object(
                    flite.subprocess, 'check_output', return_value=output
                ),
            ):
                self.assertEqual(self.flite.transliterate('Berkeley'), '')
        self.assertEqual(self.flite.arpa_text_to_list(''), [])
        self.assertEqual(self.flite.arpa_text_to_list('()'), [])

    def test_failed_lex_lookup_returns_empty_and_warns(self):
        error = subprocess.CalledProcessError(1, ['lex_lookup', 'berkeley'])
        with (
            mock.patch.object(flite.subprocess, 'check_output', side_effect=error),
            self.assertLogs('epitran', level=logging.WARNING) as cm,
        ):
            self.assertEqual(self.flite.transliterate('Berkeley'), '')
        self.assertTrue(
            any('Non-zero exit status from lex_lookup.' in m for m in cm.output)
        )

    def test_missing_lex_lookup_preserves_non_letters(self):
        with (
            mock.patch.object(
                flite.subprocess, 'check_output', side_effect=OSError('missing')
            ),
            self.assertLogs('epitran', level=logging.WARNING),
        ):
            self.assertEqual(self.flite.transliterate('Berkeley, CA'), ', ')

    def test_arpa_to_ipa_empty_and_whitespace(self):
        self.assertEqual(self.flite.arpa_to_ipa(''), '')
        self.assertEqual(self.flite.arpa_to_ipa('   \n'), '')

    def test_nonempty_lex_lookup_output_unchanged(self):
        cases = (
            (b'(b er1 k l iy0)\n', 'Berkeley', 'bɹ̩kli'),
            (b'(r iy1 d)\n(r eh1 d)\n', 'read', 'ɹid'),
        )
        for output, word, expected in cases:
            with (
                self.subTest(word=word),
                mock.patch.object(
                    flite.subprocess, 'check_output', return_value=output
                ),
            ):
                self.assertEqual(self.flite.transliterate(word), expected)

    def test_epitran_eng_latn_missing_lex_lookup(self):
        epi = epitran.Epitran('eng-Latn')
        with (
            mock.patch.object(
                flite.subprocess,
                'check_output',
                side_effect=FileNotFoundError('lex_lookup'),
            ),
            self.assertLogs('epitran', level=logging.WARNING),
        ):
            self.assertEqual(epi.transliterate('Berkeley'), '')


if __name__ == '__main__':
    unittest.main()
