import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator

def translate_text():
    text = text_box.get("1.0", tk.END).strip()

    language_codes = {
        "English": "en",
        "Hindi": "hi",
        "Malayalam": "ml",
        "Tamil": "ta"
    }

    source = language_codes[source_lang.get()]
    target = language_codes[target_lang.get()]

    translated = GoogleTranslator(
        source=source,
        target=target
    ).translate(text)

    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, translated)

root = tk.Tk()

root.title("Language Translation Tool")
root.geometry("500x550")

title_label = tk.Label(root, text="Language Translation Tool", font=("Arial", 16))
title_label.pack(pady=10)

input_label = tk.Label(root, text="Enter Text:")
input_label.pack()

text_box = tk.Text(root, height=5, width=40)
text_box.pack(pady=10)

source_label = tk.Label(root, text="Source Language:")
source_label.pack()

source_lang = ttk.Combobox(root)
source_lang["values"] = ("English", "Hindi", "Malayalam", "Tamil")
source_lang.pack()

target_label = tk.Label(root, text="Target Language:")
target_label.pack(pady=5)

target_lang = ttk.Combobox(root)
target_lang["values"] = ("English", "Hindi", "Malayalam", "Tamil")
target_lang.pack()

translate_button = tk.Button(root, text="Translate", command=translate_text)
translate_button.pack(pady=20)

result_label = tk.Label(root, text="Translated Text:")
result_label.pack()

result_box = tk.Text(root, height=5, width=40)
result_box.pack(pady=10)

root.mainloop()