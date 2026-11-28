# XPlayBox mode

XPlayBox is a **mode of the same app**, not a second codebase. Switched on, the app uses the XPlayBox logo, name and colours and a cleaner look; switched off, it is AniUltimatium exactly as before.

| Where | Default |
|---|---|
| Website (Cloudflare Worker) | **Off**. Settings → **XPlayBox mode** turns it on |
| Samsung `.wgt`, Android `.apk` | **On** (build switch, below) |

A choice saved in Settings always wins over the default (storage key `ea_xpb`). Turning it on also switches the Look to Cinematic on devices that can show it (not Tizen 3/4, not Lite, not Fast mode); turning it off puts the previous Look back. On the Classic look (low-end TVs, Tizen 3) only the logo, name, colours and a few tidy-ups change, so they stay light.

## One place for name, logo and colours
`public/brand.js` holds the `EA_BRAND` object (`ani` and `xpb`: name, logo, mark, colours, accent). Elements marked `data-brand="name|html|logo|mark"` are filled from it, and `start.js` / `main.js` / `live.js` / `dream.js` read `EA_BRAND.cur.name`. Change a name or logo there only.
Not part of the brand and **unchanged**: `ea_*` storage keys, the Android package id `com.aniultimatium.tv`, the Samsung ids, and the file names `Aniultimatium.wgt` / `.apk`.

## Build switch
```bash
python3 tools/build_wgt.py            # XPlayBox default ON, XPlayBox icon and widget name
python3 tools/build_wgt.py --lite     # same for the Lite edition
python3 tools/build_apk.py            # XPlayBox default ON, XPlayBox launcher icons, TV banner and app name
python3 tools/build_wgt.py --brand ani   # (or build_apk.py --brand ani) plain AniUltimatium, mode OFF by default
```
The scripts rewrite the single line `var BUILD_XPB = false;` in the packaged copy of `brand.js`; the repository file stays `false`.

## Logo assets
The source is `branding/xpb/logo-source.webp` (supplied by the project owner). `python3 tools/gen_xpb_assets.py` writes `public/xpb-logo.png`, `public/xpb-mark.png`, `public/xpb-icon.png` (Samsung icon), `docs/xpb-logo.png` (README) and the Android icons in `branding/xpb/res/` (copied over `android/app/src/main/res` during the XPlayBox APK build and restored afterwards).

## The Unlinked notice
The "officially available on Unlinked, code 9B671025" bar is **hidden in XPlayBox mode** (decision of the project owner; it names AniUltimatium). It still shows in AniUltimatium mode.

## Not verified
The Android APK could not be built here (no Android SDK in this container; the Gradle step failed), so the icon/name overlay in `tools/build_apk.py` is untested. The Samsung `.wgt` packaging was run and checked (brand switch, widget name, icon).
Nothing here has been tried on a real TV. Checked: unit tests, the Chromium-56 compatibility check, and desktop-browser screenshots of the splash and home with the mode on and off.
