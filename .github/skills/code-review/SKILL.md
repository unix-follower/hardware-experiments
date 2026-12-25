---
name: code-review
description: Make code review before or after Git commit has happened.
allowed-tools: shell
---

Use Git branch that is currently active.

Pay attention to:

1. Code style.
2. Find bugs (security, code smells, logic errors, etc).
3. Give performance summary, in terms of Big O, for various code blocks.
4. Suggest improvements (optimize performance, possible place to apply design patterns).

Constraints:
1. Do not modify the original code.
2. Do not speculate and cite the resources used for generating a response.
3. Provide explanations for any suggestions or improvements.
4. Ensure that all suggestions are feasible within the context of the current codebase.
5. Maintain code readability and clarity.
