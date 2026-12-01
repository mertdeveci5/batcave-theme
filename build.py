"""Batcave theme: one palette, built for Ghostty/Rex and Zed.

    python3 build.py          # write ghostty/batcave and zed/themes/batcave.json
    python3 build.py --check  # also print contrast against the background

Design: a monochrome blue CRT, the blue twin of Rex's Phosphor Archive. Text
and syntax are shades of one blue family told apart by lightness; warm amber is
the only other hue, for numbers, warnings and errors. Every text colour clears
4.5:1 on the background; the dimmest (comments, autosuggestions) clears 3.5:1.
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# The blue twin of Rex's built-in Phosphor Archive: the same lightness and
# softness, its greens turned to a cool CRT blue (OKLCH hue +103), its warm
# amber kept as the one contrasting colour.

# Surfaces, darkest to lightest.
BG       = "#080c12"   # editor and terminal
BG_DEEP  = "#06090e"   # title bar, status bar
SURFACE  = "#0c121b"   # sidebars, tab bar
RAISED   = "#121a26"   # popovers, active tab, hovered rows
LINE     = "#1a2536"   # borders, current line
LINE_HI  = "#26354d"   # focused borders, selected rows

# Text: one blue family, brightest for what matters.
FG       = "#c4e4ff"   # body text
FG_HI    = "#ecf7ff"
MUTED    = "#86acd0"
FAINT    = "#5a7da0"   # comments, autosuggestions, line numbers

# Accents.
CYAN     = "#62dcff"   # cursor, focus, keywords
CYAN_DIM = "#2f7aa3"
GOLD     = "#f5c47a"   # Phosphor Archive's amber: numbers, warnings
RED      = "#ff9e6e"   # errors stay warm, like the original
GREEN    = "#7ee8d8"   # a blue-leaning teal, so success still reads
BLUE     = "#93bbff"
VIOLET   = "#b8b8ff"
TEAL     = "#6fd0f0"

SELECTION = "#1a4366"

ANSI = [
    "#111d2b", "#ff9e6e", "#5cc4ff", "#62dcff", "#7fa8ff", "#8ad0ff", "#b0c4ff", "#9cc8ee",  # 0-7
    "#45698c", "#ffc98a", "#86d6ff", "#98ecff", "#a8c8ff", "#acdeff", "#c8d8ff", "#ecf7ff",  # 8-15
]


def a(hex_, alpha):
    """#rrggbb + alpha (0-1) -> #rrggbbaa, as Zed wants."""
    return f"{hex_}{round(alpha * 255):02x}"


def ghostty() -> str:
    lines = [
        "# Batcave for Ghostty and Rex. Built by build.py; edit the palette there.",
        f"background = {BG}",
        f"foreground = {FG}",
        f"cursor-color = {CYAN}",
        f"cursor-text = {BG}",
        f"selection-background = {SELECTION}",
        f"selection-foreground = {FG_HI}",
    ]
    lines += [f"palette = {i}={c}" for i, c in enumerate(ANSI)]
    return "\n".join(lines) + "\n"


def zed() -> dict:
    names = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]
    term = {"terminal.background": BG, "terminal.foreground": FG,
            "terminal.bright_foreground": FG_HI, "terminal.dim_foreground": MUTED,
            "terminal.ansi.background": BG}
    for i, n in enumerate(names):
        term[f"terminal.ansi.{n}"] = ANSI[i]
        term[f"terminal.ansi.bright_{n}"] = ANSI[i + 8]
        term[f"terminal.ansi.dim_{n}"] = a(ANSI[i], 0.7)

    def status(color):
        return {"": color, ".background": a(color, 0.12), ".border": a(color, 0.35)}

    statuses = {}
    for name, color in {
        "error": RED, "warning": GOLD, "info": CYAN, "success": GREEN, "hint": MUTED,
        "created": GREEN, "modified": GOLD, "deleted": RED, "renamed": BLUE,
        "conflict": VIOLET, "hidden": FAINT, "ignored": FAINT, "predictive": FAINT,
        "unreachable": FAINT,
    }.items():
        for suffix, value in status(color).items():
            statuses[name + suffix] = value

    def s(color, style=None, weight=None):
        d = {"color": color}
        if style:
            d["font_style"] = style
        if weight:
            d["font_weight"] = weight
        return d

    syntax = {
        "comment": s(FAINT, "italic"), "comment.doc": s(MUTED, "italic"),
        "keyword": s(CYAN), "preproc": s(CYAN), "operator": s(MUTED),
        "function": s(FG_HI), "constructor": s(VIOLET),
        "type": s(VIOLET), "enum": s(VIOLET), "variant": s(TEAL), "namespace": s(FG),
        "string": s(GREEN), "string.escape": s(GOLD), "string.regex": s(TEAL),
        "string.special": s(TEAL), "string.special.symbol": s(GOLD),
        "number": s(GOLD), "boolean": s(GOLD), "constant": s(GOLD),
        "constant.builtin": s(GOLD),
        "variable": s(FG), "variable.parameter": s(BLUE), "variable.special": s(CYAN),
        "property": s(TEAL), "attribute": s(VIOLET), "label": s(CYAN),
        "tag": s(CYAN), "selector": s(VIOLET), "selector.pseudo": s(TEAL),
        "punctuation": s(MUTED), "punctuation.bracket": s(MUTED),
        "punctuation.delimiter": s(MUTED), "punctuation.list_marker": s(CYAN),
        "punctuation.markup": s(CYAN), "punctuation.special": s(CYAN),
        "title": s(FG_HI, weight=700), "emphasis": s(FG_HI, "italic"),
        "emphasis.strong": s(FG_HI, weight=700), "text.literal": s(GREEN),
        "link_text": s(CYAN), "link_uri": s(TEAL, "italic"),
        "embedded": s(FG), "primary": s(FG), "hint": s(FAINT, "italic"),
        "predictive": s(FAINT, "italic"),
        "diff.plus": s(GREEN), "diff.minus": s(RED),
    }

    players = [{"cursor": c, "background": c, "selection": a(c, 0.25)}
               for c in (CYAN, GOLD, VIOLET, GREEN, RED, BLUE, TEAL, FG_HI)]

    style = {
        "background": BG_DEEP, "surface.background": SURFACE,
        "elevated_surface.background": RAISED, "drop_target.background": a(CYAN, 0.12),
        "border": LINE, "border.variant": LINE, "border.focused": CYAN_DIM,
        "border.selected": CYAN_DIM, "border.transparent": "#00000000",
        "border.disabled": LINE,
        "element.background": RAISED, "element.hover": LINE, "element.active": LINE_HI,
        "element.selected": LINE_HI, "element.disabled": SURFACE,
        "ghost_element.background": "#00000000", "ghost_element.hover": a(FG, 0.06),
        "ghost_element.active": a(FG, 0.10), "ghost_element.selected": a(CYAN, 0.12),
        "ghost_element.disabled": "#00000000",
        "text": FG, "text.muted": MUTED, "text.placeholder": FAINT,
        "text.disabled": FAINT, "text.accent": CYAN,
        "icon": FG, "icon.muted": MUTED, "icon.disabled": FAINT,
        "icon.placeholder": FAINT, "icon.accent": CYAN,
        "link_text.hover": CYAN,
        "title_bar.background": BG_DEEP, "title_bar.inactive_background": BG_DEEP,
        "toolbar.background": BG, "status_bar.background": BG_DEEP,
        "tab_bar.background": SURFACE, "tab.inactive_background": SURFACE,
        "tab.active_background": BG,
        "panel.background": SURFACE, "panel.focused_border": CYAN_DIM,
        "panel.indent_guide": LINE, "panel.indent_guide_active": LINE_HI,
        "panel.indent_guide_hover": LINE_HI,
        "pane.focused_border": CYAN_DIM, "pane_group.border": LINE,
        "scrollbar.thumb.background": a(FG, 0.10),
        "scrollbar.thumb.hover_background": a(FG, 0.20),
        "scrollbar.thumb.border": "#00000000",
        "scrollbar.track.background": "#00000000", "scrollbar.track.border": "#00000000",
        "search.match_background": a(GOLD, 0.22),
        "editor.background": BG, "editor.foreground": FG,
        "editor.gutter.background": BG, "editor.subheader.background": SURFACE,
        "editor.active_line.background": a("#ffffff", 0.03),
        "editor.highlighted_line.background": a(CYAN, 0.06),
        "editor.line_number": "#3a5878", "editor.active_line_number": CYAN,
        "editor.invisible": LINE_HI, "editor.wrap_guide": LINE,
        "editor.active_wrap_guide": LINE_HI,
        "editor.indent_guide": LINE, "editor.indent_guide_active": LINE_HI,
        "editor.document_highlight.read_background": a(CYAN, 0.10),
        "editor.document_highlight.write_background": a(GOLD, 0.14),
        "editor.document_highlight.bracket_background": a(CYAN, 0.14),
        **statuses,
        **term,
        "players": players,
        "syntax": syntax,
    }
    return {
        "$schema": "https://zed.dev/schema/themes/v0.2.0.json",
        "name": "Batcave",
        "author": "Mert Deveci",
        "themes": [{"name": "Batcave", "appearance": "dark", "style": style}],
    }


def contrast(fg: str, bg: str = BG) -> float:
    def lum(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    hi, lo = sorted((lum(fg), lum(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def main():
    (ROOT / "ghostty/batcave").write_text(ghostty())
    (ROOT / "zed/themes/batcave.json").write_text(json.dumps(zed(), indent=2) + "\n")
    print("wrote ghostty/batcave and zed/themes/batcave.json")
    if "--check" in sys.argv:
        for name, c in [("fg", FG), ("muted", MUTED), ("faint", FAINT),
                        ("selection fg", FG_HI)] + [(f"ansi {i}", c) for i, c in enumerate(ANSI)]:
            bg = SELECTION if name == "selection fg" else BG
            print(f"  {name:<13} {c}  {contrast(c, bg):4.1f}:1")


main()
