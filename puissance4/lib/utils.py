def get_conversion_offset() -> int:
    return 97


def convert_to_column_display(col: int) -> str:
    return chr(col + get_conversion_offset())


def get_possible_player_inputs(width: int) -> list[str]:
    return [convert_to_column_display(i) for i in range(width)]


def convert_player_input(player_input: str) -> int:
    return ord(player_input) - get_conversion_offset()
