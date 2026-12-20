---
name: ew-learn
description: Add one beginner-level concept card to the current EASY-WORK milestone's learning log. Use when a new technology, library, API or idea appears, as "ew-learn SendInput" or "ew-learn what is React". Cards cover what it is, what it does here, how it works in simple terms, and why it was chosen.
---

# Add a concept card

The term is in the user's message.

1. Find the current learning log: the newest `docs/learning/M*.md` whose front matter says `status: draft`. If none exists, tell the user to start a milestone first.
2. If a card with the same id already exists, show it instead of adding a duplicate. If it is a `status: todo` placeholder, fill it.
3. Write the card in the format from `docs/learning/_template.md`. Basic level. Each section under about 80 words. Plain sentences.
   - What is it?
   - What does it do in this project?
   - How does it work? (simple terms, one small example if it helps)
   - Why this and not something else?
   - Where to look (a real path in this repo, or leave the line out if the code does not exist yet)
   - Quick check: two or three plain question and answer pairs
   - Sources: at least one official documentation URL
4. Check every factual claim, and especially versions and API behaviour, against the official documentation. Use the web tools if you have them. If you cannot verify a claim, write "unverified" in the card and tell the user.
5. Run `just learn-check` and fix what it reports.
6. Show the user the finished card in the reply.

Follow `docs/STYLE.md`. No em dashes, no bold labels, no stock phrases.
