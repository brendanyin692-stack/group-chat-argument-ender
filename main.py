from pathlib import Path

MESSAGE = "Per group chat law, whoever sends the next paragraph has to organize our next group trip."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(f"{MESSAGE}\n", encoding="ascii")
    print(MESSAGE)


if __name__ == "__main__":
    main()
