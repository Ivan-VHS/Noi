# DAK appearance adapter — Ivan-VHS/Noi

Scope: productivity workspace, document panes and assistant-facing UI chrome.

Provides Signal Gold, Ivory and Blackline semantic tokens. Import `theme.css` in the owning UI and set `data-dak-theme` on the visual root to opt in. Until then, the adapter is inert; this contribution does not restyle live application screens.

Surfaces: workspace.chrome, document.surface, navigation, assistant.panel.

Guard: Does not change document data, model behavior, account/security or privacy policy.

Run `node --test integrations/dak-appearance/adapter.test.mjs`. Canonical source: https://github.com/Ivan-VHS/DAK/blob/main/distribution/dak-appearance-theme-contract.v1.json
