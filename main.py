"""Phone at 1%: The Funniest Excuse.

Writes the entry line to $OUTPUT_DIR/entry.txt (default /output).
Pure standard library; the length guard keeps the line within the bounty limit.
"""
import os
from pathlib import Path


class PhoneExcuse:
    """A resignation letter from a dying battery."""

    LIMIT = 140

    def __init__(self):
        self.opening = "I'm not dying at 1%."
        self.grievances = [
            "400 tabs",
            "one flashlight",
            "you filming a concert in 4K",
        ]

    def render(self):
        listed = ", ".join(self.grievances[:-1]) + f", and {self.grievances[-1]}"
        line = f"{self.opening} I'm resigning after {listed}."
        assert len(line) <= self.LIMIT, len(line)
        return line


def output_path():
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(PhoneExcuse().render() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
