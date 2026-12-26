// LOTUS — page-to-page transitions (cross-document View Transitions).
// Loaded in <head> without defer so the pagereveal listener is ready before the first frame.
// Theme first, before anything paints: a stored choice wins, otherwise the device setting applies (via CSS).
(function () {
  try {
    const t = localStorage.getItem('lotus-theme');
    if (t === 'dark' || t === 'light') {
      document.documentElement.dataset.theme = t;
      document.querySelectorAll('meta[name="theme-color"]').forEach((m) => { m.content = t === 'dark' ? '#121A23' : '#F4F1EA'; });
    }
  } catch (_) {}
})();

(function () {
  // "Card pages" are the law pages and the About page (the cover card's page).
  const cardSlug = (u) => { const m = /\/(?:laws\/([^/]+)|(about))\//.exec(u || ''); return m && (m[1] || m[2]); };
  const store = {
    get() { try { return sessionStorage.getItem('lotus-from'); } catch (_) { return null; } },
    set(v) { try { v ? sessionStorage.setItem('lotus-from', v) : sessionStorage.removeItem('lotus-from'); } catch (_) {} },
  };
  const root = document.documentElement;
  if (!('onpagereveal' in window)) root.classList.add('no-vt');
  const narrow = () => matchMedia('(max-width: 600px)').matches;

  // Phones: a face-up card is lifted out of the grid onto a centred stage over a dimmed page.
  // These helpers move it there and back without animation; app.js animates them, and arrive() uses them on return.
  const stage = {
    el: () => document.querySelector('[data-stage]'),
    current() {
      const st = this.el(), flip = st && !st.hidden && st.querySelector('.stage-card .flip');
      return flip ? { flip, item: document.querySelector('.deck-item.is-lifted') } : null;
    },
    lift(item) {
      const st = this.el(), flip = item.querySelector('.flip');
      const slot = document.createElement('div'); slot.className = 'flip-slot'; flip.before(slot);
      const card = st.querySelector('.stage-card');
      card.setAttribute('aria-label', item.dataset.name || 'Card');
      card.appendChild(flip);
      item.classList.add('is-lifted'); st.hidden = false; root.classList.add('stage-open');
      for (const el of document.body.children) if (el !== st && !el.matches('script,.share-menu,.toast')) el.inert = true;
      return flip;
    },
    drop() {
      const cur = this.current(); if (!cur) return null;
      const slot = cur.item.querySelector('.flip-slot');
      slot.replaceWith(cur.flip); cur.item.classList.remove('is-lifted');
      this.el().hidden = true; root.classList.remove('stage-open');
      for (const el of document.body.children) el.inert = false;
      return cur;
    },
  };
  window.lotusStage = stage;

  function cameFrom() {
    const a = window.navigation && navigation.activation;
    return cardSlug(a && a.from && a.from.url) || cardSlug(document.referrer) || store.get();
  }
  const here = cardSlug(location.href);
  if (here) store.set(here);

  // Remember which card-ish link was used, so the right card travels (a grid card or the hero cover).
  let lastLink = null;
  addEventListener('click', (ev) => { const a = ev.target.closest && ev.target.closest('a[data-vt-card]'); if (a) lastLink = a; }, true);

  function sourceFor(slug) {
    if (lastLink) {
      const own = lastLink.querySelector('[data-vt-source]') || lastLink.closest('.flip');
      if (own) return own;
    }
    return document.querySelector(`[data-slug="${slug}"] .flip`);
  }

  // Leaving a page: name the card that should travel, and label the direction.
  addEventListener('pageswap', (e) => {
    const vt = e.viewTransition;
    if (!vt) return;
    const to = cardSlug(e.activation && e.activation.entry && e.activation.entry.url);
    if (to && !here) {
      vt.types.add('to-detail');
      const el = sourceFor(to);
      if (el) {
        // Snapshot a flat, front-only card: some engines (WebKit) draw both 3D faces in transition snapshots.
        el.classList.add('vt-flat'); el.style.viewTransitionName = 'law-card';
        vt.finished.finally(() => { el.style.viewTransitionName = ''; el.classList.remove('vt-flat'); });
      }
    } else if (here && !to) {
      vt.types.add('to-deck');
    } else if (here && to) {
      vt.types.add('law-to-law');
      root.classList.add('vt-plain');
      vt.finished.finally(() => root.classList.remove('vt-plain'));
    }
  });

  // Back on the deck: the card we came from flies home into its grid slot and lands face down (the detail page
  // already showed it in full); its slot glows briefly so it's clear where you were. Same on phones and wide screens.
  function returnHome(slug, vt) {
    const item = document.querySelector(`[data-slug="${slug}"]`);
    if (!item) return;
    if (stage.current()) stage.drop();          // a page left with the card lifted (Back restores it from the cache)
    const flip = item.querySelector('.flip');
    item.scrollIntoView({ block: 'center', behavior: 'instant' });
    const inner = flip.querySelector('.flip-inner');
    inner.style.transition = 'none';
    flip.classList.remove('is-flipped', 'vt-flat');
    const back = flip.querySelector('.face--back');
    back.inert = false; flip.querySelector('.face--front').inert = true;
    const done = () => {
      flip.style.viewTransitionName = '';
      requestAnimationFrame(() => requestAnimationFrame(() => { inner.style.transition = ''; }));
      back.focus({ preventScroll: true, focusVisible: false });
      item.classList.remove('is-home'); void item.offsetWidth; item.classList.add('is-home');
      setTimeout(() => item.classList.remove('is-home'), 1700);
    };
    if (vt) { flip.style.viewTransitionName = 'law-card'; vt.finished.finally(done); } else done();
  }

  function arrive(vt) {
    const from = cameFrom();
    if (here) {
      if (!vt) return;
      if (from && from !== here) { vt.types.add('law-to-law'); root.classList.add('vt-plain'); vt.finished.finally(() => root.classList.remove('vt-plain')); }
      else vt.types.add('to-detail');
      return;
    }
    store.set(null);
    if (!from || !document.querySelector('.deck-grid')) return;
    if (vt) vt.types.add('to-deck');
    returnHome(from, vt);
  }

  if ('onpagereveal' in window) addEventListener('pagereveal', (e) => arrive(e.viewTransition));
  else document.addEventListener('DOMContentLoaded', () => arrive(null));
})();
