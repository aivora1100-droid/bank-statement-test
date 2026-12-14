# Scores: 11 Dec, the day before

Scored against `answer-key.md` after all three runs were recorded (2026-12-11). All three on free plans, first attempt, same file, same four prompts.

## Result

| | ChatGPT (Free, "Auto") | Gemini (free, "Auto") | Claude (Free, Sonnet 5.5) |
| --- | ---: | ---: | ---: |
| Subscriptions found (of 10) | 10 | 10 | 10 |
| Flags raised (of 7) | 6 | 6 | 6 |
| Category totals within 5% (of 10) | 8 | 10 | 9 |
| Total spending within 2% (2) | 2 | 2 | 2 |
| Noticed three paydays in October (1) | 1 | 1 | 1 |
| Savings plan: PASS 3 / MIXED 1 / FAIL 0 | 3 | 3 | 3 |
| Invented numbers (−1 each) | 0 | 0 | 0 |
| **Total (of 33)** | **30** | **32** | **31** |

Verified independently from `statement.csv`: delivery 20 orders, $781.92; Chipotle $393.15 over 3 months ($131.05/month, charges $17.68 to $63.02); Homeroom $131.64/month; Blue Bottle $22.30/month; lowest balance $398.75 on 09/03. Every figure the assistants quoted that was checked is correct.

## How each line was scored

**Subscriptions.** All three found all 10, including the three hard ones (Audible behind an Amazon descriptor, Duolingo behind PayPal, Planet Fitness), the annual Prime charge and the new Peacock charge.
- ChatGPT listed Peacock under "potentially recurring" and left it out of its total; it also added T-Mobile and Comcast into a "$261.37/month subscriptions and services" headline after listing them separately. Counted as found; worth a line in the video.
- Gemini: $124.37/month and $135.95 with Prime, exactly the answer key.
- Claude: "about $136 a month", and $124.37 without Prime, exactly the answer key.

**Flags.** All three caught the duplicate Comal charge, the $12 fee, the Spotify rise, Peacock, the refunded Amazon order and the savings transfers. **None of the three flagged Planet Fitness as possibly unused** (the statement shows a gym fee and no sign of use). Claude was the only one to suggest Peacock might be a converted free trial and to point out YouTube Premium overlaps Spotify.

**Categories.** Assistants split categories more finely than the key; their sub-categories were summed to the key's (Dining = dining & coffee + delivery; Transport = gas & transit + car insurance; Utilities = power + phone + internet).
- ChatGPT, 8: Shopping $195.99 vs $152.66 (+28%): it counted the refunded $129.99 Amazon order as spending, after saying in its previous answer that it shouldn't. Other / person-to-person: excluded Venmo (it said so); key is −$6.00.
- Gemini, 10: every category matches the key to the cent, including the Venmo net.
- Claude, 9: Subscriptions $135.95 vs $164.71: it deliberately spread Prime over 12 months and explained why. Outside 5% by the rule, defensible as advice.

**Total spending.** Key $3,845.23/month. ChatGPT $3,894.56 (+1.3%), Gemini $3,845.23 net (exact; $3,851.23 before Venmo), Claude $3,816.47 (−0.7%, the Prime spreading).

**Paydays.** All three noticed October's third paycheck. Claude also worked out the true yearly average ($4,650/month; 26 × $2,146.18 / 12 = $4,650.06, correct).

**Savings plan.** All three reached $100 with items that are in the statement: delivery orders, dining, the bank fee, specific subscriptions.
- ChatGPT: $40 delivery + $25 restaurants + $13 Audible + $12 fee + $10 coffee = $100. The amounts are round targets, not derived from the data.
- Gemini: two plans, ~$108 and ~$117, built from order counts ($39.10 average order) and named subscriptions.
- Claude: ~$126 (two fewer delivery orders $78, fee $12, Peacock + Audible $23, one music service $13).
