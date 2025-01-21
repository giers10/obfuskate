import tkinter as tk
import random
import re
from tkinter import messagebox

def shuffle_middle(word: str) -> str:
    """Mischt nur die mittleren Buchstaben eines Wortes zufällig."""
    if len(word) <= 2:
        return word
    first_letter = word[0]
    last_letter = word[-1]
    middle_letters = list(word[1:-1])
    random.shuffle(middle_letters)
    return first_letter + "".join(middle_letters) + last_letter

def obfuskate_text(text: str) -> str:
    """
    Sucht alle reinen Buchstabenwörter (inkl. Umlaute),
    prüft, ob sie komplett groß sind oder mit einem Großbuchstaben beginnen,
    und mischt entsprechend die mittleren Zeichen durch.
    """
    pattern = r"\b[^\W\d_]+\b"
    def replace(match):
        word = match.group(0)
        if word.isupper():
            return shuffle_middle(word).lower()  # FULL-CAPS -> kleinschreiben
        elif word[0].isupper():
            return shuffle_middle(word)          # Erster Buchstabe groß
        else:
            return word
    return re.sub(pattern, replace, text, flags=re.UNICODE)

def on_button_click_obfuskate():
    """Obfuskate-Button: Text im Eingabefeld durchmischen."""
    current_text = text_widget.get("1.0", "end-1c")  # vermeidet extra Newline am Ende
    obfuskated = obfuskate_text(current_text)
    text_widget.delete("1.0", tk.END)
    text_widget.insert("1.0", obfuskated)

def on_button_click_copy():
    """Copy to Clipboard-Button: Text in Zwischenablage kopieren."""
    current_text = text_widget.get("1.0", "end-1c")
    root.clipboard_clear()
    root.clipboard_append(current_text)

def on_button_click_info():
    """Info-Button: Zeigt ein Pop-up-Fenster mit einer Kurzbeschreibung des Programms."""
    info_text = (
        "Dieses Programm obfuskiert Text auf folgende Weise:\n\n"
        "- Vollständig großgeschriebene Wörter (z.B. TEST) werden\n"
        "  durchmischt, sodass nur der erste und der letzte Buchstabe\n"
        "  unverändert bleiben. Anschließend werden sie kleingeschrieben.\n\n"
        "- Wörter, die lediglich mit einem Großbuchstaben beginnen\n"
        "  (z.B. Hallo) werden ebenfalls durchmischt (erster und letzter\n"
        "  Buchstabe bleiben gleich), behalten aber ihre Groß-/Kleinschreibung\n"
        "  für die übrigen Buchstaben.\n\n"
        "Zudem kannst Du den obfuskierten Text in die Zwischenablage kopieren."
    )
    messagebox.showinfo("Informationen zum Programm", info_text)

# Hauptfenster
root = tk.Tk()
root.title("Obfuskate")
root.geometry("700x300")

# Grid-Konfiguration
root.rowconfigure(0, weight=1)
root.rowconfigure(1, weight=0)
root.columnconfigure(0, weight=1)

# Textfeld
text_widget = tk.Text(root, wrap="word")
text_widget.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

# Button-Frame
button_frame = tk.Frame(root)
button_frame.grid(row=1, column=0, sticky="ew")

# Buttons
btn_obfuskate = tk.Button(button_frame, text="Obfuskate", command=on_button_click_obfuskate)
btn_obfuskate.pack(side="left", padx=5, pady=5)

btn_copy = tk.Button(button_frame, text="Copy to Clipboard", command=on_button_click_copy)
btn_copy.pack(side="left", padx=5, pady=5)

btn_info = tk.Button(button_frame, text="Info", command=on_button_click_info)
btn_info.pack(side="left", padx=5, pady=5)

# Hauptloop starten
root.mainloop()
