# Text to Audio Converter 🔊

A Python tool that converts text input into audio files — supporting medical education content, accessibility applications, and automated voiceover generation.

## Overview

Text-to-speech conversion is a core component of accessible medical education and content automation pipelines. This tool takes plain text or structured medical content and outputs high-quality audio files ready for distribution.

## Features

- Plain text to MP3/WAV audio conversion
- Support for long-form medical documents and articles
- Configurable voice, speed, and pitch settings
- Batch processing for multiple text files
- Output optimized for podcast, social media, and accessibility use cases

## Tech Stack

- **Language:** Python
- **Libraries:** gTTS (Google Text-to-Speech) / pyttsx3 / OpenAI TTS API
- **Output Formats:** MP3, WAV

## How to Run

```bash
git clone https://github.com/drodutola/text-to-audio
cd text-to-audio
pip install -r requirements.txt
python convert.py --input text.txt --output audio.mp3
```

## Use Case

Built as part of the MedMotion content automation pipeline — converting medical education scripts into audio for podcast distribution and accessibility compliance.

## Author

**Dr. Peter Odutola, M.D.** — Physician, AI developer, and medical educator.  
[GitHub Profile](https://github.com/drodutola)
