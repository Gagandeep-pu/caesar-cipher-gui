#!/usr/bin/env python3
# caesar_cipher_gui.py
# Simple Caesar Cipher GUI for encryption/decryption using Tkinter

import tkinter as tk
from tkinter import messagebox

def shift_char(c, shift):
    if c.isalpha():
        base = ord('A') if c.isupper() else ord('a')
        return chr((ord(c) - base + shift) % 26 + base)
    return c

def caesar(text, shift):
    return ''.join(shift_char(c, shift) for c in text)

def on_encrypt():
    msg = input_text.get("1.0", tk.END).rstrip("\n")
    s = shift_entry.get().strip()
    if not s:
        messagebox.showerror("Invalid input", "Please enter a shift value (0-25).")
        return
    if not s.lstrip('-').isdigit():
        messagebox.showerror("Invalid input", "Shift value must be an integer.")
        return
    shift = int(s) % 26
    out = caesar(msg, shift)
    output_text.configure(state='normal')
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, out)
    output_text.configure(state='disabled')

def on_decrypt():
    msg = input_text.get("1.0", tk.END).rstrip("\n")
    s = shift_entry.get().strip()
    if not s:
        messagebox.showerror("Invalid input", "Please enter a shift value (0-25).")
        return
    if not s.lstrip('-').isdigit():
        messagebox.showerror("Invalid input", "Shift value must be an integer.")
        return
    shift = int(s) % 26
    out = caesar(msg, -shift)
    output_text.configure(state='normal')
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, out)
    output_text.configure(state='disabled')

def center_window(win, width, height):
    screen_w = win.winfo_screenwidth()
    screen_h = win.winfo_screenheight()
    x = (screen_w - width) // 2
    y = (screen_h - height) // 2
    win.geometry(f"{width}x{height}+{x}+{y}")

# Main window
root = tk.Tk()
root.title("Caesar Cipher Encryptor/Decryptor")
root.resizable(False, False)
center_window(root, 440, 360)

# Layout frames
pad = 8
frm = tk.Frame(root, padx=pad, pady=pad)
frm.pack(expand=True, fill='both')

# Input label and text
tk.Label(frm, text="Enter your message:").grid(row=0, column=0, sticky='w')
input_text = tk.Text(frm, height=6, width=50, wrap='word')
input_text.grid(row=1, column=0, columnspan=3, pady=(2, 8))

# Shift label and entry
tk.Label(frm, text="Shift value (0-25):").grid(row=2, column=0, sticky='w')
shift_entry = tk.Entry(frm, width=6, justify='center')
shift_entry.insert(0, "3")
shift_entry.grid(row=2, column=1, sticky='w')

# Buttons
encrypt_btn = tk.Button(frm, text="Encrypt", bg="#4CAF50", fg="white", width=12, command=on_encrypt)
encrypt_btn.grid(row=3, column=0, pady=(10, 0), sticky='w')

decrypt_btn = tk.Button(frm, text="Decrypt", bg="#9E9E9E", fg="black", width=12, command=on_decrypt)
decrypt_btn.grid(row=3, column=1, pady=(10, 0), sticky='w')

# Output label and text
tk.Label(frm, text="Output:").grid(row=4, column=0, sticky='w', pady=(12, 2))
output_text = tk.Text(frm, height=6, width=50, wrap='word', state='disabled', bg='#F5F5F5')
output_text.grid(row=5, column=0, columnspan=3)

# Footer
footer = tk.Label(frm, text="Developed by You", fg="#666", font=("TkDefaultFont", 8))
footer.grid(row=6, column=0, columnspan=3, pady=(10,0))

# small padding for all children
for child in frm.winfo_children():
    child.grid_configure(padx=4, pady=2)

root.mainloop()
