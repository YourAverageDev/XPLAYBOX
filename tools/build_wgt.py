"""Zip /public into Aniultimatium.wgt with config.xml and index.html at the archive root.
--lite: AniultimatiumLite.wgt (AniUltimatium Lite): lite.html becomes index.html, with its own app id and name.
--brand ani: the app starts as plain AniUltimatium. Without it the package is XPlayBox: XPlayBox mode ON by default (public/brand.js), "XPlayBox" as the widget name and the XPlayBox icon.
A choice saved in Settings still wins over that default. File names, widget ids and package ids stay as they were."""
import os, sys, zipfile, subprocess
LITE = "--lite" in sys.argv
XPB = not ("--brand" in sys.argv and sys.argv[sys.argv.index("--brand") + 1:][:1] == ["ani"])      # XPlayBox mode is the default of the Samsung package
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pub, out = os.path.join(root, "public"), os.path.join(root, "AniultimatiumLite.wgt" if LITE else "Aniultimatium.wgt")
WEB_ONLY = {"robots.txt", "sitemap.xml", "llms.txt", "og.png", "link.html", "about.html", "about-lite.html", "add.html", "adframe.html", "vastrelay.html", "lite.html", "player.html"}      # served by the website only, not needed inside the TV app
WEB_ONLY_DIRS = {"omnirift", "classicube"}                                                                # Gamehub games: served by the website only 
def xpb_brand_js(t):
    assert "var BUILD_XPB = false;" in t, "brand.js: build-default line not found"
    return t.replace("var BUILD_XPB = false;", "var BUILD_XPB = true;", 1)
if LITE: subprocess.check_call([sys.executable, os.path.join(root, "tools", "gen_lite.py")])
if os.path.exists(out): os.remove(out)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for d, dirs, files in os.walk(pub):
        dirs[:] = [x for x in dirs if x not in WEB_ONLY_DIRS]                       # games etc. are loaded from the website, not packed into the TV app
        for f in sorted(files):
            if f in WEB_ONLY or f.startswith('_t.'): continue
            p = os.path.join(d, f)
            rel = os.path.relpath(p, pub)
            if LITE and rel == "index.html":
                z.writestr("index.html", open(os.path.join(pub, "lite.html"), encoding="utf-8").read()); continue
            if LITE and rel == "config.xml":
                c = open(p, encoding="utf-8").read().replace("http://yourdomain/Aniultimatium", "http://yourdomain/AniultimatiumLite").replace('id="oXabc12345.EnglishAnime" package="oXabc12345"', 'id="AnUltLite1.AniUltimatiumLite" package="AnUltLite1"').replace("<name>Aniultimatium</name>", "<name>AniUltimatium Lite</name>")
                assert "AniUltimatium Lite" in c and "AnUltLite1" in c
                if XPB: c = c.replace("<name>AniUltimatium Lite</name>", "<name>XPlayBox Lite</name>")
                z.writestr("config.xml", c); continue
            if XPB and rel == "config.xml":
                c = open(p, encoding="utf-8").read().replace("<name>Aniultimatium</name>", "<name>XPlayBox</name>"); assert "<name>XPlayBox</name>" in c
                z.writestr("config.xml", c); continue
            if XPB and rel == "brand.js":
                z.writestr("brand.js", xpb_brand_js(open(p, encoding="utf-8").read())); continue
            if XPB and rel == "icon.png":
                z.write(os.path.join(pub, "xpb-icon.png"), "icon.png"); continue
            z.write(p, rel)
print(out, zipfile.ZipFile(out).namelist())
