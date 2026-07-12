import tkinter as tk

from tkinter import ttk

from deep_translator import GoogleTranslator

def translate():

    text = input_box.get("1.0", tk.END).strip()

    src = source_lang.get()

    dest = target_lang.get()

    if text == "":

        return

    translated = GoogleTranslator(source=src, target=dest).translate(text)

    output_box.delete("1.0", tk.END)

    output_box.insert(tk.END, translated)

root = tk.Tk()

root.title("CodeAlpha Language Translator")

root.geometry("500x450")

tk.Label(root, text="Source Language").pack(pady=5)

source_lang = ttk.Combobox(root, values=["auto","en","hi","fr","de","es"])

source_lang.set("auto")

source_lang.pack()

tk.Label(root, text="Target Language").pack(pady=5)

target_lang = ttk.Combobox(root, values=["en","hi","fr","de","es"])

target_lang.set("hi")

target_lang.pack()

tk.Label(root, text="Enter Text").pack(pady=5)

input_box = tk.Text(root, height=5, width=50)

input_box.pack()

tk.Button(root, text="Translate", command=translate).pack(pady=10)

tk.Label(root, text="Translated Text").pack()

output_box = tk.Text(root, height=5, width=50)

output_box.pack()

root.mainloop()