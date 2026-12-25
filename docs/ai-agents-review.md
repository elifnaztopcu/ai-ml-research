# microsoft/ai-agents-for-beginners — Test

- [Repository](https://github.com/microsoft/ai-agents-for-beginners)
- [Setup guide](https://github.com/microsoft/ai-agents-for-beginners/blob/main/00-course-setup/README.md)
- [Local agent lesson](https://github.com/microsoft/ai-agents-for-beginners/blob/main/17-creating-local-ai-agents/README.md)
- [License](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE)
- [Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) and [pull requests](https://github.com/microsoft/ai-agents-for-beginners/pulls)

## Repository review

An educational repository organized into lessons and code samples. It covers planning, tool calling, retrieval, memory, evaluation, and deployment. The intended audience is learners building their first LLM agents. Cloud notebooks commonly require configuration and a model endpoint; the local-agent lab uses a workstation-hosted model.

## Test results — 25 December 2026

Actual upstream checkout: `f0de570` (merge of PR #820). Python 3.14.6. The `LICENSE` is MIT. The selected notebook is [Lesson 17: Local Agent](https://github.com/microsoft/ai-agents-for-beginners/blob/main/17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb).

1. Executed the original notebook's cells 7 and 8 in an isolated temporary directory, using its generated sample project. The genuine functions listed `auth.py` and `utils.py`, read the utility file, reported 8 lines, 2 functions and 1 TODO for `auth.py`, handled a missing file and rejected access to a synthetic file outside the sample project. **5/5 tests passed.** [Test code](../test_local_agent_tools.py) / [execution log](agent-local-tools-test-log.txt).
2. Executed the repository's actual `course_auth.py` configuration and authentication preflight with mocked Azure and dotenv dependencies. Tested missing configuration, invalid endpoint, expected token audience and authentication failure. **4/4 offline tests passed.** The token success line in the log refers to the mock, not a real token. [Test code](../test_course_preflight.py) / [execution log](agent-preflight-test-log.txt).

The complete notebook's LLM inference and Chroma retrieval were not executed; Foundry Local/Qwen and Azure dependencies were not installed. The test deliberately covers local tool behavior and configuration validation, not end-to-end agent performance.

## Discussion

The lesson architecture separates agent reasoning from tool execution and makes it possible to inspect the actual output of a tool. A production version would also need permission boundaries, argument validation and failure handling.
