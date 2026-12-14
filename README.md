# Enigma project

A simplified Enigma I simulator (phase 1) and a Bombe-inspired crib search (phase 2), in plain Python 3.10+ with no third-party packages.

## Files

| File | What it is |
|------|------------|
| `enigma.py` | Phase 1 simulator: `Plugboard`, `Rotor`, `Reflector`, `EnigmaMachine`, `make_machine()` and a small CLI |
| `classical_ciphers.py` | Part A: Caesar, substitution and Vigenere functions |
| `test_enigma_public_simplified.py` | Teacher's public phase 1 tests |
| `test_enigma_student.py` | My phase 1 tests (10 tests) |
| `bombe_starter_simplified.py` | Phase 2: crib alignments, menus, Bombe search, candidate checker |
| `test_bombe_public_simplified.py`, `test_bombe_student.py` | Phase 2 public tests and my own tests |
| `phase2_intercepts_simplified.txt` | Phase 2 intercepts |
| `enigma_starter_simplified.py` | Two-line alias of `enigma.py`, so phase 2 code and public tests keep their original import |

## Run

```
python enigma.py
```

```
Starting windows [AAA]: AAA
Plugboard pairs (e.g. AB CD):
Message: HELLOWORLD
Output: ILBDAAMTAZ
Final windows: AAK
```

Decrypt by running again with the same starting windows and plugboard pairs and the ciphertext as the message.

## Test

```
python -m unittest -v test_enigma_public_simplified.py test_enigma_student.py
python -m unittest -v test_bombe_public_simplified.py test_bombe_student.py
python -m doctest -v enigma.py classical_ciphers.py
```

## Limitations

- Ring settings are fixed at A (no Ringstellung), as the project specifies.
- Only rotors I, II, III and reflector B; each rotor can be used once.
- Text is uppercased; spaces, digits and punctuation are dropped and do not step the rotors.
- No historical message procedure (indicator / message key), and no fourth rotor (naval M4).
- The Bombe is a software model of the idea, not the real machine's wiring or diagonal board; short cribs give many false stops that must be checked.
