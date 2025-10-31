from setuptools import setup, find_packages

setup(
    name="pokemon_game",
    version="1.0.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'tkinter',
        'sqlitte3',
        'winsound',
        'os',
        'sys',
        'subprocess',
        're',
        'threading',
    ],
    entry_points={
        "console_scripts": [
            "pokemon-game=main:main",  # assuming you have a main() function in main.py
        ],
    },
)



# 'tkinter',
# 'sqlitte3',
# 'winsound',
# 'os',
# 'sys',
# 'subprocess',
# 're',
# 'threading',