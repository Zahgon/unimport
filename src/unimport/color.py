import sys

from unimport.enums import Color

__all__ = (
    "TERMINAL_SUPPORT_COLOR",
    "difference",
    "paint",
    "Color",
)

if sys.platform == "win32":  # pragma: no cover (windows)

    def _enable() -> None:
        pass

    try:
        _enable()
    except OSError:
        TERMINAL_SUPPORT_COLOR = False
    else:
        TERMINAL_SUPPORT_COLOR = True
else:  # pragma: win32 no cover
    TERMINAL_SUPPORT_COLOR = True


def paint(text: str, color: Color, use_color: bool = True) -> str:
    return color.value + text + Color.RESET.value if use_color else text


def difference(text: tuple[str, ...], use_color: bool = True) -> str:  # pragma: no cover
    lines = list(text)
    for i, line in enumerate(lines):
        if line.startswith("+++") or line.startswith("---"):
            lines[i] = paint(line, Color.BOLD_WHITE, use_color)
        elif line.startswith("@@"):
            lines[i] = paint(line, Color.CYAN, use_color)
        elif line.startswith("+"):
            lines[i] = paint(line, Color.GREEN, use_color)
        elif line.startswith("-"):
            lines[i] = paint(line, Color.RED, use_color)
    return "\n".join(lines)
