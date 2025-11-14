#!/usr/bin/env python3
"""
Devanagari to SLP1 (Sanskrit Library Phonetic Basic) converter
SLP1 is a transliteration scheme for Sanskrit
"""

import re

# Devanagari to SLP1 mapping
VOWELS = {
    'अ': 'a', 'आ': 'A', 'इ': 'i', 'ई': 'I', 'उ': 'u', 'ऊ': 'U',
    'ऋ': 'f', 'ॠ': 'F', 'ऌ': 'x', 'ॡ': 'X',
    'ए': 'e', 'ऐ': 'E', 'ओ': 'o', 'औ': 'O',
    'ं': 'M', 'ः': 'H', 'ँ': '~'
}

CONSONANTS = {
    'क': 'k', 'ख': 'K', 'ग': 'g', 'घ': 'G', 'ङ': 'N',
    'च': 'c', 'छ': 'C', 'ज': 'j', 'झ': 'J', 'ञ': 'Y',
    'ट': 'w', 'ठ': 'W', 'ड': 'q', 'ढ': 'Q', 'ण': 'R',
    'त': 't', 'थ': 'T', 'द': 'd', 'ध': 'D', 'न': 'n',
    'प': 'p', 'फ': 'P', 'ब': 'b', 'भ': 'B', 'म': 'm',
    'य': 'y', 'र': 'r', 'ल': 'l', 'व': 'v',
    'श': 'S', 'ष': 'z', 'स': 's', 'ह': 'h',
    'ळ': 'L', 'क्ष': 'kz', 'ज्ञ': 'jY'
}

MATRAS = {
    'ा': 'A', 'ि': 'i', 'ी': 'I', 'ु': 'u', 'ू': 'U',
    'ृ': 'f', 'ॄ': 'F', 'ॢ': 'x', 'ॣ': 'X',
    'े': 'e', 'ै': 'E', 'ो': 'o', 'ौ': 'O',
    '्': ''  # Virama
}

def devanagari_to_slp1(text):
    """
    Convert Devanagari text to SLP1 transliteration

    Args:
        text (str): Devanagari text

    Returns:
        str: SLP1 transliterated text
    """
    result = []
    i = 0

    while i < len(text):
        char = text[i]

        # Check for two-character conjuncts
        if i + 1 < len(text):
            two_char = text[i:i+2]
            if two_char in CONSONANTS:
                result.append(CONSONANTS[two_char])
                i += 2
                continue

        # Check consonants
        if char in CONSONANTS:
            result.append(CONSONANTS[char])
            # Check if followed by virama or matra
            if i + 1 < len(text):
                next_char = text[i + 1]
                if next_char in MATRAS:
                    result.append(MATRAS[next_char])
                    i += 2
                    continue
                elif next_char not in CONSONANTS and next_char not in VOWELS:
                    # Implicit 'a'
                    result.append('a')
            else:
                # Implicit 'a' at end
                result.append('a')
            i += 1
            continue

        # Check matras (shouldn't occur independently, but handle anyway)
        if char in MATRAS:
            result.append(MATRAS[char])
            i += 1
            continue

        # Check vowels
        if char in VOWELS:
            result.append(VOWELS[char])
            i += 1
            continue

        # Keep other characters as-is (punctuation, numbers, spaces, etc.)
        result.append(char)
        i += 1

    return ''.join(result)


def slp1_to_devanagari(text):
    """
    Convert SLP1 transliteration to Devanagari

    Args:
        text (str): SLP1 text

    Returns:
        str: Devanagari text
    """
    # Create reverse mappings
    rev_vowels = {v: k for k, v in VOWELS.items()}
    rev_consonants = {v: k for k, v in CONSONANTS.items()}
    rev_matras = {v: k for k, v in MATRAS.items() if v}  # Exclude virama

    result = []
    i = 0

    while i < len(text):
        char = text[i]

        # Check for two-character sequences
        if i + 1 < len(text):
            two_char = text[i:i+2]
            if two_char in rev_consonants:
                result.append(rev_consonants[two_char])
                i += 2
                continue

        # Check consonants
        if char in rev_consonants:
            result.append(rev_consonants[char])
            # Check if followed by vowel
            if i + 1 < len(text):
                next_char = text[i + 1]
                if next_char in rev_matras:
                    result.append(rev_matras[next_char])
                    i += 2
                    continue
                elif next_char != 'a':
                    # Virama needed
                    result.append('्')
            i += 1
            continue

        # Check standalone vowels
        if char in rev_vowels:
            result.append(rev_vowels[char])
            i += 1
            continue

        # Keep other characters as-is
        result.append(char)
        i += 1

    return ''.join(result)


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 3:
        print("Usage: python devanagari_to_slp1.py <mode> <text>")
        print("  mode: 'to_slp1' or 'to_devanagari'")
        print("  text: text to convert")
        sys.exit(1)

    mode = sys.argv[1]
    text = ' '.join(sys.argv[2:])

    if mode == 'to_slp1':
        print(devanagari_to_slp1(text))
    elif mode == 'to_devanagari':
        print(slp1_to_devanagari(text))
    else:
        print(f"Unknown mode: {mode}")
        sys.exit(1)
