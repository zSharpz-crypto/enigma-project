"""Student tests for phase 1 (independent of the public tests).

Run: python -m unittest -v test_enigma_student.py
"""
import unittest

from classical_ciphers import caesar_decrypt, caesar_encrypt, vigenere_decrypt, vigenere_encrypt
from enigma import ALPHABET, Plugboard, Rotor, ROTOR_SPECS, make_machine


class TestEnigmaStudent(unittest.TestCase):
    def test_invalid_plugboard_pairs_are_rejected(self):
        for bad in (["AA"], ["AB", "BC"], ["ABC"], ["A1"]):
            with self.assertRaises(ValueError, msg=bad):
                Plugboard(bad)

    def test_rotor_position_validation(self):
        rotor = Rotor("I", *ROTOR_SPECS["I"])
        for bad in ("", "AB", "1", "?"):
            with self.assertRaises(ValueError, msg=bad):
                rotor.position = bad
        rotor.position = "d"  # lowercase is accepted and stored uppercase
        self.assertEqual(rotor.position, "D")

    def test_forward_backward_inverse_at_every_position(self):
        rotor = Rotor("II", *ROTOR_SPECS["II"])
        for letter in ALPHABET:
            rotor.position = letter
            for signal in range(26):
                self.assertEqual(rotor.backward(rotor.forward(signal)), signal)

    def test_double_step_sequence(self):
        machine = make_machine(positions="ADU")
        seen = []
        for _ in range(3):
            machine.process_text("A")
            seen.append(machine.positions)
        self.assertEqual(seen, ["ADV", "AEW", "BFX"])

    def test_nonletters_are_dropped_and_do_not_step(self):
        machine = make_machine()
        self.assertEqual(machine.process_text("Hello, World 42!"), "ILBDAAMTAZ")
        self.assertEqual(machine.positions, "AAK")

    def test_no_letter_encrypts_to_itself(self):
        machine = make_machine(positions="QEV", pairs=("AB", "CD"))
        plaintext = ALPHABET * 4
        ciphertext = machine.process_text(plaintext)
        self.assertTrue(all(p != c for p, c in zip(plaintext, ciphertext)))

    def test_round_trip_with_plugboard(self):
        settings = dict(positions="MCK", pairs=("AB", "CD", "EF"))
        ciphertext = make_machine(**settings).process_text("ATTACKATDAWN")
        self.assertNotEqual(ciphertext, "ATTACKATDAWN")
        self.assertEqual(make_machine(**settings).process_text(ciphertext), "ATTACKATDAWN")

    def test_invalid_machine_settings(self):
        with self.assertRaises(ValueError):
            make_machine(positions="AA")
        with self.assertRaises(ValueError):
            make_machine(order=("I", "I", "III"))


class TestClassicalCiphers(unittest.TestCase):
    def test_caesar_round_trip_keeps_punctuation(self):
        self.assertEqual(caesar_encrypt("Hello, World!", 3), "KHOOR, ZRUOG!")
        self.assertEqual(caesar_decrypt("KHOOR, ZRUOG!", 3), "HELLO, WORLD!")

    def test_vigenere_key_skips_spaces(self):
        self.assertEqual(vigenere_encrypt("HE LLO", "KEY"), "RI JVS")
        self.assertEqual(vigenere_decrypt("RI JVS", "key"), "HE LLO")


if __name__ == "__main__":
    unittest.main()
