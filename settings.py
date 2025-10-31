import tkinter as tk

# ---------------- Constants ----------------
POKEMON_YELLOW = "#FFCB05"
POKEMON_BLUE_LIGHT = "#3D7DCA"
POKEMON_BLUE_DARK = "#003A70"
WHITE = "#FFFFFF"
FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_BUTTON = ("Segoe UI", 12, "bold")

# ---------------- Modular Settings Window ----------------
def show_window(username, back_callback):
    settings_win = tk.Toplevel()
    settings_win.title("Settings")
    settings_win.configure(bg=POKEMON_BLUE_DARK)
    settings_win.geometry("400x400")
    settings_win.resizable(False, False)

    # Title
    tk.Label(settings_win, text="Settings", font=FONT_TITLE, fg=POKEMON_YELLOW, bg=POKEMON_BLUE_DARK).pack(pady=20)

    # Credits Section Frame
    credits_frame = tk.Frame(settings_win, bg=POKEMON_BLUE_LIGHT, padx=20, pady=20)
    credits_frame.pack(pady=30, fill="x", padx=40)

    tk.Label(credits_frame, text="Credits", font=FONT_BUTTON, fg=WHITE, bg=POKEMON_BLUE_LIGHT).pack(pady=(0,10))

    credits_text = (
        "Alexandru\n"
        "Micheal\n"
        "Hayden\n"
        "William"
    )
    tk.Label(credits_frame, text=credits_text, font=("Segoe UI", 12), fg=WHITE, bg=POKEMON_BLUE_LIGHT, justify="left").pack()

    # Close / Back button
    tk.Button(settings_win, text="Back to Menu", font=FONT_BUTTON, bg=POKEMON_YELLOW, fg=POKEMON_BLUE_DARK,
              activebackground=POKEMON_BLUE_LIGHT, command=lambda: (settings_win.destroy(), back_callback())).pack(pady=20, ipadx=10, ipady=5)


# ---------------- Optional direct test ----------------
if __name__ == "__main__":
    def dummy_back():
        print("Back callback called!")

    root = tk.Tk()
    root.withdraw()  # hide main root
    show_window("Player", back_callback=dummy_back)
    root.mainloop()