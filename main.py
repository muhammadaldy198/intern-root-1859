from pathlib import Path

# Three-word outage contingency, different cluster from the
# screenshot backup: the intern has been promoted by accident,
# and nobody noticed until the outage postmortem.
LINE = "Intern Has Root (since Tuesday, apparently)"


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line must be 1 to 140 characters")
    head = LINE.split(" (")[0]
    if len(head.split()) != 3:
        raise ValueError("alert must be exactly three words")
    if "Root" not in LINE or "Tuesday" not in LINE:
        raise ValueError("the accidental root is the joke")
    if not LINE.endswith(")"):
        raise ValueError("reason must close its parenthesis")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
