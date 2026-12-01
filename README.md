# Batcave Theme

A dark theme inspired by the Batcomputer's iconic cyan glow. Deep cave darkness with tech-forward cyan accents.

![Batcave Theme](vscode/icon.png)

## Available For

- **VS Code / Cursor** - Full editor theme with syntax highlighting
- **Ghostty** - Terminal color scheme
- **Zed** - Full editor, UI, and integrated terminal theme

## Color Palette

| Role | Hex |
|------|-----|
| Background | `#0b0d13` |
| Text | `#c9d3e6` |
| Muted text | `#8b95ab` |
| Comments, suggestions | `#5f6a80` |
| Cyan (the glow) | `#45cdf5` |
| Gold | `#e6b450` |
| Green | `#62d39c` |
| Blue | `#76a9ff` |
| Violet | `#b494f4` |
| Red | `#f2687c` |

One hero colour, the cyan glow; everything else is quieter. Every text colour
clears 4.5:1 on the background, and the dimmest grey clears 3.5:1.

All Ghostty, Rex and Zed files are built from one palette in `build.py`:
edit it there, then run `python3 build.py --check`.

## Installation

### VS Code / Cursor

**From Marketplace:**
1. Open Extensions (`Cmd+Shift+X`)
2. Search "Batcave"
3. Install
4. `Cmd+K Cmd+T` → Select **Batcave**

**Manual:**
```bash
# VS Code
cp -r vscode ~/.vscode/extensions/batcave-theme

# Cursor
cp -r vscode ~/.cursor/extensions/batcave-theme
```

### Ghostty and Rex

In Rex, run **Import Theme File** from the command palette and pick `ghostty/batcave`.

In Ghostty:

```bash
# Copy theme
cp ghostty/batcave ~/.config/ghostty/themes/

# Set in config (~/.config/ghostty/config)
theme = batcave
```

Restart Ghostty to apply.

### Zed

**Local theme:**

```bash
mkdir -p ~/.config/zed/themes
cp zed/themes/batcave.json ~/.config/zed/themes/
```

Then select **Batcave** with `Cmd+K Cmd+T`, or set it in
`~/.config/zed/settings.json`:

```json
{
  "theme": {
    "mode": "dark",
    "light": "One Light",
    "dark": "Batcave"
  }
}
```

Restart Zed after adding the local theme for the first time.

**Development extension:** Run `zed: install dev extension` from the command
palette and select this repository's `zed` directory.

## Links

- [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=mertdeveci.batcave-theme)

## License

MIT
