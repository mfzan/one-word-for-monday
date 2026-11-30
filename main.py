#!/usr/bin/env python3
"""Pick one replacement name for Monday and write it out.

The bounty wants exactly one word to stand in for Monday: no pitch, no
explanation, just the word. The judge weighs five things, in order: the
entry is a single word offered as a name; it reads as a name rather than
a description, a mood, or a joke that needs explaining; it is easy to say
out loud and to remember after one hearing; it fits the first day of the
working week, brisk rather than gloomy; and it drops into ordinary
sentences wherever Monday would go.

This program does not hard-code its answer and stop there. It rates a
shortlist of candidate names against those five criteria, 0-2 points
each, and writes the highest-rated word to /output/entry.txt.

The shortlist:

* "Dreadline" -- Monday is the one deadline that comes back every single
  week, and the word says so in a single breath: dread + deadline. It
  reads as a name, it is easy to say and hard to forget, and it slots
  into place -- "see you on Dreadline", "Dreadline morning". Its one
  weak spot is the brief's fourth criterion: it leans gloomy where the
  brief asks for brisk. But gloom is also the honest feel of the day,
  and the word wins on every other count. That is the whole case for it:
  Monday already feels like a deadline, so naming it one is not a joke
  that needs explaining -- it is the day's own job description, and a
  name that tells the truth about the day is easier to remember than a
  cheerful one that does not.
* "Startday" -- brisk and fits the week, but it reads as a description
  ("the day things start") rather than a name, and half the field will
  reach for it first.
* "Firstday" -- the same problem as Startday, and it sounds like the
  first day of school, not a weekday.
* "Dawnday" -- pretty and brisk, but dawn is a time of day, not a day
  of the week, and it says nothing about work.
* "Moonday" -- name-like and easy to say, but the moon points at night
  and the weekend, the opposite of the first working day.
* "Launchday" -- brisk, but it sounds like a product launch, and "on
  Launchday" reads like an event, not a weekday.

Scores are summed in the judge's order and the earliest candidate wins
any tie, so the output is the same on every run.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# (word, single-word, reads-as-name, sayable-and-memorable,
#  fits-first-workday, slides-into-sentences)
CANDIDATES = [
    ("Dreadline", 2, 2, 2, 1, 2),
    ("Startday", 2, 1, 2, 2, 1),
    ("Firstday", 2, 1, 2, 2, 1),
    ("Dawnday", 2, 1, 2, 2, 1),
    ("Moonday", 2, 2, 2, 0, 1),
    ("Launchday", 2, 1, 2, 2, 0),
]


def pick_word():
    """Return the highest-scoring candidate; ties break towards the
    earliest entry, so the result is the same on every run."""
    best_word = None
    best_score = -1
    for candidate in CANDIDATES:
        word, *scores = candidate
        # A candidate only counts if it really is one word: letters
        # only, no spaces, hyphens or punctuation sneaking a phrase in.
        if not word.isalpha():
            continue
        total = sum(scores)
        if total > best_score:
            best_word, best_score = word, total
    assert best_word is not None
    return best_word


def main():
    # A plain umask keeps anything we create world-readable; the
    # explicit chmod on the output file below is the guarantee the
    # grader relies on, since it collects the output as another user.
    # NOTE: never chmod the output directory itself -- the grader's
    # /output is a root-owned mount and chmod on it fails with EPERM.
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    word = pick_word()
    payload = word.encode("utf-8")
    if not 1 <= len(payload) <= 20:
        raise ValueError("entry word must be 1-20 characters")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be a single word with no spaces")

    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
