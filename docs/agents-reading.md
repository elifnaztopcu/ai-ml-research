# LLM Powered Autonomous Agents

Source: [Lilian Weng, 23 June 2023](https://lilianweng.github.io/posts/2023-06-23-agent/), reviewed 25 December 2026.

## Study notes

- Planning: an agent can break a broad task into smaller actions, observe results and revise its plan. A long workflow can still compound errors.
- Memory: the active context carries recent information; a retrieval system can bring relevant past information back into context. Retrieving text does not guarantee it is correct or relevant.
- Tool use: a model can request a program or API action. The application should validate the parameters, execute only permitted tools, and return actual results so the model does not invent them.
- Limits: bounded context, unreliable natural-language interfaces, and brittle long-horizon planning make unrestricted automation risky.

## Practical example

A study assistant can retrieve course slides, select an exercise and call a deterministic calculator. The model proposes actions while the application verifies calculation results and prevents changes to unrelated files.

## Critical discussion

An autonomous agent is not automatically preferable to a deterministic workflow. When the task has a known sequence, explicit rules and a human approval checkpoint can be cheaper and more reliable. Agent behavior should be evaluated on completed objectives, tool use, failures and resource consumption.

Personal reflection to complete: Which tool would you connect to a student assistant, and when would you require user approval?
