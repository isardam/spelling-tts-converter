#!/usr/bin/env python3
"""
Spelling List to TTS Converter
Extracts spelling words from PDF and converts them to MP3 audio files organized by alphabet.
"""

import os
import sys
import re
from pathlib import Path
from collections import defaultdict
import PyPDF2
from gtts import gTTS
import argparse

def extract_words_from_pdf(pdf_path):
    """Extract words from PDF file."""
    words = []

    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)

            for page in pdf_reader.pages:
                text = page.extract_text()

                # Extract words (letters only, minimum 2 characters)
                potential_words = re.findall(r'\b[A-Za-z]{2,}\b', text)

                # Filter out common non-spelling words and formatting artifacts
                excluded_words = {
                    'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all',
                    'can', 'her', 'was', 'one', 'our', 'had', 'day', 'get',
                    'use', 'man', 'new', 'now', 'way', 'may', 'say', 'each',
                    'which', 'their', 'time', 'will', 'about', 'if', 'up',
                    'out', 'many', 'then', 'them', 'these', 'so', 'some',
                    'her', 'would', 'make', 'like', 'into', 'him', 'has',
                    'two', 'more', 'very', 'what', 'know', 'just', 'first',
                    'could', 'any', 'my', 'now', 'than', 'its', 'only',
                    'other', 'after', 'come', 'work', 'three', 'must',
                    'because', 'does', 'part', 'even', 'place', 'well',
                    'such', 'here', 'take', 'why', 'help', 'put', 'too',
                    'old', 'still', 'should', 'back', 'good', 'each', 'those',
                    'feel', 'seem', 'how', 'high', 'too', 'place', 'little',
                    'world', 'very', 'still', 'nation', 'hand', 'life',
                    'work', 'part', 'child', 'eye', 'woman', 'day', 'case',
                    'point', 'government', 'company', 'number', 'group',
                    'problem', 'fact', 'be', 'to', 'of', 'and', 'a', 'in',
                    'that', 'have', 'i', 'it', 'for', 'not', 'on', 'with',
                    'he', 'as', 'do', 'at', 'this', 'but', 'his', 'by',
                    'from', 'they', 'we', 'say', 'her', 'she', 'or', 'an',
                    'will', 'my', 'one', 'all', 'would', 'there', 'their'
                }

                for word in potential_words:
                    word_lower = word.lower()
                    # Keep words that are likely spelling words (3+ chars, not common words)
                    if (len(word) >= 3 and
                        word_lower not in excluded_words and
                        not word.isdigit() and
                        word.isalpha()):
                        words.append(word.lower())

    except Exception as e:
        print(f"Error reading PDF: {e}")
        return []

    # Remove duplicates while preserving order
    unique_words = []
    seen = set()
    for word in words:
        if word not in seen:
            unique_words.append(word)
            seen.add(word)

    return unique_words

def organize_words_by_alphabet(words):
    """Organize words by their first letter."""
    alphabetized = defaultdict(list)

    for word in words:
        if word and word[0].isalpha():
            first_letter = word[0].upper()
            alphabetized[first_letter].append(word)

    # Sort words within each letter group
    for letter in alphabetized:
        alphabetized[letter].sort()

    return dict(alphabetized)

def create_tts_audio(words, letter, output_dir):
    """Create TTS audio file for words starting with a specific letter."""
    if not words:
        return

    # Create text for TTS - spell out each word clearly
    text_parts = [f"Words starting with {letter}."]

    for i, word in enumerate(words, 1):
        text_parts.append(f"{i}. {word}")

    full_text = " ".join(text_parts)

    try:
        # Create TTS object
        tts = gTTS(text=full_text, lang='en', slow=False)

        # Save audio file
        filename = f"{letter}_words.mp3"
        filepath = os.path.join(output_dir, filename)
        tts.save(filepath)

        print(f"Created audio file: {filename} ({len(words)} words)")

    except Exception as e:
        print(f"Error creating audio for letter {letter}: {e}")

def main():
    parser = argparse.ArgumentParser(description='Convert spelling list PDF to TTS audio files')
    parser.add_argument('--pdf', default='data/spelling-list.pdf',
                       help='Path to PDF file (default: data/spelling-list.pdf)')
    parser.add_argument('--output', default='output',
                       help='Output directory for MP3 files (default: output)')

    args = parser.parse_args()

    # Get script directory and construct paths
    script_dir = Path(__file__).parent.parent
    pdf_path = script_dir / args.pdf
    output_dir = script_dir / args.output

    # Create output directory
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"Extracting words from: {pdf_path}")

    # Check if PDF exists
    if not pdf_path.exists():
        print(f"Error: PDF file not found at {pdf_path}")
        return 1

    # Extract words from PDF
    words = extract_words_from_pdf(pdf_path)

    if not words:
        print("No words extracted from PDF. Please check the file.")
        return 1

    print(f"Extracted {len(words)} unique words")

    # Organize words by alphabet
    alphabetized_words = organize_words_by_alphabet(words)

    print(f"Words organized into {len(alphabetized_words)} letter groups")

    # Create TTS audio files for each letter
    for letter in sorted(alphabetized_words.keys()):
        word_list = alphabetized_words[letter]
        print(f"Processing letter {letter}: {len(word_list)} words")
        create_tts_audio(word_list, letter, output_dir)

    print(f"\nCompleted! Audio files saved to: {output_dir}")
    print(f"Total letters processed: {len(alphabetized_words)}")

    return 0

if __name__ == "__main__":
    sys.exit(main())