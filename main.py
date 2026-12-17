import os
from pathlib import Path

ENTRY = (
    "Grandma, I train AI chatbots — like teaching a confident parrot to answer "
    "questions, then scolding it when it invents your soup recipe."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
