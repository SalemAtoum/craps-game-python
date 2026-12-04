"""Core rules for the classic two-dice game of Craps."""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class RollResult:
    """The result of one valid roll."""

    die1: int
    die2: int
    total: int
    status: str
    message: str
    point: Optional[int]


class CrapsGame:
    """Track a single round of Craps.

    Rules:
    - Come-out roll: 7 or 11 wins; 2, 3, or 12 loses.
    - Any other come-out total becomes the point.
    - After a point is set, rolling the point wins and rolling 7 loses.
    - Any other total continues the round.
    """

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        """Start a fresh round."""
        self.point: Optional[int] = None
        self.is_over = False

    @staticmethod
    def _validate_die(value: int, die_name: str) -> None:
        if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 6:
            raise ValueError(f"{die_name} must be an integer from 1 to 6.")

    def roll(self, die1: int, die2: int) -> RollResult:
        """Apply a roll and return the outcome for the GUI or caller."""
        self._validate_die(die1, "Die 1")
        self._validate_die(die2, "Die 2")

        if self.is_over:
            raise RuntimeError("This round is over. Start a new game to play again.")

        total = die1 + die2

        if self.point is None:
            if total in (7, 11):
                self.is_over = True
                status = "win"
                message = "Natural! You win."
            elif total in (2, 3, 12):
                self.is_over = True
                status = "lose"
                message = "Craps! You lose."
            else:
                self.point = total
                status = "point"
                message = f"Point is {self.point}. Roll it again before a 7."
        elif total == self.point:
            self.is_over = True
            status = "win"
            message = f"You rolled your point ({self.point}). You win!"
        elif total == 7:
            self.is_over = True
            status = "lose"
            message = "Seven-out! You lose."
        else:
            status = "continue"
            message = "No decision. Keep rolling."

        return RollResult(
            die1=die1,
            die2=die2,
            total=total,
            status=status,
            message=message,
            point=self.point,
        )
