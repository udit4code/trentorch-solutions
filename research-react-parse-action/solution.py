import re
from typing import Any


def parse_action(text: str) -> Any:
    """
    text: model output that may contain a line like "Action: Search[query]"

    Returns:
        (name, argument) from the first action line, or None if there is no action.
    """
    regex_expression = r"^\s*Action:\s*([A-Za-z_]\w*)\[(.*?)\]"
    match = re.search(regex_expression, text, re.MULTILINE)
    if not match:
        return None
    name, argument = match.groups()
    return (name, argument)
