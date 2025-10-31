import os

COINS_FILE = "coins.txt"

def get_coins():
    if not os.path.exists(COINS_FILE):
        with open(COINS_FILE, "w") as f:
            f.write("0")
    with open(COINS_FILE, "r") as f:
        return int(f.read())

def set_coins(amount):
    with open(COINS_FILE, "w") as f:
        f.write(str(amount))