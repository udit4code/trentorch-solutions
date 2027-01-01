from typing import Any


def first_finish_index(actions: list[tuple[str, str]]) -> Any | None:
    """
    actions: list of (name, argument) tuples in the order taken

    Returns:
        The index of the first Finish action, or None if the episode has not finished.
    """
    for idx, (name, _) in enumerate(actions):
        if name == "Finish":
            return idx
    return None
