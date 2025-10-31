import tkinter as tk
from tkinter import ttk

import winsound
import threading

# Function to play sound
def play_sound():
    winsound('path/to/sound.mp3')

# Run it in a separate thread so it doesn't block your main program
threading.Thread(target=play_sound, daemon=True).start()

# Pokémon color scheme
POKEMON_YELLOW = "#FFCB05"
POKEMON_BLUE_LIGHT = "#3D7DCA"
POKEMON_BLUE_DARK = "#003A70"
WHITE = "#FFFFFF"

# Main app window
root = tk.Tk()
root.title("Pokémon Menu")
root.geometry("400x300")
root.configure(bg=POKEMON_BLUE_DARK)


# Use a modern font
FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_BUTTON = ("Segoe UI", 12, "bold")

# Frame container
frame = tk.Frame(root, bg=POKEMON_BLUE_DARK)
frame.pack(expand=True)

# Title label
title_label = tk.Label(
    frame,
    text="Pokémon Battle Simulator",
    font=FONT_TITLE,
    bg=POKEMON_BLUE_DARK,
    fg=POKEMON_YELLOW,
    pady=20
)
title_label.pack()

# Select Pokémon Button
select_button = tk.Button(
    frame,
    text="Select Pokémon",
    font=FONT_BUTTON,
    bg=POKEMON_BLUE_LIGHT,
    fg=WHITE,
    activebackground=POKEMON_YELLOW,
    activeforeground=POKEMON_BLUE_DARK,
    relief="flat",
    padx=10,
    pady=10,
    width=20,
    cursor="hand2"
)
select_button.pack(pady=10)

# Battle Button
battle_button = tk.Button(
    frame,
    text="Battle!",
    font=FONT_BUTTON,
    bg=POKEMON_YELLOW,
    fg=POKEMON_BLUE_DARK,
    activebackground=POKEMON_BLUE_LIGHT,
    activeforeground=WHITE,
    relief="flat",
    padx=10,
    pady=10,
    width=20,
    cursor="hand2"
)
battle_button.pack(pady=10)


settings_button = tk.Button(
    frame,
    text="Settings",
    font=FONT_BUTTON,
    bg=POKEMON_BLUE_LIGHT,
    fg=WHITE,
    activebackground=POKEMON_YELLOW,
    activeforeground=POKEMON_BLUE_DARK,
    relief="flat",
    padx=10,
    pady=10,
    width=20,
    cursor="hand2"
)
settings_button.pack(pady=10)

shop_button = tk.Button(
    frame,
    text='Shop',
    font=FONT_BUTTON,
    bg=POKEMON_YELLOW,
    fg=POKEMON_BLUE_DARK,
    activebackground=POKEMON_BLUE_LIGHT,
    activeforeground=WHITE,
    relief="flat",
    padx=10,
    pady=10,
    width=20,
    cursor="hand2"
)
shop_button.pack(pady=10)

root.mainloop()