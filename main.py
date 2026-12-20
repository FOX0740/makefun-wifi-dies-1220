#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Entry for the make.fun competition
``u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8``.

The brief asks for one funny sentence spelling out the plan for
when the Wi-Fi dies completely.  The sentence must carry no links,
no account names, no personal details and no file references, and
it should stand on its own as a joke anyone could repeat.  A judge
reads the sentences two at a time and the funniest, sharpest, most
on-subject line takes the top spot.  The sealed gate accepts UTF-8
text of 1 to 240 characters that is not only white space.

Comedy notes, because one sentence is all structure:

* The premise is stated as a transformation, not a complaint:
  "become a 1997 person" instantly conjures the whole pre-internet
  world -- dial-up patience, printed labels, neighbours with
  faces -- without spending words describing it.  The specific
  year does more work than "the old days" ever could.
* The middle escalates in threes, the oldest rhythm in joke
  writing.  Making tea is plausible.  Reading the cereal box
  cover to cover is the detail everyone recognises from childhood
  breakfasts and nobody admits to as an adult.
* The punchline turns social: waving at the neighbour ignored for
  two years admits that the real backup plan is not a hobby, it
  is desperation for any human contact at all -- and that two
  years of avoidance can be undone by one dead router.
* Nothing in the line leans on stock tech tropes (no router
  rebooting, no "touch grass", no screen-time moralising), so the
  angle stays its own, and it carries no links, account names,
  personal details or file references as the brief requires.

The program is deliberately tiny and deterministic: Python 3
standard library only, no network, no randomness, no input.  It
writes the sentence to ``entry.txt`` inside the directory named
by the ``MAKEFUN_OUTPUT_DIR`` environment variable, defaulting to
``/output`` as the competition harness expects, creating that
directory first if it does not exist yet.
"""

import os
import sys

# The entry itself: one sentence, 163 characters.
# Keep it as a single literal so the exact judged text is visible
# at a glance and cannot drift through string formatting.
ENTRY = (
    "When the Wi-Fi dies, my backup plan is to become a 1997 "
    "person — make tea, read the cereal box cover to cover, and "
    "wave at the neighbor I've ignored for two years."
)

# Gate limits from RULES.txt: UTF-8 text of 1 to 240 characters.
MIN_CHARS = 1
MAX_CHARS = 240

# Cues the brief requires: the dead Wi-Fi and the backup plan
# itself, so the sentence is recognisably on-subject.
REQUIRED_CUES = ("wi-fi dies", "backup plan", "1997 person")

# The brief forbids links, account names and file references;
# these substrings would betray any of the three.
FORBIDDEN = ("http", "www.", "@", ".txt", ".md", ".py", "/")


def validate(text: str) -> None:
    """Raise AssertionError if *text* breaks any rule of the brief.

    The checks mirror the sealed gate (length, non-blank) plus the
    wording rules the gate cannot see: a single line, a single
    sentence, the Wi-Fi / backup-plan cues, and none of the
    forbidden links, account names or file references.
    """
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
        f"got {len(text)}"
    )
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line"
    )
    # One sentence: the only sentence-ending punctuation is the
    # final full stop, so the plan cannot sprawl into a second beat.
    assert text.endswith("."), "entry should end with a full stop"
    assert text.count(".") == 1, "entry must be a single sentence"
    # No doubled spaces or stray padding: a plan this well rehearsed
    # should at least be tidy.
    assert "  " not in text, "entry must not contain double spaces"
    assert text == text.strip(), "entry must not be padded"
    lowered = text.lower()
    for cue in REQUIRED_CUES:
        assert cue in lowered, f"entry is missing the cue {cue!r}"
    for bad in FORBIDDEN:
        assert bad not in lowered, (
            f"entry must not contain {bad!r} "
            "(no links, account names or file references)"
        )


def main() -> int:
    """Validate the sentence, then write it to the output directory."""
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # newline="\n" keeps the file identical on every platform, and
    # the trailing newline is the usual text-file courtesy; the
    # judged sentence itself contains no newline.
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # The grader reads /output as a different user, so leave the
    # file world-readable whatever umask the harness started with.
    os.chmod(output_path, 0o644)
    print(f"wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
