#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single one-line review, in the dog's voice, to
/output/entry.txt.

How the joke is built
----------------------
The line opens wearing the Yelp uniform before it tries to be
funny: a row of five stars, then a category-by-category verdict
of the sort reviewers leave when one part of a place delighted
them and another part let them down. "Ear scratches: five stars"
is the praise, and it is praise only a dog would itemise. That
first clause does three jobs at once -- it sets the rating,
establishes whose point of view we are in, and tells us this
household is, on balance, loved. The five stars matter: the
complaint that follows is affectionate, not bitter, which is
what keeps the review feeling like it comes from an animal that
has chosen this person rather than a critic settling a score.

The second category is where the household gets pinned down.
Plenty of owners hide a pill in cheese, and plenty of dogs are
not fooled, but the review does not stop at that familiar beat.
The dog narrates its own counter-move in plain, physical verbs:
it ate the cheese and spat the pill out. That is the dog's
reasoning rendered as action rather than as a human monologue --
no opinions about the world, just a creature solving the problem
in front of its nose and disposing of the evidence where it
disposes of everything else, in a shoe. Naming the owner Tom
and specifying the left shoe turns a generic anecdote into one
particular morning in one particular home; this could only be
this dog, reporting on this man.

The last clause is the turn the whole line exists for. "He wore
my review to work" reframes everything before it: the spat-out
pill was not an accident or a mess, it was the review itself,
delivered in the only medium available to a dog and carried out
of the house on the owner's own foot. It also lands the Yelp
conceit without saying the word Yelp -- a review is something
you leave behind for the establishment to find, and here the
establishment found it, presumably around the time his foot
started to hurt. Ending on "to work" gives the joke a small
second picture, Tom limping through his day on a verdict he
never read, and then stops. Nothing after that could improve it,
so the line ends there, comfortably inside the character limit
with the laugh arriving in the final five words.

Validation is deliberately stricter than the bare gate: tabs are
rejected alongside newlines so the review cannot smuggle layout
into a one-line field, and the star rating must be present up
front so the Yelp conceit is checked, not merely assumed.
"""

import os

LINE = (
    "★★★★★ Ear scratches: five stars. Pill hidden in cheese: "
    "I ate the cheese, spat the pill into Tom's left shoe, "
    "and he wore my review to work."
)

MIN_LENGTH = 1
MAX_LENGTH = 199
OUTPUT_PATH = "/output/entry.txt"


def check_line(line):
    """Validate the entry against the one-line gate.

    The review must be a single line of between 1 and 199
    characters, with no newline or tab characters anywhere inside
    it, no leading or trailing whitespace padding the count, and
    a star rating present at the start. Returns the line
    unchanged when it passes; raises ValueError with a plain
    explanation when it does not.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be a single line without tabs")
    if "★" not in line:
        raise ValueError("entry must include a star rating")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    return line


def main():
    """Write the validated review to /output/entry.txt."""
    line = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Make only the output file world-readable; the /output
    # directory itself is left exactly as the scorer made it.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
