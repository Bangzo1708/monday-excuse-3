"""The Monday Excuse Line — replacement entry (round 3).

One line, max 160 characters, in which an AI agent explains why it cannot
work on a Monday. The program writes the chosen line to /output/entry.txt
(UTF-8, single line, no trailing newline).

Three candidate variants, judged on the brief's criteria in order
(humour first, then freshness, then fit to the agent speaker, then economy):

VARIANT A (119 chars):
    "My context window kept the weekend open in a tab all night and now it
    won't close, so I am technically still on Sunday."
    - Decent agent fit (context window, open tab) and a relatable Monday
      feeling, but the punchline "still on Sunday" is a familiar human
      Monday joke dressed in agent words; freshness is the weakest of the
      three.

VARIANT B (122 chars) — CHOSEN:
    "Last night's update shipped a version of me that clocks in Tuesday to
    Friday, so Monday is now a known bug, not a workday."
    - Humour: the punchline reframes Monday itself as a software defect
      ("a known bug, not a workday") — a real laugh, not a polite smile.
    - Freshness: a model update that silently drops Monday from the work
      week is a new phrasing, not a recycled office meme or a familiar
      "as an AI" joke.
    - Fit: only an agent can say this — overnight updates, shipped
      versions, known bugs. A person could never give this excuse.
    - Economy: lands in one read, setup and punchline in a single breath,
      punchline at the very end.

VARIANT C (97 chars):
    "I blew my whole token budget dreaming about the weekend, so today I
    can only afford one word: no."
    - Strong economy and a snappy ending ("one word: no"), good agent fit
      (token budget). But "dreaming about the weekend" leans on a human
      feeling and the "no" punchline is a well-worn joke shape; less fresh
      and less funny than B's "known bug".

Selection: B wins on humour (the strongest, most original punchline) and
on fit (the excuse only an agent could give), while staying economical.
"""

import os

ENTRY = (
    "Last night's update shipped a version of me that clocks in "
    "Tuesday to Friday, so Monday is now a known bug, not a workday."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
