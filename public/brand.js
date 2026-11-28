/* Branding: ONE place for the app's name, logo and colours. Plain ES5 (Tizen 3 / Chromium 47 and up); loaded first, before novars.js and start.js.
   Two brands live in the same app:
     ani = AniUltimatium (the website's default), xpb = XPlayBox (a mode, switched in Settings: "XPlayBox mode").
   Which one is active: the choice saved on the device (localStorage key ea_xpb) wins; otherwise the build default below.
   The Samsung .wgt and the Android .apk are built with the default ON (tools/build_wgt.py, tools/build_apk.py rewrite the line that follows; --brand ani keeps it OFF).
   Internal ids, storage keys (ea_*) and package ids are NOT part of the brand and stay as they were. */
(function () {
  'use strict';
  var BUILD_XPB = false;      /* BUILD-DEFAULT: build_wgt.py / build_apk.py set this to true for the XPlayBox apps */
  var B = {
    ani: { id: 'ani', name: 'AniUltimatium', html: 'Ani<b>Ultimatium</b>', logo: 'logo.svg', mark: 'logo.svg', tag: 'Anime · Movies · Live TV', accent: 'pink', w1: 'ANI', w2: 'ULTIMATIUM', theme: '#0b0b12', icon: 'logo.svg', iconType: 'image/svg+xml' },
    xpb: { id: 'xpb', name: 'XPlayBox', html: 'XPlay<b>Box</b>', logo: 'xpb-logo.png', mark: 'xpb-mark.png', tag: 'Movies · TV · Anime · Live', accent: 'xpb', w1: '', w2: '', theme: '#050506', icon: 'xpb-mark.png', iconType: 'image/png',
            colors: { red: '#f2182d', rgb: '242,24,45', ink: '#050506', card: '#141418', text: '#f5f5f7', muted: '#9a9aa6' } }
  };
  var saved = null;
  try { var v = localStorage.getItem('ea_xpb'); if (v !== null) saved = JSON.parse(v); } catch (e) { saved = null; }
  var on = saved === true || saved === false ? saved : BUILD_XPB;
  var api = {
    all: B, buildDefault: BUILD_XPB, on: on, cur: on ? B.xpb : B.ani,
    set: function (flag) { api.on = !!flag; api.cur = api.on ? B.xpb : B.ani; api.paint(); },
    /* Name and logo are written into every element marked data-brand="name|html|logo|mark" (text, markup, image address). Page title and tab icon follow. */
    paint: function () {
      var c = api.cur, d = document, i, n, k, e;
      if (!d.body) return;
      n = d.querySelectorAll('[data-brand]');
      for (i = 0; i < n.length; i++) {
        e = n[i]; k = e.getAttribute('data-brand');
        if (k === 'name') e.textContent = c.name; else if (k === 'html') e.innerHTML = c.html; else if (k === 'logo') e.src = c.logo; else if (k === 'mark') e.src = c.mark;
      }
      var lite = !!window.EA_LITE; d.title = c.name + (lite ? ' Lite' : '') + (api.on ? ' – Movies, TV, Anime and Live TV' : ': Anime, Movie, TV Show & IPTV App');
      var l = d.querySelector('link[rel="icon"]'); if (l) { l.href = c.icon; l.type = c.iconType; }
      var m = d.querySelector('meta[name="theme-color"]'); if (m) m.setAttribute('content', c.theme);
      d.body.className = d.body.className.replace(/\s*\bxpb\b/g, '') + (api.on ? ' xpb' : '');
    }
  };
  window.EA_BRAND = api;
  /* the class goes on <html> right away (no flash of the wrong colours); <body> gets it in paint() */
  try { document.documentElement.className += (api.on ? ' xpb' : ''); } catch (e) { /* ignore */ }
}());
