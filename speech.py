import tkinter as tk
from gtts import gTTS
import os

def speak_text():
    text = entry.get().strip()
    if text == "":
        status_label.config(text="⚠ Please enter text")
        return
    try:
        tts = gTTS(text=text, lang='en')
        tts.save("temp.mp3")
        os.system("mpg321 temp.mp3 > /dev/null 2>&1")
        status_label.config(text="✔ Speaking...")
    except:
        status_label.config(text="❌ Error")

def save_audio():
    text = entry.get().strip()
    if text == "":
        status_label.config(text="⚠ Enter text to save")
        return
    try:
        tts = gTTS(text=text, lang='en')
        tts.save("output.mp3")
        status_label.config(text="✔ Saved as output.mp3")
    except:
        status_label.config(text="❌ Error saving file")

root = tk.Tk()
root.title("Text to Speech")
root.geometry("700x400")
root.configure(bg="white")
root.resizable(False, False)

title = tk.Label(root, text="TEXT TO SPEECH",
                 font=("Arial", 22, "bold"),
                 bg="white", fg="black")
title.pack(pady=20)

frame = tk.Frame(root, bg="black", bd=2)
frame.pack(padx=40, pady=20, fill="x")

entry = tk.Entry(frame, font=("Arial", 18), bd=0)
entry.pack(padx=15, pady=20, ipady=8, fill="x")

btn_frame = tk.Frame(root, bg="white")
btn_frame.pack(pady=20)

speak_btn = tk.Button(btn_frame, text="Speak",
                      font=("Arial", 16, "bold"),
                      bg="black", fg="white",
                      activebackground="gray",
                      width=12, height=2,
                      command=speak_text)
speak_btn.grid(row=0, column=0, padx=20)

save_btn = tk.Button(btn_frame, text="Save MP3",
                     font=("Arial", 16, "bold"),
                     bg="black", fg="white",
                     activebackground="gray",
                     width=12, height=2,
                     command=save_audio)
save_btn.grid(row=0, column=1, padx=20)

status_label = tk.Label(root, text="",
                        font=("Arial", 12),
                        bg="white", fg="black")
status_label.pack(pady=15)

footer = tk.Label(root, text="Samarth's Project",
                  font=("Arial", 10),
                  bg="white", fg="gray")
footer.pack(side="bottom", pady=10)

root.mainloop()