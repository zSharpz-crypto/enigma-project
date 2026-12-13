"""Additional student tests for Phase 2 (beyond the public tests).

Run: python -m unittest -v test_bombe_student.py
"""
import unittest
from bombe_starter_simplified import (
    BombeSimulator, CribMenu, CandidateChecker, crib_alignments, _assign,
)
from enigma_starter_simplified import make_machine

ORDER = ('I', 'II', 'III')
INTERCEPT_B = 'PBFOFEPATRCLANWUMDYLLECSCMBTU'
CRIB = 'WETTERVORHERSAGE'


class TestBombeStudent(unittest.TestCase):
    def test_invalid_crib_is_rejected(self):
        # A crib with no letters, or an offset that would self-encrypt, is invalid.
        with self.assertRaises(ValueError):
            BombeSimulator('ABCDEF', '123 !')
        with self.assertRaises(ValueError):
            CribMenu('QAXD', 'AB', 1)       # A over A: self-encryption
        with self.assertRaises(ValueError):
            CribMenu('QAXD', 'AB', 3)       # crib runs past the ciphertext
        self.assertEqual(crib_alignments('AB', 'ABC'), [])  # crib too long

    def test_contradiction_is_detected(self):
        # The plugboard is reciprocal: S(A)=B forbids S(A)=C or S(B)=C.
        mapping = {}
        _assign(mapping, 'A', 'B')
        with self.assertRaises(ValueError):
            _assign(mapping, 'A', 'C')
        with self.assertRaises(ValueError):
            _assign(mapping, 'C', 'B')
        # At a wrong rotor window every partner guess contradicts: no stops.
        attack = BombeSimulator(INTERCEPT_B, CRIB)
        self.assertEqual(attack.run_menu(attack.menu(0), ORDER, ['AAA', 'ZZZ']), [])

    def test_short_crib_gives_nonunique_and_false_positive_keys(self):
        ciphertext = make_machine(positions='ABC').process_text('HELLOWORLD')
        # A one-letter crib matches many wrong windows, not only the real ABC.
        matches = BombeSimulator(ciphertext, 'H').search_no_plugboard(
            orders=[ORDER], offsets=[0])
        windows = [w for _, w, _ in matches]
        self.assertIn('ABC', windows)
        self.assertGreater(len(windows), 1)
        wrong = next(w for w in windows if w != 'ABC')
        checker = CandidateChecker(ciphertext, 'H', 0)
        result = checker.check(ORDER, wrong)
        self.assertTrue(result['matches_crib'])            # false positive...
        self.assertNotEqual(result['plaintext'], 'HELLOWORLD')  # ...wrong message
        # The full crib pins down the single correct key.
        full = BombeSimulator(ciphertext, 'HELLOWORLD').search_no_plugboard(
            orders=[ORDER], offsets=[0])
        self.assertEqual(full, [(ORDER, 'ABC', 0)])


if __name__ == '__main__':
    unittest.main()
