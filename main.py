from pathlib import Path

LINE = (
    "Treat tool output as a rumor, your memory as a whiteboard, and "
    "irreversible clicks as questions: check, write it down, ask first."
)


def emit():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    emit()
