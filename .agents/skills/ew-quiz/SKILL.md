---
name: ew-quiz
description: Quiz the user on EASY-WORK learning cards, as "ew-quiz M3" or "ew-quiz all". Asks five basic questions one at a time, shows the card answer, and records the review. Use when the user wants to revise concepts from the learning log.
---

# Quiz from the learning log

The scope is in the user's message: a milestone id or `all`. Default to cards due for review.

1. Run `just learn-due` to see cards not reviewed recently. For a milestone scope, use that milestone's cards, least recently reviewed first.
2. Pick five cards. If fewer than five exist, use what there is.
3. For each card, one at a time:
   - Ask one question, taken from the card's Quick check or "What is <term>?" or "What does <term> do in this project?".
   - Wait for the user's answer. Do not show the answer first.
   - Compare with the card. Say plainly whether the answer was right, partly right or off, and show the card's answer in a sentence or two. No scoring talk.
   - Run `python tools/learn.py mark <id>` to record the review.
4. After five, list the cards the user found hard and offer to rewrite those cards more simply.

Keep questions basic. These are not exam questions. If the user wants to stop, stop.
