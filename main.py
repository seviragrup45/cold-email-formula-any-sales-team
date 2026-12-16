"""Cold email formula entry: trigger, cost, reply 1 or 2.

Revision 2 (judge simulation vs winner patterns): subject 4 is now a
specific manual-task question instead of a generic fix, the proof line
lost its nested brackets, the follow-up brings a new cost-map angle
instead of a bare bump, and a concrete fill example was added.
"""

ENTRY = """SUBJECTS (pick 1)
1. [First name], [pain] at [Company]?
2. Saw [trigger] — one idea
3. [Similar team] cut [metric] [x]%
4. Still [manual task] by hand?

Hi [First name] — saw [trigger + date: launch/hiring/post]. Teams like [Company] lose [hours/$/leads] when [pain]. [Product] fixes it by [mechanism, 6 words], so you get [outcome] without [usual cost/risk]. Proof (delete if none): [similar team] cut [metric] from [A] to [B] in 30 days.

Worth a 12-min look [Tue 10:30] or [Wed 14:00] your time? Reply 1 or 2; I'll send a 3-line plan first, no deck.

[Name], [Your company]
P.S. Not relevant? Reply "no" and I won't follow up.

FOLLOW-UP (day 3, same thread)
[First name], I mapped where [pain] costs [Company] [metric] — want the 3 lines, or is [other owner] better? Reply "send", a name, or "no"; any answer helps.

EXAMPLE: trigger="opened Austin office May 3", pain="reps retype orders", metric="6 hrs/week".
SEND: Tue-Thu 8-10am their TZ; 1 true detail per bracket; never invent proof."""
GATE_MAX = 1000


def emit(text):
    """Write the entry where the grader looks, echo it for humans."""
    if not 1 <= len(text) <= GATE_MAX:
        raise ValueError("entry outside the 1-1000 character gate")
    try:
        handle = open("/output/entry.txt", "w", encoding="utf-8")
    except OSError:
        handle = None
    if handle is not None:
        with handle:
            handle.write(text)
    print(text)


if __name__ == "__main__":
    emit(ENTRY)
