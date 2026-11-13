# Site source

The HTML pages are generated. Edit the text in `<language>.json`, then run from the site root:

```bash
python3 source/build.py .
```

- `en.json` is the original; the other six follow its structure exactly (same keys and blocks).
- App labels inside `<strong>` match the app's `Localizable.xcstrings` for each language.
- English is at the site root; other languages are in `/<language>/`.
