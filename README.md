# NEXA Week 3 — Task 1

Fellow 2: Elif Naz Topçu. Study and implementation workspace, 25 December 2026.

## Reading notes

- [Prompt engineering best practices](docs/prompting.md)
- [LLM Powered Autonomous Agents](docs/agents-reading.md)
- [Rules of Machine Learning](docs/ml-reading.md)

## Repository work

| Assigned repository | Required work | Evidence |
|---|---|---|
| Microsoft AI Agents for Beginners | Test | [9 passed offline tests and scope](docs/ai-agents-review.md) |
| Microsoft ML for Beginners | Upstream PR | [PR #1152](https://github.com/microsoft/ML-For-Beginners/pull/1152) · [Correction details](docs/ml-pr-review.md) |
| Sebastian Raschka LLMs from Scratch | Original inspired implementation | [Toy next-token model](docs/llm-review.md), [code](bigram.py), [tests](test_bigram.py) |

These are AI-assisted technical study notes, not a claim of personal reading or personal opinions. The author should read the linked sources, review the evidence, and add their own takeaways before submission. Offline tests ran successfully; live agent inference was not tested. Upstream PR #1152 was submitted; review/merge status is not verified.

## Run the original local demonstration

```bash
python bigram.py
python -m unittest -v test_bigram
```

Python standard library only; no API credentials, downloads, or external dependencies.

The separate upstream test scripts require the corresponding sibling checkout at `../task1-ai-agents`; see the review for the exact tested revision and cells.
