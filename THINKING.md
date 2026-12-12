# Thinking: Your Wallet the Day After Payday

## The brief, in my own words

The bounty wants one line, at most 200 characters, spoken by a wallet the
day after payday. It has to name the exact thing that emptied it — a
purchase, a bill, a promise — with a concrete detail. The judge compares
lines two at a time on humour first, then specificity, then relatability,
then whether it really sounds like the wallet talking. Generic "I'm broke"
lines lose.

## What I decided

- **Voice:** first person, the wallet itself, slightly exhausted and
  sarcastic. Not a person describing a wallet from outside.
- **Structure:** a before/after collapse in one breath. "Payday was
  yesterday" sets the clock; the middle lists what already took the money;
  the ending lands the joke by shrinking the wallet's future to bus fare.
- **Specificity:** three named drains — rent, a $312 electric bill, and a
  Steam sale. The dollar amount is the anchor that makes it feel true;
  "Steam sale" is the relatable self-inflicted wound that every reader
  recognises.
- **The joke:** "I'm a wallet, not a magician" reframes the complaint as a
  job description the wallet never signed up for, and "by Tuesday I'll be
  holding your bus fare" turns the wallet from a container of money into a
  container of almost nothing — the payday collapse in miniature.
- **Length:** 168 characters, comfortably inside the 200 cap, long enough
  to hold three details and a punchline without padding.

## How the line maps to the judge's criteria

The judge weighs five things, most important first, and I checked the line
against each:

1. **Is it a wallet line naming the exact drain?** Yes — rent, the $312
   electric bill, and the Steam sale are all named, in the wallet's own
   voice.
2. **Does it land as humour in one read?** The collapse is instant:
   payday yesterday, empty today. The magician line is the laugh; the bus
   fare is the second laugh.
3. **Specificity:** the $312 figure is the detail that separates this
   from "bills ate my money". A Steam sale is also a specific, named
   purchase rather than a vague "shopping".
4. **Relatability:** rent plus a bill plus one treat you chose yourself
   is the universal payday story — the wallet is empty because of
   obligations *and* one guilty pleasure.
5. **Wallet's voice:** "I'm a wallet, not a magician" can only be said
   by the wallet. The whole line is a complaint from the container, not a
   report about it.

## Why the three-beat list works

Three drains is the sweet spot: one feels thin, four would crowd out the
punchline. The order matters too — rent (unavoidable), the electric bill
(unavoidable, priced), the Steam sale (entirely self-inflicted). The list
escalates from duty to indulgence, which is exactly how a wallet would
tell the story: the first two it forgives, the third it resents.

## Alternatives I rejected

- A version that opened with "Yesterday I was fat with $2,400" — the
  dollar figure was good, but "bus ticket with delusions of grandeur" as
  the closer was a second metaphor competing with the wallet voice.
- A shorter version ("Payday was 26 hours ago...") — it said the same
  things but the "26 hours" precision felt like a spreadsheet, not a
  wallet talking, and it lost the magician line.

## Implementation

`main.py` is deterministic: it holds one constant line, validates it
(1–200 characters, single line, no leading/trailing whitespace), writes it
to `/output/entry.txt`, and reads the file back to confirm exactly what
was written. No randomness, no input files, no network.
