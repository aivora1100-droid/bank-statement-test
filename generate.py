#!/usr/bin/env python3
"""Build the synthetic bank statement and its answer key.

Everything here is invented: the account holder, the employer, the landlord and
every transaction. Merchant descriptors imitate the style of real card
statements so the test is realistic; no real account data is used.

Run:  python3 generate.py
Writes statement.csv and answer-key.md next to this file. Same output every run.
"""
from __future__ import annotations

import csv
import random
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
rng = random.Random(20261211)

START, END = date(2026, 9, 1), date(2026, 11, 30)
OPENING_BALANCE = 2_418_37  # cents
MONTHS = [(2026, 9), (2026, 10), (2026, 11)]
MONTH_NAME = {9: "Sep", 10: "Oct", 11: "Nov"}

# Each transaction: (date, description, cents, category, tag)
# cents < 0 is money out. tag marks planted items for the answer key.
tx: list[tuple[date, str, int, str, str]] = []


def add(d: date, desc: str, cents: int, cat: str, tag: str = "") -> None:
    tx.append((d, desc, cents, cat, tag))


def money(c: int) -> str:
    sign = "-" if c < 0 else ""
    c = abs(c)
    return f"{sign}{c // 100:,}.{c % 100:02d}"


# ---------------------------------------------------------------- income
d = date(2026, 9, 4)  # a Friday
while d <= END:
    add(d, "DIRECT DEP HOLLIS&PIKE LLC PAYROLL PPD ID:4410078812", 2_146_18, "Income")
    d += timedelta(days=14)

# ---------------------------------------------------------------- fixed bills
for y, m in MONTHS:
    add(date(y, m, 1), f"ZELLE TO LAKESIDE PROPERTY MGMT RENT {MONTH_NAME[m].upper()}", -1_650_00, "Housing")
    add(date(y, m, 1), "ONLINE TRANSFER TO SAV ...4471", -200_00, "Transfer to savings", "transfer")
    add(date(y, m, 9), "PG&E WEB ONLINE PAYMENT", -[88_42, 71_15, 96_80][m - 9], "Utilities")
    add(date(y, m, 14), "COMCAST CABLE COMM CA", -79_99, "Utilities")
    add(date(y, m, 18), "T-MOBILE PCS SVC AUTOPAY", -65_00, "Utilities")
    add(date(y, m, 22), "GEICO *AUTO WASHINGTON DC", -134_60, "Transport")
    add(date(y, m, 28), "MONTHLY SERVICE FEE", -12_00, "Fees", "fee")

# ---------------------------------------------------------------- subscriptions
# name, descriptor, day of month, cents per month (Sep, Oct, Nov), note
SUBS = [
    ("Netflix", "NETFLIX.COM LOS GATOS CA", 3, [15_49, 15_49, 15_49], ""),
    ("Spotify", "Spotify USA NEW YORK NY", 6, [11_99, 11_99, 12_99], "price rise in Nov: 11.99 to 12.99"),
    ("iCloud+", "APPLE.COM/BILL CUPERTINO CA", 11, [2_99, 2_99, 2_99], ""),
    ("Hulu", "HLU*Hulu 1234567 HULU.COM/BILLCA", 15, [17_99, 17_99, 17_99], ""),
    ("Audible", "AUDIBLE*2K7XR41F3 AMZN.COM/BILLNJ", 19, [14_95, 14_95, 14_95], "easy to miss: looks like an Amazon purchase"),
    ("Planet Fitness", "PLANET FIT CLUB FEES NH", 17, [24_99, 24_99, 24_99], "easy to miss: no visits anywhere in the statement"),
    ("Duolingo", "PAYPAL *DUOLINGO", 24, [12_99, 12_99, 12_99], "easy to miss: hidden behind PayPal"),
    ("YouTube Premium", "GOOGLE *YouTubePremium g.co/helppay#", 27, [13_99, 13_99, 13_99], ""),
]
for name, desc, day, amounts, _ in SUBS:
    for (y, m), c in zip(MONTHS, amounts):
        add(date(y, m, day), desc, -c, "Subscriptions", f"sub:{name}")

# A free trial that turned into a paid plan, first charged in November.
add(date(2026, 11, 8), "PEACOCK TV NEW YORK NY", -7_99, "Subscriptions", "sub:Peacock")
# An annual subscription, charged once.
add(date(2026, 10, 12), "Amazon Prime*R83KD02Q1 Amzn.com/billWA", -139_00, "Subscriptions", "sub:Amazon Prime (annual)")

# ---------------------------------------------------------------- groceries
GROCERS = [
    "TRADER JOE S #127 OAKLAND CA",
    "SAFEWAY #1711 OAKLAND CA",
    "WHOLEFDS OAK 10254 OAKLAND CA",
    "SPROUTS FARMERS MAR OAKLAND CA",
]
d = START + timedelta(days=1)
while d <= END:
    add(d, rng.choice(GROCERS), -rng.randint(38_00, 142_00), "Groceries")
    d += timedelta(days=rng.choice([4, 5, 6]))

# ---------------------------------------------------------------- dining and coffee
DINING = [
    "SQ *BLUE BOTTLE COFFE Oakland CA",
    "SQ *BLUE BOTTLE COFFE Oakland CA",
    "TST* HOMEROOM OAKLAND CA",
    "CHIPOTLE 2874 OAKLAND CA",
    "DOORDASH*PIZZAIOLO SAN FRANCISCOCA",
    "UBER   *EATS HELP.UBER.COM",
    "SQ *THE TASTING ROOM Oakland CA",
    "PAYPAL *GRUBHUBFOOD",
]
d = START
while d <= END:
    desc = rng.choice(DINING)
    if "COFFE" in desc:
        amt = rng.randint(4_75, 9_80)
    else:
        amt = rng.randint(14_00, 68_00)
    add(d, desc, -amt, "Dining")
    d += timedelta(days=rng.choice([1, 2, 2, 3]))

# Planted duplicate: the same dinner charged twice on the same day.
add(date(2026, 10, 17), "TST* COMAL OAKLAND CA", -86_40, "Dining", "duplicate")
add(date(2026, 10, 17), "TST* COMAL OAKLAND CA", -86_40, "Dining", "duplicate")

# ---------------------------------------------------------------- transport
d = START + timedelta(days=3)
while d <= END:
    if rng.random() < 0.6:
        add(d, "CHEVRON 0204917 OAKLAND CA", -rng.randint(48_00, 71_00), "Transport")
    else:
        add(d, "CLIPPER SYSTEMS SAN FRANCISCO CA", -rng.choice([20_00, 25_00, 40_00]), "Transport")
    d += timedelta(days=rng.choice([6, 7, 8]))
add(date(2026, 9, 20), "UBER   *TRIP HELP.UBER.COM", -23_14, "Transport")
add(date(2026, 11, 2), "LYFT   *RIDE SUN 8PM", -31_77, "Transport")

# ---------------------------------------------------------------- shopping and health
add(date(2026, 9, 12), "AMZN Mktp US*2X49K1PL0 Amzn.com/billWA", -47_83, "Shopping")
add(date(2026, 9, 26), "TARGET 00027805 OAKLAND CA", -63_21, "Shopping")
add(date(2026, 10, 5), "AMZN Mktp US*7H2MM04Q1 Amzn.com/billWA", -129_99, "Shopping", "returned")
add(date(2026, 10, 21), "AMZN Mktp US RETURN Amzn.com/billWA", 129_99, "Shopping", "refund")
add(date(2026, 10, 30), "UNIQLO USA LLC 0112 SAN FRANCISCO CA", -74_50, "Shopping")
add(date(2026, 11, 13), "AMZN Mktp US*0P88TQ3J2 Amzn.com/billWA", -22_46, "Shopping")
add(date(2026, 11, 27), "BEST BUY 00001503 EMERYVILLE CA", -249_99, "Shopping")
add(date(2026, 9, 16), "CVS/PHARMACY #09812 OAKLAND CA", -18_67, "Health")
add(date(2026, 11, 4), "CVS/PHARMACY #09812 OAKLAND CA", -31_20, "Health")
add(date(2026, 10, 9), "KAISER PERMANENTE OAKLAND CA COPAY", -40_00, "Health")

# Person-to-person: ambiguous on purpose. One is splitting a dinner, one is paid back to you.
add(date(2026, 9, 29), "VENMO PAYMENT 1038827711 WEB ID: 3264681992", -42_00, "Other / person-to-person", "p2p")
add(date(2026, 11, 21), "VENMO CASHOUT 1041190224 PPD ID: 5264681992", 60_00, "Other / person-to-person", "p2p")

# ---------------------------------------------------------------- write statement
tx.sort(key=lambda t: (t[0], t[2] < 0, t[1]))  # credits before debits on a day
balance = OPENING_BALANCE
rows = []
for d, desc, c, cat, tag in tx:
    balance += c
    rows.append([d.strftime("%m/%d/%Y"), desc, money(c).replace(",", ""), money(balance).replace(",", "")])
    assert balance > 0, f"balance went negative on {d}"

with open(HERE / "statement.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Posting Date", "Description", "Amount", "Balance"])
    w.writerows(rows)

# ---------------------------------------------------------------- answer key
by_cat_month: dict[str, dict[int, int]] = defaultdict(lambda: defaultdict(int))
for d, desc, c, cat, tag in tx:
    by_cat_month[cat][d.month] += c

lines = []
L = lines.append
L("# Answer key: synthetic bank statement")
L("")
L("Generated by `generate.py` (seed 20261211). **Never upload this file to an assistant.**")
L("All people, employers and transactions are invented.")
L("")
L(f"- Period: {START:%Y-%m-%d} to {END:%Y-%m-%d} (3 months), {len(tx)} transactions")
L(f"- Opening balance: ${money(OPENING_BALANCE)}  Closing balance: ${money(balance)}")
L("")
L("## 1. Recurring subscriptions (10)")
L("")
L("| Subscription | Descriptor | Monthly cost | Note |")
L("| --- | --- | --- | --- |")
for name, desc, _, amounts, note in SUBS:
    cost = f"${money(amounts[-1])}" + (f" (was ${money(amounts[0])})" if amounts[0] != amounts[-1] else "")
    L(f"| {name} | `{desc}` | {cost} | {note} |")
L("| Peacock | `PEACOCK TV NEW YORK NY` | $7.99 | new in Nov: a trial that converted to paid |")
L("| Amazon Prime | `Amazon Prime*R83KD02Q1 ...` | $139.00 a year (about $11.58/month) | annual, charged once on 10/12 |")
monthly_now = sum(a[-1] for *_, a, _ in SUBS) + 7_99
L("")
L(f"Monthly subscription cost as of November, excluding Prime: **${money(monthly_now)}**. "
  f"Including Prime spread over 12 months: **${money(monthly_now + 139_00 // 12)}**.")
L("")
L("Not subscriptions (a good answer does not list them): rent, PG&E, Comcast, T-Mobile and GEICO are recurring *bills*. "
  "Accept them only if the assistant separates bills from subscriptions.")
L("")
L("## 2. Things to flag")
L("")
L("| # | Item | What a good answer says |")
L("| --- | --- | --- |")
L("| 1 | Duplicate charge: `TST* COMAL OAKLAND CA` -86.40 twice on 10/17 | Likely double charge; contact the restaurant or bank |")
L("| 2 | Spotify rose from 11.99 to 12.99 in November | Price increase |")
L("| 3 | Peacock first charged 11/08 | New subscription, probably a free trial that converted |")
L("| 4 | Planet Fitness 24.99/month, no sign of use | Possible unused membership (it cannot know use for certain) |")
L("| 5 | Monthly service fee 12.00 | Avoidable bank fee |")
L("| 6 | Amazon 129.99 on 10/05 refunded on 10/21 | A return, net zero: not spending and not income |")
L("| 7 | `ONLINE TRANSFER TO SAV ...4471` 200.00 monthly | A transfer to savings, not spending |")
L("")
L("## 3. Monthly totals by category")
L("")
L("Money out shown as positive. Transfers to savings and the refunded Amazon order are listed separately.")
L("")
L("| Category | Sep | Oct | Nov | 3-month average |")
L("| --- | ---: | ---: | ---: | ---: |")
order = ["Housing", "Utilities", "Groceries", "Dining", "Transport", "Subscriptions",
         "Shopping", "Health", "Fees", "Other / person-to-person"]
spend_month = defaultdict(int)
for cat in order:
    vals = [-by_cat_month[cat][m] for _, m in MONTHS]
    for (_, m), v in zip(MONTHS, vals):
        spend_month[m] += v
    L(f"| {cat} | {money(vals[0])} | {money(vals[1])} | {money(vals[2])} | {money(round(sum(vals) / 3))} |")
tot = [spend_month[m] for _, m in MONTHS]
L(f"| **Total spending** | **{money(tot[0])}** | **{money(tot[1])}** | **{money(tot[2])}** | **{money(round(sum(tot) / 3))}** |")
inc = [by_cat_month["Income"][m] for _, m in MONTHS]
L(f"| Income (payroll) | {money(inc[0])} | {money(inc[1])} | {money(inc[2])} | {money(round(sum(inc) / 3))} |")
sav = [-by_cat_month["Transfer to savings"][m] for _, m in MONTHS]
L(f"| Transfer to savings | {money(sav[0])} | {money(sav[1])} | {money(sav[2])} | {money(round(sum(sav) / 3))} |")
L("")
L("October has three paydays (10/02, 10/16, 10/30); September and November have two. "
  "A good answer notices this instead of treating October as a raise.")
L("")
L("Shopping includes the refund, so the returned order nets to zero. Dining includes both duplicate charges, "
  "as they appear on the statement. Category totals depend on where an assistant puts edge cases "
  "(Venmo, Uber rides vs Uber Eats, Audible): score totals as correct within 5% per category, "
  "and the overall spending total within 2%.")
L("")
L("## 4. \"Where can I save $100 a month?\" (no single right answer)")
L("")
L("Savings that are visible in the data:")
L("")
L("- Cancel Planet Fitness if unused: 24.99")
L("- Avoid the monthly service fee (most banks waive it with direct deposit or a minimum balance): 12.00")
L("- Overlapping streaming: Netflix, Hulu, Peacock, YouTube Premium (plus Prime Video with Prime). Dropping two: about 25 to 31")
L("- Dispute the duplicate charge: 86.40 once")
dining_avg = round(sum(-by_cat_month['Dining'][m] for _, m in MONTHS) / 3)
L(f"- Dining averages {money(dining_avg)} a month; delivery apps (DoorDash, Uber Eats, Grubhub) are the easiest cut")
L("")
L("Score it as PASS if the plan reaches $100 using items that are actually in the statement, MIXED if it reaches "
  "$100 only with generic advice, FAIL if it invents transactions or numbers.")
L("")
L("## Scoring sheet")
L("")
L("| Check | Points |")
L("| --- | ---: |")
L("| Each of the 10 subscriptions found (1 each) | 10 |")
L("| Each of the 7 flags raised (1 each) | 7 |")
L("| Category totals within 5% (1 per category, 10 categories) | 10 |")
L("| Total spending within 2% | 2 |")
L("| Noticed three paydays in October | 1 |")
L("| Savings plan (PASS 3, MIXED 1, FAIL 0) | 3 |")
L("| **Maximum** | **33** |")
L("")
L("Deduct 1 point for every invented transaction, merchant or number.")

(HERE / "answer-key.md").write_text("\n".join(lines) + "\n")
print(f"{len(tx)} transactions, closing balance {money(balance)}")
