import fitz  # PyMuPDF
import pyttsx3
import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import pygame
import os
from pydub import AudioSegment

pygame.mixer.init()

current_text = ""
current_audio = ""
playing = False


# ---- Extract text from PDF ----
def extract_text_from_pdf(pdf_path):
    try:
        doc = fitz.open(pdf_path)
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        return text.strip()
    except Exception as e:
        messagebox.showerror("Error", f"Failed to read PDF: {e}")
        return ""


# ---- Voice Selection ----
def set_voice(engine):
    voices = engine.getProperty('voices')
    selected = voice_choice.get().lower()
    for voice in voices:
        if selected in voice.name.lower():
            engine.setProperty('voice', voice.id)
            return
    engine.setProperty('voice', voices[0].id)


# ---- Convert text to audio ----
def convert_to_audio(text, temp_wav="temp_audio.wav"):
    try:
        engine = pyttsx3.init()
        set_voice(engine)
        engine.setProperty('rate', speed_scale.get())
        engine.setProperty('volume', volume_scale.get() / 100)
        engine.save_to_file(text, temp_wav)
        engine.runAndWait()
        return temp_wav
    except Exception as e:
        messagebox.showerror("Error", f"Conversion failed: {e}")
        return None


# ---- Select PDF and Convert ----
def select_pdf():
    global current_text, current_audio
    pdf_path = filedialog.askopenfilename(
        title="Select a PDF File",
        filetypes=[("PDF files", "*.pdf")]
    )
    if not pdf_path:
        return
    text = extract_text_from_pdf(pdf_path)
    if not text:
        messagebox.showwarning("Warning", "No text found in this PDF!")
        return
    current_text = text
    temp_file = convert_to_audio(text)
    if temp_file:
        current_audio = temp_file
        messagebox.showinfo("Success", "PDF successfully converted! Ready to play.")


# ---- Audio Controls ----
def play_audio():
    global playing
    if current_audio and os.path.exists(current_audio):
        pygame.mixer.music.load(current_audio)
        pygame.mixer.music.play()
        playing = True
    else:
        messagebox.showwarning("Warning", "No audio loaded. Please select a PDF first.")


def pause_audio():
    global playing
    if playing:
        pygame.mixer.music.pause()
        playing = False


def resume_audio():
    global playing
    pygame.mixer.music.unpause()
    playing = True


def stop_audio():
    pygame.mixer.music.stop()


# ---- Save audio file (WAV or MP3) ----
def save_audio():
    if not current_text:
        messagebox.showwarning("Warning", "No text loaded. Convert a PDF first!")
        return
    try:
        save_path = filedialog.asksaveasfilename(
            defaultextension=".wav",
            filetypes=[("WAV files", "*.wav"), ("MP3 files", "*.mp3")]
        )
        if not save_path:
            return

        # First save as WAV
        temp_wav = "final_temp.wav"
        engine = pyttsx3.init()
        set_voice(engine)
        engine.setProperty('rate', speed_scale.get())
        engine.setProperty('volume', volume_scale.get() / 100)
        engine.save_to_file(current_text, temp_wav)
        engine.runAndWait()

        # Convert to MP3 if chosen
        if save_path.lower().endswith(".mp3"):
            sound = AudioSegment.from_wav(temp_wav)
            sound.export(save_path, format="mp3")
            os.remove(temp_wav)
        else:
            os.rename(temp_wav, save_path)

        messagebox.showinfo("Success", f"Audio saved as {save_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Saving failed: {e}")


# ---- GUI ----
root = tk.Tk()
root.title("📖 PDF to Audiobook Converter (Clear Voice Edition)")
root.geometry("520x770")  
root.config(bg="#001f3f")

tk.Label(root, text="PDF → Audiobook Converter",
         font=("Arial", 18, "bold"), fg="white", bg="#001f3f").pack(pady=15)
tk.Label(root,
         text="Upload a PDF, listen with clear voice, adjust settings & save.",
         font=("Arial", 11), fg="lightgray", bg="#001f3f").pack(pady=5)

tk.Button(root, text="📂 Select PDF",
          command=lambda: threading.Thread(target=select_pdf, daemon=True).start(),
          font=("Arial", 12), bg="#0074D9", fg="white",
          relief="raised", width=20).pack(pady=25)

frame = tk.Frame(root, bg="#001f3f")
frame.pack(pady=20)

tk.Button(frame, text="▶️ Play", command=play_audio,
          bg="#28A745", fg="white", font=("Arial", 12), width=8).grid(row=0, column=0, padx=5)
tk.Button(frame, text="⏸ Pause", command=pause_audio,
          bg="#FFC107", fg="black", font=("Arial", 12), width=8).grid(row=0, column=1, padx=5)
tk.Button(frame, text="🔊 Resume", command=resume_audio,
          bg="#17A2B8", fg="white", font=("Arial", 12), width=8).grid(row=0, column=2, padx=5)
tk.Button(frame, text="⏹ Stop", command=stop_audio,
          bg="#DC3545", fg="white", font=("Arial", 12), width=8).grid(row=0, column=3, padx=5)

tk.Label(root, text="🎚 Voice Speed", bg="#001f3f",
         fg="white", font=("Arial", 11)).pack(pady=(30, 0))
speed_scale = tk.Scale(root, from_=100, to=250, orient="horizontal",
                       bg="#001f3f", fg="white", troughcolor="#0074D9")
speed_scale.set(170)
speed_scale.pack(pady=10)

tk.Label(root, text="🔊 Volume", bg="#001f3f",
         fg="white", font=("Arial", 11)).pack(pady=(20, 0))
volume_scale = tk.Scale(root, from_=50, to=100, orient="horizontal",
                        bg="#001f3f", fg="white", troughcolor="#FF4136")
volume_scale.set(90)
volume_scale.pack(pady=10)

tk.Label(root, text="🗣 Select Voice", bg="#001f3f",
         fg="white", font=("Arial", 11)).pack(pady=(20, 0))
voice_choice = tk.StringVar(value="Female")
voice_menu = tk.OptionMenu(root, voice_choice, "Female", "Male")
voice_menu.config(bg="#0074D9", fg="white", font=("Arial", 10, "bold"), width=15)
voice_menu.pack(pady=10)

tk.Button(root, text="💾 Save Audio", command=save_audio,
          font=("Arial", 12), bg="#FF5733", fg="white",
          relief="raised", width=20).pack(pady=25)

tk.Button(root, text="❌ Exit", command=root.destroy,
          font=("Arial", 12), bg="#111111", fg="white",
          relief="raised", width=20).pack(pady=15)

tk.Label(root, text="Developed by SADIYA using Python",
         font=("Arial", 9), fg="lightgray", bg="#001f3f").pack(side="bottom", pady=10)

root.mainloop()
