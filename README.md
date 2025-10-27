#  PDF to Audiobook Converter (Python)

Convert any PDF into a clear, human-like audiobook with playback and export options — built with Python, Tkinter, PyMuPDF, pyttsx3, pygame and pydub.

##  Project Overview
**PDF to Audiobook Converter** is a desktop app that:
- Extracts text from PDF files using **PyMuPDF (fitz)**.
- Converts text to offline speech using **pyttsx3**.
- Plays audio with **pygame** and provides playback controls (`Play`, `Pause`, `Resume`, `Stop`).
- Lets users choose **Female / Male** voice (system voices), adjust **speed** and **volume**, and **save** audio as **WAV** or **MP3** (MP3 conversion uses **pydub** + ffmpeg).
- Built with a simple, responsive GUI using **Tkinter**.

This tool is useful for accessibility, studying on-the-go, or turning documents into audiobooks.

##  Features
- Upload any PDF and auto-extract readable text.
- Listen immediately with playback controls.
- Choose voice (Female / Male) and switch dynamically.
- Adjust reading speed and volume.
- Save output as WAV or MP3.
- Works offline (TTS is local via `pyttsx3`).

##  Prerequisites
- Python 3.8+  
- Windows / macOS / Linux (voices availability varies per OS)

### Python dependencies
pip install PyMuPDF pyttsx3 pygame pydub
