# ReAct: Building the Trace Prompt

Beginner | research-papers | agents | reasoning | tool-use

### The problem, from first principles

The ReAct prompt is the whole history of the episode: the question, then every thought, action and observation so far. The model conditions its next thought on that history.

### From theory to code

Implement `build_react_prompt(question, steps)`, returning the question followed by the formatted steps.

### Constraints

- Each step occupies three labelled lines.

### Hints

<details>
<summary>Hint 1</summary>

Start with the question line, then append one three-line block per step, and join with newlines.

</details>
