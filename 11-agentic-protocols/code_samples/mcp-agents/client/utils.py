"""Helpers for the interactive MCP client."""


def cast_input_value(value: str, prop_info: dict) -> str | int | float | bool:
    """Convert terminal input according to an MCP tool's JSON schema."""
    prop_type = prop_info.get("type", "string")
    if prop_type == "integer":
        return int(value)
    if prop_type == "number":
        return float(value)
    if prop_type == "boolean":
        normalized = value.strip().lower()
        if normalized not in {"true", "t", "yes", "y", "1", "false", "f", "no", "n", "0"}:
            raise ValueError(f"Expected a boolean value, received {value!r}.")
        return normalized in {"true", "t", "yes", "y", "1"}
    return value
