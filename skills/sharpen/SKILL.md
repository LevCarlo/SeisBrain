---
name: sharpen
description: Make a task or research prompt deeper rather than broader before executing it, then return a rewritten prompt without modifying files or starting the task. Use when the user invokes /sharpen, wants to sharpen or tighten a prompt, or wants expert inputs, methods, and objective acceptance checks before starting work.
---
# Sharpen

Upgrade a rough task description into a deeper, verifiable prompt before any code is written or files are changed.

## When to Use

- The user invokes `/sharpen` or asks to refine a prompt before starting a non-trivial task, experiment, or benchmark.
- The direction is already chosen, and the user wants higher rigor without expanding scope.

## Steps

1. Keep the scope fixed: aim for a deeper version of the task, not a bigger one.
2. Before rewriting the prompt, answer four concrete questions:

   - What would a top professional in this field do here that the user did not ask for?
   - What is the rawest primary material they would start from instead of already-digested summaries?
   - Which specific methods, diagnostics, or tools would they use?
   - What outside check, other than the user or the agent's own opinion, would prove the result is right?

3. Rewrite the user's prompt so it asks for those exact elements cleanly and concisely.
4. In the rewritten prompt, instruct the executing agent to prototype or test any choice that an experiment can settle and recommend an option based on observed evidence, while leaving product, scientific convention, or preference choices for the user to decide.

## Gotchas

- Do not execute the task or edit repository files during `/sharpen`. Output the analysis and rewritten prompt so the user can review and confirm first.
- Avoid turning a simple, well-bounded request into an over-engineered multi-phase plan.
