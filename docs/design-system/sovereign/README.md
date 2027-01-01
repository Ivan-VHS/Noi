# Sovereign native appearance adapters

Noi's active application frontend is Python Tk/ttk and Canvas. UI colors and
metrics are read from the local `ui_tokens.json` contract in the application
package; the built-in fallback keeps the application usable when optional
assets are absent.

This directory retains native adapters only:

- `sovereign.tokens.json`: shared semantic design tokens.
- `sovereign.qss`: optional native Qt Widgets stylesheet.
- `sovereign_tk.py`: native Tk/ttk theme adapter.

HTML, CSS, JavaScript, browser runtimes and WebView are not part of the Noi
application. Product-specific controls and interaction stay in the native
application modules.
