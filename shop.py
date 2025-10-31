# import tkinter as tk
# from tkinter import messagebox
# from PIL import Image, ImageTk
# import math
# import os
# from coins import get_coins, set_coins


# POKEMON_YELLOW = "#FFCB05"
# POKEMON_BLUE_LIGHT = "#3D7DCA"
# POKEMON_BLUE_DARK = "#003A70"
# WHITE = "#FFFFFF"

# PURCHASED_FILE = "purchased_pokemon.txt"

# if os.path.exists(PURCHASED_FILE):
#     with open(PURCHASED_FILE, "r") as f:
#         PURCHASED = [line.strip() for line in f.readlines()]
# else:
#     PURCHASED = []



# class PokemonShop:
#     def __init__(self, root, username):
#         self.root = root
#         self.username = username
#         self.root.title("Pokémon Shop")
#         self.root.configure(bg=POKEMON_BLUE_DARK)
#         self.root.attributes('-fullscreen', True)
#         self.root.bind("<Escape>", lambda e: self.root.attributes('-fullscreen', False))

#         self.balance = get_coins()
#         self.balance_label = tk.Label(root, text=f"Balance: ${self.balance}", font=("Segoe UI", 18, "bold"), bg=POKEMON_YELLOW, fg=POKEMON_BLUE_DARK, padx=10, pady=5)
#         self.balance_label.pack(pady=10, fill="x")

#         self.pokemon_list = [
#             {"name": "Eevee", "price": 300, "image": "eevee.png", "desc": "A versatile Pokémon."},
#             {"name": "Snorlax", "price": 800, "image": "snorlax.png", "desc": "A giant Pokémon known for its appetite."},
#             {"name": "Jigglypuff", "price": 300, "image": "jigglypuff.png", "desc": "Sings lullabies."},
#             {"name": "Meowth", "price": 300, "image": "meowth.png", "desc": "A cunning Pokémon."},
#             {"name": "Gengar", "price": 800, "image": "gengar.png", "desc": "A mischievous ghost."},
#             {"name": "Mewtwo", "price": 1000, "image": "mewtwo.png", "desc": "Powerful psychic Pokémon."},
#             {"name": "Onix", "price": 600, "image": "onix.png", "desc": "Rock snake that burrows underground."},
#             {"name": "Psyduck", "price": 300, "image": "psyduck.png", "desc": "Always confused."},
#             {"name": "Machop", "price": 300, "image": "machop.png", "desc": "Strong Pokémon with disciplined training."},
#             {"name": "Abra", "price": 300, "image": "abra.png", "desc": "Teleports away at danger."},
#             {"name": "Koffing", "price": 300, "image": "koffing.png", "desc": "Emits poisonous gases."},
#         ]

#         self.shop_frame = tk.Frame(root, bg=POKEMON_BLUE_DARK)
#         self.shop_frame.pack(pady=20, fill="x")
#         self.display_frame = tk.Frame(root, bg=POKEMON_BLUE_DARK)
#         self.display_frame.pack(expand=True, fill="both")
#         self.image_label = tk.Label(self.display_frame, bg=POKEMON_BLUE_DARK)
#         self.image_label.place(relx=0.5, rely=0.4, anchor="center")
#         self.desc_label = tk.Label(self.display_frame, text="", font=("Segoe UI", 14), bg=POKEMON_BLUE_DARK, fg=WHITE, wraplength=500, justify="center")
#         self.desc_label.place(relx=0.5, rely=0.65, anchor="center")
#         self.buy_button = tk.Button(self.display_frame, text="", font=("Segoe UI", 14, "bold"), bg=POKEMON_YELLOW, fg=POKEMON_BLUE_DARK, state="disabled", command=lambda: self.buy_pokemon(self.current_pokemon))
#         self.buy_button.place(relx=0.5, rely=0.75, anchor="center")
#         self.back_button = tk.Button(self.display_frame, text="Back to Menu", font=("Segoe UI", 14, "bold"), bg=POKEMON_BLUE_LIGHT, fg=WHITE, command=self.back_to_menu)
#         self.back_button.place(relx=0.5, rely=0.85, anchor="center")

#         self.purchased_pokemon = PURCHASED.copy()
#         self.current_pokemon = None
#         self.photo_cache = None
#         self.animation_phase = 0
#         self.create_shop_buttons()
#         self.animate()

#     def create_shop_buttons(self):
#         for idx, pokemon in enumerate(self.pokemon_list):
#             button = tk.Button(self.shop_frame, text=f"{pokemon['name']} (${pokemon['price']})", font=("Segoe UI", 12, "bold"), bg=POKEMON_BLUE_LIGHT, fg=WHITE, activebackground=POKEMON_YELLOW, activeforeground=POKEMON_BLUE_DARK, padx=10, pady=5, command=lambda p=pokemon: self.show_pokemon(p))
#             button.grid(row=0, column=idx, padx=5, pady=5)

#     def show_pokemon(self, pokemon):
#         self.current_pokemon = pokemon
#         if os.path.exists(pokemon["image"]):
#             img = Image.open(pokemon["image"]).resize((200, 200), Image.LANCZOS)
#             self.photo_cache = ImageTk.PhotoImage(img)
#             self.image_label.config(image=self.photo_cache)
#         self.desc_label.config(text=pokemon["desc"])
#         self.buy_button.config(text=f"Buy for ${pokemon['price']}", state="normal")

#     def buy_pokemon(self, pokemon):
#         if self.balance >= pokemon["price"]:
#             self.balance -= pokemon["price"]
#             set_coins(self.balance)
#             self.balance_label.config(text=f"Balance: ${self.balance}")
#             if pokemon["name"] not in self.purchased_pokemon:
#                 self.purchased_pokemon.append(pokemon["name"])
#             with open(PURCHASED_FILE, "w") as f:
#                 for p in self.purchased_pokemon:
#                     f.write(p + "\n")
#             messagebox.showinfo("Purchase Successful", f"You bought {pokemon['name']}!")
#         else:
#             messagebox.showwarning("Insufficient Funds", "You don't have enough money to buy this Pokémon.")

#     def animate(self):
#         if self.photo_cache:
#             offset = 20 * math.sin(self.animation_phase)
#             self.image_label.place(relx=0.5, rely=0.4+offset/500, anchor="center")
#             self.animation_phase += 0.1
#         self.root.after(30, self.animate)

#     def back_to_menu(self):
#         self.root.destroy()
#         import main
#         main.show_main_menu(self.username)


# if __name__ == "__main__":
#     root = tk.Tk()
#     app = PokemonShop(root, username="Ash")
#     root.mainloop()

import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import math
import os
import sys
from coins import get_coins, set_coins
from Pokemon_selection_tab import get_pokemon_list  # Import helper to refresh selection

# ---------------- Constants ----------------
POKEMON_YELLOW = "#FFCB05"
POKEMON_BLUE_LIGHT = "#3D7DCA"
POKEMON_BLUE_DARK = "#003A70"
WHITE = "#FFFFFF"

PURCHASED_FILE = "purchased_pokemon.txt"

# ---------------- Resource helper ----------------
def resource_path(relative_path):
    """Get absolute path to resource, works for dev and PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# ---------------- Modular Shop Window ----------------
def show_window(username, back_callback):
    root = tk.Toplevel()
    root.title("Pokémon Shop")
    root.configure(bg=POKEMON_BLUE_DARK)
    root.attributes('-fullscreen', True)
    root.bind("<Escape>", lambda e: root.attributes('-fullscreen', False))

    # Load purchased Pokémon
    if os.path.exists(resource_path(PURCHASED_FILE)):
        with open(resource_path(PURCHASED_FILE), "r") as f:
            purchased = [line.strip() for line in f.readlines()]
    else:
        purchased = []

    balance = get_coins()

    balance_label = tk.Label(root, text=f"Balance: ${balance}", font=("Segoe UI", 18, "bold"),
                             bg=POKEMON_YELLOW, fg=POKEMON_BLUE_DARK, padx=10, pady=5)
    balance_label.pack(pady=10, fill="x")

    # ---------------- Pokémon list ----------------
    pokemon_list = [
        {"name": "Eevee", "price": 300, "image": "eevee.png", "desc": "A versatile Pokémon."},
        {"name": "Snorlax", "price": 800, "image": "snorlax.png", "desc": "A giant Pokémon known for its appetite."},
        {"name": "Jigglypuff", "price": 300, "image": "jigglypuff.png", "desc": "Sings lullabies."},
        {"name": "Meowth", "price": 300, "image": "meowth.png", "desc": "A cunning Pokémon."},
        {"name": "Gengar", "price": 800, "image": "gengar.png", "desc": "A mischievous ghost."},
        {"name": "Mewtwo", "price": 1000, "image": "mewtwo.png", "desc": "Powerful psychic Pokémon."},
        {"name": "Onix", "price": 600, "image": "onix.png", "desc": "Rock snake that burrows underground."},
        {"name": "Psyduck", "price": 300, "image": "psyduck.png", "desc": "Always confused."},
        {"name": "Machop", "price": 300, "image": "machop.png", "desc": "Strong Pokémon with disciplined training."},
        {"name": "Abra", "price": 300, "image": "abra.png", "desc": "Teleports away at danger."},
        {"name": "Koffing", "price": 300, "image": "koffing.png", "desc": "Emits poisonous gases."},
    ]

    shop_frame = tk.Frame(root, bg=POKEMON_BLUE_DARK)
    shop_frame.pack(pady=20, fill="x")
    display_frame = tk.Frame(root, bg=POKEMON_BLUE_DARK)
    display_frame.pack(expand=True, fill="both")

    image_label = tk.Label(display_frame, bg=POKEMON_BLUE_DARK)
    image_label.place(relx=0.5, rely=0.4, anchor="center")
    desc_label = tk.Label(display_frame, text="", font=("Segoe UI", 14), bg=POKEMON_BLUE_DARK, fg=WHITE,
                          wraplength=500, justify="center")
    desc_label.place(relx=0.5, rely=0.65, anchor="center")

    buy_button = tk.Button(display_frame, text="", font=("Segoe UI", 14, "bold"), bg=POKEMON_YELLOW,
                           fg=POKEMON_BLUE_DARK, state="disabled")
    buy_button.place(relx=0.5, rely=0.75, anchor="center")

    back_button = tk.Button(display_frame, text="Back to Menu", font=("Segoe UI", 14, "bold"),
                            bg=POKEMON_BLUE_LIGHT, fg=WHITE, command=lambda: (root.destroy(), back_callback()))
    back_button.place(relx=0.5, rely=0.85, anchor="center")

    purchased_pokemon = purchased.copy()
    current_pokemon = None
    photo_cache = None
    animation_phase = 0

    # ---------------- Functions ----------------
    def show_pokemon(pokemon):
        nonlocal current_pokemon, photo_cache
        current_pokemon = pokemon
        img_path = resource_path(pokemon["image"])
        if os.path.exists(img_path):
            img = Image.open(img_path).resize((200, 200), Image.LANCZOS)
            photo_cache = ImageTk.PhotoImage(img)
            image_label.config(image=photo_cache)
        desc_label.config(text=pokemon["desc"])
        buy_button.config(text=f"Buy for ${pokemon['price']}", state="normal")

    def buy_current_pokemon():
        nonlocal balance
        if current_pokemon is None:
            return
        if balance >= current_pokemon["price"]:
            balance -= current_pokemon["price"]
            set_coins(balance)
            balance_label.config(text=f"Balance: ${balance}")
            if current_pokemon["name"] not in purchased_pokemon:
                purchased_pokemon.append(current_pokemon["name"])
            with open(resource_path(PURCHASED_FILE), "w") as f:
                for p in purchased_pokemon:
                    f.write(p + "\n")
            messagebox.showinfo("Purchase Successful", f"You bought {current_pokemon['name']}!")
            # Refresh Pokémon Selection dynamically
            try:
                from Pokemon_selection_tab import get_pokemon_list
            except ImportError:
                pass  # In PyInstaller, module may be bundled
        else:
            messagebox.showwarning("Insufficient Funds", "You don't have enough money to buy this Pokémon.")

    buy_button.config(command=buy_current_pokemon)

    def animate():
        nonlocal animation_phase
        if photo_cache:
            offset = 20 * math.sin(animation_phase)
            image_label.place(relx=0.5, rely=0.4+offset/500, anchor="center")
            animation_phase += 0.1
        root.after(30, animate)

    # ---------------- Create Shop Buttons ----------------
    for idx, pokemon in enumerate(pokemon_list):
        btn = tk.Button(shop_frame, text=f"{pokemon['name']} (${pokemon['price']})", font=("Segoe UI", 12, "bold"),
                        bg=POKEMON_BLUE_LIGHT, fg=WHITE, activebackground=POKEMON_YELLOW,
                        activeforeground=POKEMON_BLUE_DARK, padx=10, pady=5,
                        command=lambda p=pokemon: show_pokemon(p))
        btn.grid(row=0, column=idx, padx=5, pady=5)

    animate()