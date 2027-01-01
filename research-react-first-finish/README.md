# ReAct: Detecting the Finish Action

Beginner | research-papers | agents | reasoning | tool-use

### The problem, from first principles

The ReAct loop stops when the model emits a Finish action with its answer. Detecting that point tells the runner when to return the final answer rather than call another tool.

### From theory to code

Implement `first_finish_index(actions)`, returning where the episode ended, or None.

### Constraints

- Match the action name exactly.

### Hints

<details>
<summary>Hint 1</summary>

Scan the actions in order and return the first index whose name is Finish.

</details>
