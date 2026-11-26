from pathlib import Path

LINE = (
    'You Ctrl+C my git diff into ChatGPT and Ctrl+V its reply back as your '
    'prompt with "Certainly!" still on line 1—you\'re just a high-latency '
    "pipe between two LLMs."
)


def write_entry(text: str) -> Path:
    for directory in (Path("/output"), Path("output")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("Unable to write entry.txt to /output or output")


if __name__ == "__main__":
    write_entry(LINE)
