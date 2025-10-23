#!/usr/bin/env python3
"""
Simple test to verify the generated MP3 files
"""

import os
from pathlib import Path

def test_audio_files():
    """Test the generated MP3 files."""
    output_dir = Path(__file__).parent / "output"

    if not output_dir.exists():
        print("❌ Output directory doesn't exist")
        return False

    mp3_files = list(output_dir.glob("*.mp3"))

    if not mp3_files:
        print("❌ No MP3 files found in output directory")
        return False

    print(f"✅ Found {len(mp3_files)} MP3 files:")

    total_size = 0
    for mp3_file in sorted(mp3_files):
        size = mp3_file.stat().st_size
        total_size += size
        size_kb = size / 1024

        if size == 0:
            print(f"   ⚠️  {mp3_file.name} - EMPTY FILE")
        else:
            print(f"   ✅ {mp3_file.name} - {size_kb:.1f} KB")

    total_mb = total_size / (1024 * 1024)
    print(f"\n📊 Total size: {total_mb:.2f} MB")
    print(f"📁 Files location: {output_dir}")

    # Basic validation
    valid_files = [f for f in mp3_files if f.stat().st_size > 0]
    print(f"✅ {len(valid_files)} valid audio files generated")

    if len(valid_files) >= 20:  # Expecting most letters of alphabet
        print("🎉 SUCCESS: Audio files generated for most letters!")
    else:
        print("⚠️  WARNING: Only a few letters generated. Check the PDF extraction.")

    return True

if __name__ == "__main__":
    test_audio_files()