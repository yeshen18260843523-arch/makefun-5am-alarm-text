"""The 5 A.M. Alarm Clock Text-Off.

What if the alarm clock could text you first — politely, and with a
memory of who set it?  This entry is that message: one short line,
ending in a period, blaming last night's version of you.
"""

import os

WAKE_TIME = "5 a.m."


def compose_text():
    """The alarm's opening (and only) message to its owner."""
    return (
        f"It's {WAKE_TIME} — your dreams have been cancelled due to "
        "a decision you made with last night's confidence."
    )


def vet_message(msg):
    """Contest rules: short, one line, and it must end with a period."""
    if "\n" in msg:
        raise ValueError("one text, one line")
    if not msg.endswith("."):
        raise ValueError("the message must end with a period")
    if WAKE_TIME not in msg:
        raise ValueError("the alarm should state the time it is ruining")
    if len(msg) > 160:
        raise ValueError("keep it text-message short")
    # Deadpan is the whole personality: no shouting, no emoji, and the
    # blame has to land on last night's confidence specifically.
    if "!" in msg:
        raise ValueError("an alarm this smug does not use exclamation marks")
    if "last night's confidence" not in msg:
        raise ValueError("the culprit must be named")
    return msg


def send(msg):
    """Deliver to /output/entry.txt; fall back to the current folder."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(msg)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(msg)


if __name__ == "__main__":
    message = vet_message(compose_text())
    send(message)
    print(f"[{WAKE_TIME}] {message} ({len(message)} chars)")
