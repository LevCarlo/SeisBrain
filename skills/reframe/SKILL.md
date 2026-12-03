---
name: reframe
description: Teach expert terminology for what the user is building or researching, borrow framing from neighboring fields that solved the same problem, verify every cited project or paper link, and rewrite the user's description using those terms. Use when the user invokes /reframe, asks to name or frame a vague problem, or wants expert vocabulary before designing or searching.
---
# Reframe

Translate a plain-language problem or idea into precise domain terminology, cross-field analogies, and a sharper problem statement grounded in verified references.

## When to Use

- The user invokes `/reframe` or asks to find the right expert terms for a problem.
- The user has an intuitive description, code, or notes but does not know the standard literature or engineering names for it.
- Starting exploration in an unfamiliar or cross-disciplinary area before designing an implementation.

## Steps

1. Start from the user's own files, code, and exact description rather than a loose summary.
2. Check for problem ambiguity. If the description could name more than one distinct problem, list the 2 or 3 candidate problems first, each with its canonical term and the concrete sign that tells them apart. Pick the likeliest one, explain why, and proceed with it.
3. Provide 8 to 12 expert terms ranked by how much each term would change what gets built or how the problem is solved. For each term, include:

   - The exact term and its meaning in one plain sentence.
   - Which part of the user's description it names.
   - One real project, paper, or system that uses the term that way, with a verified link.
   - What knowing this term lets the user ask an agent or search for.

4. Borrow from 2 or 3 neighboring fields that solved the same shape of problem under different names. For each field, state what carries over, where the analogy breaks down, and which terms are worth bringing back.
5. Call out important concerns the user did not mention but should care about.
6. Rewrite the user's original description using the new, precise vocabulary.

## Gotchas

- Open and verify every link you cite to confirm the project or paper actually uses the term in that sense. Cut any citation you cannot confirm.
- Do not pad the list with generic buzzwords. Every term must materially sharpen architecture, algorithm choice, or literature search.
- Do not modify files or start implementing the solution unless the user asks in a follow-up.
