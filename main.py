# Entry for "Empty Mug, 3 PM: One Text, 160
# Characters" on make.fun.
#
# The brief asks for one witty text message, at most
# 160 characters, sent by an empty coffee mug on a
# desk at 3 PM, begging its owner for an afternoon
# refill. Clean everyday humor, funny at a glance.
#
# The line gives the mug the upper hand: it is empty,
# the owner is yawning at a spreadsheet, and the mug
# trades a refill for keeping the owner's secrets.
# Three beats, one text, no setup needed.
# Revised once: kept within 160 characters.
import os

ENTRY = (
    "3:00 PM. I'm empty, you're yawning at a "
    "spreadsheet, and we both know who runs this "
    "office. Refill me and I'll keep your secrets."
)


def emit() -> None:
    """Write the entry where the harness looks, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
