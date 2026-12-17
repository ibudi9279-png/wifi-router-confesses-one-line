# Build log

Competition: One Line: Your Wi-Fi Router Finally Confesses ($2.20, top 7 paid).
Gate from kit: UTF-8 text, 1–280 characters, not only whitespace; judge wants
one deadpan sentence, specific absurd grudge, short.

## Candidates drafted (first idea discarded)

1. DISCARDED (stock): tired router clocks out / dies at the finale because of
   "one more episode" — the field's first idea.
2. Throttles the movie to 144p, gives the band to a daughter's secret livestream, refuses to stop.
3. Gave the 5GHz band to a brother-in-law in March for compliments; won't take it back.
4. Promised the sister the good band for 2 a.m. ranked games; unplugging just makes both wait.
5. Sold 11:47 bandwidth to the sister for one compliment in 2021; she tips better.
6. Dad gets 800 Mbps for solitaire and said "let the boy buffer."
7. Mother-in-law gets 700 Mbps for her church livestream; "bless this house" taken as orders.
8. Sister renamed it "Gary" in March; Gary has boundaries, her ranked game first.
9. Told mother the 3:12 a.m. searches, throttled to 2 Mbps for lying about "work," will repeat tonight.
10. WINNER: logged 214 "one more episode" lies, sent them to the sister, she
    replied "cut him off" — so it does. Router acts (logs + informs), exact
    count, family member reacts with an order, retaliatory closing.

Revision after first test: added the exact 11:47 timestamp and "every night"
to the closing so the confession answers why it dies at the worst moment
nightly, and tightened the guard to reject leading/trailing whitespace.

## Tests

- Local runs with `python3 -P -s main.py` to two temp output dirs; outputs
  byte-identical, gate length checked, no trailing newline.
- Negative test: guard rejects blank / multi-line / over-280 text.
