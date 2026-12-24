// LOTUS — page-to-page transitions (cross-document View Transitions).
// Loaded in <head> without defer so the pagereveal listener is ready before the first frame.
(function () {
  const lawSlug = (u) => { const m = /\/laws\/([^/]+)\//.exec(u || ''); return m && m[1]; };
  const store = {
    get() { try { return sessionStorage.getItem('lotus-from'); } catch (_) { return null; } },
    set(v) { try { v ? sessionStorage.setItem('lotus-from', v) : sessionStorage.removeItem('lotus-from'); } catch (_) {} },
  };
  if (!('onpagereveal' in window)) document.documentElement.classList.add('no-vt');

  // Where did we come from? Navigation API first, then the referrer, then what the law page left behind.
  function cameFrom() {
    const a = window.navigation && navigation.activation;
    return lawSlug(a && a.from && a.from.url) || lawSlug(document.referrer) || store.get();
  }

  // A law page remembers itself, so the deck can find the card even when the browser hides the referrer.
  if (lawSlug(location.href)) store.set(lawSlug(location.href));

  // Leaving a page: name the card that should travel, and label the direction.
  addEventListener('pageswap', (e) => {
    if (!e.viewTransition) return;
    const to = e.activation && e.activation.entry && e.activation.entry.url;
    const toLaw = lawSlug(to), fromLaw = lawSlug(location.href);
    if (toLaw && !fromLaw) {
      e.viewTransition.types.add('to-detail');
      const flip = document.querySelector(`[data-slug="${toLaw}"] .flip`);
      if (flip) {
        flip.style.viewTransitionName = 'law-card';
        e.viewTransition.finished.finally(() => { flip.style.viewTransitionName = ''; });
      }
    } else if (fromLaw && !toLaw) e.viewTransition.types.add('to-deck');
    else if (fromLaw && toLaw) e.viewTransition.types.add('law-to-law');
  });

  // Back on the deck: put the card we came from face up in its slot, with or without an animation.
  function restoreCard(slug, vt) {
    const item = document.querySelector(`[data-slug="${slug}"]`);
    const flip = item && item.querySelector('.flip');
    if (!flip) return;
    const inner = flip.querySelector('.flip-inner');
    inner.style.transition = 'none';
    flip.classList.add('is-flipped');
    flip.querySelector('.face--back').inert = true;
    flip.querySelector('.face--front').inert = false;
    item.scrollIntoView({ block: 'center' });
    const done = () => { flip.style.viewTransitionName = ''; requestAnimationFrame(() => { inner.style.transition = ''; }); };
    if (vt) { flip.style.viewTransitionName = 'law-card'; vt.finished.finally(done); }
    else done();
  }

  function arrive(vt) {
    const hereLaw = lawSlug(location.href);
    if (hereLaw) {
      if (vt) vt.types.add(cameFrom() && cameFrom() !== hereLaw ? 'law-to-law' : 'to-detail');
      return;
    }
    const fromLaw = cameFrom();
    store.set(null);
    if (!fromLaw || !document.querySelector('.deck-grid')) return;
    if (vt) vt.types.add('to-deck');
    restoreCard(fromLaw, vt);
  }

  if ('onpagereveal' in window) addEventListener('pagereveal', (e) => arrive(e.viewTransition));
  else document.addEventListener('DOMContentLoaded', () => arrive(null));
})();
