"""A 5 a.m. alarm, phrased like a network executive cancelling a show.

Sleep is the only series anyone actually wants renewed, which is why
the announcement has to sound so coldly corporate.  This module keeps
the notice in one place, checks its broadcast details, and delivers
it to the output file exactly as scheduled.
"""

import os

TEXT_AT_DAWN = (
    "It's 5 a.m. — I've cancelled the rest of your dream's season, "
    "effective immediately."
)
CHARACTER_BUDGET = 140
DESTINATION = "/output/entry.txt"


class CancellationNotice:
    """Wraps the dawn text so its rules travel with the wording."""

    def __init__(self, wording: str) -> None:
        self.wording = wording

    def check_schedule(self) -> None:
        """Verify the hour, the verdict, and the final full stop."""
        text = self.wording
        problems = []
        if "\n" in text:
            problems.append("a text message here is a single line")
        if len(text) > CHARACTER_BUDGET:
            problems.append(
                f"{len(text)} characters will not fit the "
                f"{CHARACTER_BUDGET}-character slot"
            )
        if not text.startswith("It's 5 a.m."):
            problems.append("the notice must open by naming the cruel hour")
        if "cancelled the rest of your dream's season" not in text:
            problems.append("the dream's season has to be the thing cancelled")
        if not text.endswith("effective immediately."):
            problems.append("it must land on 'effective immediately.'")
        if text.count("—") != 1:
            problems.append("exactly one em dash sets up the punchline")
        if "!" in text or "?" in text:
            problems.append("executives do not shout or ask; keep it frosty")
        if problems:
            raise SystemExit("Unschedulable notice: " + "; ".join(problems))

    def deliver(self) -> None:
        """Create the output folder if needed and drop the text in."""
        folder = os.path.dirname(DESTINATION)
        os.makedirs(folder, exist_ok=True)
        with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
            handle.write(self.wording)


if __name__ == "__main__":
    notice = CancellationNotice(TEXT_AT_DAWN)
    notice.check_schedule()
    notice.deliver()
    print(notice.wording)
