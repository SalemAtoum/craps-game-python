"""Display the original background preview from the submitted project."""

import tkinter as tk
from pathlib import Path

from PIL import Image, ImageTk

PROJECT_DIR = Path(__file__).resolve().parents[1]
IMAGE_PATH = PROJECT_DIR / "assets" / "reference" / "original-background-preview.png"


def main() -> None:
    root = tk.Tk()
    root.title("Original Craps GUI Background Preview")
    with Image.open(IMAGE_PATH) as image:
        resampling = getattr(Image, "Resampling", Image)
        image.thumbnail((650, 900), resampling.LANCZOS)
        preview = ImageTk.PhotoImage(image.copy())

    label = tk.Label(root, image=preview, bg="#111827")
    label.image = preview
    label.pack(padx=10, pady=10)
    root.mainloop()


if __name__ == "__main__":
    main()
