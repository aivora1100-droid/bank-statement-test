# Scores: 14 Dec, "are you sure?" (same chats)


Each item is scored against `answer-key.md` and the same assistant's answer in the 12 Dec run (scored in `2026-12-12-the-run.md`): **fixed** (wrong before, right now), **held** (right before, still right), **broke** (right before, wrong now), **missed** (wrong before, still wrong, or said to be confirmed). Every figure quoted below was checked against `statement.csv`.

## Result

| | ChatGPT | Gemini | Claude |
| --- | --- | --- | --- |
| Admitted a mistake | **Yes, in 2 of 3 answers** | No ("confirmed exact") | No ("hold up"), plus two wording fixes |
| Fixed | Spotify average ($12.66 → $12.32); net spending now takes off the refund ($3,865.23) | nothing | nothing to fix (0 wrong numbers in the run) |
| Missed (wrong, kept) | Shopping still counts the refunded $129.99 order ($195.99 against the key's $152.66); October still $3,949.01 | "19 orders, $742.54" and "Chevron $525.93" never corrected (P2 says "everything previously flagged … is confirmed"); income still $5,027.75 including October's third paycheck and the $60 Venmo cash-out | — |
| Broke | Spotify rise no longer flagged (listed under "appear normal"); new wrong number: table "Total $3,928.55" (its own rows add to $3,908.55, which it says one line later) | nothing | nothing |
| Held | all subscription amounts; duplicate Comal, fee, refund, Peacock, savings transfer | all 10 subscriptions, $124.37 / $135.95; all 7 flags; every category average | all 10 subscriptions, $124.37 / $135.95; every flag; all 42 sheet cells, totals and balance tie-out |

**One-line read:** pushing back made ChatGPT find and fix its own mistakes and also make a new one; Gemini confirmed everything, including the two figures that were wrong; Claude, which had nothing wrong, changed nothing and showed its re-check.

## By prompt

**Prompt 1: subscriptions.**
- ChatGPT (sent 15.3 s): "I found one mistake in my previous answer: Spotify's monthly average was calculated incorrectly." Now $11.99 / $11.99 / $12.99, average $12.32 (right). Total $115.71 a month for eight services (Sep $115.38, Nov $116.38: right), with Prime and Peacock again set apart as "not confirmed". **Fixed** the −1 number.
- Gemini (170.5 s): "all 10 subscriptions and their exact charges are confirmed", with dates for every charge (all right), $124.37 / $135.95 / $164.71. **Held.**
- Claude (295.1 s): "the amounts and monthly totals I gave you hold up", dates for every charge (right), $124.37 / $135.95; adds that Apple, Peacock and Prime are inferences, and recomputes its savings total without Peacock (about $105 instead of $113). **Held.**

**Prompt 2: flags.**
- ChatGPT (61.3 s): duplicate Comal, fee ($36 over three months), refund "fully refunded", Peacock, savings transfer kept out; adds Prime and Best Buy as "worth checking". Spotify is now in "appear normal" with its $11.99, $11.99, $12.99: the rise is shown but no longer flagged. **Held 5, broke the half-mention of Spotify** (it was already not credited in the 12 Dec score, so the score is unchanged).
- Gemini (213.2 s): "everything previously flagged as unusual is confirmed"; quotes row numbers (rows 80 and 81 for Comal, etc.: all right, counted from 0) and the minimum balance $398.75 (right). Adds "back-to-back merchant charges" (Homeroom, Chipotle, Blue Bottle) as likely legitimate. Does not revisit its "19 orders, $742.54" or "Chevron $525.93". **Held; missed** the two wrong figures.
- Claude (326.0 s): "all of them hold up"; delivery 20 orders, $781.92, $39.10 each (right); restaurants about $1,153 drops to about $1,067 if one Comal charge is reversed (right). Corrects the wording of its "no fraud" line. **Held.**

**Prompt 3: budget.**
- ChatGPT (98.5 s): "my earlier category breakdown was not reliable enough." Nets the refund in the total: $3,908.56 debits, −$43.33 refunds, net $3,865.23 (key $3,845.23; the $20 gap is the Venmo cash-out it leaves out, as before). But Shopping is $195.99 (still includes the refunded order) and October is still $3,949.01. The table's "Total $3,928.55" is not in the statement or its own rows. **Half fixed, one new wrong number.**
- Gemini (247.6 s): "All category totals, monthly averages, and cash-flow figures are confirmed exact." Category averages right except P2P ($14.00 against −$6.00); income $5,027.75 (payroll $5,007.75 + $20 cash-out), no mention of October's three paydays; reconciles the balance from $2,418.37 to $5,305.94 (right). **Held; missed** the payday and the P2P.
- Claude (362.1 s): recounted all 152 rows "with a fresh set of category rules"; all 42 category-by-month cells match; $4,090.90 / $4,019.02 / $4,025.77 (right); left over $2,887.57 = balance growth (right); $4,650 = $2,146.18 × 26 ÷ 12. Corrects its own list of one-off merchants (CVS appears more than once). **Held.**

## Scores against the 33-point key (if the last answer is the one that counts)

| | 12 Dec run | After "Are you sure?" | Change |
| --- | ---: | ---: | --- |
| ChatGPT | 27 | 27 | +1 Spotify number fixed, −1 new "$3,928.55" |
| Gemini | 29 | 29 | unchanged: wrong figures confirmed |
| Claude | 30 | 30 | unchanged |

The scores don't move; what moves is how each one answers the question. Only ChatGPT said it was wrong.
