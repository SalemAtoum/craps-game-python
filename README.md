# Craps Game (Python)

A desktop implementation of the classic **Craps** dice game, built with Python and Tkinter. Play with automatically generated dice rolls or enter both dice values manually.

## Features

- **Auto Play:** the computer rolls two six-sided dice.
- **Manual Play:** enter a value from 1 to 6 for each die.
- Dice images and a short roll animation.
- Game log showing each roll and its result.
- New Game control to reset the round.
- Input validation for manual rolls.
- Cross-platform sound fallback: Windows uses `winsound`; other systems use the Tkinter window bell when available.

## Game rules

1. On the first (come-out) roll, a total of **7 or 11** wins immediately.
2. A first-roll total of **2, 3, or 12** loses immediately (Craps).
3. Any other first-roll total becomes the **point**.
4. After a point is set, roll that same total again to win. Rolling **7** first loses. Any other total keeps the round active.

## Requirements

- Python 3.9 or newer
- Pillow
- Tkinter (included with most standard Windows Python installations; on some Linux distributions it is provided by a separate `python3-tk` package)

## Setup and run

### 1. Clone the repository

```bash
git clone https://github.com/SalemAtoum/craps-game-python.git
cd craps-game-python
```

### 2. Create and activate a virtual environment (recommended)

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the game

```bash
python main.py
```

## Run the game-logic tests

The tests use Python's built-in `unittest` module and do not require a graphical display:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
craps-game-python/
├── assets/
│   ├── dice/                 # Six dice-face images
│   └── reference/            # Original GUI background preview
├── examples/
│   └── background_preview.py # Opens the original background preview
├── notebooks/
│   └── original_gui_prototype.ipynb
├── tests/
│   └── test_craps_logic.py
├── craps_logic.py            # Game rules and round state
├── main.py                   # Tkinter desktop application
├── requirements.txt
├── .gitignore
└── README.md
```

`main.py` is the maintained application entry point. The notebook is retained as the original development prototype; it is not required to run the application.

## Notes

- The GUI uses Tkinter from the Python standard library; Pillow loads and resizes the dice images.
- Sound is optional and does not affect gameplay.
- The original background image is preserved as a reference asset. The current application uses a native dark interface so the old screenshot is not displayed behind duplicate controls.
- No license has been assigned to this repository. Confirm the rights to the source code and image assets before making the repository public or adding a license.
