"""Meeting excuse entry: one sentence for a boss.

The gate wants UTF-8 text of 1 to 150 characters in
/output/entry.txt, and the brief wants a single English
sentence of at most 20 words. The joke obeys a competing
duty (a fire-warden headcount) and lands on the counter
being the only head missing from the boss's meeting.
The shipped line measures 20 words and 105 bytes.
"""
import os

WARDEN = "the fire warden"
HEADS = 47
COUNTS = "twice"


def excuse():
    return (
        f"Sorry, {WARDEN} made me count {HEADS} heads "
        f"{COUNTS}, and mine was the only one missing "
        "from your meeting."
    )


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text.encode("utf-8")) > 150:
        raise ValueError("entry exceeds 150 bytes")
    if len(text.split()) > 20:
        raise ValueError("entry exceeds 20 words")
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence on one line")
    return text


def build_entry():
    return validate(excuse())


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(build_entry())


if __name__ == "__main__":
    main()
