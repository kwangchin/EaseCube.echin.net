# Site screenshots

JPEGs shown by `index.html`, one light and one dark per screen, named `<device>-<screen>-<light|dark>.jpg`.
A device's tab only appears once its first screenshot exists (Mac is not added yet).

Taken from the EaseCube repo's `PageTourUITests` in the simulator (English), then resized:

1. `xcrun simctl ui <device> appearance light` (then `dark`).
2. `TEST_RUNNER_EASECUBE_LANGUAGE=en TEST_RUNNER_EASECUBE_APPEARANCE=<light|dark> xcodebuild test … -only-testing:EaseCubeUITests/PageTourUITests`.
3. Export the attachments with `xcrun xcresulttool export attachments`, and pick `solve-0`, `learn-0`, `library-PLL-0` and `lesson-0`.
4. Resize: `magick <file>.png -resize x1100 -strip -quality 80 <file>.jpg` (`x1200` for iPad).
