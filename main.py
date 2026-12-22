import os
from pathlib import Path

VARIANTS = [
    "I didn't knock your vase over; at 3:07 a.m. it was the finish-line tape on lap 9 of my zoomies, and I won by a whisker.",
    "A moth landed on your lamp at 11:48 p.m.; I saved the house in one swipe, and the lamp took the fall.",
    "I stared at you for 11 seconds, pushed your glass one inch at a time, and you still call that an accident?",
    "Your alarm rang at 6:30, I knocked it off the nightstand for nine more minutes, and you're welcome.",
    "The treat jar needed a password, so at 2 a.m. I knocked it off the counter and ate the three that escaped.",
    "You left your king undefended at move 23, so I knocked him off the board and declared myself champion.",
    "The robot vacuum chased me at 9:15, I jumped on the bookshelf, and your snow globe volunteered as a shield.",
    "The red dot hid behind your candle at 8:04; I lunged like a hero, and the candle died a coward.",
    "My box fit 90% of me, so I cleared your shelf for the other 10%; the plant paid the rent.",
    "Blame my tail: it knocked your remote off at 7:42 while I was asleep, and we are no longer speaking.",
]

# Pairwise winner: zoomies finish-line beats the moth, alarm, red-dot and
# box lines on cat-specific smugness, concrete timestamp/lap, and the
# whisker callback landing last.
ENTRY = VARIANTS[0]


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
