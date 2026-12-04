"""Tkinter interface for the Craps Game."""

from __future__ import annotations

import random
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk
from typing import Optional

from PIL import Image, ImageTk

from craps_logic import CrapsGame, RollResult

try:  # winsound is available on Windows only.
    import winsound
except ImportError:  # pragma: no cover - depends on the operating system
    winsound = None


PROJECT_DIR = Path(__file__).resolve().parent
DICE_DIR = PROJECT_DIR / "assets" / "dice"


class CrapsApp:
    """Desktop Craps game with automatic and manual dice modes."""

    BG = "#111827"
    PANEL = "#1F2937"
    PANEL_DARK = "#0B1220"
    TEXT = "#F9FAFB"
    MUTED = "#9CA3AF"
    GREEN = "#16A34A"
    BLUE = "#2563EB"

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.game = CrapsGame()
        self.dice_images: list[ImageTk.PhotoImage] = []
        self._animation_job: Optional[str] = None
        self._load_dice_images()
        self._configure_window()
        self._build_ui()
        self.start_new_game()

    def _configure_window(self) -> None:
        self.root.title("Craps Game")
        self.root.geometry("620x790")
        self.root.resizable(False, False)
        self.root.configure(bg=self.BG)

        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure(
            "Game.TCombobox",
            fieldbackground=self.PANEL_DARK,
            background=self.PANEL,
            foreground=self.TEXT,
            arrowcolor=self.TEXT,
            padding=6,
        )

    def _load_dice_images(self) -> None:
        resampling = getattr(Image, "Resampling", Image)
        for face in range(1, 7):
            image_path = DICE_DIR / f"dice{face}.png"
            with Image.open(image_path) as image:
                resized = image.convert("RGB").resize((132, 132), resampling.LANCZOS)
                self.dice_images.append(ImageTk.PhotoImage(resized))

    def _build_ui(self) -> None:
        container = tk.Frame(self.root, bg=self.BG, padx=24, pady=20)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="CRAPS GAME",
            font=("Arial", 27, "bold"),
            fg=self.TEXT,
            bg=self.BG,
        ).pack(pady=(2, 3))
        tk.Label(
            container,
            text="Roll the dice. Set your point. Beat the seven.",
            font=("Arial", 10),
            fg=self.MUTED,
            bg=self.BG,
        ).pack(pady=(0, 16))

        controls = tk.Frame(container, bg=self.PANEL, padx=16, pady=13)
        controls.pack(fill="x", pady=(0, 14))

        tk.Label(
            controls, text="Game mode", font=("Arial", 11, "bold"),
            fg=self.TEXT, bg=self.PANEL,
        ).grid(row=0, column=0, sticky="w", padx=(0, 12))

        self.mode_box = ttk.Combobox(
            controls,
            values=("Auto Play", "Manual Play"),
            state="readonly",
            width=16,
            style="Game.TCombobox",
        )
        self.mode_box.current(0)
        self.mode_box.grid(row=0, column=1, sticky="w")
        self.mode_box.bind("<<ComboboxSelected>>", self._update_manual_inputs)

        self.manual_frame = tk.Frame(controls, bg=self.PANEL)
        self.manual_frame.grid(row=1, column=0, columnspan=2, sticky="w", pady=(12, 0))

        tk.Label(self.manual_frame, text="Die 1 (1–6)", fg=self.MUTED, bg=self.PANEL).grid(row=0, column=0, padx=(0, 6))
        self.manual_d1 = tk.Entry(self.manual_frame, width=5, justify="center")
        self.manual_d1.grid(row=0, column=1, padx=(0, 16))
        tk.Label(self.manual_frame, text="Die 2 (1–6)", fg=self.MUTED, bg=self.PANEL).grid(row=0, column=2, padx=(0, 6))
        self.manual_d2 = tk.Entry(self.manual_frame, width=5, justify="center")
        self.manual_d2.grid(row=0, column=3)
        self._update_manual_inputs()

        dice_panel = tk.Frame(container, bg=self.PANEL, padx=16, pady=16)
        dice_panel.pack(fill="x", pady=(0, 14))
        tk.Label(dice_panel, text="YOUR DICE", font=("Arial", 10, "bold"), fg=self.MUTED, bg=self.PANEL).pack(pady=(0, 12))

        dice_row = tk.Frame(dice_panel, bg=self.PANEL)
        dice_row.pack()
        self.dice_label1 = tk.Label(dice_row, image=self.dice_images[0], bg=self.PANEL, bd=0)
        self.dice_label1.grid(row=0, column=0, padx=12)
        self.dice_label2 = tk.Label(dice_row, image=self.dice_images[0], bg=self.PANEL, bd=0)
        self.dice_label2.grid(row=0, column=1, padx=12)

        self.point_label = tk.Label(
            dice_panel, text="Point: not set", font=("Arial", 11, "bold"),
            fg=self.TEXT, bg=self.PANEL,
        )
        self.point_label.pack(pady=(12, 0))

        log_panel = tk.Frame(container, bg=self.PANEL, padx=12, pady=12)
        log_panel.pack(fill="both", expand=True, pady=(0, 14))
        tk.Label(log_panel, text="GAME LOG", font=("Arial", 10, "bold"), fg=self.MUTED, bg=self.PANEL).pack(anchor="w", pady=(0, 8))

        log_frame = tk.Frame(log_panel, bg=self.PANEL_DARK)
        log_frame.pack(fill="both", expand=True)
        self.result_box = tk.Text(
            log_frame,
            height=8,
            wrap="word",
            font=("Consolas", 10),
            bg=self.PANEL_DARK,
            fg=self.TEXT,
            insertbackground=self.TEXT,
            relief="flat",
            padx=12,
            pady=10,
            state="disabled",
        )
        scrollbar = ttk.Scrollbar(log_frame, orient="vertical", command=self.result_box.yview)
        self.result_box.configure(yscrollcommand=scrollbar.set)
        self.result_box.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        buttons = tk.Frame(container, bg=self.BG)
        buttons.pack(fill="x")
        self.start_button = tk.Button(
            buttons, text="New Game", command=self.start_new_game,
            bg=self.GREEN, fg="white", activebackground="#15803D",
            activeforeground="white", relief="flat", font=("Arial", 11, "bold"),
            padx=20, pady=11, cursor="hand2",
        )
        self.start_button.pack(side="left", expand=True, fill="x", padx=(0, 8))
        self.roll_button = tk.Button(
            buttons, text="Roll Dice", command=self.roll_dice,
            bg=self.BLUE, fg="white", activebackground="#1D4ED8",
            activeforeground="white", relief="flat", font=("Arial", 11, "bold"),
            padx=20, pady=11, cursor="hand2",
        )
        self.roll_button.pack(side="left", expand=True, fill="x", padx=(8, 0))

    def _update_manual_inputs(self, _event: Optional[tk.Event] = None) -> None:
        state = "normal" if self.mode_box.get() == "Manual Play" else "disabled"
        self.manual_d1.configure(state=state)
        self.manual_d2.configure(state=state)

    def _append_log(self, text: str) -> None:
        self.result_box.configure(state="normal")
        self.result_box.insert(tk.END, text + "\n")
        self.result_box.see(tk.END)
        self.result_box.configure(state="disabled")

    def start_new_game(self) -> None:
        if self._animation_job is not None:
            self.root.after_cancel(self._animation_job)
            self._animation_job = None

        self.game.reset()
        self.dice_label1.configure(image=self.dice_images[0])
        self.dice_label2.configure(image=self.dice_images[0])
        self.point_label.configure(text="Point: not set")
        self.roll_button.configure(state="normal")
        self.result_box.configure(state="normal")
        self.result_box.delete("1.0", tk.END)
        self.result_box.configure(state="disabled")
        self._append_log("New game started. Roll the dice!")

    def _read_manual_roll(self) -> Optional[tuple[int, int]]:
        try:
            die1 = int(self.manual_d1.get().strip())
            die2 = int(self.manual_d2.get().strip())
        except ValueError:
            messagebox.showwarning("Invalid dice values", "Enter a whole number from 1 to 6 for each die.")
            return None

        if die1 not in range(1, 7) or die2 not in range(1, 7):
            messagebox.showwarning("Invalid dice values", "Each die must be between 1 and 6.")
            return None
        return die1, die2

    def roll_dice(self) -> None:
        if self.game.is_over or str(self.roll_button["state"]) == "disabled":
            return

        if self.mode_box.get() == "Manual Play":
            manual_roll = self._read_manual_roll()
            if manual_roll is None:
                return
            final_die1, final_die2 = manual_roll
        else:
            final_die1 = random.randint(1, 6)
            final_die2 = random.randint(1, 6)

        self.roll_button.configure(state="disabled")
        self._animate_roll(final_die1, final_die2, frames_left=8)

    def _animate_roll(self, final_die1: int, final_die2: int, frames_left: int) -> None:
        if frames_left > 0:
            self.dice_label1.configure(image=self.dice_images[random.randint(0, 5)])
            self.dice_label2.configure(image=self.dice_images[random.randint(0, 5)])
            self._animation_job = self.root.after(
                65, lambda: self._animate_roll(final_die1, final_die2, frames_left - 1)
            )
            return

        self._animation_job = None
        self.dice_label1.configure(image=self.dice_images[final_die1 - 1])
        self.dice_label2.configure(image=self.dice_images[final_die2 - 1])
        self._finish_roll(final_die1, final_die2)

    def _finish_roll(self, die1: int, die2: int) -> None:
        try:
            result = self.game.roll(die1, die2)
        except (ValueError, RuntimeError) as exc:
            messagebox.showerror("Game error", str(exc))
            self.roll_button.configure(state="normal")
            return

        self._append_log(f"You rolled {result.die1} + {result.die2} = {result.total}")
        self._append_log(result.message)
        self.point_label.configure(
            text=f"Point: {result.point}" if result.point is not None else "Point: not set"
        )
        self._play_outcome_sound(result)

        if self.game.is_over:
            self.roll_button.configure(state="disabled")
        else:
            self.roll_button.configure(state="normal")

    def _play_outcome_sound(self, result: RollResult) -> None:
        if result.status not in ("win", "lose"):
            return
        try:
            if winsound is not None:
                frequency = 1000 if result.status == "win" else 400
                winsound.Beep(frequency, 220)
            else:
                self.root.bell()
        except (RuntimeError, tk.TclError):
            # Sound is optional; the game should continue if the system cannot play it.
            pass


def main() -> None:
    root = tk.Tk()
    CrapsApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
