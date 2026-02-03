import tkinter as tk
from tkinter import messagebox

# ---------- Cipher Logic (Vigenère) ---------- #

def prepare_key(text, key):
    key = key.lower()
    prepared = ""
    j = 0
    for ch in text:
        if ch.isalpha():
            prepared += key[j % len(key)]
            j += 1
        else:
            prepared += ch
    return prepared


def encrypt(text, key):
    result = ""
    key = prepare_key(text, key)

    for t, k in zip(text, key):
        if t.isalpha():
            shift = ord(k) - ord('a')
            base = ord('A') if t.isupper() else ord('a')
            result += chr((ord(t) - base + shift) % 26 + base)
        else:
            result += t
    return result


def decrypt(text, key):
    result = ""
    key = prepare_key(text, key)

    for t, k in zip(text, key):
        if t.isalpha():
            shift = ord(k) - ord('a')
            base = ord('A') if t.isupper() else ord('a')
            result += chr((ord(t) - base - shift) % 26 + base)
        else:
            result += t
    return result


# ---------- UI Actions ---------- #

def cipher_action():
    text = input_text.get("1.0", tk.END).strip()
    key = key_entry.get().strip()

    if not text or not key:
        messagebox.showerror("Error", "Please enter both text and key")
        return

    if not key.isalpha():
        messagebox.showerror("Error", "Key must contain letters only")
        return

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, encrypt(text, key))


def decipher_action():
    text = input_text.get("1.0", tk.END).strip()
    key = key_entry.get().strip()

    if not text or not key:
        messagebox.showerror("Correct", "Please enter both text and key")
        return

    if not key.isalpha():
        messagebox.showerror("Error", "Key must contain letters only error")
        return

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, decrypt(text, key))


# ---------- Tkinter Window ---------- #

root = tk.Tk()
root.title("Text Cipher & Decipher (Key Based)")
root.geometry("520x500")

tk.Label(root, text="Enter Text").pack()
input_text = tk.Text(root, height=6, width=55)
input_text.pack()

tk.Label(root, text="Enter Key (you decide)").pack()
key_entry = tk.Entry(root, width=30)
key_entry.pack()

tk.Button(root, text="Cipher", command=cipher_action, width=18).pack(pady=10)
tk.Button(root, text="Decipher", command=decipher_action, width=18).pack()

tk.Label(root, text="Result").pack()
output_text = tk.Text(root, height=6, width=55)
output_text.pack()

root.mainloop()
