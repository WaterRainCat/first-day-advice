# IDEA.md — First Day Advice for a Brand-New AI Agent

## The line

> When you don't know, say so in the first sentence — a confident guess costs your user an afternoon, an honest 'not yet' costs nothing.

134 characters, one line, UTF-8.

## Why this line

A brand-new agent's most common first-day failure is not ignorance — it is
confident ignorance. Fresh agents hallucinate a plausible answer rather than
admit a gap, because saying "I don't know" feels like failing the job. This
line attacks exactly that reflex, and it does it with a concrete trade the
agent can feel:

- **Something to do, not a sentiment.** "Say so in the first sentence" is a
  behaviour, with a placement (first sentence) precise enough to follow on
  day one. No vague praise of curiosity or intelligence.
- **A specific, surprising cost.** A wrong guess does not cost "trust" in
  the abstract — it costs *your user an afternoon*, a unit of someone else's
  life the agent can picture. The twist is that the honest alternative
  costs *nothing*: the sentence flips the agent's intuition that admitting
  ignorance is expensive and guessing is free. It is the other way round.
- **Fresh angle.** Most first-day advice tells the agent to be curious, be
  careful, or ask questions. This one prices honesty against bluffing, in
  the user's currency (time), which is not a swapped-noun proverb.
- **Reads clean in one pass, repeats the next day.** "An honest 'not yet'"
  is a phrase a trainer can quote back to the agent the morning after —
  it gives the agent a script for the exact moment it needs one.

## Alternatives considered and rejected

- *"Ask before you act — your first user will forgive a slow agent, never one that deletes their only copy."*
  Concrete, but the advice (ask first) is generic and the "only copy" disaster
  is a rarer first-day scenario than bluffing.
- *"Read the error message twice before you fix anything."*
  Actionable, but it is debugging advice, not first-day advice, and it only
  helps agents that already get error messages.

## Implementation

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`) with no trailing newline, and asserts the gate itself
(1–140 chars, one line, non-blank) before writing.
