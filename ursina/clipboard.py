"""Optional system clipboard integration with an in-app fallback."""

try:
    import pyperclip
except ImportError:
    pyperclip = None

_internal_clipboard = ""
_use_internal_clipboard = pyperclip is None


def copy(text):
    """Copy text to the system clipboard, falling back when unavailable."""
    global _internal_clipboard, _use_internal_clipboard
    if not isinstance(text, str):
        text = str(text)
    _internal_clipboard = text
    if pyperclip is None:
        _use_internal_clipboard = True
        return
    try:
        pyperclip.copy(text)
    except Exception:
        _use_internal_clipboard = True
    else:
        _use_internal_clipboard = False


def paste():
    """Return clipboard text, using the in-app value if the OS clipboard fails."""
    global _use_internal_clipboard
    if pyperclip is None or _use_internal_clipboard:
        return _internal_clipboard
    try:
        value = pyperclip.paste()
        return value if isinstance(value, str) else _internal_clipboard
    except Exception:
        _use_internal_clipboard = True
        return _internal_clipboard
