from enum import Enum


class AnsiEscapeCode:
    RESET = 0

    ITALIC = 3

    FOREGROUND_GREEN = 32
    FOREGROUND_YELLOW = 33
    FOREGROUND_BLUE = 34
    FOREGROUND_MAGENTA = 35
    FOREGROUND_CYAN = 36


    FOREGROUND_BRIGHT_RED = 91
    FOREGROUND_BRIGHT_BLUE = 94
    FOREGROUND_BRIGHT_MAGENTA = 95


def ansi_str(code: AnsiEscapeCode, *args: list[AnsiEscapeCode]):
    ret = f"\x1b[{code}m"
    for i in args:
        ret += f"\x1b[{i}m"

    return ret
