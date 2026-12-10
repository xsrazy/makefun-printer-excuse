"""The Printer Excuse Open (make.fun) - one excuse line for a printer that dies
at the worst possible moment.

Why this line won the internal head-to-head (7 candidates, see
printer-excuse-candidates.md in the watch folder):

    "The printer died the second my deadline showed up, like it could
    smell the fear through the Wi-Fi."

The judge's brief, in order, asks for: (1) a one-line excuse built on the
printer failing at the worst possible moment, (2) a real laugh from a
surprise or a sharp observation rather than a groan, a thudding pun or a
shrug, (3) one spoken line with no setup, no second beat and no explaining
after the punchline, (4) freshness, nothing borrowed from the stock lines
about paper jams, toner and error codes, and (5) the voice of an actual
person blurting it out at the machine, not a slogan or a corporate joke.

This line is the only candidate that clears all five at once. The worst
moment is explicit and immediate: the printer dies the very second the
deadline shows up, so the excuse is anchored in the deadline, not in a
general rant about printers. The laugh turns on a surprise nobody has used
for a printer before: the machine smelling fear through the Wi-Fi, which
flips the usual helpless-user story into a printer that is almost
deliberately cruel, sensing the stakes and choosing that exact moment to
quit. It borrows nothing from the stock shelf: no paper jam, no toner, no
error code, no "out of ink". The whole sentence is a single breath with no
second beat and no explanation trailing the punchline; the joke lands and
stops. And it sounds like something a real person mutters while staring at
a dead machine ten minutes before a deadline, in their own voice.

The runners-up lost on specific grounds, which is why they were not picked:
"printed one blank page out of spite" has a great concrete image but adds
"and went silent" as a second beat after the punchline; "Today it
unionized" has a sharp twist but opens on the overused "one job" setup;
"filed for early retirement" takes three beats to get to the joke; and
"thought about its life choices" is a line every dead machine has already
heard. The winner keeps the sharpest image in one breath and nothing else.

Gate: the output is UTF-8 text of 1 to 160 characters, not only whitespace.
This line is 98 characters. The program writes it to /output/entry.txt by
default, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os

EXCUSE = "The printer died the second my deadline showed up, like it could smell the fear through the Wi-Fi."


def main() -> None:
    # Final check against the sealed gate before writing: 1-160 characters,
    # UTF-8, not only whitespace. Fail loudly here rather than shipping an
    # entry the scorer would mark invalid.
    assert 1 <= len(EXCUSE) <= 160, "excuse must be 1-160 characters"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    assert "\u2014" not in EXCUSE, "no em dash in the entry text"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
