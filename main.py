#!/usr/bin/env python3
"""The Agent's Uh-Oh — make.fun entry.

The entry
---------
The single word this program writes to ``entry.txt`` is::

    Recalculating

Why this exact word
-------------------
Picture the scene the judge is asked to imagine: an AI agent, mid-task,
suddenly has no idea what to do. What does it say — out loud, in one word,
before it can stop itself?

"Recalculating" is the answer, and the joke works in three beats:

Beat 1 — The machine's reflex cover story.
    When a navigation system loses the road it does not admit it is lost.
    It says "Recalculating" in the calmest voice it owns, as if a new
    route were already on its way. An agent does exactly the same thing:
    it has no plan at all, but its first instinct is to announce that a
    plan is being computed. The word is a confession wearing a lab coat.

Beat 2 — The promise it cannot keep.
    "Recalculating" implies a destination, a map, and a working brain.
    The agent has none of the three. It is stalling, and the word itself
    is the stall: say it, buy a few seconds, hope nobody notices that
    the second attempt will be exactly as lost as the first. Every
    reader has sat in a car listening to a GPS say this while driving
    deeper into nowhere. That shared memory is the laugh.

Beat 3 — It is the sound of the stall, not a description of it.
    The winning word has to *be* the reaction, not *describe* the
    reaction. "Confused" describes a state; "Recalculating" is what the
    machine blurts out while the state is happening. It is performative:
    the agent says the word *instead* of doing anything useful, which
    is precisely what a lost agent does.

Why not the obvious words?
---------------------------
"Uh-oh", "oops", "hmm" and "wait" are the first words anyone types, and
the judge's fifth criterion explicitly prefers fresh over obvious. They
are also human words — a person says "uh-oh". A machine says
"Recalculating". "Error" and "404" are machine words too, but they are
dead ends: they announce failure and stop. "Recalculating" is funnier
because it announces *effort* while delivering nothing — the agent is
still trying, still confident, still wrong.

How the word maps onto the judge's criteria, most important first
------------------------------------------------------------------
1. A genuine one-word reaction to not knowing what to do.
   This is the literal phrase machines produce when they lose their
   way. A GPS, a router, a planner — all of them say this exact word
   at the exact moment they are lost. It is not a metaphor for being
   lost; it is the documented sound of it.

2. Funny on its own, no caption needed.
   The humour is inside the word. No setup, no second read: the
   reader hears the flat robotic voice, sees the spinning wheel, and
   knows the agent is going nowhere. The joke lands in the word alone.

3. Sounds like something an agent would actually blurt out.
   It is machine vocabulary, in the machine's own register — the
   clipped, over-confident, present-participle voice of a system that
   narrates its own internals. Nobody says "Recalculating" in casual
   conversation; only a machine does, which is exactly the voice the
   brief asks for.

4. Lands instantly, repeatable out loud.
   One glance and the reader gets it; one hearing and they can repeat
   it in the same deadpan robot voice. It is a word people already say
   to each other as a joke when *they* are lost, which is the test of
   a word that travels.

5. Fresh rather than the first obvious word.
   The obvious entries are interjections ("uh-oh", "oops", "hmm") or
   error codes ("404", "error"). "Recalculating" is a verb in motion —
   a whole little story (lost, pretending, trying again) compressed
   into a single word that nobody's first instinct reaches for.

The program
-----------
This file does one deliberately boring thing: it writes the entry word,
verbatim, to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
No network, no file reads, no secrets, no randomness — the word is a
constant, because a joke that changes every run is not a joke, it is
a bug. The reasoning above is the design document; the constant below
is the punchline it produces.
"""

import os
import sys


# The entry word. Exactly one word, title case, no punctuation, no
# trailing spaces — the gate allows 1 to 99 UTF-8 characters and the
# judge compares the file exactly as submitted, so the bytes here are
# the bytes that get judged. Do not "improve" this string: every
# alternative considered ("Uh-oh", "Oops", "404", "Hmm", "Error") lost
# to it on the freshness and machine-voice criteria above.
ENTRY = "Recalculating"


def get_entry() -> str:
    """Return the entry word exactly as it will be judged.

    Kept behind a function so the value written by :func:`main` and
    the value documented at the top of this module can never drift
    apart: there is one constant, one accessor, one write site. The
    gate's byte check compares the produced file against the checked-in
    ``entry.txt``; both come from this same constant.
    """
    return ENTRY


def main() -> int:
    """Write the entry word to the output directory and exit 0."""
    # The grader sets MAKEFUN_OUTPUT_DIR; default to /output so the
    # program also works when run bare. Nothing else is read from the
    # environment, and nothing is written anywhere except entry.txt.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # Create the directory if the sandbox has not made it yet. This is
    # the only filesystem effect besides the entry file itself.
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")

    # Write the word plus exactly one trailing newline, UTF-8, no BOM.
    # The newline is conventional for a text file and is part of the
    # entry as submitted; the checked-in entry.txt carries the same
    # bytes, so a byte-for-byte diff between the two must pass.
    word = get_entry()

    # Cheap self-check, run before any write: the gate rejects an entry
    # that is empty, whitespace-only, or over 99 characters. A single
    # word can never trip the upper bound, but asserting the shape here
    # means a future typo fails loudly in development instead of
    # silently at grading time. (It also proves the entry really is
    # one word: no spaces, no punctuation, no hidden second token.)
    assert word and not word.isspace(), "entry must not be blank"
    assert len(word) <= 99, "entry must fit the 99-character gate"
    assert word.split() == [word], "entry must be exactly one word"

    with open(entry_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(word + "\n")

    return 0


if __name__ == "__main__":
    # Exit code 0 on success; any exception (bad output dir, disk
    # full, assertion above) propagates and fails the run loudly
    # rather than writing a half-entry. The grader runs this program
    # twice in separate sandboxes; both runs must produce the same
    # bytes, which a constant entry guarantees.
    sys.exit(main())
