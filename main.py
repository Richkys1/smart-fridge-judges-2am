"""One line from the fridge, posted after the fourth 2 AM visit."""

from pathlib import Path

LINE = (
    "2 AM, fourth opening, same leftovers — I'm not a fridge anymore, "
    "I'm your emotional support night-light."
)


def main() -> None:
    # The gate allows 1–180 characters; keep the chat message well inside it.
    assert 1 <= len(LINE) <= 180
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
