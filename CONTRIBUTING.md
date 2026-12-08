# Contributing

## Adding a slide type
1. Add the type to `REQUIRED` or `KNOWN` in `scripts/check_deck.py`, and add any alias to `ALIASES`.
2. Add a row to the slide type table in `references/outline-format.md`.
3. Add a message section to `references/slide-messages.md` with a good and a bad headline.

## Changing a rule
Keep the rule as a single check with an OK, WARN or FAIL outcome. Explain the threshold in the docstring and in `SKILL.md`. If the threshold is a judgement call, make it a WARN, not a FAIL.

## Testing the checker
```sh
python -I scripts/check_deck.py scripts/examples/deck.sample.md
python -I scripts/check_deck.py scripts/examples/deck.bad.md
python -I scripts/check_deck.py scripts/examples/deck.sample.json
```

The markdown sample must score 100. The bad sample must score below 50. The JSON sample is the same deck and must score the same as the markdown sample.

## Samples
Sample figures are illustrative. Keep them obviously invented in shape and never copy real client decks into `scripts/examples/`.

## Style
Plain words. No em or en dashes. No monospace display type in any example.
