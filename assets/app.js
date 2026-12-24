// LOTUS — flip cards, flip all, shuffle, filter by suit
(function () {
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

  let allMode = false; // true after "Flip all": taps then turn single cards back without touching the rest

  grid.addEventListener('click', (ev) => {
    if (ev.target.closest('.c-more')) return;              // Details opens the card's page
    const flip = ev.target.closest('.flip');
    if (!flip) return;
    const keyboard = ev.detail === 0;
    if (flip.classList.contains('is-flipped')) {           // tap a face-up card: turn it back
      if (pending && pending.cards.includes(flip)) pending.cards = pending.cards.filter((f) => f !== flip);
      setFlipped(flip, false, keyboard);
      return;
    }
    setFlipped(flip, true, keyboard);
    if (!allMode) {                                        // one card face up at a time:
      flushPending(flip);                                  // finish any earlier hand-off first
      const others = [...grid.querySelectorAll('.flip.is-flipped')].filter((f) => f !== flip);
      if (!others.length) return;
      const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
      pending = { cards: others, timer: setTimeout(() => flushPending(), reduce ? 0 : 520) };
    }
  });

  // The previously open card turns back shortly after the new one opens, not at the same moment.
  let pending = null;
  function flushPending(keep) {
    if (!pending) return;
    clearTimeout(pending.timer);
    pending.cards.forEach((f) => { if (f !== keep) setFlipped(f, false, false); });
    pending = null;
  }

  const allBtn = document.querySelector('[data-flip-all]');
  if (allBtn) allBtn.addEventListener('click', () => {
    const on = allBtn.getAttribute('aria-pressed') !== 'true';
    allMode = on;
    flushPending();
    allBtn.setAttribute('aria-pressed', String(on));
    allBtn.querySelector('span').textContent = on ? 'Turn all face down' : 'Flip all';
    const flips = [...grid.querySelectorAll('.deck-item:not([hidden]) .flip')];
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    flips.forEach((f, i) => setTimeout(() => setFlipped(f, on, false), reduce ? 0 : i * 45));
    say(on ? 'All cards turned face up.' : 'All cards turned face down.');
  });

  const shuffleBtn = document.querySelector('[data-shuffle]');
  if (shuffleBtn) shuffleBtn.addEventListener('click', () => {
    const items = [...grid.children];
    for (let i = items.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [items[i], items[j]] = [items[j], items[i]];
    }
    items.forEach((it) => grid.appendChild(it));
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
