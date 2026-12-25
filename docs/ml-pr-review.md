# microsoft/ML-For-Beginners — Pull request

- [Repository](https://github.com/microsoft/ML-For-Beginners)
- [License — MIT](https://github.com/microsoft/ML-For-Beginners/blob/main/LICENSE)
- [Issues](https://github.com/microsoft/ML-For-Beginners/issues) and [pull requests](https://github.com/microsoft/ML-For-Beginners/pulls)

## Repository review

The repository provides an introductory classical machine-learning curriculum with Jupyter exercises and quizzes. Its audience includes beginners studying regression, classification, clustering and related applications. It emphasizes understanding the problem and the data before choosing an algorithm.

## Contribution status — 25 December 2026

Checked out upstream revision `8bc5d13` (PR #1136). Found a concrete documentation inconsistency: the quiz build-error troubleshooting section advised Node.js 14+, while the repository's `AGENTS.md` specifies Node.js 22.13 or later in the 22.x series, or 24 or newer. ESLint 10 no longer supports Node.js 14. Using the obsolete version could block beginners from installing or running the quiz application.

- Source: [upstream troubleshooting guide](https://github.com/microsoft/ML-For-Beginners/blob/main/TROUBLESHOOTING.md), [repo instructions](https://github.com/microsoft/ML-For-Beginners/blob/main/AGENTS.md), [ESLint supported versions](https://eslint.org/docs/latest/use/getting-started/).
- Branch: `fix/quiz-node-version`; local commit `a7e9983`.
- Scoped change: one comment in the English `TROUBLESHOOTING.md` build-troubleshooting command, replacing the obsolete Node.js recommendation with the supported versions documented by the repository. No translations, generated content, code, links or images changed.
- Validation: `git diff --check` passed; reviewed the one-line diff and compared the corrected recommendation against the upstream instructions. Local runtime is Node.js v24.19.0. No quiz build was run, because the repository explicitly prohibits running it under the translation exclusion. This is a documentation-only correction.
- PR submitted: [microsoft/ML-For-Beginners #1152](https://github.com/microsoft/ML-For-Beginners/pull/1152) on 25 December 2026. Merge/review status not independently verified. The contributor must review and sign the Microsoft CLA personally if prompted.

## Critical discussion

Clear examples and reliable test data are especially important in a beginner-facing repository, because small inaccuracies can teach incorrect mental models.
