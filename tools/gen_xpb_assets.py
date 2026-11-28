"""Builds every XPlayBox logo/icon from branding/xpb/logo-source.webp (the logo supplied by the project owner).
Writes: public/xpb-logo.png (512, web/splash/header), public/xpb-icon.png (117, Samsung widget icon),
branding/xpb/res/** (Android launcher icons + TV banner, copied over android/app/src/main/res by tools/build_apk.py), docs/xpb-logo.png (README).
Run:  python3 tools/gen_xpb_assets.py   (needs Pillow; idempotent)"""
import os
from PIL import Image
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = Image.open(os.path.join(root, 'branding', 'xpb', 'logo-source.webp')).convert('RGBA')
bb = src.split()[3].point(lambda v: 255 if v > 128 else 0).getbbox()          # the artwork; the rest of the file is transparent
art = src.crop(bb); side = max(art.size)
sq = Image.new('RGBA', (side, side), (0, 0, 0, 0)); sq.paste(art, ((side - art.width) // 2, (side - art.height) // 2))
def sized(n): return sq.resize((n, n), Image.LANCZOS)
def save(im, *p):
    f = os.path.join(root, *p); os.makedirs(os.path.dirname(f), exist_ok=True); im.save(f, optimize=True)
save(sized(512), 'public', 'xpb-logo.png'); save(sized(128), 'public', 'xpb-mark.png'); save(sized(117), 'public', 'xpb-icon.png'); save(sized(512), 'docs', 'xpb-logo.png')
res = os.path.join('branding', 'xpb', 'res')
for d, n in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
    save(sized(n), res, 'mipmap-' + d, 'ic_launcher.png')
    save(sized(n), res, 'mipmap-' + d, 'ic_launcher_fg.png')                  # adaptive icon: black background + this, inset 18 %
ban = Image.new('RGB', (320, 180), (8, 8, 10)); lg = sized(150); ban.paste(lg, (85, 15), lg); save(ban, res, 'drawable-xhdpi', 'banner.png')
print('xpb assets written from', bb)
