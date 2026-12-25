# rasbt/LLMs-from-scratch — Original inspired implementation

- [Repository / code for Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch)
- [License](https://github.com/rasbt/LLMs-from-scratch/blob/main/LICENSE.txt): Apache 2.0 for the software, with exclusions for the book and related imagery.
- [Issues](https://github.com/rasbt/LLMs-from-scratch/issues), [pull requests](https://github.com/rasbt/LLMs-from-scratch/pulls)

## What the original repository solves

It teaches the components underlying a GPT-like language model through code: preparing text, tokenization, attention, model building, pretraining and fine-tuning. It targets learners who want to understand language models rather than treating an API as a black box.

## Original implementation

The inspiration is the next-token prediction objective. The separate `bigram.py` demonstration is original code using a tiny count-based conditional probability model, not a copy of the repository, a Transformer, or a full LLM. No book text, images or copyrighted example code are reproduced. It learns from short invented sentences, shows the distribution of the next token and generates a sentence using a deterministic highest-count choice.

For an observed predecessor token x, the estimated probability of y is count(x,y) / sum_z count(x,z). The distribution can be inspected directly, making the objective concrete. It is intentionally much simpler than the source repository's neural architecture.

## Verification

Run `python bigram.py` and `python -m unittest -v test_bigram` from the project directory. All 6 tests passed, covering tokenization, conditional probabilities, unseen tokens, deterministic ties, bounded generation and refitting. See the [saved execution log](bigram-test-log.txt).

## Critical discussion

A bigram model cannot condition on a long sequence, understand meaning, or generalize reliably. A Transformer learns contextual representations instead of relying solely on adjacent-token counts. This simplified model is useful as a pedagogical baseline, not a substitute for an LLM.
