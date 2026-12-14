"""Part A: classical ciphers (Caesar, substitution, Vigenere).

Letters are uppercased; spaces, digits and punctuation are kept unchanged.

>>> caesar_encrypt('HELLO', 3)
'KHOOR'
>>> caesar_encrypt('HELLO', 26)
'HELLO'
>>> substitute('HELLO', 'QWERTYUIOPASDFGHJKLZXCVBNM')
'ITSSG'
>>> vigenere_encrypt('HELLO', 'KEY')
'RIJVS'
>>> vigenere_decrypt('RIJVS', 'KEY')
'HELLO'
"""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def caesar_encrypt(message, shift):
    return "".join(ALPHABET[(ALPHABET.index(c) + shift) % 26] if c in ALPHABET else c
                   for c in message.upper())


def caesar_decrypt(message, shift):
    return caesar_encrypt(message, -shift)


def substitute(message, cipher_alphabet):
    return "".join(cipher_alphabet[ALPHABET.index(c)] if c in ALPHABET else c
                   for c in message.upper())


def unsubstitute(message, cipher_alphabet):
    return "".join(ALPHABET[cipher_alphabet.index(c)] if c in ALPHABET else c
                   for c in message.upper())


def vigenere_encrypt(message, key, sign=1):
    """The key only advances on letters, so spaces do not change the shifts."""
    key = key.upper()
    out, i = [], 0
    for c in message.upper():
        if c in ALPHABET:
            shift = ALPHABET.index(key[i % len(key)])
            out.append(ALPHABET[(ALPHABET.index(c) + sign * shift) % 26])
            i += 1
        else:
            out.append(c)
    return "".join(out)


def vigenere_decrypt(message, key):
    return vigenere_encrypt(message, key, -1)
