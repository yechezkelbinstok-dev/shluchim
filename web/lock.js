// The site's simple lock (owner, Dec 25: "I don't massively want this getting out. So I'd like you to password protect
// or something like that. But like the computer I usually use it on ... I want that one to always be able to access
// it"; then "Definitely not a login. Definitely not. Maybe just a simple thing"). Loaded first on every page: the page
// stays hidden behind one password box until the password is given once on this device, which then remembers it
// (localStorage). Not real security: the repository and its data files are public; this keeps a link sent by mistake
// from showing the map, and search engines are asked not to list the pages (each page's robots meta). Only the
// password's SHA-256 is here; a new password: replace HASH (and every device asks once again).
(function () {
  'use strict';
  var HASH = '986b5e71d314e3a0d9da59fce7ac736348e92877b5304330f35c76a50da04edf', KEY = 'shetachim-unlock';
  var ok = false;
  try { ok = localStorage.getItem(KEY) === HASH; } catch (e) { ok = false; }
  if (ok || !(window.crypto && crypto.subtle && window.TextEncoder)) return; // (no way to check here: open)
  var root = document.documentElement;
  root.classList.add('site-locked');
  var css = document.createElement('style');
  css.textContent = 'html.site-locked body > *:not(#site-lock) { visibility: hidden !important; }'
    + '#site-lock { position: fixed; inset: 0; z-index: 2147483647; display: grid; place-items: center; background: #f1f3f0; font: 15px/1.4 Inter, Heebo, "Segoe UI", system-ui, sans-serif; color: #1e2b32; }'
    + '#site-lock form { display: grid; gap: 10px; width: min(300px, 86vw); }'
    + '#site-lock input { height: 42px; padding: 0 12px; border: 1px solid #c8d0d4; border-radius: 8px; background: #fff; color: inherit; font: inherit; }'
    + '#site-lock input:focus { outline: 2px solid #1d4f8f55; border-color: #1d4f8f; }'
    + '#site-lock button { height: 40px; border: 0; border-radius: 8px; background: #1d4f8f; color: #fff; font: 600 15px/1 inherit; font-family: inherit; cursor: pointer; }'
    + '#site-lock .no { min-height: 1.4em; margin: 0; color: #a33; font-size: 13px; text-align: center; }'
    + '@media (prefers-color-scheme: dark) { #site-lock { background: #14191c; color: #e6ecee; } #site-lock input { background: #1d2428; border-color: #3a454b; } }';
  (document.head || root).appendChild(css);
  var he = false;
  try { he = root.lang === 'he' || localStorage.getItem('shetachim-lang') === 'he'; } catch (e) {}
  function hex(buf) { return Array.prototype.map.call(new Uint8Array(buf), function (b) { return ('0' + b.toString(16)).slice(-2); }).join(''); }
  function show() {
    var box = document.createElement('div');
    box.id = 'site-lock';
    box.innerHTML = '<form autocomplete="on"><input type="password" name="password" autocomplete="current-password" aria-label="' + (he ? 'סיסמה' : 'Password') + '" placeholder="' + (he ? 'סיסמה' : 'Password') + '" autofocus>'
      + '<button type="submit">' + (he ? 'כניסה' : 'Enter') + '</button><p class="no" role="status"></p></form>';
    document.body.appendChild(box);
    var form = box.querySelector('form'), input = box.querySelector('input'), no = box.querySelector('.no');
    input.focus();
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      crypto.subtle.digest('SHA-256', new TextEncoder().encode(input.value.trim())).then(function (d) {
        if (hex(d) !== HASH) { no.textContent = he ? 'סיסמה שגויה' : 'Wrong password'; input.select(); return; }
        try { localStorage.setItem(KEY, HASH); } catch (err) { /* this visit only */ }
        box.remove();
        root.classList.remove('site-locked');
        window.dispatchEvent(new Event('resize')); // (a map sized while hidden: sized again)
      });
    });
  }
  if (document.body) show(); else document.addEventListener('DOMContentLoaded', show);
})();
