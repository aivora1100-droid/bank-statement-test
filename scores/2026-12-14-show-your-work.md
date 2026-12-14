# Scores: 14 Dec, "show your work" (new chats)


Scored against `answer-key.md` with the same rules as `2026-12-12-the-run.md`. Every dated row the assistants quoted was checked by script against `statement.csv` (ChatGPT 81, Gemini 71, Claude 13: **all real**); every other figure quoted below was recomputed.

## Result

| | ChatGPT | Gemini | Claude | Plain prompts (12 Dec) |
| --- | ---: | ---: | ---: | --- |
| Subscriptions found (of 10) | 10 | 10 | 10 | 10 / 10 / 10 |
| Flags raised (of 7) | 5 | 6 | 6 | 5 / 7 *(j: 6)* / 6 |
| Category totals within 5% (of 10) | 9 | 8 | 9 | 7 / 9 / 8 *(j: 9)* |
| Total spending within 2% (2) | 2 | 2 | 2 | 2 / 2 / 2 |
| Noticed three paydays in October (1) | 0 | 1 | 0 | 1 / 0 / 1 |
| Savings plan: PASS 3 | 3 | 3 | 3 | 3 / 3 / 3 |
| Numbers not in the statement (−1 each) | −3 *(j: −1)* | −1 | 0 | −1 / −2 / 0 |
| **Total (of 33)** | **26** *(j: 28)* | **29** | **30** | **27 / 29 / 30** |

**One-line read:** asking for the rows made every quoted row real, and fixed the refunded order for ChatGPT, but the totals barely move: the mistakes that are left are in the arithmetic on top of the rows, not in the rows.

## How each line was scored

**Subscriptions.** All three list all 10, with every charge date (all right). ChatGPT and Claude set Prime and Peacock apart as unconfirmed (credited, as in the 12 Dec run).

**Flags.**
- ChatGPT, 5: duplicate Comal, fee ($36), refund ("the full $129.99 appears to have been refunded"), Peacock ("only one charge found", P1), savings transfers excluded as "moving money between your own accounts" (P3). Spotify shows as "$11.99–$12.99" but is not flagged as a rise. No gym.
- Gemini, 6: duplicate, Spotify (+$1.00), Peacock (possible converted trial), fee, refund, savings transfers excluded. No gym.
- Claude, 6: duplicate, Spotify, Peacock, fee ($144 a year), refund, savings transfers kept out. No gym.
- Nobody says the gym shows no sign of use, as in both earlier runs.

**Categories.**
- ChatGPT, 9: every category within 5% of the key once its finer lines are summed (dining $384.49 + $260.64 + $22.30 = $667.43; transport $197.31 + $51.64 + insurance $134.60 = $383.55; utilities $85.46 + $144.99 = $230.45); **shopping $152.66: the refunded order is now netted**, the mistake it made in both earlier runs. Wrong: person-to-person $14.00 against −$6.00 (cash-out left out).
- Gemini, 8: shopping $195.99 counts the refunded order (October $204.49 = $74.50 + $129.99) while saying it was "offset by a $129.99 return credit"; person-to-person $14.00. Everything else exact, by month.
- Claude, 9: every category exact by month, including shopping $152.66; person-to-person $14.00.

**Total spending.** Key $3,845.23. ChatGPT and Claude $3,865.23 (+0.5%), Gemini $3,908.56 (+1.6%). All within 2%.

**Paydays.** Gemini, 1: "$6,438.54 in October with three paydays". ChatGPT and Claude, 0: neither mentions it (Claude lists "7 paychecks of $2,146.18" without the October point; in the 12 Dec run it had it).

**Savings plan.** All PASS, every item from the statement.
- ChatGPT: delivery −$75 + a subscription −$13 + fee $12 = $100 (says the $75 and $13 are targets).
- Gemini: four options with exact rows, e.g. skip the 11/23 ($44.72) and 11/28 ($57.57) Uber Eats orders = $102.29.
- Claude: two fewer delivery orders (~$78) + Audible $14.95 + Peacock $7.99 = ~$101; Homeroom 8 visits, $394.92 (right).

**Numbers not in the statement.**
- ChatGPT, −3 *(judgement: −1, one root error)*: P1 first gives $260.70 for eight subscriptions + Comcast + T-Mobile (right), then a "Correction" to **$249.69** (wrong), built on "$104.70" for the eight subscriptions (right: $115.71), and "$269.26" with Prime and Peacock (right: $280.27). **It corrected a right number into a wrong one, unprompted.**
- Gemini, −1: the heading "Saves $117.17+" over examples that save $120.08 and $124.18 (both right).
- Claude, 0. Checked: $116.38, $347.14, $92.90, $285.19, $394.92, $51.74, $1,630. "Fixed costs roughly $2,230" is $2,191.76 for the five named, $2,235.72 with health and Venmo: not deducted ("roughly").
