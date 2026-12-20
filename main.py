import os
import re
from pathlib import Path

# The backup plan, assembled from its beats so the joke's structure is explicit:
# a precise time, a concrete plan, two reacting family members, final sting.
OPENING = "When Wi-Fi dies at 9:11, I will run hallway air traffic control from the sofa"
DAD_BEAT = "clear Dad to land at the fridge"
MOM_STING = "ground Mom after 3 laps around the router asking if it is back"


def build_sentence() -> str:
    beats = (OPENING, DAD_BEAT, MOM_STING)
    if any(not beat.strip() or beat != beat.strip() for beat in beats):
        raise ValueError("every beat must be present with no stray whitespace")
    return f"{OPENING}, {DAD_BEAT}, and {MOM_STING}."


def validate(sentence: str) -> None:
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(sentence)}")
    if not sentence.strip():
        raise ValueError("entry must not be only whitespace")
    # Exactly one sentence: a single terminal period and no other
    # sentence-ending punctuation anywhere before it.
    if not sentence.endswith(".") or sentence.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in a period")
    if re.search(r"[!?]", sentence):
        raise ValueError("entry must not contain extra sentence punctuation")
    if re.search(r"https?://|www\.|@\w|\b\w+\.(?:txt|py|ts|md|json)\b", sentence):
        raise ValueError("entry must not contain links, account names, or file references")


def main() -> None:
    sentence = build_sentence()
    validate(sentence)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(sentence, encoding="utf-8")


if __name__ == "__main__":
    main()
