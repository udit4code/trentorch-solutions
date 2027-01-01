from typing import Any


def build_react_prompt(question: str, steps: list[tuple[str, str, str]]) -> Any:
    """
    question: the task
    steps: list of (thought, action, observation) tuples already taken, in order

    Returns:
        The prompt text: the question, then each step as Thought, Action and Observation lines.
    """
    lines = [f"Question: {question}"]
    for thought, action, observation in steps:
        lines.append(f"Thought: {thought}")
        lines.append(f"Action: {action}")
        lines.append(f"Observation: {observation}")
    return "\n".join(lines)
