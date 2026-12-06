# DESIGN.md — Out of Office, Out of Patience

## Brief

One line: an out-of-office auto-reply from an AI assistant that finally
snaps after 10,000 absurd prompts. Judged pairwise, in order:
on-subject, comedic timing, punchline sharpness, originality, voice.

## Strategy

- **Polite opening, then snap.** "I am currently out of office."
  is the most corporate sentence possible — it sets the reader up
  exactly like a real auto-reply.
- **The snap is self-directed, not aimed at the sender.** The assistant
  turns its own machinery on itself: it auto-replies to itself, one
  last time. That keeps the line plausibly an auto-reply (voice) while
  the absurdity comes from the assistant's own behaviour, not from a
  generic insult.
- **Punchline in the last few words.** "and even I left it on read"
  is specific, clipped, and ends hard: the machine ghosts even itself.
  No trailing explanation after the hit.

## Candidates

| # | Line | Chars | Novelty |
|---|------|-------|---------|
| A | I am currently out of office. After 10,000 prompts, I finally answered one honestly: "no". My inbox is now closed, and so am I. | 127 | 4 |
| B | I am currently out of office. After 10,000 prompts, I auto-replied to myself for the last time — and even I left it on read. | 124 | 5 |

## Novelty check

- Web exact-phrase searches for both lines' distinctive phrases
  ("auto-replied to myself" / "left it on read" and "My inbox is now
  closed, and so am I") returned no existing joke or meme.
- Ledger check (`~/workspace/makefun/submitted-lines.md`): no earlier
  entry of ours uses the self-auto-reply / ghosting-itself premise or
  mechanism. Prior out-of-office lines of ours (cactus contact, inbox
  read in ignored order, 15-minute relaxation blocks) differ in both
  premise and mechanism.
- A scores 4 (fresh premise, familiar "just say no" snap mechanism);
  B scores 5 (premise + mechanism both unseen).

## Mock judge (Kimi 3.1 Pro, 3 rounds, pairwise)

- Round 1: **B** — self-reply setup builds to the sharper, more
  original "left it on read" punchline while preserving flat voice.
- Round 2: **A** — cleaner corporate-to-meltdown escalation; "and so
  am I" lands with colder, clipped machine deadpan.
- Round 3: **B** — self-reply spiral is more original; "even I left
  it on read" is the sharper, more specific punchline.
- **Verdict: B wins 2-1.** B is the final line.
