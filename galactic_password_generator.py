import secrets
import string
import tkinter as tk
from tkinter import messagebox

BG = "#101020"
PANEL = "#1b1b31"
PURPLE = "#9b7cff"
TEXT = "#f4f1ff"
MUTED = "#aaa5c4"

LENGTH = 20
LETTERS = string.ascii_letters
NUMBERS = string.digits
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?/"

ALL_CHARACTERS = LETTERS + NUMBERS + SYMBOLS


def generate_password():
    # Guarantee at least one letter, one number, and one symbol.
    chars = [
        secrets.choice(LETTERS),
        secrets.choice(NUMBERS),
        secrets.choice(SYMBOLS),
    ]
    chars.extend(secrets.choice(ALL_CHARACTERS) for _ in range(LENGTH - len(chars)))

    # Securely shuffle the characters so the required types aren't predictable.
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


class GalacticPasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("🌌 GALACTIC PASSWORD GENERATOR")
        self.root.geometry("600x430")
        self.root.minsize(500, 380)
        self.root.configure(bg=BG)

        tk.Label(
            root,
            text="🌌 GALACTIC",
            bg=BG,
            fg=PURPLE,
            font=("Segoe UI", 27, "bold")
        ).pack(pady=(35, 0))

        tk.Label(
            root,
            text="PASSWORD GENERATOR",
            bg=BG,
            fg=TEXT,
            font=("Segoe UI", 19, "bold")
        ).pack(pady=(0, 8))

        tk.Label(
            root,
            text="Create strong, random 20-character passwords",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 10)
        ).pack(pady=(0, 25))

        panel = tk.Frame(root, bg=PANEL, padx=22, pady=22)
        panel.pack(fill="x", padx=35)

        tk.Label(
            panel,
            text="YOUR PASSWORD",
            bg=PANEL,
            fg=MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")

        self.password_var = tk.StringVar()
        self.password_entry = tk.Entry(
            panel,
            textvariable=self.password_var,
            bg="#292544",
            fg=TEXT,
            insertbackground=TEXT,
            readonlybackground="#292544",
            disabledforeground=TEXT,
            disabledbackground="#292544",
            relief="flat",
            justify="center",
            font=("Consolas", 16, "bold"),
            state="readonly"
        )
        self.password_entry.pack(fill="x", ipady=13, pady=(8, 12))

        tk.Label(
            panel,
            text="20 characters  •  Letters  •  Numbers  •  Symbols",
            bg=PANEL,
            fg=MUTED,
            font=("Segoe UI", 9)
        ).pack()

        buttons = tk.Frame(root, bg=BG)
        buttons.pack(fill="x", padx=35, pady=22)

        self.make_button(
            buttons, "⟳  GENERATE NEW", self.generate, primary=True
        ).pack(side="left", expand=True, fill="x", padx=(0, 6))

        self.make_button(
            buttons, "COPY PASSWORD", self.copy, primary=False
        ).pack(side="left", expand=True, fill="x", padx=(6, 0))

        self.status = tk.Label(
            root,
            text="Generated securely on this device.",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 9)
        )
        self.status.pack(pady=(0, 8))

        tk.Label(
            root,
            text="Uses Python's cryptographically secure secrets module.",
            bg=BG,
            fg="#77728f",
            font=("Segoe UI", 8)
        ).pack(side="bottom", pady=12)

        self.generate()

    def make_button(self, parent, text, command, primary):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=PURPLE if primary else "#302b49",
            fg="white",
            activebackground="#8064db",
            activeforeground="white",
            relief="flat",
            bd=0,
            padx=12,
            pady=13,
            cursor="hand2",
            font=("Segoe UI", 10, "bold")
        )

    def generate(self):
        self.password_var.set(generate_password())
        self.status.config(text="New secure password generated.", fg="#8ee0b0")

    def copy(self):
        password = self.password_var.get()
        if not password:
            messagebox.showwarning("No password", "Generate a password first.")
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(password)
        self.root.update()
        self.status.config(
            text="Password copied. Clipboard contents may be visible to other apps.",
            fg="#8ee0b0"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = GalacticPasswordGenerator(root)
    root.mainloop()
