# Prompt engineering best practices

Source: [OpenAI Help Center](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt), reviewed 25 December 2026. This is the selected common reading; confirm it is the mentor's intended version if a different link was assigned.

## Study notes

1. A useful request makes the objective precise, includes relevant context, and describes the expected answer. Ambiguous requirements make assessment hard.
2. Refining a prompt is an iterative process: inspect the first answer, identify a concrete gap, and revise the instruction. The output can be tested against explicit criteria.
3. Specify tone only where the audience or task warrants it; for code and ML, explicit deliverables and checks matter more than a long role description.

Example: Instead of asking for a finance app, specify a single HTML file that imports a fictional transaction CSV, computes income and expenses separately, warns when a category exceeds its budget, and includes test cases.

## Critical discussion

More context can help, but adding unrelated constraints may increase ambiguity or waste tokens. A testable short prompt can outperform a verbose prompt. Task 3's finance artifacts demonstrate why the existence and correctness of the deliverable must be checked separately from fluent explanation.

Personal reflection to complete: Which of these techniques changed your own prompt-writing process? Give one experiment-based example.
