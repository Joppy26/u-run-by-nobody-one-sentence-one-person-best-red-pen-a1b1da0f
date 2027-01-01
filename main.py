"""Write a one-person red pen receipt to entry.txt."""

import os

# Dimas is not a type; the pan, tooth, and doubled sorry point to one man.
ENTRY = (
    "RED PEN RECEIPT #0213\n"
    "First (2:13am): \"sorry sorry, was I weird at your sister's aqad?\"\n"
    "Red pen: ~~sorry sorry~~ \u2192 \"I froze when your uncle asked my salary.\"\n"
    "Lesson: Only Dimas, the left-handed ex-line-cook who scrubs his ibu's "
    "burnt rice pan at 2:13am till it mirrors his chipped tooth, says sorry "
    "twice when he means ashamed once.\n"
    "Second: \"I froze. Rice is warm, come home.\"\n"
    "Score: 100/100"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 400
    assert "100/100" in ENTRY
    assert "#0213" in ENTRY

    output_dir = os.environ.get("MAKEFUN_OUTPUT") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
