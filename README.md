# Spelling List TTS Converter

Converts a spelling list PDF to Text-to-Speech audio files organized by alphabet.

## Project Structure

```
spelling-tts-converter/
├── scripts/
│   └── spelling_to_tts.py    # Main conversion script
├── data/
│   └── spelling-list.pdf     # Downloaded PDF file
├── output/                   # Generated MP3 files (created after running)
├── requirements.txt          # Python dependencies
├── setup.py                 # Setup and run script
└── README.md               # This file
```

## Quick Start

1. **Run the complete setup:**
   ```bash
   cd spelling-tts-converter
   python setup.py
   ```

   This will:
   - Install required dependencies
   - Extract words from the PDF
   - Generate MP3 files for each letter

## Manual Usage

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the converter:**
   ```bash
   python scripts/spelling_to_tts.py
   ```

3. **Custom options:**
   ```bash
   python scripts/spelling_to_tts.py --pdf path/to/your/pdf --output custom/output/dir
   ```

## Output

The script generates MP3 files in the `output/` directory:
- `A_words.mp3` - Words starting with A
- `B_words.mp3` - Words starting with B
- And so on...

Each audio file contains:
- An introduction: "Words starting with [Letter]"
- Numbered list of words: "1. apple, 2. about, 3. always..."

## Dependencies

- **PyPDF2**: For extracting text from PDF files
- **gTTS**: Google Text-to-Speech for audio generation
- **requests**: For HTTP requests (used by gTTS)

## Features

- Automatic word extraction from PDF
- Intelligent filtering of common words
- Alphabetical organization
- Clear pronunciation with numbering
- Batch processing for all letters

## Troubleshooting

If you encounter issues:
1. Ensure you have an internet connection (required for gTTS)
2. Check that the PDF file exists in `data/spelling-list.pdf`
3. Verify Python 3.6+ is installed
4. Try installing dependencies manually: `pip install PyPDF2 gTTS requests`