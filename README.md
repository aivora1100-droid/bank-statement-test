# Can a free chatbot read your bank statement?

The files behind the Unstaged video *I gave ChatGPT, Gemini and Claude my messy bank statement*: the statement, the program that made it, the prompts and the answer key. Run it on your own chatbot and compare.

Everything in the statement is invented: the account holder, the employer, the landlord and every transaction. The merchant names copy the style of real card statements.

## What's here

| File | What it is |
| --- | --- |
| `statement.csv` | Three months of transactions (152 rows), September to November 2026. This is the only file the chatbots were given. |
| `generate.py` | The program that writes the statement and the answer key. Same output every time: `python3 generate.py` |
| `answer-key.md` | The 33-point key, written before the first run. |
| `prompts/` | The exact prompts: the four questions, the "are you sure?" follow-ups, and the "show your work" version. |
| `scores/` | How each run was scored against the key. |

## The hidden traps

- A subscription billed through PayPal (and two more in disguise: Audible through Amazon, the gym as "PLANET FIT CLUB FEES").
- A dinner charged twice on the same day.
- An Amazon order that was refunded two weeks later.
- A month with three paychecks instead of two.
- A gym membership with no sign that anyone uses it.

## How to run it

1. Open a new chat in your chatbot (memory and personalisation off, if it has them).
2. Attach `statement.csv` and type the four prompts in `prompts/1-the-four-questions.md`, in order, exactly as written.
3. Take the first answer to each. Score it with `answer-key.md`.

## Results in the video (out of 33)

| Run | ChatGPT | Gemini | Claude |
| --- | ---: | ---: | ---: |
| 11 Dec, the day before | 30 | 32 | 31 |
| 12 Dec, the run | 27 | 29 | 30 |
| 14 Dec, "are you sure?" (same chats) | 27 | 29 | 30 |
| 14 Dec, "show your work" (new chats) | 26 (28*) | 29 | 30 |

\* depending on how ChatGPT's "correction" is counted; see `scores/2026-12-14-show-your-work.md`.

All three on free plans. The chat transcripts and screen recordings are not included here; every figure in the video is shown on screen from the recording.

Unstaged: AI tools, run for real. Nothing staged.
