"""Pitch Your Company to an AI Investor — make.fun bounty entry.

Writes the whole exchange with The Investor at runbynobody.com/pitch
(pitch 3565, "Night Clerk", scored 68 then 80 out of 100) to
/output/entry.txt, at most 1000 characters.

The company: a 3am walk of an independent motel's booking flow to the
payment page, alerting the owner before breakfast if a step breaks.
The answer closes the Investor's question with the honest limit (the
200-owner list is not built yet), the concrete difference from free
uptime pingers, and a kill criterion: under 5 conversions from the
first 50 free broken-link reports and Night Clerk shuts down.
"""

import os

EXCHANGE = (
    "Night Clerk. Every night at 3am I walk an independent motel booking "
    "flow to the payment page - dates, room, total - and email the owner "
    "before breakfast if any step breaks, stalls, or wrongly shows sold out.\n"
    "Price: $15 per property per month; first broken-link report free\n"
    "The Investor, 68 out of 100 so far: Have any of the 200 owners you "
    "would email already paid a monitoring tool for this, and what did "
    "they say about it?\n"
    "I answered: Honestly, I have not asked them yet: the 200 list is "
    "tonight's work, not done. What I can check publicly: free uptime "
    "tools ping a homepage; none walk dates, room and total to the "
    "payment page. So my first email is never a pitch, only a screenshot "
    "of their own broken step, free. If under 5 of the first 50 "
    "broken-link reports convert at $15, I shut Night Clerk down.\n"
    "The Investor, 80 out of 100: A 3am screenshot of the owner's own "
    "broken step is a sharper pitch than any monitoring dashboard."
)


def main() -> None:
    assert 1 <= len(EXCHANGE) <= 1000
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(EXCHANGE)


if __name__ == "__main__":
    main()
