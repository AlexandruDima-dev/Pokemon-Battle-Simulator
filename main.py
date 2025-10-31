import tkinter as tk
from tkinter import messagebox
import sqlite3
import re
import os
import sys
import winsound
import threading

# ============================================================
# --- CONSTANTS ---
# ============================================================
name = ""
POKEMON_YELLOW = "#FFCB05"
POKEMON_BLUE_LIGHT = "#3D7DCA"
POKEMON_BLUE_DARK = "#003A70"
WHITE = "#FFFFFF"
FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_BUTTON = ("Segoe UI", 12, "bold")
DB_FILE = "mydb.db"
POKEMON_FILE = "pokemon_choice.txt"

# ============================================================
# --- DATABASE SETUP ---
# ============================================================
conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    points INTEGER DEFAULT 0,
    pokemon TEXT,
    password TEXT,
    leader INTEGER DEFAULT 0
)
""")
conn.commit()

login_attempts = {"count": 0, "max": 4}

# ============================================================
# --- HELPER FUNCTIONS ---
# ============================================================
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def is_strong_password(password: str) -> bool:
    if len(password) < 6: return False
    if not re.search(r"[A-Za-z]", password): return False
    if not re.search(r"\d", password): return False
    return True

def center_window(win, width=400, height=300):
    screen_w = win.winfo_screenwidth()
    screen_h = win.winfo_screenheight()
    x = (screen_w // 2) - (width // 2)
    y = (screen_h // 2) - (height // 2)
    win.geometry(f"{width}x{height}+{x}+{y}")

# ============================================================
# --- LOGIN / REGISTER WINDOW ---
# ============================================================
def show_login_window():
    login_win = tk.Tk()
    login_win.title("Pokémon Login")
    login_win.configure(bg=POKEMON_BLUE_DARK)
    center_window(login_win, 400, 350)

    def register_user():
        global name
        name = entry_name.get().strip()
        password = entry_pass.get().strip()
        if not name or not password:
            messagebox.showwarning("Error", "Fill all fields.")
            return
        if not is_strong_password(password):
            messagebox.showwarning("Weak Password", "Password must be at least 6 characters,\ncontain letters and numbers.")
            return
        cursor.execute("SELECT * FROM users WHERE name=?", (name,))
        if cursor.fetchone():
            messagebox.showwarning("Error", "Username already exists.")
            return
        cursor.execute("INSERT INTO users (name, password) VALUES (?, ?)", (name, password))
        conn.commit()
        messagebox.showinfo("Success", f"User {name} registered!")
        entry_name.delete(0, tk.END)
        entry_pass.delete(0, tk.END)

    def login_user():
        global name
        global login_attempts
        name = entry_name.get().strip()
        password = entry_pass.get().strip()
        if login_attempts["count"] >= login_attempts["max"]:
            messagebox.showerror("Blocked", "Too many failed attempts.")
            return
        cursor.execute("SELECT * FROM users WHERE name=? AND password=?", (name, password))
        user = cursor.fetchone()
        if user:
            messagebox.showinfo("Welcome", f"Welcome, {name}!")
            login_attempts["count"] = 0
            login_win.destroy()
            show_main_menu(name)
        else:
            login_attempts["count"] += 1
            remaining = login_attempts["max"] - login_attempts["count"]
            if remaining > 0:
                messagebox.showwarning("Failed", f"Wrong username or password.\nAttempts left: {remaining}")
            else:
                messagebox.showerror("Blocked", "No attempts left.\nPlease contact support.")

    frame = tk.Frame(login_win, bg=POKEMON_BLUE_DARK, padx=20, pady=20)
    frame.pack(expand=True)
    tk.Label(frame, text="Pokémon Battle Login", font=FONT_TITLE, bg=POKEMON_BLUE_DARK, fg=POKEMON_YELLOW).pack(pady=10)
    tk.Label(frame, text="Username:", bg=POKEMON_BLUE_DARK, fg=WHITE).pack(anchor="w")
    entry_name = tk.Entry(frame, width=30)
    entry_name.pack(pady=5)
    tk.Label(frame, text="Password:", bg=POKEMON_BLUE_DARK, fg=WHITE).pack(anchor="w")
    entry_pass = tk.Entry(frame, width=30, show="*")
    entry_pass.pack(pady=5)
    tk.Button(frame, text="Register", font=FONT_BUTTON, bg=POKEMON_BLUE_LIGHT, fg=WHITE, activebackground=POKEMON_YELLOW, relief="flat", width=20, command=register_user).pack(pady=5)
    tk.Button(frame, text="Login", font=FONT_BUTTON, bg=POKEMON_YELLOW, fg=POKEMON_BLUE_DARK, activebackground=POKEMON_BLUE_LIGHT, relief="flat", width=20, command=login_user).pack(pady=5)

    login_win.mainloop()

# ============================================================
# --- MAIN MENU ---
# ============================================================
def music():
    wav_path = resource_path('main_menu.wav')
    winsound.PlaySound(wav_path, winsound.SND_LOOP | winsound.SND_ASYNC)

def show_main_menu(username: str):
    music_thread = threading.Thread(target=music, daemon=True)
    music_thread.start()

    root = tk.Tk()
    root.title("Pokémon Menu")
    root.configure(bg=POKEMON_BLUE_DARK)
    root.attributes("-fullscreen", True)
    root.bind("<Escape>", lambda e: root.attributes("-fullscreen", False))

    pokemon_chosen = None
    if os.path.exists(POKEMON_FILE):
        with open(POKEMON_FILE, "r") as f:
            pokemon_chosen = f.read().strip()

    frame = tk.Frame(root, bg=POKEMON_BLUE_DARK)
    frame.pack(expand=True)
    tk.Label(frame, text=f"Welcome {username}!", font=FONT_TITLE, bg=POKEMON_BLUE_DARK, fg=POKEMON_YELLOW, pady=20).pack()
    tk.Label(frame, text=f"Selected Pokémon: {pokemon_chosen or 'None'}", font=FONT_BUTTON, bg=POKEMON_BLUE_DARK, fg=WHITE, pady=10).pack()

    # --- Buttons opening Toplevel windows ---
    def open_module(module_name):
        from importlib import import_module
        mod = import_module(module_name)
        mod.show_window(username, back_callback=lambda: show_main_menu(username))

    tk.Button(frame, text="Select Pokémon", font=FONT_BUTTON, bg=POKEMON_BLUE_LIGHT, fg=WHITE,
              activebackground=POKEMON_YELLOW, width=20,
              command=lambda: open_module('Pokemon_selection_tab')).pack(pady=10)
    tk.Button(frame, text="Battle!", font=FONT_BUTTON, bg=POKEMON_YELLOW, fg=POKEMON_BLUE_DARK,
              activebackground=POKEMON_BLUE_LIGHT, width=20,
              command=lambda: open_module('Battle_Screen')).pack(pady=10)
    tk.Button(frame, text="Settings", font=FONT_BUTTON, bg=POKEMON_BLUE_LIGHT, fg=WHITE,
              activebackground=POKEMON_YELLOW, width=20,
              command=lambda: open_module('settings')).pack(pady=10)
    tk.Button(frame, text="Shop", font=FONT_BUTTON, bg=POKEMON_BLUE_LIGHT, fg=WHITE,
              activebackground=POKEMON_YELLOW, width=20,
              command=lambda: open_module('shop')).pack(pady=10)
    tk.Button(frame, text="Exit", font=FONT_BUTTON, bg=POKEMON_BLUE_LIGHT, fg=WHITE,
              activebackground=POKEMON_YELLOW, width=20,
              command=lambda: root.destroy()).pack(pady=10)

    root.mainloop()

# ============================================================
# --- PROGRAM ENTRY ---
# ============================================================
if __name__ == "__main__":
    if "--skip-login" in sys.argv:
        show_main_menu("Player")
    else:
        show_login_window()
    conn.close()
