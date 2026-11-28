# Divin Documentation

Static documentation site for **Divin** (Godot 4.7, GL Compatibility, `640×360` pixel art).

## Local Preview & Build

```bash
# Live preview at http://127.0.0.1:8000
mkdocs serve

# Strict static HTML build into .docs_site/ (gitignored, ignored by Godot)
mkdocs build --strict
```

## Notes
- `docs/.gdignore` keeps Godot from importing documentation files.
- `.docs_site/` is gitignored and starts with `.` so Godot automatically ignores it even when `mkdocs build` cleans and rebuilds it; deploy only `.docs_site/` when sharing the static site externally.
- Sections and pages will be added here as each system or pipeline is finalized.
