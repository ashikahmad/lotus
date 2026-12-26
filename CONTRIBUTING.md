# Contributing to LOTUS

LOTUS is a small, curated deck: 16 cards (a cover and 15 laws) in four suits, printed on four sheets.
Keeping it small is the point, so contributions are welcome in a few specific ways, and the owner
(@ashikahmad) makes the final call on everything.

## What's welcome

- **Fix a fact or a source.** A wrong date, a misattributed origin, a broken or weak source link, a typo.
  Open a [Fix a fact](https://github.com/ashikahmad/lotus/issues/new?template=fix-a-fact.yml) issue, or send a
  pull request that edits `tools/laws.py`. Please include a source for any factual change.
- **Suggest a law.** Open a [Suggest a law](https://github.com/ashikahmad/lotus/issues/new?template=suggest-a-law.yml)
  issue. Vote for suggestions you like with a 👍 reaction on the issue (not a "+1" comment).

## What's not being taken

- New site features, pages or settings.
- Illustrations or redesigns. The cards share one hand-made style and stay that way. You can describe an idea in
  an issue, though.
- Translations. The deck is English only for now; each language would multiply the print files and checks.
- Growing the deck beyond 16 cards. A new law replaces an existing one (see below).

## What makes a good law for the deck

A suggestion has the best chance when it is:

1. **An established, named idea**: a law, razor, principle or effect that people already know by that name, with a
   traceable origin (a person, a paper or a book). Not a quote, proverb or saying, and not something newly coined.
2. **Useful outside its home field.** Someone outside that field should recognise it in everyday work or life.
3. **Short enough for a card.** It can be stated in one sentence of about 20 words or fewer.
4. **Not already covered.** Not in the deck, and not a near-twin of a card that's there.
5. **Neutral.** Not a political, religious or partisan claim, and not a joke "law".

In the issue, say which suit it fits (Time & Work, Thinking, People, or Luck & Leverage), and which current card it
could replace, if any.

One law per issue, please. Issues that list many laws, or don't fit the points above, may be closed with a short note.

## How suggestions are chosen

- The deck stays at 16 cards. A new law goes in only by replacing a card, or by waiting for a possible expansion pack
  of a fixed size (8 or 16 cards, so it prints on whole sheets).
- 👍 reactions show what people want. They inform the decision but don't decide it.
- Every accepted law needs a clear source and an illustration in the deck's style, which the owner draws.
- No reply doesn't mean no; suggestions are reviewed in batches.

## Working on the site

The pages are generated: content lives in `tools/laws.py`, and `python3 tools/build.py` writes the site.
Run `python3 tools/test_build.py` before sending a pull request. See [README.md](README.md) for details.
