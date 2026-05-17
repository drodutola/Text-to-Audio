"""
Text to Audio Converter
------------------------
Supports two engines:
  1. pyttsx3  — offline, works without internet (uses system TTS)
  2. gTTS    — online, uses Google's TTS (higher quality, requires internet)

Install dependencies:
  pip install pyttsx3
  pip install gtts
"""

import argparse
import sys


def convert_with_pyttsx3(text: str, output_file: str, rate: int = 150, volume: float = 1.0):
    """Convert text to audio using pyttsx3 (offline)."""
    import pyttsx3

    engine = pyttsx3.init()
    engine.setProperty("rate", rate)
    engine.setProperty("volume", volume)

    voices = engine.getProperty("voices")
    print("Available voices:")
    for i, voice in enumerate(voices):
        print(f"  [{i}] {voice.name} — {voice.languages}")

    engine.setProperty("voice", voices[0].id)

    engine.save_to_file(text, output_file)
    engine.run()
    print(f"Audio saved to: {output_file}")


def convert_with_gtts(text: str, output_file: str, lang: str = "en", slow: bool = False):
    """Convert text to audio using Google TTS (requires internet)."""
    from gtts import gTTS

    tts = gTTS(text=text, lang=lang, slow=slow)
    tts.save(output_file)
    print(f"Audio saved to: {output_file}")


def main():
    parser = argparse.ArgumentParser(description="Convert text to audio.")
    parser.add_argument("text",
                        nargs="?",
                        default=None,
                        help="Text to convert. If omitted, reads from --file.")
    parser.add_argument("-f", "--file",
                        help="Path to a .txt file to read input from.")
    parser.add_argument("-o", "--output",
                        default="output.mp3",
                        help="Output audio file path (default: output.mp3)")
    parser.add_argument("-e", "--engine",
                        choices=["pyttsx3", "gtts"],
                        default="gtts",
                        help="TTS engine to use (default: gtts)")
    parser.add_argument("-l", "--lang",
                        default="en",
                        help="Language code for gTTS (default: en).")
    parser.add_argument("--slow",
                        action="store_true",
                        help="[gTTS] Speak more slowly.")
    parser.add_argument("--rate",
                        type=int,
                        default=150,
                        help="[pyttsx3] Speaking rate in words/min (default: 150).")
    parser.add_argument("--volume",
                        type=float,
                        default=1.0,
                        help="[pyttsx3] Volume 0.0–1.0 (default: 1.0).")

    args = parser.parse_args()

    if args.text:
        text = args.text
    elif args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read().strip()
    else:
        print("Error: Provide text as an argument or use --file to specify a .txt file.")
        sys.exit(1)

    if not text:
        print("Error: Input text is empty.")
        sys.exit(1)

    if args.engine == "gtts":
        convert_with_gtts(text, args.output, lang=args.lang, slow=args.slow)
    else:
        if not args.output.endswith(".wav"):
            args.output = args.output.rsplit(".", 1)[0] + ".wav"
            print(f"Note: pyttsx3 outputs .wav — saving as {args.output}")
        convert_with_pyttsx3(text, args.output, rate=args.rate, volume=args.volume)


if __name__ == "__main__":
    main()