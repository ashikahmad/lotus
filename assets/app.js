// LOTUS — deck interactions and sharing
(function () {
  const reduceMotion = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  const narrow = () => matchMedia('(max-width: 600px)').matches;
  const toastEl = document.querySelector('[data-toast]');
  let toastTimer;
  function toast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg; toastEl.hidden = false;
    clearTimeout(toastTimer); toastTimer = setTimeout(() => { toastEl.hidden = true; }, 2200);
  }

  /* ---------------- theme ---------------- */
  const rootEl = document.documentElement;
  const systemDark = matchMedia('(prefers-color-scheme: dark)');
  const themeBtns = document.querySelectorAll('[data-theme-toggle]');
  const effective = () => rootEl.dataset.theme || (systemDark.matches ? 'dark' : 'light');
  function paintThemeUi() {
    const dark = effective() === 'dark';
    themeBtns.forEach((b) => { if (b.querySelector('[data-theme-label]')) return; const t = dark ? 'Switch to light theme' : 'Switch to dark theme'; b.setAttribute('aria-label', t); b.title = t; });
    document.querySelectorAll('[data-theme-label]').forEach((l) => { l.textContent = dark ? 'Light theme' : 'Dark theme'; });
    document.querySelectorAll('meta[name="theme-color"]').forEach((m) => {
      m.content = rootEl.dataset.theme ? (dark ? '#121A23' : '#F4F1EA') : (m.media.includes('dark') ? '#121A23' : '#F4F1EA');
    });
  }
  function setTheme(next) {
    const system = systemDark.matches ? 'dark' : 'light';
    const apply = () => {
      // Picking the device's own theme goes back to following the device.
      if (next === system) { delete rootEl.dataset.theme; try { localStorage.removeItem('lotus-theme'); } catch (_) {} }
      else { rootEl.dataset.theme = next; try { localStorage.setItem('lotus-theme', next); } catch (_) {} }
      paintThemeUi();
    };
    if (document.startViewTransition && !reduceMotion()) document.startViewTransition(apply); else apply();
  }
  themeBtns.forEach((b) => b.addEventListener('click', () => setTheme(effective() === 'dark' ? 'light' : 'dark')));
  systemDark.addEventListener('change', paintThemeUi);
  paintThemeUi();

  /* ---------------- sharing ---------------- */
  const menu = document.getElementById('share-menu');
  let current = null, opener = null;
  const links = {
    whatsapp: (d) => `https://wa.me/?text=${encodeURIComponent(d.text + ' ' + d.url)}`,
    x: (d) => `https://twitter.com/intent/tweet?text=${encodeURIComponent(d.text)}&url=${encodeURIComponent(d.url)}`,
    facebook: (d) => `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(d.url)}`,
    linkedin: (d) => `https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(d.url)}`,
    email: (d) => `mailto:?subject=${encodeURIComponent(d.title)}&body=${encodeURIComponent(d.text + '\n\n' + d.url)}`,
  };
  function closeMenu(restore) {
    if (!menu || menu.hidden) return;
    menu.hidden = true;
    if (opener) opener.setAttribute('aria-expanded', 'false');
    if (restore && opener) opener.focus();
  }
  function openMenu(btn, d) {
    current = d; opener = btn;
    menu.querySelectorAll('[data-share-to]').forEach((a) => { a.href = links[a.dataset.shareTo](d); });
    menu.querySelector('[data-share-url-text]').textContent = d.url;
    menu.hidden = false;
    btn.setAttribute('aria-expanded', 'true');
    const r = btn.getBoundingClientRect(), m = menu.getBoundingClientRect();
    const left = Math.min(Math.max(12, r.right - m.width), innerWidth - m.width - 12);
    const below = r.bottom + 8 + m.height < innerHeight;
    menu.style.left = left + 'px';
    menu.style.top = (below ? r.bottom + 8 : Math.max(12, r.top - m.height - 8)) + 'px';
    menu.querySelector('[data-share-copy]').focus();
  }
  async function copy(text) {
    try { await navigator.clipboard.writeText(text); return true; }
    catch (_) {
      const t = document.createElement('textarea'); t.value = text; t.setAttribute('readonly', '');
      t.style.position = 'fixed'; t.style.opacity = '0'; document.body.appendChild(t); t.select();
      let ok = false; try { ok = document.execCommand('copy'); } catch (_) {}
      t.remove(); return ok;
    }
  }
  document.addEventListener('click', async (ev) => {
    const btn = ev.target.closest('[data-share]');
    if (btn) {
      ev.preventDefault();
      const d = { title: btn.dataset.shareTitle, text: btn.dataset.shareText, url: btn.dataset.shareUrl };
      if (!menu.hidden && opener === btn) { closeMenu(true); return; }
      // Phones and some desktops have a system share sheet; use it, and fall back to our menu.
      if (navigator.share && matchMedia('(pointer: coarse)').matches) {
        try { await navigator.share(d); return; } catch (err) { if (err && err.name === 'AbortError') return; }
      }
      openMenu(btn, d);
      return;
    }
    if (ev.target.closest('[data-share-copy]') && current) {
      const ok = await copy(current.url);
      closeMenu(true);
      toast(ok ? 'Link copied' : 'Couldn’t copy. The link is shown in the menu.');
      return;
    }
    if (ev.target.closest('[data-share-to]')) { setTimeout(() => closeMenu(false), 0); return; }
    if (menu && !menu.hidden && !ev.target.closest('#share-menu')) closeMenu(false);
  });
  document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape') closeMenu(true); });
  addEventListener('resize', () => closeMenu(false));
  addEventListener('scroll', () => closeMenu(false), { passive: true });

  /* ---------------- print page ---------------- */
  const sheets = document.querySelector('[data-sheets]');
  if (sheets) {
    // Wrap each sheet in a frame and scale it to the frame's width; real millimetres stay for printing.
    sheets.querySelectorAll('.sheet').forEach((sh) => { const f = document.createElement('div'); f.className = 'sheet-frame'; sh.before(f); f.appendChild(sh); });
    const fit = () => sheets.querySelectorAll('.sheet-frame').forEach((f) => {
      const sh = f.firstElementChild; sh.style.transform = 'none';
      const k = f.clientWidth / sh.offsetWidth;
      sh.style.transform = `scale(${k})`; f.style.height = sh.offsetHeight * k + 'px';
    });
    new ResizeObserver(fit).observe(sheets);
    let pageStyle = document.createElement('style'); document.head.appendChild(pageStyle);
    function setPaper(p) {
      sheets.classList.toggle('paper-letter', p === 'letter');
      pageStyle.textContent = `@media print{@page{size:${p === 'letter' ? 'letter' : 'A4'};margin:0}}`;
      document.querySelectorAll('[data-paper]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.paper === p)));
      fit();
    }
    document.querySelectorAll('[data-paper]').forEach((b) => b.addEventListener('click', () => setPaper(b.dataset.paper)));
    const q = new URLSearchParams(location.search).get('paper');
    setPaper(q === 'letter' ? 'letter' : 'a4');
    const pb = document.querySelector('[data-print]');
    if (pb) pb.addEventListener('click', () => window.print());
    addEventListener('beforeprint', () => sheets.querySelectorAll('.sheet').forEach((sh) => { sh.style.transform = 'none'; }));
    addEventListener('afterprint', fit);
  }

  /* ---------------- phone menu: the page links fold under the hamburger (≤ 820 px) ---------------- */
  const head = document.querySelector('.site-head');
  const navBtn = document.querySelector('[data-nav-menu]');
  if (head && navBtn) {
    const setNav = (open, refocus) => {
      head.classList.toggle('nav-open', open);
      navBtn.setAttribute('aria-expanded', String(open));
      navBtn.setAttribute('aria-label', open ? 'Close menu' : 'Menu');
      if (open) { const first = head.querySelector('.nav-links a'); if (first) first.focus(); }
      else if (refocus) navBtn.focus();
    };
    navBtn.addEventListener('click', () => setNav(!head.classList.contains('nav-open'), false));
    document.addEventListener('click', (ev) => {
      if (!head.classList.contains('nav-open')) return;
      if (ev.target.closest('.nav-links a, .nav-links [data-share]')) { setNav(false, false); return; }  // the theme row keeps the menu open
      if (!ev.target.closest('.nav-links, [data-nav-menu]')) setNav(false, false);
    });
    document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && head.classList.contains('nav-open')) setNav(false, true); });
    matchMedia('(min-width: 821px)').addEventListener('change', (m) => { if (m.matches) setNav(false, false); });
  }

  /* ---------------- GitHub star count on the About page (quietly absent if GitHub doesn't answer) ---------------- */
  const starEl = document.querySelector('[data-stars]');
  if (starEl) {
    const show = (n) => { if (typeof n === 'number') { starEl.textContent = n.toLocaleString(); starEl.hidden = false; starEl.setAttribute('aria-label', `${n} stars`); } };
    let cached = null;
    try { cached = JSON.parse(sessionStorage.getItem('lotus-stars') || 'null'); } catch (_) {}
    if (cached) show(cached);
    else fetch('https://api.github.com/repos/ashikahmad/lotus', { headers: { Accept: 'application/vnd.github+json' } })
      .then((r) => (r.ok ? r.json() : null))
      .then((d) => { if (d) { show(d.stargazers_count); try { sessionStorage.setItem('lotus-stars', JSON.stringify(d.stargazers_count)); } catch (_) {} } })
      .catch(() => {});
  }

  /* ---------------- the deck ---------------- */
  const grid = document.querySelector('.deck-grid');
  if (!grid) return;
  const status = document.querySelector('[data-status]');
  const say = (t) => { if (status) status.textContent = t; };

  function setFlipped(flip, on, focus) {
    flip.classList.toggle('is-flipped', on);
    const back = flip.querySelector('.face--back');
    const front = flip.querySelector('.face--front');
    back.inert = on; front.inert = !on;
    if (focus) (on ? front.querySelector('.c-more') : back).focus({ preventScroll: true });
  }

  /* --- phones: the grid never moves; the tapped card lifts onto a centred stage over a dimmed page --- */
  const stage = window.lotusStage;
  const stageEl = stage && stage.el();
  const holder = stageEl && stageEl.querySelector('.stage-card');
  const EASE = 'cubic-bezier(.2,.8,.2,1)', DUR = 460;
  let busy = false, wasFlipped = false;

  // Animate the holder between a rect (the grid slot) and where it sits now (the centre).
  function fly(fromRect, reverse) {
    const to = holder.getBoundingClientRect();
    const k = fromRect.width / to.width;
    const away = { transform: `translate(${fromRect.left - to.left}px, ${fromRect.top - to.top}px) scale(${k})` };
    const frames = reverse ? [{ transform: 'none' }, away] : [away, { transform: 'none' }];
    const dim = stageEl.querySelector('.stage-dim'), x = stageEl.querySelector('.stage-close');
    const fade = reverse ? [{ opacity: 1 }, { opacity: 0 }] : [{ opacity: 0 }, { opacity: 1 }];
    if (reduceMotion()) {
      [dim, x].forEach((el) => el.animate(fade, { duration: 160, fill: reverse ? 'forwards' : 'none' }));
      return new Promise((r) => setTimeout(r, reverse ? 160 : 0));
    }
    [dim, x].forEach((el) => el.animate(fade, { duration: reverse ? 300 : 340, easing: 'ease', fill: reverse ? 'forwards' : 'none' }));
    return holder.animate(frames, { duration: DUR, easing: EASE, fill: reverse ? 'forwards' : 'none' }).finished;
  }
  async function openStage(item) {
    if (busy || stage.current()) return;
    busy = true;
    const flip = item.querySelector('.flip');
    wasFlipped = flip.classList.contains('is-flipped');
    const from = flip.getBoundingClientRect();
    stage.lift(item);
    history.pushState({ lotusStage: item.dataset.slug }, '');
    setFlipped(flip, true, false);
    say(`${item.dataset.name}, face up.`);
    await fly(from, false);
    flip.querySelector('.c-more').focus({ preventScroll: true });
    busy = false;
  }
  async function closeStage() {
    const cur = stage.current();
    if (busy || !cur) return;
    busy = true;
    const slot = cur.item.querySelector('.flip-slot').getBoundingClientRect();
    if (!wasFlipped) setFlipped(cur.flip, false, false);
    await fly(slot, true);
    stage.drop();
    holder.getAnimations().forEach((a) => a.cancel());
    stageEl.querySelectorAll('.stage-dim,.stage-close').forEach((el) => el.getAnimations().forEach((a) => a.cancel()));
    cur.item.querySelector('.face--back').focus({ preventScroll: true });
    say(wasFlipped ? '' : `${cur.item.dataset.name}, face down.`);
    wasFlipped = false; busy = false;
  }
  // Closing goes through history when opening added an entry, so the phone's back button and our close agree.
  const requestClose = () => { if (history.state && history.state.lotusStage) history.back(); else closeStage(); };
  if (stageEl) {
    stageEl.addEventListener('click', (ev) => {
      if (ev.target.closest('.c-more')) {                     // Details opens the card's page; coming back lands
        if (history.state && history.state.lotusStage) history.replaceState(null, '');   // in the grid, not the stage
        return;
      }
      requestClose();                                         // anything else (backdrop, ×, the card) closes
    });
    addEventListener('popstate', () => { if (stage.current() && !(history.state && history.state.lotusStage)) closeStage(); });
    document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && stage.current()) requestClose(); });
    // Rotating to a wide screen while a card is lifted: put it back without ceremony.
    matchMedia('(max-width: 600px)').addEventListener('change', (m) => {
      if (!m.matches && stage.current()) { const c = stage.drop(); if (!wasFlipped) setFlipped(c.flip, false, false); busy = false; }
    });
  }

  /* --- wide screens: cards turn over in place --- */
  let allMode = false;   // after "Flip all", taps turn single cards without touching the rest
  let pending = null;    // the previously open card turns back just after the new one opens
  function flushPending(keep) {
    if (!pending) return;
    clearTimeout(pending.timer);
    pending.cards.forEach((f) => { if (f !== keep) setFlipped(f, false, false); });
    pending = null;
  }

  grid.addEventListener('click', (ev) => {
    if (ev.target.closest('.c-more')) return;            // Details/About opens the card's page
    const flip = ev.target.closest('.flip');
    if (!flip) return;
    if (narrow() && stageEl) { openStage(flip.closest('.deck-item')); return; }
    const keyboard = ev.detail === 0;
    if (flip.classList.contains('is-flipped')) {         // tap a face-up card: turn it back
      if (pending) pending.cards = pending.cards.filter((f) => f !== flip);
      setFlipped(flip, false, keyboard);
      return;
    }
    const others = allMode ? [] : [...grid.querySelectorAll('.flip.is-flipped')].filter((f) => f !== flip);
    setFlipped(flip, true, keyboard);
    flushPending(flip);
    if (others.length) pending = { cards: others, timer: setTimeout(() => flushPending(), reduceMotion() ? 0 : 520) };
  });

  const allBtn = document.querySelector('[data-flip-all]');
  if (allBtn) allBtn.addEventListener('click', () => {
    const on = allBtn.getAttribute('aria-pressed') !== 'true';
    allMode = on; flushPending();
    allBtn.setAttribute('aria-pressed', String(on));
    allBtn.querySelector('span').textContent = on ? 'Turn all face down' : 'Flip all';
    const flips = [...grid.querySelectorAll('.deck-item:not([hidden]) .flip')];
    flips.forEach((f, i) => setTimeout(() => {
      f.classList.toggle('is-flipped', on);
      f.querySelector('.face--back').inert = on; f.querySelector('.face--front').inert = !on;
    }, reduceMotion() ? 0 : i * 45));
    say(on ? 'All cards turned face up.' : 'All cards turned face down.');
  });

  const shuffleBtn = document.querySelector('[data-shuffle]');
  if (shuffleBtn) shuffleBtn.addEventListener('click', () => {
    const cover = grid.querySelector('.deck-item--cover');
    const items = [...grid.children].filter((it) => it !== cover);
    for (let i = items.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [items[i], items[j]] = [items[j], items[i]];
    }
    const apply = () => { items.forEach((it) => grid.appendChild(it)); if (cover) grid.appendChild(cover); };
    if (document.startViewTransition && !reduceMotion()) {
      const all = [...grid.children];
      all.forEach((it, i) => { it.style.viewTransitionName = `slot-${i}`; it.style.viewTransitionClass = 'deck-slot'; });
      document.startViewTransition(apply).finished.finally(() => all.forEach((it) => { it.style.viewTransitionName = ''; it.style.viewTransitionClass = ''; }));
    } else apply();
    say('Deck shuffled.');
  });

  const chips = [...document.querySelectorAll('.chip[data-filter]')];
  chips.forEach((chip) => chip.addEventListener('click', () => {
    const f = chip.dataset.filter;
    chips.forEach((c) => { const on = c === chip; c.classList.toggle('is-on', on); c.setAttribute('aria-pressed', String(on)); });
    let n = 0;
    grid.querySelectorAll('.deck-item').forEach((it) => {
      const show = f === 'all' || it.dataset.cat === f;
      it.hidden = !show; if (show) n++;
    });
    say(`Showing ${n} card${n === 1 ? '' : 's'}.`);
  }));
})();
