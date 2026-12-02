# Site screenshots

JPEGs shown by `index.html`, one light and one dark per screen, named `<device>-<screen>-<light|dark>.jpg`.
Screens: `solve`, `timer`, `practice`, `smartcube`, `lesson`, `algorithms`.

Taken from the EaseCube repo's `StoreScreenshotsUITests` (English), then resized:

1. Light: the App Store screenshots in `AppStore/Screenshots/{iPhone-6.9,iPad-13,Mac}/en-<n>-<screen>.png`.
2. Dark: `xcrun simctl ui <device> appearance dark`, then `TEST_RUNNER_EASECUBE_LANGUAGE=en TEST_RUNNER_EASECUBE_APPEARANCE=dark xcodebuild test … -only-testing:EaseCubeUITests/StoreScreenshotsUITests`, and export the attachments with `xcrun xcresulttool export attachments`.
3. Resize to 506 px wide for iPhone, 900 for iPad and 1200 for Mac:

   ```bash
   sips -s format jpeg -s formatOptions 80 --resampleWidth 506 <file>.png --out iphone-<screen>-<light|dark>.jpg
   ```
