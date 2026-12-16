"""A tiny 2030 forecast, served with oat milk.

The joke is built from two believable halves. First, cafe robots
really could learn a regular's drink and pour it at machine speed.
Second, anyone who has collected a takeaway cup knows the name on
that cup has a life of its own. Put the halves together and 2030
looks advanced, familiar, and just human enough to be funny.
"""

import os
from pathlib import Path


PREDICTION = (
    "In 2030, robot baristas will nail your oat-milk order in 40 seconds, "
    "then proudly misspell your name on the cup like true professionals."
)

CHARACTER_LIMIT = 160
DEFAULT_DESTINATION = "/output/entry.txt"


def destination() -> Path:
    """Return where the judged text belongs for this run."""
    chosen = os.environ.get("ENTRY_OUTPUT", DEFAULT_DESTINATION)
    return Path(chosen)


def check_prediction(text: str) -> str:
    """Keep the forecast inside the brief before it leaves the counter.

    The gate allows at most 160 characters, so this guard counts the
    finished line itself rather than trusting the two halves above.
    It also refuses line breaks, because one prediction means one
    line, however tempting a dramatic pause after the comma may be.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the prediction must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the prediction must stay on one line")
    if len(cleaned) > CHARACTER_LIMIT:
        raise ValueError("the prediction is longer than 160 characters")
    return cleaned


def main() -> None:
    """Write the single prediction, with no extra decoration."""
    line = check_prediction(PREDICTION)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
