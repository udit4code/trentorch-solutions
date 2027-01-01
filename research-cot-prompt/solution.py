from typing import Any


def build_cot_prompt(examples: list[tuple[str, str, str]], question: str) -> Any:
    """
    examples: list of (question, reasoning, answer) demonstrations
    question: the new question to answer

    Returns:
        A few-shot prompt where each example shows its reasoning before the answer,
        followed by the new question with an open answer.
    """
    blocks = []
    for ex_question, reasoning, answer in examples:
        blocks.append(f"Q: {ex_question}\nA: {reasoning} The answer is {answer}.")

    blocks.append(f"Q: {question}\nA:")
    return "\n\n".join(blocks)
