import click

# Category name -> (color, list of (keys, description))
SHORTCUTS: dict[str, tuple[str, list[tuple[str, str]]]] = {
    "cursor": (
        "cyan",  # closest to mint in click
        [
            ("Ctrl + A",          "Jump to the beginning of the line"),
            ("Ctrl + B",          "Move back one character"),
            ("Ctrl + E",          "Jump to the end of the line"),
            ("Ctrl + F",          "Move forward one character"),
            ("Ctrl + I",          "Tab key"),
            ("Alt + Left Arrow",  "Move back one word"),
            ("Alt + Right Arrow", "Move forward one word"),
            ("Ctrl + XX",         "Toggle between start of line and current cursor position"),
        ],
    ),
    "function": (
        "magenta",
        [
            ("Ctrl + L",          "Clear the screen"),
            ("Cmd + K",           "Clear the screen (macOS)"),
            ("Ctrl + T",          "Swap the last two characters"),
            ("Esc + T",           "Swap the last two words"),
            ("Ctrl + Shift + -",  "Undo"),
            ("Ctrl + X, Ctrl + E","Open current command in $EDITOR (great for long commands)"),
        ],
    ),
    "process": (
        "blue",
        [
            ("Ctrl + C", "Terminate the current process"),
            ("Ctrl + D", "Exit the shell, or send EOF to a running process"),
            ("Ctrl + S", "Stop all output on screen (XOFF)"),
            ("Ctrl + G", "Cancel an initiated action (e.g. after Ctrl+R)"),
            ("Ctrl + Q", "Resume output after Ctrl+S (XON)"),
            ("Ctrl + Z", "Suspend foreground process; resume with fg / bg"),
        ],
    ),
    "text": (
        "yellow",
        [
            ("Ctrl + U",        "Cut everything from cursor to beginning of line"),
            ("Ctrl + K",        "Cut everything from cursor to end of line"),
            ("Ctrl + W",        "Cut the word before the cursor"),
            ("Esc + Backspace", "Cut word before cursor (non-alphabetic delimiters)"),
            ("Ctrl + Y",        "Paste the last cut text"),
        ],
    ),
    "history": (
        "bright_red",  # click has no orange; bright_red reads as orange-ish in most terminals
        [
            ("Ctrl + R", "Search command history interactively"),
            ("Ctrl + P", "Previous command in history (same as Up arrow)"),
            ("Ctrl + N", "Next command in history (same as Down arrow)"),
            ("Alt + .",  "Use last word of previous command; repeat to traverse history"),
        ],
    ),
    "misc": (
        "white",
        [
            ("Ctrl + X, Ctrl + V", "Display current shell version (not all shells)"),
            ("Ctrl + X, @",        "Show possible hostname completions — handy with SSH"),
        ],
    ),
}

# Human-readable category labels
CATEGORY_LABELS: dict[str, str] = {
    "cursor":  "Cursor Movement",
    "function":"Function Related",
    "process": "Controlling Processes",
    "text":    "Text Manipulation",
    "history": "Navigating Command History",
    "misc":    "Miscellaneous",
}


def _print_category(key: str) -> None:
    """Print a single category with its color."""
    color, entries = SHORTCUTS[key]
    label = CATEGORY_LABELS[key]

    # Header
    click.echo("")
    click.echo(click.style(f"  ── {label} ──", fg=color, bold=True))
    click.echo("")

    # Find the longest key string for alignment
    max_key_len = max(len(k) for k, _ in entries)

    for shortcut_key, description in entries:
        key_part  = click.style(f"  {shortcut_key:<{max_key_len}}", fg=color, bold=True)
        desc_part = click.style(f"  {description}", fg="white")
        click.echo(key_part + desc_part)

    click.echo("")


def show_shortcuts(category: str | None = None) -> None:
    """
    Display Linux terminal shortcuts.

    Args:
        category: One of 'cursor', 'function', 'process', 'text', 'history', 'misc'.
                  If None, all categories are shown.
    """
    if category is None:
        click.echo(click.style("\n  Linux Terminal Shortcuts", fg="bright_white", bold=True))
        click.echo(click.style("  " + "─" * 40, fg="bright_black"))
        for key in SHORTCUTS:
            _print_category(key)
    else:
        key = category.lower()
        if key not in SHORTCUTS:
            valid = ", ".join(SHORTCUTS.keys())
            click.echo(
                click.style(
                    f"  Unknown category '{category}'. Valid options: {valid}",
                    fg="red",
                )
            )
            return
        _print_category(key)